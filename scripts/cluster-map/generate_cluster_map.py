#!/usr/bin/env python3
"""
Generate two Cluster pages:

- docs/Cluster.md: legacy cluster-card grid (Cluster & Project Map), grouping
  federated runners by the clusters they can target.
- docs/Cluster-runner-map.md: two sections — cluster hardware inventory from
  scripts/cluster-map/cluster-inventory.yaml, and per-project Karmada runner
  targets resolved from federation configs.

Data sources in the deployment repo:
  - argocd/runner-values/*.yaml for Karmada federated and direct runner pools:
    tiers, scaleSetLabels, npu count/model, githubConfigUrl (owner-only URL = org pool)
  - manifests/arc-fedsched/prod-host/federation-*.yaml for Karmada federated
    scale sets (members, member/scaleSet nodeSelector, fair-share pool assignment)

Required env:
  GH_TOKEN   token with read access to opensourceways/ascend-ci-deployment

Optional env:
  DEPLOYMENT_DIR  local checkout of the deployment repo (for offline testing)
"""

import json
import os
import re
import sys
import urllib.error
import urllib.request
from collections import Counter

DEPLOYMENT_REPO = "opensourceways/ascend-ci-deployment"
CLUSTERS_DIR = "argocd/clusters"
RUNNER_VALUES_DIR = "argocd/runner-values"
PROJECTS_DIR = "projects"
FEDSCHED_DIR = "manifests/arc-fedsched/prod-host"
OUT_FILE = "docs/Cluster.md"
RUNNER_MAP_OUT_FILE = "docs/Cluster-runner-map.md"
INVENTORY_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "cluster-inventory.yaml"
)
DEPLOYMENT_DIR = os.environ.get("DEPLOYMENT_DIR", "")

TOKEN = os.environ.get("GH_TOKEN", "")

# Guard: a partial scan (API rate limit / throttling) silently drops projects.
# Refuse to overwrite Cluster.md when the project count drops by more than this,
# so a flaky run cannot wipe the map. Increases are allowed (self-healing).
MAX_PROJECT_DROP = 3

# scaleSetLabels cluster labels (short names), excluded from runner capability labels
CLUSTER_SHORTNAMES = {
    "gy-001", "gy-002", "gy-003", "gy-004", "gy-005", "gy-006", "gy-007",
    "hk-001", "hk-ci", "cn12-001", "sh-002", "wlcb-001", "wlcb-002",
    "guiyang-001", "guiyang-003", "guiyang-004", "guiyang-005", "guiyang-006",
    "hb-003", "huabei-003", "verl-suzhou", "suzhou", "in-cluster",
}

# Federated (fedsched) runner scale sets target the Karmada control plane by a
# destination.server URL instead of a registered cluster name. We identify them
# by their namespace prefix (non-sensitive), without publishing API server URLs.
FEDSCHED_NAMESPACE_PREFIX = "arc-fedsched"


# ---------------------------------------------------------------------------
# Data source access (GitHub API or local deployment checkout)
# ---------------------------------------------------------------------------

def _api(path, *, accept="application/vnd.github+json"):
    url = f"https://api.github.com{path}"
    req = urllib.request.Request(url)
    req.add_header("Authorization", f"Bearer {TOKEN}")
    req.add_header("Accept", accept)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:  # nosec B310
                return json.loads(resp.read()), resp.status
        except urllib.error.HTTPError as exc:
            body = exc.read()
            try:
                return json.loads(body), exc.code
            except Exception:
                return {"message": body.decode(errors="replace")}, exc.code
        except (urllib.error.URLError, TimeoutError, OSError):
            if attempt == 2:
                raise
    return {"message": "unreachable"}, 500


def list_dir(path):
    if DEPLOYMENT_DIR:
        full = os.path.join(DEPLOYMENT_DIR, path)
        if not os.path.isdir(full):
            return []
        entries = []
        for name in sorted(os.listdir(full)):
            entries.append({
                "name": name,
                "type": "dir" if os.path.isdir(os.path.join(full, name)) else "file",
            })
        return entries
    data, status = _api(f"/repos/{DEPLOYMENT_REPO}/contents/{path}")
    if status != 200:
        return []
    return data if isinstance(data, list) else []


def get_file_content(path):
    if DEPLOYMENT_DIR:
        try:
            with open(os.path.join(DEPLOYMENT_DIR, path), encoding="utf-8") as fh:
                return fh.read()
        except OSError:
            return None
    import base64
    data, status = _api(f"/repos/{DEPLOYMENT_REPO}/contents/{path}")
    if status != 200:
        return None
    raw = data.get("content", "")
    try:
        return base64.b64decode(raw).decode(errors="replace")
    except Exception:
        return None


# ---------------------------------------------------------------------------
# Minimal YAML loader (no PyYAML dependency)
# ---------------------------------------------------------------------------

def _strip_comment(s):
    out = []
    quote = None
    escaped = False
    for i, ch in enumerate(s):
        if quote:
            out.append(ch)
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == quote:
                quote = None
        else:
            if ch in ('"', "'"):
                quote = ch
                out.append(ch)
            elif ch == "#":
                if i == 0 or s[i - 1].isspace():
                    break
                out.append(ch)
            else:
                out.append(ch)
    return "".join(out).rstrip()


def _map_key(k):
    """Unquote YAML mapping keys while keeping string form for tier/label keys."""
    s = str(k).strip()
    if len(s) >= 2 and s[0] in ('"', "'") and s[-1] == s[0]:
        return str(_scalar(s))
    return s


def _scalar(v):
    v = v.strip()
    if not v:
        return None
    if (v[:1] == '"' and v[-1:] == '"') or (v[:1] == "'" and v[-1:] == "'"):
        return v[1:-1]
    if v.startswith("[") and v.endswith("]"):
        inner = v[1:-1].strip()
        if not inner:
            return []
        return [_scalar(x) for x in inner.split(",")]
    if v.startswith("{") and v.endswith("}"):
        inner = v[1:-1].strip()
        d = {}
        if not inner:
            return d
        for part in inner.split(","):
            if ":" in part:
                k, val = part.split(":", 1)
                d[_map_key(k)] = _scalar(val)
        return d
    if v in ("true", "True"):
        return True
    if v in ("false", "False"):
        return False
    if v in ("null", "Null", "~"):
        return None
    if re.fullmatch(r"-?\d+", v):
        return int(v)
    if re.fullmatch(r"-?\d+\.\d+", v):
        return float(v)
    return v


