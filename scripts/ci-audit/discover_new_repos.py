#!/usr/bin/env python3
"""
Scan opensourceways/ascend-ci-deployment projects/ via GitHub API.
For each project dir not yet in docs/Repo.md:
  - resolve the real GitHub repo name (values.yaml githubConfigUrl + API canonicalization)
  - append a new row to docs/Repo.md and scripts/ci-audit/repos.txt

Writes discovered new repos to /tmp/new_repos.txt for downstream steps.
Sets GITHUB_OUTPUT has_new=true|false.

Auth: GH_TOKEN env var (CACHE_AUDIT_TOKEN, already configured in the audit workflow).
"""
import base64
import json
import os
import re
import sys
import tempfile
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import repo_table  # noqa: E402  (同目录共享的表格解析/渲染模块)

DEPLOY_REPO = "opensourceways/ascend-ci-deployment"
URL_RE      = re.compile(
    r"githubConfigUrl:\s*https?://github\.com/([^/\s]+)/([^/\s]+)"
)
TOKEN = os.environ.get("GH_TOKEN", "")


# ---------------------------------------------------------------------------
# GitHub API helper
# ---------------------------------------------------------------------------

def _api(path):
    """Call the GitHub contents/repos API.

    Returns (body, status). Only HTTP 404 is treated as a normal "not found";
    any other failure (403 rate limit, 5xx, timeout, bad JSON) is fatal:
    sys.exit BEFORE any file write, so a transient API error can never cause
    the removal logic below to prune valid repos (or wipe the whole table).
    The workflow step runs with continue-on-error, which keeps the audit
    running on the previous state instead.
    """
    url = f"https://api.github.com{path}"
    req = urllib.request.Request(url)
    req.add_header("Authorization", f"Bearer {TOKEN}")
    req.add_header("Accept", "application/vnd.github+json")
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:  # nosec B310
            return json.loads(resp.read()), resp.status
    except urllib.error.HTTPError as exc:
        body = exc.read() or b"{}"
        if exc.code == 404:
            return json.loads(body), exc.code
        sys.exit(
            f"FATAL: GitHub API {exc.code} on {path}; aborting before any file "
            f"write to avoid pruning valid repos: {body[:200]!r}"
        )
    except Exception as exc:  # network / timeout / JSON decode failures
        sys.exit(f"FATAL: GitHub API request failed on {path}: {exc!r}")


def list_dir(path, fatal_on_missing=False):
    """Return names of subdirectories at the given repo path."""
    data, status = _api(f"/repos/{DEPLOY_REPO}/contents/{path}")
    if status != 200:
        if fatal_on_missing:
            # With _api treating non-404 as fatal, this means the root
            # projects/ listing itself 404'd: refuse to scan an empty set,
            # which the removal logic would read as "everything removed".
            sys.exit(f"FATAL: {path} not found in {DEPLOY_REPO}; refusing to prune")
        return []
    return [item["name"] for item in data if item["type"] == "dir"]


# ---------------------------------------------------------------------------
# Repo name resolution
# ---------------------------------------------------------------------------

def _url_from_values(org, repo):
    """Fetch one values.yaml from a runner subdir and extract githubConfigUrl."""
    runner_dirs = list_dir(f"projects/{org}/{repo}")
    for rdir in runner_dirs:
        data, status = _api(
            f"/repos/{DEPLOY_REPO}/contents/projects/{org}/{repo}/{rdir}/values.yaml"
        )
        if status != 200:
            continue
        content = base64.b64decode(data.get("content", "")).decode("utf-8", errors="ignore")
        m = URL_RE.search(content)
        if m:
            return f"{m.group(1)}/{m.group(2).rstrip('/')}"
    return None


def _canonical(candidate):
    """Return GitHub's canonical full_name for a repo, or None if not found."""
    data, status = _api(f"/repos/{candidate}")
    if status == 200:
        return data.get("full_name")
    return None


def resolve_repo(org, repo):
    """
    Resolve the real GitHub org/repo for a deployment directory.

    Priority: githubConfigUrl (API-canonicalized) → dir name (API-canonicalized)
    → None (dir skipped: API 404, i.e. confirmed not a GitHub repo, likely a
    runner-config dir; transient API errors abort the whole script instead).

    Directory names are often stale org names (e.g. volcengine/verl-omni is
    actually verl-project/verl-omni). Values.yaml URLs can also be stale but
    the GitHub API follows renames transparently.
    """
    url_repo = _url_from_values(org, repo)
    if url_repo and url_repo == f"{org}/{repo}":
        return url_repo  # URL already matches dir name, no API round-trip needed
    candidates = []
    if url_repo and url_repo != f"{org}/{repo}":
        candidates.append(url_repo)
    candidates.append(f"{org}/{repo}")
    for c in candidates:
        full = _canonical(c)
        if full:
            if full != f"{org}/{repo}":
                print(f"  resolved {org}/{repo} -> {full}")
            return full
    print(f"  SKIP: {org}/{repo} does not resolve to a GitHub repo")
    return None


# ---------------------------------------------------------------------------
# Removal / rename helpers（直接操作解析后的数据模型，Markdown / HTML 表通用）
# ---------------------------------------------------------------------------

def _remove_repos(order, rows, repos):
    """Drop rows for the given repos; returns (order, rows)."""
    drop = set(repos)
    order = [r for r in order if r not in drop]
    for r in drop:
        rows.pop(r, None)
    return order, rows


def _rename_repos(order, rows, renames):
    """Rename repo keys / rows in place; returns (order, rows)."""
    for old, new in renames.items():
        if old in rows:
            rows[new] = rows.pop(old)
        order = [new if r == old else r for r in order]
    return order, rows


