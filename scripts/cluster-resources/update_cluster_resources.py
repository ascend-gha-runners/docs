#!/usr/bin/env python3
"""Regenerate cluster resource overview and repo-to-cluster mapping.

Inputs:
  - scripts/cluster-resources/inventory.json (physical snapshot, local refresh)
  - opensourceways/ascend-ci-deployment (providers via --deployment-dir,
    DEPLOYMENT_REPO_DIR, or shallow clone of the public repo)

Outputs:
  - docs/assets/cluster-resources.json
  - CLUSTER_RESOURCES_START/END block in docs/cluster-resources.md

Requires PyYAML (pip install pyyaml).
"""

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is required: pip install pyyaml")

DEPLOYMENT_REPO = "opensourceways/ascend-ci-deployment"
CST = timezone(timedelta(hours=8))
HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent
RUNNER_VALUES_DIR = "argocd/runner-values"
FEDSCHED_NAMESPACE_PREFIX = "arc-fedsched"
RETIRED_CLUSTERS = {"sh-001"}

CLUSTER_REGIONS = {
    "ascend-hk-001": "香港",
    "wlcb-001": "乌兰察布",
    "wlcb-002": "乌兰察布",
    "gy-001": "贵阳",
    "openmerlin-guiyang-003": "贵阳",
    "openmerlin-guiyang-004": "贵阳",
    "openmerlin-guiyang-005": "贵阳",
    "openmerlin-guiyang-006": "贵阳",
    "karc": "苏州（线下）",
    "cn12-001": "华北三",
    "aiframework": "华北三",
    "mind-third-ci": "华北三",
    "sh-002": "上海",
}

FAMILY_CHIPS = {
    "a2-1980": ["910B1", "910B2", "910B3", "910B4", "910B4-1"],
    "a3-n": ["Ascend910"],
    "a5": ["Ascend950PR", "Ascend950DT"],
}

FAMILY_LABELS = {
    "a2-1980": "A2（910B 系列）",
    "a3-n": "A3（Ascend910）",
    "a5": "A5（950 系列）",
}

GROUP_LABELS = {
    "A2": "A2",
    "A3": "A3",
    "A5": "A5",
    "310P": "310P",
    "其他": "其他",
}

RESOURCE_ROWS = [
    ("A2", "a2b1", "910B1", ["910B1"], None),
    ("A2", "a2b2", "910B2（线下 karc）", ["910B2"], None),
    ("A2", "a2b3", "910B3", ["910B3"], None),
    ("A2", "a2b4", "910B4 / 910B4-1", ["910B4", "910B4-1"], None),
    ("A3", "a3-800i", "800I(560T)", ["Ascend910"], "800I"),
    ("A3", "a3-800t", "800T(752T)", ["Ascend910"], "800T"),
    ("A5", "a5-950pr", "Ascend950PR", ["Ascend950PR"], None),
    ("A5", "a5-950dt", "Ascend950DT", ["Ascend950DT"], None),
    ("310P", "310p3", "310P3", ["310P3"], None),
]

SHORT_CHIPS = {
    "a2b1": "910B1",
    "a2b2": "910B2",
    "a2b3": "910B3",
    "a2b4": "910B4 / B4-1",
    "a3-800i": "560T",
    "a3-800t": "752T",
    "a5-950pr": "950PR",
    "a5-950dt": "950DT",
    "310p3": "310P3",
}

# Allocatable scheduling units per physical card.
UNITS_PER_CARD = {
    "Ascend910": 2,
    "310P3": 2,
}

# Chips with a confirmed multi-die mapping; None means die count is unknown.
DIE_PER_CARD = {
    "Ascend910": 2,
    "310P3": None,
}


def chip_has_die_count(chip):
    return DIE_PER_CARD.get(chip, 1) is not None


def chip_shows_die(chip):
    value = DIE_PER_CARD.get(chip, 1)
    return value is not None and value > 1


POOL_ORDER = [
    "a2b1",
    "a2b2",
    "a2b3",
    "a2b4",
    "a2b1b3",
    "a2",
    "a3-800i",
    "a3-800t",
    "a3",
    "a5-950pr",
    "a5-950dt",
    "a5",
]