def mini_yaml_load(text):
    """Parse the block-map/list subset used by federation and inventory YAML."""
    lines = []
    for raw in text.splitlines():
        s = _strip_comment(raw)
        if not s.strip():
            continue
        indent = len(s) - len(s.lstrip(" "))
        lines.append((indent, s.strip()))

    def parse_block(i, min_indent):
        if i >= len(lines):
            return None, i
        indent, content = lines[i]
        if indent < min_indent:
            return None, i
        if content.startswith("- ") or content == "-":
            return parse_seq(i, indent)
        return parse_map(i, indent)

    def parse_seq(i, indent):
        res = []
        while i < len(lines):
            ind, content = lines[i]
            if ind < indent:
                break
            if ind != indent or not (content.startswith("- ") or content == "-"):
                break
            item = content[1:].strip()
            i += 1
            if item == "":
                val, i = parse_block(i, indent + 1)
                res.append(val)
            elif re.match(r"^[A-Za-z0-9_.\-/]+\s*:", item):
                k, _, v = item.partition(":")
                d = {}
                k = _map_key(k)
                v = v.strip()
                if v == "":
                    val, i = parse_block(i, indent + 1)
                else:
                    val = _scalar(v)
                d[k] = val
                if i < len(lines) and lines[i][0] > indent and not lines[i][1].startswith("- "):
                    more, i = parse_map(i, lines[i][0])
                    if isinstance(more, dict):
                        d.update(more)
                res.append(d)
            else:
                res.append(_scalar(item))
        return res, i

    def parse_map(i, indent):
        d = {}
        while i < len(lines):
            ind, content = lines[i]
            if ind < indent:
                break
            if ind != indent or content.startswith("- "):
                break
            m = re.match(r"^([^:]+?)\s*:\s*(.*)$", content)
            if not m:
                i += 1
                continue
            k = _map_key(m.group(1))
            v = m.group(2).strip()
            i += 1
            if v in ("|", ">"):
                parts = []
                while i < len(lines) and lines[i][0] > indent:
                    parts.append(lines[i][1])
                    i += 1
                d[k] = " ".join(parts) if v == ">" else "\n".join(parts)
            elif v == "":
                if i < len(lines) and (
                    lines[i][0] > indent
                    or (lines[i][0] == indent and lines[i][1].startswith("- "))
                ):
                    val, i = parse_block(i, lines[i][0])
                    d[k] = val
                else:
                    d[k] = None
            else:
                d[k] = _scalar(v)
        return d, i

    val, _ = parse_block(0, 0)
    return val


# ---------------------------------------------------------------------------
# values.yaml / Application parsers
# ---------------------------------------------------------------------------

def _parse_sequence(lines, start):
    """Return list of string values from a YAML sequence starting at start."""
    items = []
    for line in lines[start:]:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("- "):
            items.append(stripped[2:].strip().strip('"').strip("'"))
        elif not stripped.startswith("-"):
            break
    return items


def parse_values_yaml(text):
    """Extract scaleSetLabels, required-npu-count, npu-resource-model from values.yaml."""
    if not text:
        return [], None, None

    lines = text.splitlines()
    labels = []
    npu_count = None
    npu_model = None

    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith("scaleSetLabels:"):
            labels = _parse_sequence(lines, i + 1)
        elif "ascend-ci.com/required-npu-count:" in stripped:
            m = re.search(r'required-npu-count:\s*["\']?(\d+)["\']?', stripped)
            if m:
                npu_count = m.group(1)
        elif "ascend-ci.com/npu-resource-model:" in stripped:
            m = re.search(r'npu-resource-model:\s*["\']?([^\s"\']+)["\']?', stripped)
            if m:
                npu_model = m.group(1)

    return labels, npu_count, npu_model


def parse_applications(text):
    """
    Split multi-doc YAML by '---', extract Application docs whose source.path
    starts with 'projects/' (runner apps, not config apps).
    Returns list of dicts: {destination_name, namespace, source_path, federated}
    """
    apps = []
    for doc in text.split("\n---"):
        doc = doc.strip()
        if not doc:
            continue
        if "kind: Application" not in doc:
            continue
        dest_block = re.search(r"destination:\s*\n((?:[ \t]+\S[^\n]*\n?)+)", doc)
        if not dest_block:
            continue
        dest_text = dest_block.group(1)
        name_m = re.search(r"name:\s*(\S+)", dest_text)
        server_m = re.search(r"server:\s*(\S+)", dest_text)
        ns_m = re.search(r"namespace:\s*(\S+)", dest_text)
        namespace = ns_m.group(1) if ns_m else ""
        federated = bool(server_m) and namespace.startswith(FEDSCHED_NAMESPACE_PREFIX)
        if name_m:
            dest_name = name_m.group(1)
        elif federated:
            dest_name = ""
        else:
            continue

        path_m = re.search(r"path:\s*(projects/\S+)", doc)
        if not path_m:
            continue
        source_path = path_m.group(1).rstrip("/")

        last_seg = source_path.split("/")[-1]
        if last_seg.startswith("config") or last_seg == "config":
            continue

        apps.append({
            "destination_name": dest_name,
            "namespace": namespace,
            "source_path": source_path,
            "federated": federated,
        })
    return apps


def _namespace_from_config(org, repo):
    content = get_file_content(f"projects/{org}/{repo}/config/namespace.yaml")
    if not content:
        return ""
    m = re.search(r"^\s*name:\s*(\S+)", content, re.MULTILINE)
    return m.group(1) if m else ""


def build_app_index():
    """source.path -> {destination_name, namespace, federated} for runner Applications."""
    index = {}
    for entry in list_dir(CLUSTERS_DIR):
        if entry.get("type") != "dir":
            continue
        dir_name = entry["name"]
        for f in list_dir(f"{CLUSTERS_DIR}/{dir_name}"):
            if f.get("type") != "file" or not f["name"].endswith(".yaml"):
                continue
            content = get_file_content(f"{CLUSTERS_DIR}/{dir_name}/{f['name']}")
            if not content:
                continue
            for app in parse_applications(content):
                index.setdefault(app["source_path"], {
                    "destination_name": app["destination_name"],
                    "namespace": app["namespace"],
                    "federated": app["federated"],
                })
    return index


# ---------------------------------------------------------------------------
# Inventory + federation resolution
# ---------------------------------------------------------------------------

def _values(v):
    if v is None:
        return []
    if isinstance(v, list):
        return [str(x) for x in v]
    return [str(v)]


def load_inventory():
    with open(INVENTORY_FILE, encoding="utf-8") as fh:
        data = mini_yaml_load(fh.read())
    clusters = []
    by_name = {}
    alias_to_name = {}
    for raw in (data or {}).get("clusters") or []:
        if not isinstance(raw, dict) or not raw.get("name"):
            continue
        models = []
        for m in raw.get("models") or []:
            if not isinstance(m, dict):
                continue
            models.append({
                "name": str(m.get("name") or m.get("short") or "?"),
                "short": str(m.get("short") or m.get("name") or "?"),
                "arch": str(m.get("arch") or ""),
                "nodes": int(m.get("nodes") or 0),
                "cards_per_node": int(m.get("cards_per_node") or 0),
                "total_cards": int(m.get("total_cards") or 0),
                "scheduling_units_per_node": int(m.get("scheduling_units_per_node") or m.get("cards_per_node") or 0),
                "total_scheduling_units": int(
                    m.get("total_scheduling_units")
                    or (m.get("nodes") or 0) * (m.get("scheduling_units_per_node") or m.get("cards_per_node") or 0)
                ),
                "labels": {
                    str(k): str(v)
                    for k, v in (m.get("labels") or {}).items()
                    if v is not None
                },
            })
        c = {
            "name": str(raw["name"]),
            "aliases": [str(a) for a in _values(raw.get("aliases"))],
            "models": models,
        }
        clusters.append(c)
        by_name[c["name"]] = c
        alias_to_name[c["name"]] = c["name"]
        for alias in c["aliases"]:
            alias_to_name[alias] = c["name"]
    return clusters, by_name, alias_to_name


def load_federations():
    feds = []
    for entry in list_dir(FEDSCHED_DIR):
        if entry.get("type") != "file":
            continue
        name = entry.get("name", "")
        if not (name.startswith("federation-") and name.endswith(".yaml")):
            continue
        content = get_file_content(f"{FEDSCHED_DIR}/{name}")
        if not content:
            continue
        data = mini_yaml_load(content)
        if isinstance(data, dict) and data.get("name"):
            feds.append(data)
    return feds


