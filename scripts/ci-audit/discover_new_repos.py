#!/usr/bin/env python3
"""Discover active runner repositories in ascend-ci-deployment.

Active repository sources (documented in docs/cache-audit-strategy-zh.md):
  1. argocd/runner-values/*.yaml GHA tiers (ApplicationSet arc-prod-runners), excluding
     rawChart Buildkite files, effective maxRunners: 0 (profile merged + tier override)
     and organization-only pools;
  2. legacy projects/<org>/<repo>/.../values.yaml tiers that are referenced by an
     Application, have maxRunners != 0 and are not in retired sh-001;
  3. other/<org>/<repo>/.../values.yaml tiers under the same Application/maxRunners
     rules (`other/` IS in scope; bare empty project directories are NOT).

Repository identity comes from explicit githubConfigUrl first, then an active
legacy values directory's org/repo (needed by Buildkite agent-stack-k8s values).
Directory names alone are never sufficient. Canonical names are resolved through
GitHub API when GH_TOKEN is set; if /repos returns 404 (private repo invisible to the
token), the active deployment candidate is KEPT with a warning (never token-dependent).

Set DEPLOYMENT_DIR to a local checkout for a fast, offline source scan; otherwise
download the repository tarball through the GitHub API in one request.

Writes discovered new repos to /tmp/new_repos.txt and GITHUB_OUTPUT has_new=...
"""
import io
import json
import os
import re
import sys
import tarfile
import tempfile
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import repo_table  # noqa: E402
from deployment_wiring import (  # noqa: E402
    RUNNER_VALUES_DIR,
    _github_repo,
    _legacy_app_index,
    _load_yaml,
    _max_runners_inactive,
    load_profile_max_runners,
)

DEPLOY_REPO = "opensourceways/ascend-ci-deployment"
TOKEN = os.environ.get("GH_TOKEN", "")


def _api(path):
    url = f"https://api.github.com{path}"
    req = urllib.request.Request(url)
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    req.add_header("Accept", "application/vnd.github+json")
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:  # nosec B310
            raw = resp.read()
            ctype = resp.headers.get("Content-Type", "")
            if "application/json" in ctype:
                return json.loads(raw), resp.status
            return raw, resp.status
    except urllib.error.HTTPError as exc:
        body = exc.read() or b"{}"
        if exc.code == 404:
            try:
                return json.loads(body), exc.code
            except Exception:
                return {}, exc.code
        sys.exit(f"FATAL: GitHub API {exc.code} on {path}; refusing to write: {body[:200]!r}")
    except Exception as exc:
        sys.exit(f"FATAL: GitHub API request failed on {path}: {exc!r}")


def _canonical(candidate):
    data, status = _api(f"/repos/{candidate}")
    if status == 200 and isinstance(data, dict):
        return data.get("full_name")
    return None


def download_deployment_checkout(dest: Path):
    """Download one tarball archive into dest (works for private repos with token)."""
    raw, status = _api(f"/repos/{DEPLOY_REPO}/tarball/HEAD")
    if status != 200 or not isinstance(raw, (bytes, bytearray)):
        sys.exit(f"FATAL: failed to download deployment tarball (HTTP {status})")
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r:gz") as tf:
        # Python 3.12+ safe extraction filter; strip the top-level wrapper dir.
        for member in tf.getmembers():
            parts = Path(member.name).parts
            if len(parts) <= 1 or member.name.startswith("/") or ".." in parts:
                continue
            member.name = str(Path(*parts[1:]))
            tf.extract(member, dest, filter="data")