def natural_key(value):
    return [int(part) if part.isdigit() else part for part in re.split(r"(\d+)", value)]


def string_list(value):
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [str(v) for v in value]
    return []


def clone_deployment_repo():
    tmp = tempfile.mkdtemp(prefix="ascend-ci-deployment-")
    dest = os.path.join(tmp, "repo")
    token = os.environ.get("GH_TOKEN", "").strip()
    # Git smart-HTTP uses Basic auth (x-access-token:<token>); a bearer extraheader
    # is rejected by git clone here. Sanitize token from any error message below.
    if token:
        url = f"https://x-access-token:{token}@github.com/{DEPLOYMENT_REPO}.git"
    else:
        url = f"https://github.com/{DEPLOYMENT_REPO}.git"
    env = dict(os.environ)
    env["GIT_TERMINAL_PROMPT"] = "0"
    cmd = ["git", "clone", "--depth", "1", "--quiet", url, dest]
    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        env=env,
    )
    if proc.returncode != 0:
        shutil.rmtree(tmp, ignore_errors=True)
        msg = (proc.stderr or proc.stdout or "").replace(token, "***") if token else (proc.stderr or proc.stdout or "")
        raise SystemExit("failed to clone deployment repo: " + msg.strip()[-300:])
    return Path(dest), tmp


def resolve_deployment_dir(arg):
    if arg:
        p = Path(arg).resolve()
        if not p.is_dir():
            raise SystemExit(f"deployment dir not found: {p}")
        return p, None
    env = os.environ.get("DEPLOYMENT_REPO_DIR")
    if env:
        p = Path(env).resolve()
        if not p.is_dir():
            raise SystemExit(f"DEPLOYMENT_REPO_DIR not found: {p}")
        return p, None
    return clone_deployment_repo()