def build_fed_index(feds):
    by_key = {}
    by_name = {}
    for fed in feds:
        for ss in fed.get("scaleSets") or []:
            if not isinstance(ss, dict) or not ss.get("name"):
                continue
            name = str(ss["name"])
            ns = str(ss.get("namespace") or "")
            by_key[(ns, name)] = (fed, ss)
            by_name.setdefault(name, []).append((fed, ss))
    return by_key, by_name


def _merge_selector(base, extra):
    out = {k: list(v) for k, v in (base or {}).items()}
    for k, v in (extra or {}).items():
        vals = _values(v)
        if k in out:
            out[k] = [x for x in out[k] if x in vals]
        else:
            out[k] = vals
    return out


def _model_matches(model, selector):
    """Match only selector keys known to static inventory (ignore pool/workerselector)."""
    labels = model.get("labels") or {}
    for key, vals in (selector or {}).items():
        if key in labels and labels.get(key, "") not in vals:
            return False
    return True


def _find_runner_fed(app_info, runner_dir, fed_by_key, fed_by_name):
    ns = app_info.get("namespace", "")
    hit = fed_by_key.get((ns, runner_dir))
    if hit:
        return hit
    hits = fed_by_name.get(runner_dir) or []
    for fed, ss in hits:
        if ss.get("namespace") == ns:
            return fed, ss
    if len(hits) == 1:
        return hits[0]
    return None


def resolve_federated_targets(fed, ss, by_name, alias_to_name):
    member_defs = {}
    for m in fed.get("members") or []:
        if isinstance(m, dict) and m.get("name"):
            member_defs[str(m["name"])] = m

    raw_members = ss.get("members")
    if raw_members:
        members = [str(x) for x in (_values(raw_members))]
    else:
        members = list(member_defs.keys())

    selector = {}
    fs = fed.get("fairShare") or {}
    pools = {
        str(p.get("id")): p
        for p in fs.get("pools") or []
        if isinstance(p, dict) and p.get("id")
    }
    for assignment in fs.get("assignments") or []:
        if not isinstance(assignment, dict):
            continue
        if (assignment.get("namespace") == ss.get("namespace")
                and assignment.get("scaleSet") == ss.get("name")):
            pool = pools.get(str(assignment.get("poolID") or ""))
            if pool:
                if pool.get("clusters"):
                    allowed = set(_values(pool.get("clusters")))
                    members = [
                        m for m in members
                        if m in allowed or alias_to_name.get(m) in allowed
                    ]
                selector = _merge_selector(selector, pool.get("nodeSelector"))
            break

    selector = _merge_selector(selector, ss.get("nodeSelector"))

    targets = []
    seen = set()
    for member in members:
        cname = alias_to_name.get(member, member)
        if cname in seen:
            continue
        seen.add(cname)
        cluster = by_name.get(cname)
        member_sel = _merge_selector(
            selector, member_defs.get(member, {}).get("nodeSelector")
        )
        if cluster:
            models = [m for m in cluster["models"] if _model_matches(m, member_sel)]
        else:
            models = []
        targets.append({"cluster": cname, "models": models})
    return targets


def _direct_model_filter(runner):
    text = " ".join((runner.get("labels") or []) + [runner.get("runner_dir", "")]).lower()

    def chip(m):
        return str((m.get("labels") or {}).get("node.kubernetes.io/npu.chip.name", ""))

    def short(m):
        return str(m.get("short") or "")

    if "950dt" in text:
        return lambda m: chip(m) == "Ascend950DT"
    if "950pr" in text:
        return lambda m: chip(m) == "Ascend950PR"
    if "310p" in text:
        return lambda m: chip(m) == "310P3"
    if "a2b1b3" in text:
        return lambda m: chip(m) in ("910B1", "910B3")
    if "a2b1" in text:
        return lambda m: chip(m) == "910B1"
    if "a2b3" in text:
        return lambda m: chip(m) == "910B3"
    if "a2b4" in text:
        return lambda m: chip(m) in ("910B4", "910B4-1")
    if "910b" in text:
        return lambda m: chip(m).startswith("910B")
    if re.search(r"(^|[^a-z0-9])a2([^a-z0-9]|$)", text):
        return lambda m: chip(m).startswith("910B")
    if "800i" in text:
        return lambda m: chip(m) == "Ascend910" and "800I" in short(m)
    if "800t" in text:
        return lambda m: chip(m) == "Ascend910" and "800T" in short(m)
    if re.search(r"(^|[^a-z0-9])a3([^a-z0-9]|$)", text):
        return lambda m: chip(m) == "Ascend910"
    if re.search(r"(^|[^a-z0-9])a5([^a-z0-9]|$)", text):
        return lambda m: chip(m).startswith("Ascend950")
    return None


# ---------------------------------------------------------------------------
# Project / runner scan
# ---------------------------------------------------------------------------

def _machine_bucket(runner):
    """Unified bucket: never classify an NPU-requesting tier as cpu when model is unknown."""
    try:
        npu_num = int(runner.get("npu_count"))
    except (TypeError, ValueError):
        npu_num = 0
    if npu_num == 0 and re.search(r"-0(?:-|$)", runner["runner_dir"]):
        return "on-demand"
    if npu_num == 0 and runner["npu_model"] in (None, "", "-"):
        return "cpu"
    if not runner["npu_model"] or runner["npu_model"] in ("-", ""):
        return "NPU"
    return runner["npu_model"]


def _runner_values_model(tier, fallback_model="-"):
    """NPU resource model from tier job-npu annotation or merged profile npuResourceModel."""
    ssv = tier.get("scaleSetValues") or {}
    meta = (ssv.get("resourceMeta") or {}).get("ephemeralRunnerSet") or {}
    ann = meta.get("annotations") or {}
    job_npu = ann.get("actions.github.com/job-npu")
    if job_npu:
        resource = str(job_npu).rsplit(":", 1)[0]
        return resource.split("/", 1)[-1] if resource else (fallback_model or "-")
    return fallback_model if fallback_model else "-"


_PROFILE_RUNNER_CACHE = {}


def _load_profile_runner(profile_name):
    """Load merged profile `runner` map from repo-chart files (handles `extends`)."""
    if not profile_name:
        return {}
    if profile_name in _PROFILE_RUNNER_CACHE:
        return _PROFILE_RUNNER_CACHE[profile_name]
    path = f"manifests/runner-onboarding/repo-chart/files/values-{profile_name}.yaml"
    content = get_file_content(path)
    data = mini_yaml_load(content) if content else {}
    if not isinstance(data, dict):
        data = {}
    parent = data.get("extends")
    merged = {}
    if parent:
        merged.update(_load_profile_runner(str(parent)))
    runner = data.get("runner")
    if isinstance(runner, dict):
        merged.update(runner)
    _PROFILE_RUNNER_CACHE[profile_name] = merged
    return merged


_PROFILE_MAX_CACHE = {}


def _load_profile_max_runners(profile_name):
    if not profile_name:
        return None
    if profile_name in _PROFILE_MAX_CACHE:
        return _PROFILE_MAX_CACHE[profile_name]
    content = get_file_content(f"manifests/runner-onboarding/repo-chart/files/values-{profile_name}.yaml")
    data = mini_yaml_load(content) if content else {}
    if not isinstance(data, dict):
        data = {}
    val = _load_profile_max_runners(str(data["extends"])) if data.get("extends") else None
    g = data.get("gha-runner-scale-set")
    if isinstance(g, dict) and "maxRunners" in g:
        val = g.get("maxRunners")
    _PROFILE_MAX_CACHE[profile_name] = val
    return val


