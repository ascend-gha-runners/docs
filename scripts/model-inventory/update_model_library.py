#!/usr/bin/env python3
"""Generate docs/Model-Library.md from the sync-tools disk-scan ledger.

Data source
-----------
`ascend-gha-runners/sync-tools` keeps one ledger per cluster under
`model-library/<cluster>.json`.  The nightly `ledger-scan` workflow scans the
mounted shared disks and reconciles those ledgers (add-only, plus local
revision metadata).  This script reads the newest `ledger/scan-*` branch when
one exists, overlays it on `main` (so entries added after the scan are kept),
and compares every model with its upstream repository.

Latest check
------------
* HuggingFace: local `refs/main` commit (recorded by the scanner) vs the
  `sha` returned by `https://huggingface.co/api/models/<org>/<name>`.
* ModelScope: local download timestamp (the legacy layout has no checkout
  commit) vs `LastUpdatedTime` from
  `https://modelscope.cn/api/v1/models/<org>/<name>`.

The comparison is deliberately conservative: API errors, gated/private repos
and ledgers without scan metadata are reported as `unknown`, never as current.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any

SYNC_TOOLS_REPO = "ascend-gha-runners/sync-tools"
SYNC_TOOLS_URL = f"https://github.com/{SYNC_TOOLS_REPO}.git"
RAW_BASE = f"https://raw.githubusercontent.com/{SYNC_TOOLS_REPO}"
HF_API = "https://huggingface.co/api/models"
MS_API = "https://modelscope.cn/api/v1/models"
OUT_FILE = "docs/Model-Library.md"
USER_AGENT = "ascend-gha-runners-docs-model-inventory/1.0"

STATUS_CURRENT = "current"
STATUS_OUTDATED = "outdated"
STATUS_UNKNOWN = "unknown"
STATUS_ORDER = {STATUS_OUTDATED: 0, STATUS_UNKNOWN: 1, STATUS_CURRENT: 2}

STATUS_LABEL = {
    STATUS_CURRENT: "✅ up to date",
    STATUS_OUTDATED: "⬆️ upstream updated",
    STATUS_UNKNOWN: "❓ unknown",
}

# ModelScope's LastUpdatedTime is repository metadata, not a file-level
# commit.  Allow one day of slack before calling a copy stale.
MS_TIMESTAMP_SLACK = 24 * 60 * 60
HF_TIMESTAMP_SLACK = 60 * 60


# ---------------------------------------------------------------------------
# small helpers
# ---------------------------------------------------------------------------

def log(msg: str) -> None:
    print(msg, file=sys.stderr)


def run(cmd: list[str], check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, check=check, text=True, capture_output=True)


def iso_to_epoch(value: str | None) -> int | None:
    if not value:
        return None
    text = value.strip()
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        return int(datetime.fromisoformat(text).timestamp())
    except ValueError:
        return None


def normalize_epoch(epoch: int | None) -> int | None:
    """Accept seconds or milliseconds; ModelScope has used epoch seconds."""
    if epoch is None:
        return None
    if epoch > 10**12:
        return epoch // 1000
    return epoch


def fmt_date(epoch: int | None) -> str:
    epoch = normalize_epoch(epoch)
    if not epoch:
        return "-"
    return datetime.fromtimestamp(epoch, timezone.utc).strftime("%Y-%m-%d")


def short_sha(value: str | None, n: int = 8) -> str:
    if not value:
        return "-"
    value = value.strip()
    return value[:n] if re.fullmatch(r"[0-9a-fA-F]{40}", value) else value


def md_cell(value: Any) -> str:
    """Escape a value for a Markdown table cell / link text."""
    text = str(value).replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")
    return text.replace("\n", " ").strip()


def model_key(entry: dict[str, Any]) -> tuple[str, str, str] | None:
    platform = str(entry.get("platform", "")).strip().lower()
    if platform in ("hf", "hugging-face", "huggingface_hub"):
        platform = "huggingface"
    elif platform in ("ms", "model-scope"):
        platform = "modelscope"
    org = str(entry.get("organization", "")).strip()
    name = str(entry.get("model_name", "")).strip()
    if platform not in ("huggingface", "modelscope") or not org or not name:
        return None
    return platform, org, name


def dataset_key(entry: dict[str, Any]) -> tuple[str, str, str] | None:
    platform = str(entry.get("platform", "")).strip().lower()
    org = str(entry.get("organization", "")).strip()
    name = str(entry.get("dataset_name", "")).strip()
    if platform not in ("huggingface", "modelscope") or not org or not name:
        return None
    return platform, org, name


def api_url(platform: str, org: str, name: str) -> str:
    org_q = urllib.parse.quote(org, safe="")
    name_q = urllib.parse.quote(name, safe="")
    if platform == "huggingface":
        return f"{HF_API}/{org_q}/{name_q}"
    return f"{MS_API}/{org_q}/{name_q}"


def web_url(platform: str, org: str, name: str) -> str:
    org_q = urllib.parse.quote(org, safe="")
    name_q = urllib.parse.quote(name, safe="")
    if platform == "huggingface":
        return f"https://huggingface.co/{org_q}/{name_q}"
    return f"https://modelscope.cn/models/{org_q}/{name_q}"


# ---------------------------------------------------------------------------
# HTTP
# ---------------------------------------------------------------------------

@dataclass
class Upstream:
    ok: bool = False
    sha: str | None = None
    last_modified: int | None = None
    error: str | None = None
    extra: dict[str, Any] = field(default_factory=dict)


def fetch_json(url: str, headers: dict[str, str] | None = None,
               timeout: int = 25, retries: int = 4) -> tuple[Any | None, str | None]:
    req_headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    if headers:
        req_headers.update(headers)
    last_error = "unknown error"
    for attempt in range(retries):
        req = urllib.request.Request(url, headers=req_headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:  # nosec B310
                try:
                    return json.loads(resp.read()), None
                except json.JSONDecodeError:
                    return None, "invalid JSON response"
        except urllib.error.HTTPError as exc:
            retry_after = exc.headers.get("Retry-After") if exc.headers else None
            if exc.code in (401, 403):
                return None, f"HTTP {exc.code} (private/gated)"
            if exc.code == 404:
                return None, "HTTP 404 (not found)"
            if exc.code == 429 or 500 <= exc.code < 600:
                last_error = f"HTTP {exc.code}"
                wait = int(retry_after) if retry_after and retry_after.isdigit() else 2 ** attempt
                time.sleep(min(wait, 30))
                continue
            return None, f"HTTP {exc.code}"
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_error = str(exc)
            time.sleep(min(2 ** attempt, 15))
    return None, last_error


def check_upstream(platform: str, org: str, name: str, hf_token: str) -> Upstream:
    headers = {}
    if platform == "huggingface" and hf_token:
        headers["Authorization"] = f"Bearer {hf_token}"
    data, err = fetch_json(api_url(platform, org, name), headers=headers)
    if err:
        return Upstream(ok=False, error=err)
    if not isinstance(data, dict):
        return Upstream(ok=False, error="unexpected response")

    if platform == "huggingface":
        return Upstream(
            ok=True,
            sha=str(data.get("sha") or "") or None,
            last_modified=iso_to_epoch(data.get("lastModified")),
            extra={
                "gated": bool(data.get("gated")),
                "private": bool(data.get("private")),
                "downloads": data.get("downloads"),
            },
        )

    payload = data.get("Data")
    if not isinstance(payload, dict):
        return Upstream(ok=False, error="unexpected ModelScope response")
    if payload.get("IsAccessible") in (False, 0, "false", "False"):
        return Upstream(ok=False, error="ModelScope inaccessible/private")
    last = payload.get("LastUpdatedTime")
    try:
        last_ts = int(last) if last is not None else None
    except (TypeError, ValueError):
        last_ts = None
        log(f"warning: non-numeric ModelScope LastUpdatedTime for {org}/{name}: {last!r}")
    last_ts = normalize_epoch(last_ts)
    return Upstream(
        ok=True,
        sha=str(payload.get("Revision") or "master"),
        last_modified=last_ts,
        extra={
            "downloads": payload.get("Downloads"),
            "accessible": payload.get("IsAccessible"),
        },
    )


# ---------------------------------------------------------------------------
# source repository
# ---------------------------------------------------------------------------

def list_scan_refs(repo_url: str) -> list[str]:
    try:
        proc = run(["git", "ls-remote", "--heads", repo_url], check=False)
    except OSError as exc:
        log(f"git ls-remote failed: {exc}")
        return []
    refs: list[str] = []
    for line in proc.stdout.splitlines():
        if "\t" not in line:
            continue
        ref = line.split("\t", 1)[1].strip()
        if ref.startswith("refs/heads/ledger/scan-"):
            name = ref[len("refs/heads/"):]
            if re.fullmatch(r"ledger/scan-\d{8}-\d+", name):
                refs.append(name)
    return refs


def scan_ref_sort_key(ref: str) -> tuple[str, int]:
    match = re.fullmatch(r"ledger/scan-(\d{8})-(\d+)", ref)
    if not match:
        return ("", 0)
    return (match.group(1), int(match.group(2)))


def newest_scan_ref(repo_url: str) -> str | None:
    refs = list_scan_refs(repo_url)
    if not refs:
        return None
    return max(refs, key=scan_ref_sort_key)


def prepare_repo(workdir: str, scan_ref: str | None, repo_url: str) -> tuple[str, str]:
    """Fetch main + the scan ref; return (scan_ref_used, main_ref)."""
    os.makedirs(workdir, exist_ok=True)
    git = ["git", "-C", workdir]
    if not os.path.isdir(os.path.join(workdir, ".git")):
        run(["git", "init", "-q", workdir])
        run(git + ["remote", "add", "origin", repo_url])
    # Explicit refspecs: a plain `git fetch origin <branch>` only populates
    # FETCH_HEAD, while we need both refs available to `git show` later.
    run(git + ["fetch", "-q", "--depth", "1", "origin",
               "+refs/heads/main:refs/sync/main"])
    used = "main"
    if scan_ref and scan_ref != "main":
        proc = run(git + ["fetch", "-q", "--depth", "1", "origin",
                          f"+refs/heads/{scan_ref}:refs/sync/{scan_ref}"], check=False)
        if proc.returncode == 0:
            used = scan_ref
        else:
            log(f"warning: cannot fetch {scan_ref}; falling back to main")
    return used, "main"


def git_show(repo: str, ref: str, path: str) -> str | None:
    # Branch names are fetched under refs/sync/* to avoid clashing with the
    # workdir's own branch (git init default may already be main).
    for candidate in (f"refs/sync/{ref}", ref):
        proc = run(["git", "-C", repo, "show", f"{candidate}:{path}"], check=False)
        if proc.returncode == 0:
            return proc.stdout
    return None


def load_json(text: str | None) -> dict[str, Any] | None:
    if not text:
        return None
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        log(f"warning: invalid JSON: {exc}")
        return None
    return data if isinstance(data, dict) else None


def load_clusters(repo: str, ref: str) -> list[str]:
    text = git_show(repo, ref, "model-library/clusters.json")
    data = load_json(text)
    if not data:
        return []
    return [name for name in data if not name.startswith("_")]


def load_ledger(repo: str, ref: str, cluster: str) -> dict[str, Any] | None:
    return load_json(git_show(repo, ref, f"model-library/{cluster}.json"))


def load_repo_labels(repo: str, ref: str) -> dict[str, dict[str, list[str]]]:
    """Load repo -> runner label -> target clusters from sync-tools runner-map."""
    data = load_json(git_show(repo, ref, "model-library/runner-map.json")) or {}
    raw = data.get("map_by_repo")
    if not isinstance(raw, dict):
        return {}
    repos: dict[str, dict[str, list[str]]] = {}
    for repo_name, labels in raw.items():
        if not isinstance(labels, dict):
            continue
        clean: dict[str, list[str]] = {}
        for label, clusters in labels.items():
            if isinstance(clusters, list):
                clean[str(label)] = [str(c) for c in clusters]
        if clean:
            repos[str(repo_name)] = clean
    return repos


# ---------------------------------------------------------------------------
# aggregation
# ---------------------------------------------------------------------------

@dataclass
class ModelRecord:
    platform: str
    org: str
    name: str
    clusters: set[str] = field(default_factory=set)
    entries: dict[str, dict[str, Any]] = field(default_factory=dict)

    @property
    def key(self) -> tuple[str, str, str]:
        return self.platform, self.org, self.name


def scan_run_id(ref: str) -> str | None:
    match = re.fullmatch(r"ledger/scan-\d{8}-(\d+)", ref)
    return match.group(1) if match else None


def aggregate(repo: str, scan_ref: str, main_ref: str, clusters: list[str]):
    models: dict[tuple[str, str, str], ModelRecord] = {}
    dataset_count: dict[str, int] = {}
    run_id = scan_run_id(scan_ref)
    for cluster in clusters:
        main_ledger = load_ledger(repo, main_ref, cluster)
        scan_ledger = load_ledger(repo, scan_ref, cluster) if scan_ref != main_ref else None
        if main_ledger is None and scan_ledger is None:
            continue

        if scan_ledger is not None:
            scan_models = list(scan_ledger.get("models") or [])
            scan_datasets = list(scan_ledger.get("datasets") or [])
            scan_ids = {str(e.get("scan_id")) for e in scan_models if e.get("scan_id")}
            dataset_ids = {str(e.get("scan_id")) for e in scan_datasets if e.get("scan_id")}
            if scan_ids and run_id:
                # New scanner format: exact run id, so stale entries from a
                # previous scan are excluded even if they still carry metadata.
                scan_models = [e for e in scan_models if str(e.get("scan_id")) == run_id]
                if dataset_ids:
                    scan_datasets = [e for e in scan_datasets if str(e.get("scan_id")) == run_id]
            else:
                # Backward-compatible: the scanner writes local_revision or
                # local_updated_at for every model it actually saw.  A ledger
                # entry without either came from main only (empty shell/stale).
                scan_models = [
                    e for e in scan_models
                    if e.get("local_revision") or e.get("local_updated_at")
                ]

            main_by_key: dict[tuple[str, str, str], dict[str, Any]] = {}
            for entry in ((main_ledger or {}).get("models") or []):
                key = model_key(entry)
                if key:
                    main_by_key[key] = entry
            merged: dict[tuple[str, str, str], dict[str, Any]] = {}
            for entry in scan_models:
                key = model_key(entry)
                if not key:
                    continue
                # Keep main-only fields (e.g. legacy_layout), scan fields win.
                merged[key] = {**main_by_key.get(key, {}), **entry}
        else:
            # No scan branch for this cluster: keep main as a fallback rather
            # than dropping the whole cluster on a transient scan failure.
            merged = {}
            for entry in ((main_ledger or {}).get("models") or []):
                key = model_key(entry)
                if key:
                    merged[key] = dict(entry)
            scan_datasets = list((main_ledger or {}).get("datasets") or [])

        for key, entry in merged.items():
            rec = models.setdefault(key[0:3], ModelRecord(*key))
            rec.clusters.add(cluster)
            rec.entries[cluster] = entry

        dataset_count[cluster] = len({
            key for key in (dataset_key(e) for e in scan_datasets) if key
        })
    return models, dataset_count


# ---------------------------------------------------------------------------
# evaluation
# ---------------------------------------------------------------------------

def local_revisions(entry: dict[str, Any]) -> list[tuple[str, str]]:
    rev = str(entry.get("local_revision") or "").strip()
    if not rev:
        return []
    kind = str(entry.get("local_revision_kind") or "commit")
    return [(rev, kind)]


def local_updated(entry: dict[str, Any]) -> int | None:
    value = entry.get("local_updated_at")
    try:
        return normalize_epoch(int(value)) if value is not None else None
    except (TypeError, ValueError):
        return None


def evaluate(platform: str, entry: dict[str, Any], up: Upstream) -> tuple[str, str]:
    """Return (status, short detail)."""
    if not up.ok:
        return STATUS_UNKNOWN, up.error or "upstream check failed"

    revs = local_revisions(entry)
    commit_revs = [rev for rev, kind in revs if kind == "commit"]

    if platform == "huggingface":
        if commit_revs and up.sha:
            if all(rev.lower() == up.sha.lower() for rev in commit_revs):
                return STATUS_CURRENT, ""
            return STATUS_OUTDATED, "local commit differs from upstream"

        local_ts = local_updated(entry)
        if local_ts and up.last_modified:
            if up.last_modified > local_ts + HF_TIMESTAMP_SLACK:
                return STATUS_OUTDATED, "upstream updated after download"
            return STATUS_CURRENT, "timestamp check"
        return STATUS_UNKNOWN, "no local revision recorded"

    # ModelScope: branch/timestamp comparison only.
    local_ts = local_updated(entry)
    if local_ts and up.last_modified:
        if up.last_modified > local_ts + MS_TIMESTAMP_SLACK:
            return STATUS_OUTDATED, "upstream updated after download"
        return STATUS_CURRENT, "timestamp check"
    return STATUS_UNKNOWN, "no local download timestamp"


def aggregate_status(statuses: list[str]) -> str:
    if any(s == STATUS_OUTDATED for s in statuses):
        return STATUS_OUTDATED
    if any(s == STATUS_UNKNOWN for s in statuses):
        return STATUS_UNKNOWN
    return STATUS_CURRENT


# ---------------------------------------------------------------------------
# rendering
# ---------------------------------------------------------------------------

def join_clusters(values: set[str], clusters: list[str], limit: int = 8) -> str:
    ordered = [c for c in clusters if c in values]
    if not ordered:
        ordered = sorted(values)
    if len(ordered) > limit:
        return ", ".join(ordered[:limit]) + f", +{len(ordered) - limit}"
    return ", ".join(ordered)


def format_local(rec: ModelRecord) -> str:
    by_rev: dict[tuple[str, str], set[str]] = {}
    for cluster, entry in rec.entries.items():
        for rev, kind in local_revisions(entry):
            by_rev.setdefault((rev, kind), set()).add(cluster)
    if not by_rev:
        return "-"
    parts = []
    for (rev, kind), clusters in sorted(by_rev.items()):
        if kind == "branch":
            stamps = [local_updated(rec.entries[c]) for c in clusters]
            stamps = [ts for ts in stamps if ts]
            label = rev + (f" · {fmt_date(max(stamps))}" if stamps else "")
        else:
            label = f"`{short_sha(rev)}`"
        if len(rec.clusters) > 1 and len(clusters) < len(rec.clusters):
            label += f" ({join_clusters(clusters, sorted(rec.clusters), limit=3)})"
        parts.append(label)
    return ", ".join(parts)


def format_upstream(platform: str, up: Upstream) -> str:
    if not up.ok:
        return "-"
    if platform == "huggingface":
        value = f"`{short_sha(up.sha)}`" if up.sha else "-"
    else:
        value = up.sha or "master"
    if up.last_modified:
        value += f" · {fmt_date(up.last_modified)}"
    return value


def format_local_entry(entry: dict[str, Any]) -> str:
    revs = local_revisions(entry)
    if not revs:
        return "-"
    rev, kind = revs[0]
    if kind == "branch":
        stamp = local_updated(entry)
        return rev + (f" · {fmt_date(stamp)}" if stamp else "")
    return short_sha(rev)


def format_upstream_plain(platform: str, up: Upstream) -> str:
    return format_upstream(platform, up).replace("`", "")


def build_data(models: dict[tuple[str, str, str], ModelRecord],
               clusters: list[str],
               statuses: dict[tuple[str, str, str], str],
               details: dict[tuple[str, str, str], str],
               upstream: dict[tuple[str, str, str], Upstream],
               source_note: str,
               repo_labels: dict[str, dict[str, list[str]]]) -> dict[str, Any]:
    active_clusters = [c for c in clusters if any(c in rec.clusters for rec in models.values())]
    ordered = sorted(
        models.values(),
        key=lambda rec: (STATUS_ORDER[statuses[rec.key]], rec.name.lower(), rec.org.lower()),
    )
    out_models = []
    for rec in ordered:
        up = upstream.get(rec.key) or Upstream(ok=False)
        cluster_entries: dict[str, dict[str, str]] = {}
        for cluster in active_clusters:
            entry = rec.entries.get(cluster)
            if entry is None:
                continue
            c_status, c_detail = evaluate(rec.platform, entry, up)
            cluster_entries[cluster] = {
                "status": c_status,
                "detail": c_detail or "",
                "local": format_local_entry(entry),
                "upstream": format_upstream_plain(rec.platform, up),
            }
        out_models.append({
            "platform": rec.platform,
            "org": rec.org,
            "name": rec.name,
            "url": web_url(rec.platform, rec.org, rec.name),
            "status": statuses[rec.key],
            "detail": details.get(rec.key, "") or "",
            "local": format_local(rec).replace("`", ""),
            "upstream": format_upstream_plain(rec.platform, up),
            "clusters": cluster_entries,
        })
    return {
        "source": source_note,
        "clusters": active_clusters,
        "models": out_models,
        "repos": repo_labels,
    }


def render(models: dict[tuple[str, str, str], ModelRecord],
           dataset_count: dict[str, int],
           clusters: list[str],
           statuses: dict[tuple[str, str, str], str],
           details: dict[tuple[str, str, str], str],
           upstream: dict[tuple[str, str, str], Upstream],
           source_note: str,
           disk_scan: bool) -> str:
    total = len(models)
    counts = {s: 0 for s in STATUS_ORDER}
    for status in statuses.values():
        counts[status] = counts.get(status, 0) + 1
    active_clusters = [c for c in clusters if any(c in rec.clusters for rec in models.values())]

    lines: list[str] = []
    lines.append("# Model Library")
    lines.append("")
    lines.append(
        "Model repositories physically present on the CI shared disks, reconciled daily "
        "from the [sync-tools](https://github.com/ascend-gha-runners/sync-tools) "
        "disk scan and compared with the upstream HuggingFace / ModelScope "
        "repositories."
    )
    lines.append("")
    cluster_word = "cluster" if len(active_clusters) == 1 else "clusters"
    lines.append(f"- **Model repositories:** {total} across {len(active_clusters)} {cluster_word}")
    lines.append(
        f"- **Up to date:** {counts[STATUS_CURRENT]} · "
        f"**Upstream updated:** {counts[STATUS_OUTDATED]} · "
        f"**Unknown:** {counts[STATUS_UNKNOWN]}"
    )
    lines.append(f"- **Source:** `{source_note}`")
    lines.append(
        "- **Version check:** HuggingFace exact commit (`refs/main` vs API `sha`); "
        "ModelScope download time vs upstream `LastUpdatedTime`"
    )
    lines.append("")
    lines.append(
        "> `✅ up to date` = local copy matches the upstream revision · "
        "`⬆️ upstream updated` = upstream has a newer revision than at least one "
        "copy on disk · `❓ unknown` = gated/private repo, API error, or the "
        "scan ledger has no local revision yet."
    )
    has_local_revision = any(
        local_revisions(entry)
        for rec in models.values()
        for entry in rec.entries.values()
    )
    if total and not has_local_revision:
        lines.append("")
        lines.append(
            "> **Version status is warming up.** The current scan ledger has no "
            "local revision metadata yet, so every model is reported as unknown. "
            "The scanner records HuggingFace `refs/main` commits and ModelScope "
            "download timestamps on subsequent scans."
        )
    if disk_scan:
        lines.append("")
        lines.append(
            "> Only entries seen by the latest disk scan are listed; ledger "
            "entries that were not found on disk (empty shells, deleted or "
            "not-yet-scanned paths) are omitted."
        )
    lines.append("")
    lines.append('<div class="ml-search" id="model-library-search">')
    lines.append("  <h2>查询模型可用性</h2>")
    lines.append(
        '  <p class="ml-hint">搜索模型，选择业务仓库与标签，查看该标签落点集群是否都有该模型及版本状态。</p>'
    )
    lines.append('  <div class="ml-controls">')
    lines.append(
        '    <label class="ml-field"><span>模型</span>'
        '<input type="search" id="ml-model" placeholder="输入模型名或 org/name，如 DeepSeek-V4.1" autocomplete="off"></label>'
    )
    lines.append(
        '    <label class="ml-field"><span>业务仓库</span>'
        '<select id="ml-repo"><option value="">请选择仓库</option></select></label>'
    )
    lines.append(
        '    <label class="ml-field"><span>标签</span>'
        '<select id="ml-label"><option value="">请先选择仓库</option></select></label>'
    )
    lines.append("  </div>")
    lines.append('  <div id="ml-suggestions" class="ml-suggestions" hidden></div>')
    lines.append('  <div id="ml-summary" class="ml-summary" aria-live="polite"></div>')
    lines.append('  <div id="ml-results" class="ml-results"></div>')
    lines.append(
        "  <noscript><p>启用 JavaScript 后可使用搜索与仓库/标签筛选；下方静态表格仍可查看全部模型。</p></noscript>"
    )
    lines.append("</div>")
    lines.append("")

    lines.append("## By cluster")
    lines.append("")
    lines.append("| Cluster | Models | Up to date | Upstream updated | Unknown | Datasets |")
    lines.append("| :--- | ---: | ---: | ---: | ---: | ---: |")
    for cluster in clusters:
        cluster_models = [k for k, rec in models.items() if cluster in rec.clusters]
        if not cluster_models:
            continue
        c_status = [statuses[k] for k in cluster_models]
        lines.append(
            f"| `{md_cell(cluster)}` | {len(cluster_models)} | "
            f"{sum(1 for s in c_status if s == STATUS_CURRENT)} | "
            f"{sum(1 for s in c_status if s == STATUS_OUTDATED)} | "
            f"{sum(1 for s in c_status if s == STATUS_UNKNOWN)} | "
            f"{dataset_count.get(cluster, 0)} |"
        )
    lines.append("")

    lines.append("## Models")
    lines.append("")
    lines.append("| Model | Platform | Clusters | Local revision | Upstream latest | Status | Detail |")
    lines.append("| :--- | :---: | :--- | :--- | :--- | :---: | :--- |")
    ordered = sorted(
        models.values(),
        key=lambda rec: (STATUS_ORDER[statuses[rec.key]], rec.name.lower(), rec.org.lower()),
    )
    for rec in ordered:
        status = statuses[rec.key]
        up = upstream.get(rec.key) or Upstream(ok=False)
        lines.append(
            f"| [{md_cell(rec.org)}/{md_cell(rec.name)}]({web_url(rec.platform, rec.org, rec.name)}) "
            f"| {'HF' if rec.platform == 'huggingface' else 'MS'} "
            f"| {md_cell(join_clusters(rec.clusters, clusters))} "
            f"| {md_cell(format_local(rec))} "
            f"| {md_cell(format_upstream(rec.platform, up))} "
            f"| {STATUS_LABEL[status]} "
            f"| {md_cell(details.get(rec.key, '') or '-')} |"
        )
    lines.append("")
    lines.append(
        "Generated by [`.github/workflows/update-model-library.yml`]"
        "(https://github.com/ascend-gha-runners/docs/blob/main/.github/workflows/update-model-library.yml)."
    )
    lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default=OUT_FILE, help="output markdown file ('-' = stdout)")
    parser.add_argument("--source-ref", default="", help="sync-tools scan ref (default: newest ledger/scan-*)")
    parser.add_argument("--repo-url", default=SYNC_TOOLS_URL, help="sync-tools git URL (default: upstream)")
    parser.add_argument("--workdir", default="", help="sync-tools clone directory (default: temp)")
    parser.add_argument("--limit", type=int, default=0, help="only check the first N models (debug)")
    parser.add_argument("--stats-out", default="", help="write total/status counts as JSON")
    parser.add_argument("--data-out", default="", help="write searchable model/cluster/repo-label data JSON")
    parser.add_argument("--offline", action="store_true", help="do not call upstream APIs (debug)")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    scan_ref = args.source_ref.strip() or newest_scan_ref(args.repo_url)
    if not scan_ref:
        scan_ref = "main"

    workdir = args.workdir or tempfile.mkdtemp(prefix="sync-tools-")
    cleanup = not args.workdir
    try:
        used_ref, main_ref = prepare_repo(workdir, scan_ref, args.repo_url)
        clusters = load_clusters(workdir, main_ref)
        models, dataset_count = aggregate(workdir, used_ref, main_ref, clusters)
        repo_labels = load_repo_labels(workdir, main_ref) if args.data_out else {}

        if args.limit:
            for key in list(models)[args.limit:]:
                del models[key]

        log(f"source: {args.repo_url}@{used_ref} (main={main_ref}); "
            f"clusters={len(clusters)} models={len(models)}")

        hf_token = os.environ.get("HF_TOKEN", "").strip()
        keys = list(models)
        upstream: dict[tuple[str, str, str], Upstream] = {}
        if args.offline:
            for key in keys:
                upstream[key] = Upstream(ok=False, error="offline mode")
        else:
            def work(key):
                platform, org, name = key
                try:
                    return key, check_upstream(platform, org, name, hf_token)
                except Exception as exc:  # noqa: BLE001 - one bad model must not kill the page
                    return key, Upstream(ok=False, error=str(exc)[:120])

            with ThreadPoolExecutor(max_workers=4) as pool:
                futures = [pool.submit(work, key) for key in keys]
                for done, future in enumerate(as_completed(futures), 1):
                    key, up = future.result()
                    upstream[key] = up
                    if done % 25 == 0 or done == len(futures):
                        log(f"upstream: {done}/{len(futures)}")

        statuses: dict[tuple[str, str, str], str] = {}
        details: dict[tuple[str, str, str], str] = {}
        for key, rec in models.items():
            up = upstream.get(key) or Upstream(ok=False, error="not checked")
            per_cluster = [evaluate(rec.platform, entry, up) for entry in rec.entries.values()]
            statuses[key] = aggregate_status([s for s, _ in per_cluster])
            unique_details = sorted({d for _, d in per_cluster if d})
            details[key] = "; ".join(unique_details)

        source_note = used_ref
        if used_ref != main_ref:
            source_note = f"{used_ref} (overlay on {main_ref})"
        else:
            source_note = f"{main_ref} (no scan branch found)"

        if args.stats_out:
            counts = {status: 0 for status in STATUS_ORDER}
            for status in statuses.values():
                counts[status] = counts.get(status, 0) + 1
            stats = {
                "total": len(models),
                "current": counts.get(STATUS_CURRENT, 0),
                "outdated": counts.get(STATUS_OUTDATED, 0),
                "unknown": counts.get(STATUS_UNKNOWN, 0),
                "source": source_note,
            }
            stats_dir = os.path.dirname(args.stats_out)
            if stats_dir:
                os.makedirs(stats_dir, exist_ok=True)
            with open(args.stats_out, "w", encoding="utf-8") as handle:
                json.dump(stats, handle, indent=2, sort_keys=True)
                handle.write("\n")
            log(f"wrote {args.stats_out}")

        if args.data_out:
            data = build_data(models, clusters, statuses, details, upstream,
                              source_note, repo_labels)
            data_dir = os.path.dirname(args.data_out)
            if data_dir:
                os.makedirs(data_dir, exist_ok=True)
            with open(args.data_out, "w", encoding="utf-8") as handle:
                json.dump(data, handle, ensure_ascii=False, sort_keys=True,
                          separators=(",", ":"))
                handle.write("\n")
            log(f"wrote {args.data_out} ({len(data['models'])} models, "
                f"{len(data['repos'])} repos)")

        markdown = render(models, dataset_count, clusters,
                          statuses, details, upstream, source_note,
                          disk_scan=used_ref != main_ref)

        if args.out == "-":
            print(markdown)
        else:
            out_dir = os.path.dirname(args.out)
            if out_dir:
                os.makedirs(out_dir, exist_ok=True)
            with open(args.out, "w", encoding="utf-8") as handle:
                handle.write(markdown)
            log(f"wrote {args.out} ({len(markdown.splitlines())} lines)")
        return 0
    finally:
        if cleanup:
            shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