def collect_active_candidates(root: str | Path) -> dict[str, dict]:
    """Return {lower_candidate: {candidate, sources:set}} of active repo pools."""
    root = Path(root)
    found: dict[str, dict] = {}

    def add(candidate: str | None, source: str):
        if not candidate or candidate.lower().endswith("/org"):
            return
        key = candidate.lower()
        entry = found.setdefault(key, {"candidate": candidate, "sources": set()})
        entry["sources"].add(source)

    rv_dir = root / RUNNER_VALUES_DIR
    for path in sorted(rv_dir.glob("*.y*ml")) if rv_dir.is_dir() else []:
        data = _load_yaml(path)
        if not isinstance(data, dict) or data.get("rawChart") or not isinstance(data.get("tiers"), dict):
            continue
        max_cache: dict = {}
        for tier in data["tiers"].values():
            profile_max = load_profile_max_runners(
                root,
                str(tier.get("baseProfile") or data.get("baseProfile") or data.get("clusterLabel") or "")
                if isinstance(tier, dict) else "",
                max_cache,
            )
            if not isinstance(tier, dict) or _max_runners_inactive(tier, profile_max):
                continue
            url = tier.get("githubConfigUrl") or data.get("githubConfigUrl")
            t_repo, owner = _github_repo(url)
            if t_repo:
                add(t_repo, "runner-values")
            elif not (url and owner):
                org = str(tier.get("org") or data.get("org") or "")
                name = str(tier.get("repo") or data.get("repo") or "")
                if org and name and name != "org":
                    add(f"{org}/{name}", "runner-values")

    legacy_apps = _legacy_app_index(root)
    for sub in ("projects", "other"):
        base = root / sub
        if not base.is_dir():
            continue
        for vpath in sorted(base.rglob("values.yaml")):
            rel_dir = str(vpath.parent.relative_to(root))
            if "sh-001" in rel_dir or rel_dir not in legacy_apps:
                continue
            data = _load_yaml(vpath)
            if not isinstance(data, dict) or _max_runners_inactive(data):
                continue
            g = data.get("gha-runner-scale-set") or data
            if not isinstance(g, dict):
                continue
            url = g.get("githubConfigUrl")
            t_repo, owner = _github_repo(url)
            if t_repo:
                add(t_repo, f"{sub}/values.yaml")
            elif not (url and owner):
                parts = rel_dir.split("/")
                if len(parts) >= 3 and parts[2] != "org":
                    # Legacy / Buildkite values without githubConfigUrl (vllm-omni).
                    add(f"{parts[1]}/{parts[2]}", f"{sub}/values-dir-fallback")

    return found