def load_federations(root):
    feds = {}
    fed_dir = root / "manifests" / "arc-fedsched" / "prod-host"
    for path in sorted(fed_dir.glob("federation-*.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        if isinstance(data, dict) and data.get("name"):
            feds[str(data["name"])] = data
    return feds


def load_runner_values(root):
    """Federated runner definitions live in argocd/runner-values/*.yaml."""
    files = []
    rv_dir = root / RUNNER_VALUES_DIR
    if not rv_dir.is_dir():
        return files
    for path in sorted(rv_dir.glob("*.y*ml")):
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        except Exception as exc:
            print(f"WARN {path.name}: yaml parse failed: {exc}", file=sys.stderr)
            continue
        if not isinstance(data, dict):
            continue
        ns = str(data.get("namespace") or "")
        if not ns.startswith(FEDSCHED_NAMESPACE_PREFIX):
            continue
        files.append((path, data))
    return files


def values_affinity_chips(values):
    g = values.get("gha-runner-scale-set")
    if g is None:
        g = values  # runner-values tier scaleSetValues has template at top level
    if not isinstance(g, dict):
        return []
    spec = (g.get("template") or {}).get("spec") or {}
    chips = []
    node_selector = spec.get("nodeSelector") or {}
    chips.extend(string_list(node_selector.get("node.kubernetes.io/npu.chip.name")))
    aff = spec.get("affinity") or {}
    required = (
        (aff.get("nodeAffinity") or {}).get(
            "requiredDuringSchedulingIgnoredDuringExecution"
        )
        or {}
    )
    for term in required.get("nodeSelectorTerms") or []:
        for expr in term.get("matchExpressions") or []:
            if expr.get("key") == "node.kubernetes.io/npu.chip.name":
                chips.extend(string_list(expr.get("values")))
    seen = []
    for chip in chips:
        if chip not in seen:
            seen.append(chip)
    return seen


def derive_tag(fed_name, name, effective_chips):
    if fed_name == "a5":
        s = set(effective_chips)
        if s == {"Ascend950PR"}:
            return "a5-950pr"
        if s == {"Ascend950DT"}:
            return "a5-950dt"
        return "a5"
    if fed_name == "a3-n":
        if "a3-800i" in name:
            return "a3-800i"
        if "a3-800t" in name:
            return "a3-800t"
        return "a3"
    if fed_name == "a2-1980":
        s = set(effective_chips)
        if s == {"910B1", "910B3"}:
            return "a2b1b3"
        if s == {"910B1"}:
            return "a2b1"
        if s == {"910B3"}:
            return "a2b3"
        if s and s <= {"910B4", "910B4-1"}:
            return "a2b4"
        if s == {"910B2"}:
            return "a2b2"
        return "a2"
    return fed_name


def build_mapping(deployment_dir, inventory, feds, runner_values):
    clusters_inv = inventory.get("clusters") or {}
    scale_sets = {}
    for fed_name, fed in feds.items():
        for ss in fed.get("scaleSets") or []:
            if not isinstance(ss, dict) or not ss.get("name"):
                continue
            if ss["name"] in scale_sets:
                raise SystemExit(f"duplicate federation scaleSet name: {ss['name']}")
            scale_sets[str(ss["name"])] = (fed_name, fed, ss)

    records = []
    org_records = []
    warnings = []
    used_chips = defaultdict(set)
    for path, data in runner_values:
        ns = str(data.get("namespace") or "")
        org = str(data.get("org") or "")
        repo_name = str(data.get("repo") or "")
        tiers = data.get("tiers")
        if not isinstance(tiers, dict):
            continue
        for tier_name, tier in tiers.items():
            if not isinstance(tier, dict):
                continue
            ssv = tier.get("scaleSetValues") or {}
            if tier.get("maxRunners") == 0 or ssv.get("maxRunners") == 0:
                continue
            t_url = str(tier.get("githubConfigUrl") or data.get("githubConfigUrl") or "")
            match = re.search(r"github\.com/([^/\s#]+)/([^/\s#]+)", t_url)
            org_match = re.search(r"github\.com/([^/\s#]+?)/?$", t_url.strip())
            is_org_pool = False
            org_owner = org
            if match:
                repo = f"{match.group(1)}/{match.group(2).rstrip('/')}"
            elif org_match:
                is_org_pool = True
                org_owner = org_match.group(1)
            elif repo_name == "org" or not repo_name:
                is_org_pool = True
            else:
                repo = f"{org}/{repo_name}"
            rsn = str(tier.get("releaseName") or tier_name)
            labels = [str(x) for x in string_list(tier.get("scaleSetLabels"))]
            if not labels:
                labels = [rsn]
            if rsn not in scale_sets:
                warnings.append(f"{path.name}/{tier_name}: releaseName {rsn} not found in federation configs")
                continue
            fed_name, fed, ss = scale_sets[rsn]
            ss_ns = str(ss.get("namespace") or "")
            if ss_ns and ss_ns != ns:
                warnings.append(f"{path.name}/{tier_name}: namespace {ns} != federation scaleSet namespace {ss_ns}")
                continue
            members = [str(x) for x in string_list(ss.get("members"))]
            if not members:
                members = [
                    str(m.get("name"))
                    for m in fed.get("members") or []
                    if isinstance(m, dict) and m.get("name")
                ]
            members = [m for m in members if m not in RETIRED_CLUSTERS]
            if not members:
                continue
            ss_selector = ss.get("nodeSelector") or {}
            explicit_chips = string_list(ss_selector.get("node.kubernetes.io/npu.chip.name"))
            if not explicit_chips:
                explicit_chips = values_affinity_chips(tier.get("scaleSetValues") or {})

            family_chips = FAMILY_CHIPS.get(fed_name)
            targets = []
            present_chips = set()
            for cluster in members:
                cluster_inv = clusters_inv.get(cluster) or {}
                allowed = set(explicit_chips) if explicit_chips else (
                    set(family_chips) if family_chips else set(cluster_inv)
                )
                machines = 0
                physical_cards = 0
                dies = 0
                show_die = False
                for chip, rec in cluster_inv.items():
                    if chip in allowed:
                        rec_machines = int(rec.get("machines") or 0)
                        machines += rec_machines
                        units = int(rec.get("cards") or 0)
                        physical_cards += units // UNITS_PER_CARD.get(chip, 1)
                        if chip_shows_die(chip):
                            dies += units
                        if rec_machines or units:
                            show_die = show_die or chip_shows_die(chip)
                        if rec_machines > 0:
                            present_chips.add(chip)
                            used_chips[cluster].add(chip)
                targets.append(
                    {
                        "cluster": cluster,
                        "machines": machines,
                        "physical_cards": physical_cards,
                        "dies": dies,
                        "show_die": show_die,
                    }
                )
            effective_chips = sorted(explicit_chips) if explicit_chips else sorted(present_chips)
            tag = derive_tag(fed_name, rsn, effective_chips)
            rec = {
                    "repo": "" if is_org_pool else repo,
                    "org": org_owner,
                    "name": rsn,
                    "label": labels[0],
                    "aliases": labels[1:],
                    "federation": fed_name,
                    "family_label": FAMILY_LABELS.get(fed_name, fed_name),
                    "tag": tag,
                    "chips": effective_chips,
                    "present_chips": sorted(present_chips),
                    "chip_explicit": bool(explicit_chips),
                    "members": members,
                    "targets": targets,
                }
            if is_org_pool:
                org_records.append(rec)
            else:
                records.append(rec)

    # Group scale sets of one repo into display pools.
    grouped = defaultdict(list)
    for rec in records:
        key = (
            rec["repo"],
            rec["tag"],
            tuple(rec["chips"]),
            tuple(rec["members"]),
        )
        grouped[key].append(rec)

    repo_map = {}
    for (repo, tag, chips, members), recs in grouped.items():
        labels = sorted({r["label"] for r in recs}, key=natural_key)
        aliases = sorted(
            {alias for r in recs for alias in r["aliases"]} - set(labels),
            key=natural_key,
        )
        targets = recs[0]["targets"]
        # Merge targets in case records somehow differ (they share members).
        if any(r["targets"] != targets for r in recs):
            by_cluster = {}
            for r in recs:
                for t in r["targets"]:
                    prev = by_cluster.get(t["cluster"])
                    if prev is None or (
                        t["machines"],
                        t["physical_cards"],
                        t["dies"],
                    ) > (
                        prev["machines"],
                        prev["physical_cards"],
                        prev["dies"],
                    ):
                        by_cluster[t["cluster"]] = t
            targets = list(by_cluster.values())
        targets = sorted(targets, key=lambda t: t["cluster"].lower())
        total_machines = sum(t["machines"] for t in targets)
        total_physical_cards = sum(t["physical_cards"] for t in targets)
        total_dies = sum(t["dies"] for t in targets)
        present_chips = sorted({c for r in recs for c in r["present_chips"]})
        missing_chips = sorted(set(chips) - set(present_chips))
        show_die = any(chip_shows_die(c) for c in chips)
        pool = {
            "tag": tag,
            "chips": list(chips),
            "present_chips": present_chips,
            "missing_chips": missing_chips,
            "chip_explicit": recs[0]["chip_explicit"],
            "federation": recs[0]["federation"],
            "family_label": recs[0]["family_label"],
            "members": list(members),
            "targets": targets,
            "show_die": show_die,
            "total_machines": total_machines,
            "total_physical_cards": total_physical_cards,
            "total_dies": total_dies,
            "labels": labels,
            "aliases": aliases,
        }
        repo_map.setdefault(repo, []).append(pool)

    def pool_sort_key(pool):
        tag = pool["tag"]
        rank = POOL_ORDER.index(tag) if tag in POOL_ORDER else len(POOL_ORDER)
        return (rank, tag, pool["members"], pool["chips"])

    out = {}
    for repo in sorted(repo_map, key=str.lower):
        pools = sorted(repo_map[repo], key=pool_sort_key)
        out[repo] = {
            "pools": pools,
            "label_count": len({lbl for p in pools for lbl in p["labels"]}),
            "alias_count": len({alias for p in pools for alias in p["aliases"]}),
            "federations": sorted({p["federation"] for p in pools}),
        }
    org_out = {}
    for owner in sorted({r["org"] for r in org_records if r.get("org")}, key=str.lower):
        recs = [r for r in org_records if r.get("org") == owner]
        labels = sorted({lbl for r in recs for lbl in ([r["label"]] + r["aliases"])}, key=natural_key)
        org_out[owner] = {
            "labels": labels,
            "label_count": len(labels),
            "members": sorted({m for r in recs for m in r["members"]}, key=str.lower),
            "federations": sorted({r["federation"] for r in recs}),
            "tier_count": len(recs),
        }
    if warnings:
        for warning in warnings:
            print("WARN " + warning, file=sys.stderr)
    return out, used_chips, org_out


def build_overview(inventory, used_chips, rows_config=None, short_chips=None):
    clusters_inv = inventory.get("clusters") or {}
    clusters = sorted(clusters_inv, key=str.lower)
    config = list(rows_config or RESOURCE_ROWS)
    short_map = short_chips or SHORT_CHIPS
    mapped_chips = {chip for _, _, _, chips, _ in config for chip in chips}
    extra_chips = sorted(
        {chip for c in clusters for chip in (clusters_inv.get(c) or {})} - mapped_chips
    )
    for chip in extra_chips:
        config.append(("其他", chip, chip, [chip], None))

    groups = []
    rows_out = []
    cluster_total_machines = defaultdict(int)
    cluster_total_physical_cards = defaultdict(int)
    cluster_total_dies = defaultdict(int)
    cluster_total_scheduling_units = defaultdict(int)
    cluster_total_show_die = defaultdict(bool)
    total_machines = 0
    total_physical_cards = 0
    total_dies = 0
    total_scheduling_units = 0
    for group, key, chip_label, chips, variant in config:
        if not groups or groups[-1] != group:
            groups.append(group)
        per_cluster = {}
        row_machines = 0
        row_physical_cards = 0
        row_dies = 0
        row_scheduling_units = 0
        row_show_die = any(chip_shows_die(chip) for chip in chips)
        for cluster in clusters:
            machines = 0
            physical_cards = 0
            dies = 0
            scheduling_units = 0
            active = False
            breakdown = []
            allowed = used_chips.get(cluster, set())
            for chip, rec in (clusters_inv.get(cluster) or {}).items():
                if chip not in chips:
                    continue
                if variant:
                    for part in rec.get("breakdown") or []:
                        if part.get("variant") != variant:
                            continue
                        part_machines = int(part.get("machines") or 0)
                        part_units = int(part.get("cards") or 0)
                        machines += part_machines
                        physical_cards += part_units // UNITS_PER_CARD.get(chip, 1)
                        scheduling_units += part_units
                        if chip_shows_die(chip):
                            dies += part_units
                        if part_machines and chip_shows_die(chip):
                            cluster_total_show_die[cluster] = True
                        if part_machines and chip in allowed:
                            active = True
                    continue
                rec_machines = int(rec.get("machines") or 0)
                machines += rec_machines
                units = int(rec.get("cards") or 0)
                physical_cards += units // UNITS_PER_CARD.get(chip, 1)
                scheduling_units += units
                if chip_shows_die(chip):
                    dies += units
                if chip_shows_die(chip) and (rec_machines or units):
                    cluster_total_show_die[cluster] = True
                if chip in allowed:
                    active = True
                for part in rec.get("breakdown") or []:
                    breakdown.append(
                        {
                            "label": str(part.get("label") or ""),
                            "machines": int(part.get("machines") or 0),
                            "physical_cards": int(part.get("cards") or 0)
                            // UNITS_PER_CARD.get(chip, 1),
                        }
                    )
            if machines or physical_cards:
                cell = {
                    "machines": machines,
                    "physical_cards": physical_cards,
                    "dies": dies,
                    "scheduling_units": scheduling_units,
                    "active": active,
                }
                if breakdown:
                    cell["breakdown"] = breakdown
                per_cluster[cluster] = cell
            row_machines += machines
            row_physical_cards += physical_cards
            row_dies += dies
            row_scheduling_units += scheduling_units
            cluster_total_machines[cluster] += machines
            cluster_total_physical_cards[cluster] += physical_cards
            cluster_total_dies[cluster] += dies
            cluster_total_scheduling_units[cluster] += scheduling_units
        total_machines += row_machines
        total_physical_cards += row_physical_cards
        total_dies += row_dies
        total_scheduling_units += row_scheduling_units
        rows_out.append(
            {
                "group": group,
                "key": key,
                "variant": variant,
                "chip_label": chip_label,
                "short": short_map.get(key, chip_label),
                "chips": chips,
                "show_die": row_show_die,
                "clusters": per_cluster,
                "machines": row_machines,
                "physical_cards": row_physical_cards,
                "dies": row_dies,
                "scheduling_units": row_scheduling_units,
                "active": any(rec["active"] for rec in per_cluster.values()),
            }
        )
    rows_out = [
        row
        for row in rows_out
        if row["machines"] or row["physical_cards"] or row["dies"]
    ]
    groups = []
    for row in rows_out:
        if not groups or groups[-1] != row["group"]:
            groups.append(row["group"])
    cluster_arch = inventory.get("cluster_arch") or {}
    return {
        "groups": groups,
        "clusters": clusters,
        "cluster_regions": {
            c: CLUSTER_REGIONS.get(c, "") for c in clusters
        },
        "cluster_arch": {
            c: cluster_arch.get(c, "") for c in clusters
        },
        "rows": rows_out,
        "cluster_totals": {
            c: {
                "machines": cluster_total_machines[c],
                "physical_cards": cluster_total_physical_cards[c],
                "dies": cluster_total_dies[c],
                "scheduling_units": cluster_total_scheduling_units[c],
                "show_die": cluster_total_show_die[c],
            }
            for c in clusters
        },
        "total_machines": total_machines,
        "total_physical_cards": total_physical_cards,
        "total_dies": total_dies,
        "total_scheduling_units": total_scheduling_units,
        "total_show_die": any(row["show_die"] for row in rows_out),
    }


def esc(value):
    return html.escape(str(value), quote=True)


def breakdown_text(breakdown):
    return " · ".join(
        f'{part["machines"]} × {part["label"]}'
        for part in (breakdown or [])
        if part.get("machines")
    )


def count_display(machines, physical_cards, dies, show_die, breakdown=None, arch=""):
    text = f"<strong>{machines}</strong> / {physical_cards}"
    if show_die:
        text += f'<span class="resource-die">({dies} die)</span>'
    bd = breakdown_text(breakdown)
    if bd:
        text += f'<span class="resource-model-breakdown">{esc(bd)}</span>'
    if arch:
        text += f'<span class="resource-cell-arch">[{esc(arch)}]</span>'
    return text


def count_title(machines, physical_cards, dies, show_die, breakdown=None):
    text = f"{machines} 台 / {physical_cards} 卡"
    if show_die:
        text += f" / {dies} die"
    bd = breakdown_text(breakdown)
    if bd:
        text += f"（{bd}）"
    return text


def render_block(data):
    inv = data["inventory"]
    ov = data["overview"]
    repos = data["repos"]
    clusters = ov["clusters"]
    rows = ov["rows"]
    groups = []
    for row in rows:
        if not groups or groups[-1][0] != row["group"]:
            groups.append((row["group"], []))
        groups[-1][1].append(row)
    n_cols = 2 + len(rows)
    lines = []
    lines.append("<!-- CLUSTER_RESOURCES_START -->")
    lines.append('<div class="cluster-stats resource-stats">')
    stats = [
        (len(clusters), "物理集群"),
        (ov["total_machines"], "物理机器"),
        (ov["total_physical_cards"], "NPU 物理卡"),
        (ov["total_scheduling_units"], "NPU 调度单元"),
        (ov["total_dies"], "NPU die（A3）"),
        (len(repos), "联邦仓库"),
    ]
    for num, label in stats:
        lines.append('  <div class="stat-card">')
        lines.append(f'    <span class="stat-num">{num}</span>')
        lines.append(f'    <span class="stat-label">{esc(label)}</span>')
        lines.append("  </div>")
    lines.append("</div>")
    lines.append(
        '<p class="cluster-legend">'
        f'生成时间：<code>{esc(data["generated_at"])}</code> · '
        f'物理盘点：<code>{esc(inv.get("generated_at", ""))}</code> · '
        "单元格格式：<code>机器台数 / 物理卡数</code>，仅 A3 910C 另标 <code>(die 数)</code>；"
        "物理卡 = allocatable ÷ 每卡调度单元数（A3、310P3 为 2，A2/A5 为 1），"
        "调度单元 = K8s allocatable（A3 16/台、310P3 8/台、A2/A5 8/台）；"
        "NPU die 卡片只汇总已确认 2 die/卡的 A3 910C（310P3 die 未确认，不计入）；"
        "A3 按 a3-800i（560T）/ a3-800t（752T）分列；"
        "单元格内 [amd64] / [arm64] 表示集群节点架构；"
        "灰色表示未参与 Karmada 联邦或未被联邦选择器命中，仓库查询不会路由到这些资源。"
        "组织级共享池按 org 计入 JSON 的 orgs 字段，不计入上方联邦仓库数。"
        "</p>"
    )
    lines.append('<div class="resource-table-wrap">')
    lines.append('<table class="resource-table" data-resource-overview>')
    lines.append("  <thead>")
    lines.append("    <tr>")
    lines.append('      <th rowspan="2" class="resource-cluster-col">集群</th>')
    for group, group_rows in groups:
        group_label = GROUP_LABELS.get(group, group)
        group_class = (
            "resource-group-col"
            if any(row["active"] for row in group_rows)
            else "resource-group-col resource-group-inactive"
        )
        lines.append(
            f'      <th colspan="{len(group_rows)}" class="{group_class}">'
            f"{esc(group_label)}</th>"
        )
    lines.append('      <th rowspan="2" class="resource-total-col">合计</th>')
    lines.append("    </tr>")
    lines.append("    <tr>")
    for _group, group_rows in groups:
        for row in group_rows:
            subcol_class = (
                "resource-subcol"
                if row["active"]
                else "resource-subcol resource-subcol-inactive"
            )
            lines.append(
                f'      <th class="{subcol_class}">'
                f'<span class="resource-subkey">{esc(row["key"])}</span>'
                f'<span class="resource-subhead">{esc(row["short"])}</span>'
                "</th>"
            )
    lines.append("    </tr>")
    lines.append("  </thead>")
    lines.append("  <tbody>")
    for cluster in clusters:
        row_active = any(
            (row["clusters"].get(cluster) or {}).get("active") for row in rows
        )
        row_class = "" if row_active else ' class="resource-row-inactive"'
        lines.append(f"    <tr{row_class}>")
        region = ov.get("cluster_regions", {}).get(cluster, "")
        region_html = (
            f'<span class="resource-cluster-region">{esc(region)}</span>'
            if region
            else ""
        )
        arch = ov.get("cluster_arch", {}).get(cluster, "")
        lines.append(
            '      <td class="resource-cluster-cell">'
            f'<span class="resource-cluster-name">{esc(cluster)}</span>'
            f"{region_html}</td>"
        )
        for row in rows:
            rec = row["clusters"].get(cluster)
            if rec:
                cell_class = "" if rec["active"] else ' class="resource-cell-inactive"'
                breakdown = rec.get("breakdown")
                title = (
                    f'{esc(cluster)} · {esc(row["key"])}: '
                    f'{count_title(rec["machines"], rec["physical_cards"], rec["dies"], row["show_die"], breakdown)}'
                )
                display = count_display(
                    rec["machines"],
                    rec["physical_cards"],
                    rec["dies"],
                    row["show_die"],
                    breakdown,
                    arch,
                )
                lines.append(
                    f'      <td{cell_class}><span class="resource-cell" '
                    f'title="{title}">{display}</span></td>'
                )
            else:
                lines.append('      <td class="resource-cell-empty">–</td>')
        total = ov["cluster_totals"].get(cluster) or {
            "machines": 0,
            "physical_cards": 0,
            "dies": 0,
            "show_die": False,
        }
        total_display = count_display(
            total["machines"],
            total["physical_cards"],
            total["dies"],
            total["show_die"],
        )
        lines.append(
            f'      <td class="resource-total-cell">{total_display}</td>'
        )
        lines.append("    </tr>")
    lines.append('    <tr class="resource-total-row" data-sort-pin="last">')
    lines.append('      <td class="resource-cluster-cell">合计</td>')
    for row in rows:
        row_display = count_display(
            row["machines"],
            row["physical_cards"],
            row["dies"],
            row["show_die"],
        )
        lines.append(f"      <td>{row_display}</td>")
    all_display = count_display(
        ov["total_machines"],
        ov["total_physical_cards"],
        ov["total_dies"],
        ov["total_show_die"],
    )
    lines.append(
        f'      <td class="resource-total-cell">{all_display}</td>'
    )
    lines.append("    </tr>")
    lines.append("  </tbody>")
    lines.append("</table>")
    lines.append("</div>")
    lines.append("<!-- CLUSTER_RESOURCES_END -->")
    return "\n".join(lines)


def replace_block(text, block):
    pattern = re.compile(
        r"<!-- CLUSTER_RESOURCES_START -->.*?<!-- CLUSTER_RESOURCES_END -->",
        re.S,
    )
    if not pattern.search(text):
        raise SystemExit(
            "docs page is missing CLUSTER_RESOURCES_START/END markers"
        )
    return pattern.sub(lambda _m: block, text, count=1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deployment-dir", default="")
    parser.add_argument("--inventory", default=str(HERE / "inventory.json"))
    parser.add_argument("--docs-dir", default=str(REPO_ROOT / "docs"))
    args = parser.parse_args()

    inv_path = Path(args.inventory)
    inventory = json.loads(inv_path.read_text(encoding="utf-8"))
    docs_dir = Path(args.docs_dir)
    page_path = docs_dir / "cluster-resources.md"
    asset_path = docs_dir / "assets" / "cluster-resources.json"

    deployment_dir, cleanup = resolve_deployment_dir(args.deployment_dir)
    try:
        feds = load_federations(deployment_dir)
        if not feds:
            raise SystemExit("no federation configs found in deployment repo")
        runner_values = load_runner_values(deployment_dir)
        repos, used_chips, orgs = build_mapping(
            deployment_dir, inventory, feds, runner_values
        )
    finally:
        if cleanup:
            shutil.rmtree(cleanup, ignore_errors=True)

    if not repos:
        raise SystemExit("no federated repositories discovered; refusing to write")
    overview = build_overview(inventory, used_chips)
    now = datetime.now(CST)
    data = {
        "generated_at": now.strftime("%Y-%m-%d %H:%M CST"),
        "inventory_updated_at": inventory.get("generated_at", ""),
        "inventory": inventory,
        "overview": overview,
        "repos": repos,
        "orgs": orgs,
    }
    if asset_path.exists():
        try:
            existing = json.loads(asset_path.read_text(encoding="utf-8"))
        except Exception:
            existing = {}
        same = (
            existing.get("inventory_updated_at") == data["inventory_updated_at"]
            and existing.get("inventory") == data["inventory"]
            and existing.get("overview") == data["overview"]
            and existing.get("repos") == data["repos"]
            and existing.get("orgs") == data["orgs"]
            and existing.get("generated_at")
        )
        if same:
            data["generated_at"] = existing["generated_at"]
    asset_path.parent.mkdir(parents=True, exist_ok=True)
    with open(asset_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    if not page_path.exists():
        raise SystemExit(f"missing docs page: {page_path}")
    page = page_path.read_text(encoding="utf-8")
    updated = replace_block(page, render_block(data))
    with open(page_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(updated)

    total_labels = sum(v["label_count"] for v in repos.values())
    print(
        f"updated {page_path} and {asset_path}: "
        f"{len(repos)} repos, {total_labels} labels, "
        f"{data['overview']['total_machines']} machines / "
        f"{data['overview']['total_physical_cards']} physical cards / "
        f"{data['overview']['total_dies']} dies"
    )


if __name__ == "__main__":
    main()