def _remove_from_txt(content, repos):
    """Drop lines for the given repos from repos.txt."""
    out = [ln for ln in content.splitlines()
           if ln and not any(ln.startswith(f"{r}|") for r in repos)]
    return "\n".join(out) + ("\n" if out else "")


def _rename_in_txt(content, renames):
    """Rename repo lines (preserving the rest of the line) in repos.txt."""
    out = []
    for line in content.splitlines():
        if not line:
            continue
        renamed = False
        for old, new in renames.items():
            if line.startswith(f"{old}|"):
                out.append(new + line[len(old):])
                renamed = True
                break
        if not renamed:
            out.append(line)
    return "\n".join(out) + ("\n" if out else "")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    # ---- Read known repos from Repo.md ----
    with open("docs/Repo.md", encoding="utf-8") as f:
        repo_md = f.read()
    order, rows = repo_table.parse(repo_md)
    known = set(order)
    print(f"Known repos in Repo.md: {len(known)}")

    # ---- Scan deployment repo projects/ ----
    print(f"Scanning {DEPLOY_REPO} projects/...")
    project_dirs = []
    for org in list_dir("projects", fatal_on_missing=True):
        for repo in list_dir(f"projects/{org}"):
            project_dirs.append((org, repo))
    print(f"Found {len(project_dirs)} project dirs")

    # Hard guard: a non-404 API failure is already fatal, but a bizarre
    # 200-but-degenerate upstream state must never translate into writes.
    if not project_dirs:
        sys.exit("FATAL: projects scan returned no dirs; refusing to write or prune")

    # ---- Resolve every project dir to its real repo name ----
    resolved = {}  # dir_name -> real name (unresolvable dirs are skipped)
    for org, repo in project_dirs:
        dir_name = f"{org}/{repo}"
        real = resolve_repo(org, repo)
        if real is not None:
            resolved[dir_name] = real
    active_real = set(resolved.values())

    # ---- Rename stale tracked names (e.g. volcengine/verl -> verl-project/verl) ----
    renamed = {}
    for dir_name, real in resolved.items():
        if real != dir_name and dir_name in known and real not in known:
            renamed[dir_name] = real
            known.discard(dir_name)
            known.add(real)
    if renamed:
        print(f"Renamed tracked repos: {renamed}")
        order, rows = _rename_repos(order, rows, renamed)
        with open("scripts/ci-audit/repos.txt", encoding="utf-8") as f:
            repos_txt = f.read()
        with open("scripts/ci-audit/repos.txt", "w", encoding="utf-8") as f:
            f.write(_rename_in_txt(repos_txt, renamed))

    # ---- New repos: real name not yet tracked ----
    new_repos = []
    for real in resolved.values():
        if real not in known:
            new_repos.append(real)
            known.add(real)  # deduplicate within this run

    # ---- Removed repos: in Repo.md but no longer in deployment projects/ ----
    removed = sorted(known - active_real)
    # Hard guard: refuse mass removal — if more than half of the known repos
    # would be pruned, the upstream listing is more likely degenerate than
    # a genuine offboarding. Real mass removals need a manual look first.
    if removed and len(removed) * 2 > len(known):
        sys.exit(
            f"FATAL: scan wants to remove {len(removed)} of {len(known)} known "
            f"repos ({removed}); refusing, upstream listing looks degenerate"
        )
    if removed:
        print(f"Removed repos (gone from deployment projects/): {removed}")
        order, rows = _remove_repos(order, rows, removed)
        with open("scripts/ci-audit/repos.txt", encoding="utf-8") as f:
            repos_txt = f.read()
        with open("scripts/ci-audit/repos.txt", "w", encoding="utf-8") as f:
            f.write(_remove_from_txt(repos_txt, removed))

    # ---- Write new_repos.txt for downstream steps ----
    new_repos_file = os.path.join(tempfile.gettempdir(), "new_repos.txt")
    with open(new_repos_file, "w", encoding="utf-8") as f:
        f.write("\n".join(new_repos) + ("\n" if new_repos else ""))

    github_output = os.environ.get("GITHUB_OUTPUT", "")
    if not new_repos and not removed and not renamed:
        print("No repo changes.")
        if github_output:
            with open(github_output, "a") as f:
                f.write("has_new=false\n")
        return

    print(f"New repos to add: {new_repos}")

    # ---- Update Repo.md ----
    # 新行只占位（全部 "-"），update_repo_md.py 随后会刷新缓存格；
    # 表格形态（Markdown / HTML）由 repo_table 自动保持。
    for r in new_repos:
        if r not in rows:
            order.append(r)
            rows[r] = ["-"] * repo_table.CELL_COUNT
    repo_md = repo_table.replace_table(repo_md, order, rows)
    with open("docs/Repo.md", "w", encoding="utf-8") as f:
        f.write(repo_md)
    print(f"Inserted {len(new_repos)} row(s) into docs/Repo.md")

    # ---- Update repos.txt ----
    with open("scripts/ci-audit/repos.txt", encoding="utf-8") as f:
        repos_txt = f.read()
    existing = set(repos_txt.strip().splitlines())
    additions = []
    for r in new_repos:
        line = f"{r}||||||||"
        if line not in existing and not any(
            ln.startswith(f"{r}|") for ln in existing
        ):
            additions.append(line)
    if additions:
        with open("scripts/ci-audit/repos.txt", "w", encoding="utf-8") as f:
            f.write(repos_txt.rstrip("\n") + "\n" + "\n".join(additions) + "\n")
        print(f"Appended {len(additions)} line(s) to repos.txt")

    if github_output:
        with open(github_output, "a") as f:
            f.write("has_new=true\n")


if __name__ == "__main__":
    main()
