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
    "sh-001": "上海",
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
    ("A2", "a2b1", "910B1", ["910B1"]),
    ("A2", "a2b2", "910B2（线下 karc）", ["910B2"]),
    ("A2", "a2b3", "910B3", ["910B3"]),
    ("A2", "a2b4", "910B4 / 910B4-1", ["910B4", "910B4-1"]),
    ("A3", "a3", "Ascend910（910C）", ["Ascend910"]),
    ("A5", "a5-950pr", "Ascend950PR", ["Ascend950PR"]),
    ("A5", "a5-950dt", "Ascend950DT", ["Ascend950DT"]),
    ("310P", "310p3", "310P3", ["310P3"]),
]

SHORT_CHIPS = {
    "a2b1": "910B1",
    "a2b2": "910B2",
    "a2b3": "910B3",
    "a2b4": "910B4 / B4-1",
    "a3": "Ascend910",
    "a5-950pr": "950PR",
    "a5-950dt": "950DT",
    "310p3": "310P3",
}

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
    url = f"https://github.com/{DEPLOYMENT_REPO}.git"
    env = dict(os.environ)
    env["GIT_TERMINAL_PROMPT"] = "0"
    proc = subprocess.run(
        ["git", "clone", "--depth", "1", "--quiet", url, dest],
        capture_output=True,
        text=True,
        env=env,
    )
    if proc.returncode != 0:
        shutil.rmtree(tmp, ignore_errors=True)
        msg = proc.stderr or proc.stdout or ""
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


def load_fedsched_apps(root):
    apps = {}
    clusters_dir = root / "argocd" / "clusters"
    if not clusters_dir.is_dir():
        return apps
    for path in sorted(clusters_dir.rglob("*.y*ml")):
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        if "kind: Application" not in text:
            continue
        for doc in re.split(r"(?m)^---\s*$", text):
            if "kind: Application" not in doc:
                continue
            try:
                data = yaml.safe_load(doc)
            except Exception:
                continue
            if not isinstance(data, dict) or data.get("kind") != "Application":
                continue
            spec = data.get("spec") or {}
            dest = spec.get("destination") or {}
            ns = str(dest.get("namespace") or "")
            src = spec.get("source") or {}
            rel = str(src.get("path") or "").rstrip("/")
            if not ns.startswith("arc-fedsched") or not rel.startswith("projects/"):
                continue
            apps[rel] = ns
    return apps


def values_affinity_chips(values):
    g = values.get("gha-runner-scale-set") or {}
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