def _is_zero_max(tier, profile_max=None):
    """Same maxRunners merge precedence as repo-chart: tier scaleSetValues > profile."""
    if not isinstance(tier, dict):
        return False
    ssv = tier.get("scaleSetValues")
    if isinstance(ssv, dict) and "maxRunners" in ssv:
        v = ssv.get("maxRunners")
        return v == 0 or str(v) == "0"
    if "maxRunners" in tier:
        v = tier.get("maxRunners")
        return v == 0 or str(v) == "0"
    if profile_max is not None:
        return profile_max == 0 or str(profile_max) == "0"
    return False


def _effective_scale_labels(data, tier_name, tier):
    """Mirror repo-chart/templates/applications.yaml scaleSetLabels computation."""
    tier_key = str(tier_name)
    if "scaleSetLabels" in tier:
        return [str(x) for x in _values(tier.get("scaleSetLabels"))]
    if bool(tier.get("omitScaleSetLabels") or False):
        return []
    label_prefix = str(data.get("labelPrefix") or "")
    labels = [f"{label_prefix}-{tier_key}"]
    shared = data.get("sharedLabelPrefix")
    if shared:
        labels.append(f"{shared}-{tier_key}")
    for prefix in _values(data.get("extraLabelPrefixes")):
        labels.append(f"{prefix}-{tier_key}")
    cluster_label = str(data.get("clusterLabel") or "")
    if cluster_label:
        labels.append(cluster_label)
    for lbl in _values(data.get("extraLabels")):
        labels.append(str(lbl))
    tier_extra_map = data.get("tierExtraLabels") or {}
    extra = tier_extra_map.get(tier_key, tier_extra_map.get(tier_name)) if isinstance(tier_extra_map, dict) else []
    for lbl in _values(extra):
        labels.append(str(lbl))
    return labels


def scan_projects(by_name, alias_to_name, fed_by_key, fed_by_name):
    """Scan GHA scale sets from argocd/runner-values/*.yaml (Karmada and direct).

    Explicit githubConfigUrl with only an owner segment denotes an organization
    pool; it is grouped under `org:<owner>` instead of a fake `<owner>/org` repo.
    """
    projects = {}

    for entry in list_dir(RUNNER_VALUES_DIR):
        if entry.get("type") != "file" or not entry["name"].endswith((".yaml", ".yml")):
            continue
        rel = f"{RUNNER_VALUES_DIR}/{entry['name']}"
        content = get_file_content(rel)
        if not content:
            continue
        data = mini_yaml_load(content)
        if not isinstance(data, dict):
            continue
        if data.get("rawChart"):
            continue
        ns = str(data.get("namespace") or "")
        federated = ns.startswith(FEDSCHED_NAMESPACE_PREFIX)
        org = str(data.get("org") or "")
        repo = str(data.get("repo") or "")
        if not org or not repo:
            continue

        tiers = data.get("tiers")
        if not isinstance(tiers, dict):
            continue
        for tier_name, tier in tiers.items():
            profile_max = _load_profile_max_runners(
                str(tier.get("baseProfile") or data.get("baseProfile") or data.get("clusterLabel") or "")
                if isinstance(tier, dict) else ""
            )
            if not isinstance(tier, dict) or _is_zero_max(tier, profile_max):
                continue
            t_url = str(tier.get("githubConfigUrl") or data.get("githubConfigUrl") or "").strip()
            m = re.search(r"github\.com/([^/\s#?]+)/([^/\s#?]+)", t_url)
            org_m = re.search(r"github\.com/([^/\s#?]+?)/?$", t_url)
            repo_full = f"{m.group(1)}/{m.group(2).rstrip('/')}" if m else ""
            if org_m:
                owner = org_m.group(1)
                is_org = True
                project = f"org:{owner}"
            elif repo_full:
                is_org = False
                project = repo_full
            elif repo == "org":
                is_org = True
                project = f"org:{org}"
            else:
                is_org = False
                project = f"{org}/{repo}"

            label_prefix = str(data.get("labelPrefix") or "")
            # Mirror repo-chart default $releaseName: <labelPrefix>-<tierKey>
            runner_dir = str(tier.get("releaseName") or (f"{label_prefix}-{tier_name}" if label_prefix else tier_name))
            raw_labels = _effective_scale_labels(data, tier_name, tier)
            # When scaleSetLabels is empty/omitted, ARC registers the scale set name.
            reg_labels = raw_labels or [runner_dir]
            cap_labels = [
                lbl for lbl in reg_labels
                if lbl not in CLUSTER_SHORTNAMES and lbl not in alias_to_name
            ]
            if not cap_labels and reg_labels:
                cap_labels = list(reg_labels)
            job_npu = tier.get("jobNpu", tier.get("npu"))
            npu_count = str(job_npu) if job_npu is not None else "-"
            profile_name = str(tier.get("baseProfile") or data.get("baseProfile") or data.get("clusterLabel") or "")
            prof_runner = _load_profile_runner(profile_name)
            fallback_model = str(
                tier.get("npuResourceModel") or prof_runner.get("npuResourceModel")
                or prof_runner.get("npuResourceName") or "-"
            )
            npu_model = _runner_values_model(tier, fallback_model)
            if npu_count == "0":
                npu_model = "-"

            runner = {
                "runner_dir": runner_dir,
                "labels": cap_labels,
                "scale_labels": reg_labels,
                "npu_count": npu_count,
                "npu_model": npu_model,
                "repo_full": "" if is_org else (repo_full or project),
                "project_ns": ns,
                "namespace": ns,
                "federated": federated,
                "is_org_pool": is_org,
                "federation": "",
                "targets": [],
            }
            if federated:
                hit = fed_by_key.get((ns, runner_dir))
                if not hit:
                    hit = _find_runner_fed(
                        {"namespace": ns}, runner_dir, fed_by_key, fed_by_name
                    )
                if hit:
                    fed, ss = hit
                    runner["federation"] = str(fed.get("name") or "")
                    runner["targets"] = resolve_federated_targets(
                        fed, ss, by_name, alias_to_name
                    )
            else:
                cluster_raw = str(
                    tier.get("cluster") or data.get("cluster")
                    or data.get("clusterLabel") or ""
                )
                cname = alias_to_name.get(cluster_raw, cluster_raw)
                cluster = by_name.get(cname)
                if npu_count == "0":
                    models = []
                    cpu_only = True
                else:
                    chip_filter = _direct_model_filter(runner)
                    cluster_models = (cluster or {}).get("models") or []
                    models = [
                        model for model in cluster_models
                        if chip_filter is None or chip_filter(model)
                    ]
                    if not models:
                        # Do not let an over-specific label guess hide a direct pool's
                        # cluster hardware when its resource model is generic.
                        models = list(cluster_models)
                    cpu_only = False
                if cname:
                    runner["targets"] = [{
                        "cluster": cname,
                        "models": models,
                        "cpu": cpu_only,
                    }]
            projects.setdefault(project, []).append(runner)

    return projects


# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------