def _read_text(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def _write_text(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    dry_run = "--dry-run" in sys.argv
    with tempfile.TemporaryDirectory(prefix="discover-deploy-") as tmp:
        deploy_dir = os.environ.get("DEPLOYMENT_DIR", "")
        if deploy_dir:
            root = Path(deploy_dir)
            if not root.is_dir():
                sys.exit(f"FATAL: DEPLOYMENT_DIR not found: {deploy_dir}")
        else:
            download_deployment_checkout(Path(tmp))
            root = Path(tmp)

        order, rows = repo_table.parse(_read_text("docs/Repo.md"))
        known = set(order)
        known_by_lower = {r.lower(): r for r in order}
        candidates = collect_active_candidates(root)
        if not candidates:
            sys.exit("FATAL: active runner candidate scan returned empty; refusing to prune")

        canonical_cache: dict[str, str | None] = {}

        def resolve(cand: str) -> str | None:
            low = cand.lower()
            # Already-tracked exact case-insensitive match needs no API round-trip.
            if low in known_by_lower:
                return known_by_lower[low]
            if low not in canonical_cache:
                full = _canonical(cand) if TOKEN else None
                if full:
                    canonical_cache[low] = full
                else:
                    # 404 for a private repo can mean "not visible to THIS token".
                    # Deployment config already proves an active scale set: keep the
                    # configured candidate deterministically instead of dropping it
                    # (and later pruning it) based on token permissions.
                    print(
                        f"  WARN: GitHub /repos/{cand} not visible/404 for current token; "
                        "keeping active deployment candidate",
                        file=sys.stderr,
                    )
                    canonical_cache[low] = cand
            return canonical_cache[low]

        resolved = {}  # candidate lower -> canonical full_name
        for low, info in sorted(candidates.items()):
            full = resolve(info["candidate"])
            if full:
                resolved[low] = full
            else:
                print(f"  SKIP: {info['candidate']} is not a GitHub repository")

        active_real = set(resolved.values())
        active_lower = {r.lower() for r in active_real}

        rename_map = {}
        for low, full in resolved.items():
            existing = known_by_lower.get(low)
            if existing is not None and full.lower() != low and full not in known:
                rename_map[existing] = full

        removed = sorted(r for r in known if r.lower() not in active_lower and r not in rename_map)
        if removed and len(removed) * 2 > len(known):
            sys.exit(
                f"FATAL: scan wants to remove {len(removed)} of {len(known)} known repos "
                f"({removed}); refusing, upstream state looks degenerate"
            )

        occupied_lower = {r.lower() for r in known if r not in removed} | {
            new.lower() for new in rename_map.values()
        }
        new_repos = []
        for full in sorted(active_real, key=str.lower):
            if full.lower() not in occupied_lower:
                new_repos.append(full)
                occupied_lower.add(full.lower())

        print(f"Known repos: {len(known)}; active candidates: {len(active_real)}")
        if rename_map:
            print(f"Renamed repos: {rename_map}")
        if removed:
            print(f"Removed inactive repos: {removed}")
        if new_repos:
            print(f"New repos to add: {new_repos}")
        if dry_run:
            return

        repos_txt_path = "scripts/ci-audit/repos.txt"
        repos_txt = _read_text(repos_txt_path)
        for old, new in rename_map.items():
            if old in rows:
                rows[new] = rows.pop(old)
            order = [new if r == old else r for r in order]
            repos_txt = "\n".join(
                (new + ln[len(old):]) if ln.startswith(f"{old}|") else ln
                for ln in repos_txt.splitlines()
            ) + "\n"
        if removed:
            order, rows = _remove_repos(order, rows, removed)
            repos_txt = _remove_from_txt(repos_txt, removed)
        if new_repos:
            for r in new_repos:
                order.append(r)
                rows[r] = ["-"] * repo_table.CELL_COUNT
            additions = [f"{r}|||||||" for r in new_repos]
            repos_txt = repos_txt.rstrip("\n") + "\n" + "\n".join(additions) + "\n"
        # Keep repos.txt in sync with every Repo.md row (upstream bot runs may have
        # dropped lines for repos that are still active in runner-values/other).
        txt_lines = repos_txt.splitlines()
        missing_txt = [
            f"{r}|||||||" for r in order
            if not any(ln.startswith(f"{r}|") for ln in txt_lines)
        ]
        if missing_txt:
            repos_txt = repos_txt.rstrip("\n") + "\n" + "\n".join(missing_txt) + "\n"
        if rename_map or removed or new_repos or missing_txt:
            _write_text("docs/Repo.md", repo_table.replace_table(_read_text("docs/Repo.md"), order, rows))
            _write_text(repos_txt_path, repos_txt)

        new_repos_file = os.path.join(tempfile.gettempdir(), "new_repos.txt")
        _write_text(new_repos_file, "\n".join(new_repos) + ("\n" if new_repos else ""))
        github_output = os.environ.get("GITHUB_OUTPUT", "")
        has_changes = bool(new_repos or removed)
        if github_output:
            with open(github_output, "a") as f:
                f.write(f"has_new={'true' if has_changes else 'false'}\n")
        changed = bool(rename_map or removed or new_repos or missing_txt)
        print(f"Repo changes: new={len(new_repos)}, removed={len(removed)}, changed={changed}")


def _remove_repos(order, rows, repos):
    drop = set(repos)
    order = [r for r in order if r not in drop]
    for r in drop:
        rows.pop(r, None)
    return order, rows


def _remove_from_txt(content, repos):
    out = [
        ln for ln in content.splitlines()
        if ln and not any(ln.startswith(f"{r}|") for r in repos)
    ]
    return "\n".join(out) + ("\n" if out else "")


if __name__ == "__main__":
    main()