def build_mapping(deployment_dir, inventory, feds, apps):
    clusters_inv = inventory.get("clusters") or {}
    scale_sets = {}
    for fed_name, fed in feds.items():
        for ss in fed.get("scaleSets") or []:
            if not isinstance(ss, dict) or not ss.get("name"):
                continue
            if ss["name"] in scale_sets:
                raise SystemExit(f"duplicate federation scaleSet name: {ss['name']}")
            scale_sets[str(ss["name"])] = (fed_name, fed, ss)

    projects_dir = deployment_dir / "projects"
    records = []
    warnings = []
    used_chips = defaultdict(set)
    for values_path in sorted(projects_dir.glob("*/*/*/values.yaml")):
        rel = values_path.parent.relative_to(deployment_dir).as_posix()
        if rel not in apps:
            continue
        parts = rel.split("/")
        if len(parts) < 4:
            continue
        org, repo_name = parts[1], parts[2]
        runner_dir = parts[3]
        try:
            values = yaml.safe_load(values_path.read_text(encoding="utf-8")) or {}
        except Exception as exc:
            warnings.append(f"{rel}: yaml parse failed: {exc}")
            continue
        if not isinstance(values, dict):
            continue
        g = values.get("gha-runner-scale-set") or {}
        if not isinstance(g, dict):
            continue
        match = re.search(
            r"github\.com/([^/\s#]+)/([^/\s#]+)",
            str(g.get("githubConfigUrl") or ""),
        )
        repo = f"{match.group(1)}/{match.group(2).rstrip('/')}" if match else f"{org}/{repo_name}"
        rsn = str(g.get("runnerScaleSetName") or runner_dir)
        labels = [str(x) for x in string_list(g.get("scaleSetLabels"))]
        if not labels:
            labels = [rsn]
        if rsn not in scale_sets:
            warnings.append(f"{rel}: runnerScaleSetName {rsn} not found in federation configs")
            continue
        fed_name, fed, ss = scale_sets[rsn]
        members = [str(x) for x in string_list(ss.get("members"))]
        if not members:
            members = [
                str(m.get("name"))
                for m in fed.get("members") or []
                if isinstance(m, dict) and m.get("name")
            ]
        ss_selector = ss.get("nodeSelector") or {}
        explicit_chips = string_list(ss_selector.get("node.kubernetes.io/npu.chip.name"))
        if not explicit_chips:
            explicit_chips = values_affinity_chips(values)

        family_chips = FAMILY_CHIPS.get(fed_name)
        targets = []
        present_chips = set()
        for cluster in members:
            cluster_inv = clusters_inv.get(cluster) or {}
            allowed = set(explicit_chips) if explicit_chips else (
                set(family_chips) if family_chips else set(cluster_inv)
            )
            machines = 0
            cards = 0
            for chip, rec in cluster_inv.items():
                if chip in allowed:
                    machines += int(rec.get("machines") or 0)
                    cards += int(rec.get("cards") or 0)
                    if int(rec.get("machines") or 0) > 0:
                        present_chips.add(chip)
                        used_chips[cluster].add(chip)
            targets.append(
                {
                    "cluster": cluster,
                    "machines": machines,
                    "cards": cards,
                }
            )
        effective_chips = sorted(explicit_chips) if explicit_chips else sorted(present_chips)
        tag = derive_tag(fed_name, rsn, effective_chips)
        records.append(
            {
                "repo": repo,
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
        )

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
                    if prev is None or (t["machines"], t["cards"]) > (
                        prev["machines"],
                        prev["cards"],
                    ):
                        by_cluster[t["cluster"]] = t
            targets = list(by_cluster.values())
        targets = sorted(targets, key=lambda t: t["cluster"].lower())
        total_machines = sum(t["machines"] for t in targets)
        total_cards = sum(t["cards"] for t in targets)
        present_chips = sorted({c for r in recs for c in r["present_chips"]})
        missing_chips = sorted(set(chips) - set(present_chips))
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
            "total_machines": total_machines,
            "total_cards": total_cards,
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
    if warnings:
        for warning in warnings:
            print("WARN " + warning, file=sys.stderr)
    return out, used_chips


def build_overview(inventory, used_chips):
    clusters_inv = inventory.get("clusters") or {}
    clusters = sorted(clusters_inv, key=str.lower)
    mapped_chips = {chip for _, _, _, chips in RESOURCE_ROWS for chip in chips}
    extra_chips = sorted(
        {chip for c in clusters for chip in (clusters_inv.get(c) or {})} - mapped_chips
    )
    rows_config = list(RESOURCE_ROWS)
    for chip in extra_chips:
        rows_config.append(("其他", chip, chip, [chip]))

    groups = []
    rows_out = []
    cluster_total_machines = defaultdict(int)
    cluster_total_cards = defaultdict(int)
    total_machines = 0
    total_cards = 0
    for group, key, chip_label, chips in rows_config:
        if not groups or groups[-1] != group:
            groups.append(group)
        per_cluster = {}
        row_machines = 0
        row_cards = 0
        for cluster in clusters:
            machines = 0
            cards = 0
            active = False
            allowed = used_chips.get(cluster, set())
            for chip, rec in (clusters_inv.get(cluster) or {}).items():
                if chip in chips:
                    machines += int(rec.get("machines") or 0)
                    cards += int(rec.get("cards") or 0)
                    if chip in allowed:
                        active = True
            if machines or cards:
                per_cluster[cluster] = {
                    "machines": machines,
                    "cards": cards,
                    "active": active,
                }
            row_machines += machines
            row_cards += cards
            cluster_total_machines[cluster] += machines
            cluster_total_cards[cluster] += cards
        total_machines += row_machines
        total_cards += row_cards
        rows_out.append(
            {
                "group": group,
                "key": key,
                "chip_label": chip_label,
                "short": SHORT_CHIPS.get(key, chip_label),
                "chips": chips,
                "clusters": per_cluster,
                "machines": row_machines,
                "cards": row_cards,
                "active": any(rec["active"] for rec in per_cluster.values()),
            }
        )
    rows_out = [row for row in rows_out if row["machines"] or row["cards"]]
    groups = []
    for row in rows_out:
        if not groups or groups[-1] != row["group"]:
            groups.append(row["group"])
    return {
        "groups": groups,
        "clusters": clusters,
        "cluster_regions": {
            c: CLUSTER_REGIONS.get(c, "") for c in clusters
        },
        "rows": rows_out,
        "cluster_totals": {
            c: {
                "machines": cluster_total_machines[c],
                "cards": cluster_total_cards[c],
            }
            for c in clusters
        },
        "total_machines": total_machines,
        "total_cards": total_cards,
    }


def esc(value):
    return html.escape(str(value), quote=True)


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
        (ov["total_cards"], "NPU 卡"),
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
        f'最近更新：<code>{esc(data["generated_at"])}</code> · '
        f'物理盘点：<code>{esc(inv.get("generated_at", ""))}</code> · '
        "单元格格式：<code>机器台数 / NPU 卡数</code>，"
        "灰色表示未参与 Karmada 联邦或未被联邦选择器命中，"
        "仓库查询不会路由到这些资源。"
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
        lines.append(
            '      <td class="resource-cluster-cell">'
            f'<span class="resource-cluster-name">{esc(cluster)}</span>'
            f"{region_html}</td>"
        )
        for row in rows:
            rec = row["clusters"].get(cluster)
            if rec:
                cell_class = "" if rec["active"] else ' class="resource-cell-inactive"'
                lines.append(
                    f"      <td{cell_class}><span class=\"resource-cell\" "
                    f'title="{esc(cluster)} · '
                    f'{esc(row["key"])}: {rec["machines"]} 台 / {rec["cards"]} 卡">'
                    f'<strong>{rec["machines"]}</strong> / {rec["cards"]}</span></td>'
                )
            else:
                lines.append('      <td class="resource-cell-empty">–</td>')
        total = ov["cluster_totals"].get(cluster) or {"machines": 0, "cards": 0}
        lines.append(
            f'      <td class="resource-total-cell"><strong>{total["machines"]}</strong>'
            f' / {total["cards"]}</td>'
        )
        lines.append("    </tr>")
    lines.append('    <tr class="resource-total-row">')
    lines.append('      <td class="resource-cluster-cell">合计</td>')
    for row in rows:
        lines.append(
            f'      <td><strong>{row["machines"]}</strong> / {row["cards"]}</td>'
        )
    lines.append(
        f'      <td class="resource-total-cell"><strong>{ov["total_machines"]}</strong>'
        f' / {ov["total_cards"]}</td>'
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
        apps = load_fedsched_apps(deployment_dir)
        repos, used_chips = build_mapping(deployment_dir, inventory, feds, apps)
    finally:
        if cleanup:
            shutil.rmtree(cleanup, ignore_errors=True)

    if not repos:
        raise SystemExit("no federated repositories discovered; refusing to write")
    now = datetime.now(CST)
    data = {
        "generated_at": now.strftime("%Y-%m-%d %H:%M CST"),
        "inventory_updated_at": inventory.get("generated_at", ""),
        "inventory": inventory,
        "overview": build_overview(inventory, used_chips),
        "repos": repos,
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
        f"{data['overview']['total_machines']} machines / {data['overview']['total_cards']} cards"
    )


if __name__ == "__main__":
    main()