def _esc(s):
    return (
        str(s)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def _project_display(project, runners):
    for r in runners:
        if r.get("repo_full"):
            return r["repo_full"]
    return project


def _project_namespace(runners):
    ns_list = [r.get("project_ns", "") for r in runners if r.get("project_ns")]
    if not ns_list:
        return ""
    return Counter(ns_list).most_common(1)[0][0]


def _runner_bucket_text(runner):
    bucket = _machine_bucket(runner)
    if bucket == "on-demand":
        return "on-demand"
    if bucket == "cpu":
        return "cpu"
    count = runner["npu_count"]
    model = runner["npu_model"]
    return f"{count} × {model}" if count and count != "-" else model


def _runner_target_shorts(runner):
    shorts = []
    for target in runner.get("targets") or []:
        if target.get("cpu"):
            shorts.append("CPU")
        elif target.get("models"):
            shorts.extend(m["short"] for m in target["models"])
        elif target.get("cluster"):
            shorts.append("no matching model")
        else:
            shorts.append("?")
    if not shorts:
        shorts.append("?")
    return sorted(set(shorts))


def _runner_target_clusters(runner):
    seen = []
    for target in runner.get("targets") or []:
        c = target.get("cluster")
        if c and c not in seen:
            seen.append(c)
    return seen


def _runner_targets_html(runner):
    targets = runner.get("targets") or []
    if not targets:
        return '<span class="runner-target runner-target--unknown">no target resolved</span>'
    parts = []
    for target in targets:
        cluster = target.get("cluster") or "?"
        models = target.get("models") or []
        if target.get("cpu"):
            model_txt = "CPU"
            title = f"{cluster}: CPU-only"
        elif models:
            model_txt = ", ".join(m["short"] for m in models)
            title = f"{cluster}: " + "; ".join(
                f"{m['name']} ({m['nodes']} nodes × {m['cards_per_node']} cards)"
                for m in models
            )
        else:
            model_txt = "no matching model"
            title = f"{cluster}: no model matching the runner selector in static inventory"
        parts.append(
            f'<span class="runner-target" title="{_esc(title)}">'
            f'<span class="target-cluster">{_esc(cluster)}</span>'
            f'<span class="target-models">{_esc(model_txt)}</span></span>'
        )
    return "".join(parts)


CARD_COUNTS = {0, 1, 2, 4, 8, 16, 32, 64}


def _split_runner_dir(runner_dir):
    """Split a runner dir into (prefix, suffix, count) using card-count tokens."""
    matches = [
        m for m in re.finditer(r"-(\d+)(?=-|$)", runner_dir)
        if m.group(1) == str(int(m.group(1))) and int(m.group(1)) in CARD_COUNTS
    ]
    if not matches:
        return None, "", None
    m = matches[-1]
    return runner_dir[:m.start()], runner_dir[m.end():], m.group(1)


def _target_signature(runner):
    return tuple(
        (
            t.get("cluster"),
            tuple(m["short"] for m in (t.get("models") or [])),
            bool(t.get("cpu")),
        )
        for t in runner.get("targets") or []
    )


def _group_class(runner):
    bucket = _machine_bucket(runner)
    return bucket if bucket in ("cpu", "on-demand") else "npu"


def _shortest_runner_alias(runner):
    labels = [
        lbl.rstrip("-") for lbl in (runner.get("labels") or [])
        if lbl and lbl.rstrip("-")
    ]
    if not labels:
        return runner["runner_dir"]
    return min(set(labels), key=lambda x: (len(x), x))


def _combine_alias_tokens(tokens, counts):
    if len(tokens) == 1:
        return tokens[0]
    if len(set(tokens)) == 1:
        return tokens[0]
    parts = [_split_runner_dir(t) for t in tokens]
    if all(p[0] is not None for p in parts):
        prefixes = {p[0] for p in parts}
        suffixes = {p[1] for p in parts}
        token_counts = sorted({int(p[2]) for p in parts})
        if len(prefixes) == 1 and len(suffixes) == 1 and token_counts == counts:
            prefix = parts[0][0]
            suffix = parts[0][1]
            counts_txt = ",".join(str(c) for c in token_counts)
            return f"{prefix}-{{{counts_txt}}}{suffix}"
    return " / ".join(sorted(set(tokens), key=lambda x: (len(x), x)))


def _group_runners(runners):
    """Merge runners that differ only by card count (1/2/4/8/16...) and targets."""
    bucket_map = {}
    order = []
    for runner in runners:
        prefix, suffix, count = _split_runner_dir(runner["runner_dir"])
        base = (prefix if prefix is not None else runner["runner_dir"], suffix)
        key = (base, _target_signature(runner), _group_class(runner))
        if key not in bucket_map:
            bucket_map[key] = []
            order.append(key)
        bucket_map[key].append((count, runner))

    groups = []
    for key in order:
        items = bucket_map[key]
        items.sort(key=lambda x: (int(x[0]) if x[0] is not None else -1, x[1]["runner_dir"]))
        rs = [r for _, r in items]
        counts = sorted({int(c) for c, _ in items if c is not None})
        prefix, suffix = key[0]
        if len(rs) > 1 and counts and all(c is not None for c, _ in items):
            counts_txt = ",".join(str(c) for c in counts)
            label_display = f"{prefix}-{{{counts_txt}}}{suffix}" if prefix else rs[0]["runner_dir"]
        else:
            label_display = rs[0]["runner_dir"]
        runner_display = label_display
        aliases = [_shortest_runner_alias(r) for r in rs]
        alias_display = _combine_alias_tokens(aliases, counts)

        cls = key[2]
        if cls == "cpu":
            bucket_txt = "cpu"
        elif cls == "on-demand":
            bucket_txt = "on-demand"
        else:
            models = sorted({
                str(r["npu_model"]) for r in rs
                if r.get("npu_model") not in (None, "", "-")
            })
            count_vals = []
            for count, r in items:
                if count is not None:
                    count_vals.append(int(count))
                elif r.get("npu_count") not in (None, "", "-"):
                    try:
                        count_vals.append(int(r["npu_count"]))
                    except (TypeError, ValueError):
                        pass
            count_vals = sorted(set(count_vals))
            count_txt = "/".join(str(c) for c in count_vals) if count_vals else "-"
            model_txt = "/".join(models) if models else "?"
            bucket_txt = f"{count_txt} × {model_txt}"

        fed_count = sum(1 for r in rs if r.get("federated"))
        if fed_count == len(rs):
            fed_names = sorted({r.get("federation") for r in rs if r.get("federation")})
            kind_txt = "fed · " + (", ".join(fed_names) if fed_names else "?")
            kind_cls = "runner-kind--fed"
        elif fed_count:
            kind_txt = "fed/direct"
            kind_cls = "runner-kind--fed"
        else:
            kind_txt = "direct"
            kind_cls = ""

        ns_list = sorted({r.get("namespace", "") for r in rs if r.get("namespace")})
        ns = ns_list[0] if len(ns_list) == 1 else ""

        target_clusters = _runner_target_clusters(rs[0])
        target_shorts = _runner_target_shorts(rs[0])
        target_model_names = sorted({
            m["name"]
            for t in rs[0]["targets"]
            for m in (t.get("models") or [])
        })
        all_labels = []
        group_scale_labels = []
        for r in rs:
            all_labels.append(r["runner_dir"])
            all_labels.extend(r.get("labels") or [])
            all_labels.extend(r.get("scale_labels") or [])
            group_scale_labels.extend(r.get("scale_labels") or [])
        label_values = sorted(set(group_scale_labels or [r["runner_dir"] for r in rs]))
        cap_pool_labels = sorted({lbl for r in rs for lbl in (r.get("labels") or [])})
        shortest_label = min(
            cap_pool_labels or label_values, key=lambda x: (len(x), x)
        )
        search = " ".join(
            [alias_display, runner_display, bucket_txt, kind_txt, ns]
            + sorted(set(all_labels))
            + aliases + target_clusters + target_shorts + target_model_names
        )

        groups.append({
            "display": alias_display,
            "runner_display": runner_display,
            "bucket_txt": bucket_txt,
            "kind_txt": kind_txt,
            "kind_cls": kind_cls,
            "ns": ns,
            "targets_html": _runner_targets_html(rs[0]),
            "target_clusters": target_clusters,
            "target_shorts": target_shorts,
            "search": search,
            "labels_attr": "|".join(label_values),
            "first_label": shortest_label,
        })

    groups.sort(key=lambda g: (len(g["display"]), g["display"]))
    return groups


def _model_sort_key(short):
    aliases = {
        "910B1": 0, "910B2": 1, "910B3": 2, "910B4": 3, "910B4-1": 4,
        "no matching model": 98,
        "910C 800I": 10, "910C 800T": 11, "910C 800T-A3": 12,
        "310P3": 20,
        "950PR": 30, "950PR (amd64)": 31, "950PR (arm64)": 32, "950DT": 33,
        "CPU": 90, "?": 99,
    }
    return (aliases.get(short, 50), short)


LEGACY_MAIN_CLUSTERS = {
    "cn12-001",
    "gy-001",
    "ascend-hk-001",
    "openmerlin-guiyang-003",
    "openmerlin-guiyang-004",
    "openmerlin-guiyang-005",
}


def _legacy_machine(runner):
    label = _shortest_runner_alias(runner)
    bucket = _machine_bucket(runner)
    if bucket == "on-demand":
        suffix = " · on-demand"
        cls = " machine--ondemand"
    elif bucket == "cpu":
        suffix = " · cpu"
        cls = " machine--cpu"
    else:
        suffix = f" · {_runner_bucket_text(runner)}"
        cls = ""
    full_labels = " + ".join(runner.get("labels") or [runner["runner_dir"]])
    title = f"runs-on: {full_labels}; scale set: {runner['runner_dir']}"
    return (
        f'<div class="machine{cls}" data-label="{_esc(runner["runner_dir"])}" '
        f'data-npu="{_esc(bucket)}" title="{_esc(title)}">'
        f'<span class="machine-label">{_esc(label)}</span>'
        f'<span class="machine-npu">{_esc(suffix)}</span></div>'
    )


def render_legacy_cluster_md(projects, inventory_clusters):
    by_cluster = {}
    all_projects = set()
    total_entries = 0
    bucket_counts = {}
    for project in sorted(projects.keys()):
        runners = sorted(
            projects[project],
            key=lambda r: (len(r["runner_dir"]), r["runner_dir"]),
        )
        for runner in runners:
            for cluster in (_runner_target_clusters(runner) or ["unresolved"]):
                by_cluster.setdefault(cluster, {}).setdefault(project, []).append(runner)
                all_projects.add(project)
                total_entries += 1
                bucket = _machine_bucket(runner)
                bucket_counts[bucket] = bucket_counts.get(bucket, 0) + 1

    lines = [
        "# Cluster & Project Map",
        "",
        "Auto-generated from CI deployment configuration: each card lists the projects "
        "whose runner labels can be scheduled on that cluster.",
        "",
        "See [Cluster & Runner Map](Cluster-runner-map.md) for the hardware inventory "
        "and per-project runner-target view.",
        "",
        "<!-- CLUSTER_MAP_START -->",
    ]

    if not by_cluster:
        lines.append("<p><em>No active runner deployments found.</em></p>")
        lines.append("")
        lines.append("<!-- CLUSTER_MAP_END -->")
        return "\n".join(lines) + "\n"

    lines.append(
        '<p class="cluster-legend">Each card is one target cluster: click a project '
        "to show the runner labels whose jobs can be scheduled there "
        "(<code>runner label</code> · <code>N × NPU model</code>). "
        "<code>· cpu</code> = CPU-only · <code>· on-demand</code> = elastic pool.</p>"
    )

    lines.append('<div class="cluster-stats">')
    for num, label in (
        (len(by_cluster), "Clusters"),
        (len(all_projects), "Projects"),
        (total_entries, "Labels"),
    ):
        lines.append('  <div class="stat-card">')
        lines.append(f'    <span class="stat-num">{num}</span>')
        lines.append(f'    <span class="stat-label">{label}</span>')
        lines.append("  </div>")
    lines.append("</div>")

    lines.append('<div class="cluster-toolbar">')
    lines.append(
        '<input type="search" id="cluster-filter" class="cluster-filter" '
        'placeholder="Filter by keywords (space-separated)" aria-label="Filter clusters">'
    )
    lines.append('<select id="cluster-npu" class="cluster-npu-filter" aria-label="Filter by hardware">')
    lines.append('<option value="">All hardware</option>')
    for bucket in sorted(bucket_counts, key=lambda b: (-bucket_counts[b], b)):
        if bucket == "cpu":
            opt_label = f"CPU (no NPU) · {bucket_counts[bucket]}"
        else:
            opt_label = f"{bucket} · {bucket_counts[bucket]}"
        lines.append(f'  <option value="{_esc(bucket)}">{_esc(opt_label)}</option>')
    lines.append("</select>")
    lines.append(
        f'<span class="cluster-hint">{len(by_cluster)} clusters · {total_entries} labels</span>'
    )
    lines.append("</div>")

    lines.append('<div class="cluster-grid" id="cluster-grid">')
    lines.append("")
    inventory_order = {
        c["name"]: i for i, c in enumerate(inventory_clusters)
    }
    main_dests = sorted(
        (d for d in by_cluster if d in LEGACY_MAIN_CLUSTERS),
        key=lambda d: (inventory_order.get(d, 999), d),
    )
    other_dests = sorted(d for d in by_cluster if d not in LEGACY_MAIN_CLUSTERS)
    divider_emitted = False
    for dest in main_dests + other_dests:
        if dest in other_dests and not divider_emitted:
            lines.append('<div class="cluster-divider">Other clusters</div>')
            divider_emitted = True
        projects_map = by_cluster[dest]
        n_proj = len(projects_map)
        n_run = sum(len(rs) for rs in projects_map.values())
        lines.append(f'<div class="cluster-card" data-name="{_esc(dest)}">')
        lines.append('  <div class="cluster-card-header">')
        lines.append(f'    <span class="cluster-name">{_esc(dest)}</span>')
        lines.append(
            f'    <span class="cluster-meta">{n_proj} project{"s" if n_proj != 1 else ""} · '
            f'{n_run} label{"s" if n_run != 1 else ""}</span>'
        )
        lines.append("  </div>")
        lines.append('  <div class="cluster-body">')
        for project in sorted(projects_map.keys()):
            runners = sorted(
                projects_map[project],
                key=lambda r: (len(r["runner_dir"]), r["runner_dir"]),
            )
            display = _project_display(project, runners)
            label_text = " ".join(
                [display, project]
                + [
                    token
                    for runner in runners
                    for token in ([runner["runner_dir"]] + (runner.get("labels") or []))
                ]
            )
            lines.append(
                f'    <div class="project-row" data-search="{_esc(label_text)}">'
            )
            lines.append('      <div class="project-line">')
            lines.append('        <button type="button" class="project-head" aria-expanded="false">')
            lines.append('          <span class="project-toggle"></span>')
            lines.append(f'          <span class="project-name-text">{_esc(display)}</span>')
            lines.append(
                f'          <span class="project-count">{len(runners)} label{"s" if len(runners) != 1 else ""}</span>'
            )
            lines.append("        </button>")
            lines.append(
                f'        <a class="project-link" href="https://github.com/{_esc(display)}" '
                'target="_blank" rel="noopener" title="Open on GitHub">↗</a>'
            )
            lines.append("      </div>")
            lines.append('      <div class="machine-list" hidden>')
            for runner in runners:
                lines.append(f"        {_legacy_machine(runner)}")
            lines.append("      </div>")
            lines.append("    </div>")
        lines.append("  </div>")
        lines.append("</div>")
        lines.append("")

    lines.append("</div>")
    lines.append(
        '<div class="cluster-empty" id="cluster-empty" hidden>'
        "<p>No matching clusters.</p>"
        "</div>"
    )
    lines.append("<!-- CLUSTER_MAP_END -->")
    return "\n".join(lines) + "\n"


def render_cluster_md(projects, inventory_clusters):
    projects = {project: runners for project, runners in projects.items() if runners}
    total_runners = sum(len(rs) for rs in projects.values())
    repo_projects = {p: rs for p, rs in projects.items() if not p.startswith("org:")}
    org_projects = {p: rs for p, rs in projects.items() if p.startswith("org:")}
    n_clusters = len(inventory_clusters)
    n_nodes = sum(m["nodes"] for c in inventory_clusters for m in c["models"])
    n_cards = sum(m["total_cards"] for c in inventory_clusters for m in c["models"])
    n_units = sum(m.get("total_scheduling_units", m["total_cards"]) for c in inventory_clusters for m in c["models"])

    model_options = set()
    for c in inventory_clusters:
        for m in c["models"]:
            model_options.add(m["short"])
    for runners in projects.values():
        for r in runners:
            model_options.update(_runner_target_shorts(r))
    model_options.discard("?")
    model_options = sorted(model_options, key=_model_sort_key)

    lines = [
        "# Cluster & Runner Map",
        "",
        "Auto-generated from CI deployment configuration and "
        "`scripts/cluster-map/cluster-inventory.yaml`.",
        "",
        "<!-- CLUSTER_MAP_START -->",
    ]

    # --- stats -----------------------------------------------------------
    stats = [
        (n_clusters, "Clusters"),
        (n_nodes, "NPU Nodes"),
        (n_cards, "Physical NPU Cards"),
        (n_units, "NPU Scheduling Units"),
        (len(model_options) - (1 if "CPU" in model_options else 0), "Models"),
        (len(repo_projects), "Projects"),
        (len(org_projects), "Org Scopes"),
        (total_runners, "Runners"),
    ]
    lines.append('<div class="cluster-stats">')
    for num, label in stats:
        lines.append('  <div class="stat-card">')
        lines.append(f'    <span class="stat-num">{num}</span>')
        lines.append(f'    <span class="stat-label">{label}</span>')
        lines.append("  </div>")
    lines.append("</div>")

    # --- section 1: clusters & hardware ----------------------------------
    lines += [
        "## 1. Clusters & hardware",
        "",
        '<p class="cluster-legend">Each cluster lists its NPU machine models. '
        "<code>Cards/node</code> is physical NPU cards (A3 = 8 cards / 16 scheduling units (dies), "
        "310P3 = 4 physical cards / 8 allocatable units); "
        "<code>Units/node</code> is Kubernetes allocatable scheduling units. "
        "Inventory snapshot: <code>scripts/cluster-map/cluster-inventory.yaml</code>.</p>",
        "",
        '<div class="cluster-toolbar">',
        '<input type="search" id="inventory-filter" class="cluster-filter" '
        'placeholder="Filter clusters / models (space-separated)" aria-label="Filter clusters">',
        '<select id="inventory-model" class="cluster-npu-filter" aria-label="Filter by model">',
        '  <option value="">All models</option>',
    ]
    inv_model_counts = {}
    for c in inventory_clusters:
        for m in c["models"]:
            inv_model_counts[m["short"]] = inv_model_counts.get(m["short"], 0) + 1
    for short in sorted(inv_model_counts, key=_model_sort_key):
        lines.append(
            f'  <option value="{_esc(short)}">{_esc(short)} · {inv_model_counts[short]}</option>'
        )
    lines += [
        "</select>",
        f'<span class="cluster-hint" id="inventory-hint" data-total="{n_clusters} clusters · {n_cards} physical cards">{n_clusters} clusters · {n_cards} physical cards</span>',
        "</div>",
        '<div class="inventory-grid" id="inventory-grid">',
    ]

    for c in inventory_clusters:
        n_models = len(c["models"])
        c_nodes = sum(m["nodes"] for m in c["models"])
        c_cards = sum(m["total_cards"] for m in c["models"])
        lines.append(
            f'<div class="cluster-card inventory-card" data-name="{_esc(c["name"])}" '
            f'data-aliases="{_esc(" ".join(c["aliases"]))}">'
        )
        lines.append('  <div class="cluster-card-header">')
        lines.append(f'    <span class="cluster-name">{_esc(c["name"])}</span>')
        lines.append(
            f'    <span class="cluster-meta">{n_models} model{"s" if n_models != 1 else ""} · '
            f'{c_nodes} nodes · {c_cards} physical cards</span>'
        )
        lines.append("  </div>")
        lines.append('  <div class="cluster-body">')
        lines.append('    <table class="inventory-table">')
        lines.append(
            "      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th>"
            "<th>Cards/node</th><th>Units/node</th><th>Physical cards</th></tr></thead>"
        )
        lines.append("      <tbody>")
        for m in c["models"]:
            m_search = " ".join(
                [m["name"], m["short"], m["arch"]] + list((m["labels"] or {}).values())
            )
            lines.append(
                f'        <tr class="model-row" data-model="{_esc(m["short"])}" '
                f'data-search="{_esc(m_search)}">'
            )
            lines.append(f'          <td><span class="model-name">{_esc(m["name"])}</span></td>')
            lines.append(f'          <td>{_esc(m["arch"] or "-")}</td>')
            lines.append(f'          <td>{m["nodes"]}</td>')
            lines.append(f'          <td>{m["cards_per_node"]}</td>')
            lines.append(f'          <td>{m.get("scheduling_units_per_node", m["cards_per_node"])}</td>')
            lines.append(f'          <td><strong>{m["total_cards"]}</strong></td>')
            lines.append("        </tr>")
        lines.append("      </tbody>")
        lines.append("    </table>")
        if c["aliases"]:
            lines.append(
                f'    <div class="cluster-aliases">alias: {_esc(", ".join(c["aliases"]))}</div>'
            )
        lines.append("  </div>")
        lines.append("</div>")
    lines += [
        "</div>",
        '<div class="cluster-empty" id="inventory-empty" hidden>'
        "<p>No matching clusters or models.</p></div>",
        "",
    ]

    # --- section 2: runners ----------------------------------------------
    lines += [
        "## 2. Runners — Karmada federated & direct pools",
        "",
        '<p class="cluster-legend">Each row lists scale sets from '
        "<code>argocd/runner-values/</code> GHA scale sets (both Karmada federated and direct clusters; "
        "rawChart Buildkite tiers and legacy <code>projects/</code>/<code>other/</code> pools are not listed). "
        "Federated targets come from the federation config; direct targets come from "
        "the runner-values cluster and NPU labels. The highlighted label is the shortest "
        "<code>scaleSetLabels</code> entry; every row's data-labels carries its full "
        "<code>scaleSetLabels</code> set. Organization-level pools (githubConfigUrl points "
        "to an owner, not owner/repo) are listed as <code>org:&lt;owner&gt;</code> and are "
        "not linked as GitHub repositories.</p>",
        "",
        '<div class="cluster-toolbar">',
        '<input type="search" id="runner-filter" class="cluster-filter" '
        'placeholder="Filter projects / labels / clusters / models (space-separated)" aria-label="Filter runners">',
        '<select id="runner-model" class="cluster-npu-filter" aria-label="Filter by target model">',
        '  <option value="">All target models</option>',
    ]
    runner_model_counts = {}
    for runners in projects.values():
        for r in runners:
            for short in _runner_target_shorts(r):
                if short == "?":
                    continue
                runner_model_counts[short] = runner_model_counts.get(short, 0) + 1
    for short in sorted(runner_model_counts, key=_model_sort_key):
        label = "CPU (no NPU)" if short == "CPU" else short
        lines.append(
            f'  <option value="{_esc(short)}">{_esc(label)} · {runner_model_counts[short]}</option>'
        )
    lines += [
        "</select>",
        f'<span class="cluster-hint" id="runner-hint" data-total="{len(projects)} projects · {total_runners} runners">{len(projects)} projects · {total_runners} runners</span>',
        "</div>",
        '<div class="runner-map" id="runner-map">',
        "",
    ]

    for project in sorted(projects.keys()):
        runners = sorted(
            projects[project],
            key=lambda r: (len(r["runner_dir"]), r["runner_dir"]),
        )
        display = _project_display(project, runners)
        ns = _project_namespace(runners)
        groups = _group_runners(runners)
        runner_blocks = []
        for g in groups:
            detail_bits = [f"cards: {g['bucket_txt']}", g["kind_txt"]]
            if g.get("ns"):
                detail_bits.append(f"namespace: {g['ns']}")
            detail_title = "; ".join(detail_bits)
            runner_blocks.append(
                f'    <div class="runner-row" data-label="{_esc(g["first_label"])}" '
                f'data-labels="{_esc(g["labels_attr"])}" '
                f'data-clusters="{_esc(" ".join(g["target_clusters"]))}" '
                f'data-models="{_esc("|".join(g["target_shorts"]))}" '
                f'data-search="{_esc(g["search"])}" '
                f'title="{_esc(detail_title)}">'
            )
            runner_blocks.append('      <div class="runner-head">')
            runner_blocks.append(
                f'        <span class="runner-label" title="shortest registered runs-on alias">'
                f'{_esc(g["display"])}</span>'
            )
            if g["runner_display"] != g["display"]:
                runner_blocks.append(
                    f'        <span class="runner-dir" title="runner scale set">'
                    f'scale set: {_esc(g["runner_display"])}</span>'
                )
            runner_blocks.append("      </div>")
            runner_blocks.append(
                f'      <div class="runner-targets">{g["targets_html"]}</div>'
            )
            runner_blocks.append("    </div>")

        n_runners = len(runners)
        n_groups = len(groups)
        if n_groups < n_runners:
            runner_count_txt = (
                f'{n_groups} group{"s" if n_groups != 1 else ""} · '
                f'{n_runners} runner{"s" if n_runners != 1 else ""}'
            )
        else:
            runner_count_txt = f'{n_runners} runner{"s" if n_runners != 1 else ""}'
        lines.append(
            f'  <div class="project-row" data-name="{_esc(display)}">'
        )
        lines.append('    <div class="project-line">')
        lines.append('      <button type="button" class="project-head" aria-expanded="false">')
        lines.append('        <span class="project-toggle"></span>')
        lines.append(f'        <span class="project-name-text">{_esc(display)}</span>')
        lines.append(
            f'        <span class="project-count">{_esc(runner_count_txt)}</span>'
        )
        lines.append("      </button>")
        if not project.startswith("org:"):
            lines.append(
                f'      <a class="project-link" href="https://github.com/{_esc(display)}" '
                'target="_blank" rel="noopener" title="Open on GitHub">↗</a>'
            )
        lines.append("    </div>")
        lines.append('    <div class="machine-list" hidden>')
        lines.extend(runner_blocks)
        if ns:
            lines.append(
                f'      <div class="project-ns">project namespace: <code>{_esc(ns)}</code></div>'
            )
        lines.append("    </div>")
        lines.append("  </div>")
        lines.append("")

    lines += [
        "</div>",
        '<div class="cluster-empty" id="runner-empty" hidden>'
        "<p>No matching runners.</p></div>",
        "<!-- CLUSTER_MAP_END -->",
    ]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------

def _previous_project_count():
    """Projects count recorded in the existing Cluster.md (None if unavailable)."""
    try:
        with open(OUT_FILE, encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return None
    m = re.search(
        r'<span class="stat-num">(\d+)</span>\s*'
        r'<span class="stat-label">Projects</span>',
        text,
    )
    return int(m.group(1)) if m else None


def main():
    print("Loading cluster inventory...", flush=True)
    inventory_clusters, by_name, alias_to_name = load_inventory()
    if not inventory_clusters:
        print(f"ERROR: no clusters in {INVENTORY_FILE}; keeping existing {OUT_FILE} unchanged.", flush=True)
        sys.exit(1)

    print("Loading federation configs...", flush=True)
    feds = load_federations()
    fed_by_key, fed_by_name = build_fed_index(feds)

    print("Scanning deployment repo projects...", flush=True)
    projects = scan_projects(by_name, alias_to_name, fed_by_key, fed_by_name)
    rendered_projects = {p: rs for p, rs in projects.items() if rs}
    if not rendered_projects:
        print(
            "ERROR: no runner data fetched from deployment repo; "
            "keeping existing docs/Cluster.md unchanged.",
            flush=True,
        )
        sys.exit(1)

    # Must match render_legacy_cluster_md's Projects stat (all project/org scopes,
    # including org:<owner>), otherwise _previous_project_count() reads a larger
    # number on the next run and trips MAX_PROJECT_DROP on every subsequent run.
    total_runners = sum(len(rs) for rs in rendered_projects.values())
    n_projects = len(rendered_projects)

    prev_projects = _previous_project_count()
    if prev_projects is not None and n_projects == 0:
        print(
            "ERROR: rendered federated project count is 0; "
            f"keeping existing {OUT_FILE} unchanged.",
            flush=True,
        )
        sys.exit(1)
    if prev_projects is not None and prev_projects - n_projects > MAX_PROJECT_DROP:
        print(
            f"ERROR: project count dropped abnormally ({prev_projects} -> {n_projects}, "
            f"allowed drop <= {MAX_PROJECT_DROP}); "
            f"keeping existing {OUT_FILE} unchanged.",
            flush=True,
        )
        sys.exit(1)

    print(
        f"Found {len(inventory_clusters)} clusters, {len(feds)} federations, "
        f"{n_projects} projects, {total_runners} runners",
        flush=True,
    )

    legacy_md = render_legacy_cluster_md(projects, inventory_clusters)
    md = render_cluster_md(projects, inventory_clusters)
    with open(OUT_FILE, "w", encoding="utf-8") as fh:
        fh.write(legacy_md)
    with open(RUNNER_MAP_OUT_FILE, "w", encoding="utf-8") as fh:
        fh.write(md)
    print(f"Written: {OUT_FILE}, {RUNNER_MAP_OUT_FILE}", flush=True)


if __name__ == "__main__":
    main()
