# CI Cache Audit Script

Scan GitHub repositories integrated with our NPU runners and determine whether
their CI actually benefits from the cluster's caches (CCache / uv /
BuildKit / Squid / git-cdn / runs-on cache).

Detection strategy is documented in
[docs/cache-audit-strategy-zh.md](../../docs/cache-audit-strategy-zh.md).
In short:

- **Project-side caches** (CCache / uv / runs-on cache) are
  detected from GitHub Actions job logs (runtime evidence) plus a workflow
  static scan for runs-on/cache.
- **Infra-injected caches** (BuildKit / Squid / git-cdn) are wired by
  [ascend-ci-deployment](https://github.com/opensourceways/ascend-ci-deployment)
  pod templates and are invisible in the audited repos' workflows. Their
  authoritative signal is the deployment repo wiring (grep a local clone via
  `DEPLOY_REPO_DIR`, zero API calls); job logs only provide supplementary
  runtime evidence (e.g. `building with "buildkitd" instance using remote
  driver`, `#N CACHED`, `Runner is running behind proxy server`).

## Usage

1. `repos.txt` lists one entry per line. Keep column 2 on every line, even when
   it is empty (`org/repo|` is enough): the audit scripts also accept a bare
   `org/repo`, but `discover_new_repos.py` matches entries by their
   `org/repo|` prefix, so a bare line is never renamed or removed and may get
   a duplicate appended. Column format, default-column position and when defaults
   apply are documented in the comment at the top of `repos.txt` (the column order
   authority is `repo_table.CACHE_DIMS`).
2. Run:
   ```bash
   # with the deployment repo available (enables infra-wiring detection):
   git clone --depth 1 https://github.com/opensourceways/ascend-ci-deployment /tmp/deploy
   DEPLOY_REPO_DIR=/tmp/deploy GH_TOKEN=... \
     ./check_cache_from_logs.sh repos.txt
   ```

## Configuration

Defaults live in `check_cache_from_logs.sh` as shell assignments (`VAR=${VAR:-default}`
for the scan caps; `AUDIT_TOKENS` falls back to `GH_TOKEN`) — not duplicated here.

| Variable | Description |
| :--- | :--- |
| `DEPLOY_REPO_DIR` | Local clone of ascend-ci-deployment; authoritative source for BuildKit/Squid/git-cdn wiring. Unset = degrade to log-only detection |
| `CCACHE_KEYWORD` | ccache detection keyword |
| `RUNNER_FILTER` | Runner label filter (comma separated) |
| `MAX_NPU_SEARCH` / `MAX_CANDIDATES` / `MAX_LOGS_TO_CHECK` | Scan caps (0 = full scan mode with internal caps) |
| `PARALLEL` | Concurrent repo workers |
| `AUDIT_TOKENS` | Comma-separated read-only tokens, rotated per repo (falls back to `GH_TOKEN`) |

## Output

A Markdown table with one row per repo: run/runner metadata, one mark per cache
dimension (order: `repo_table.CACHE_DIMS`; legend: `repo_table.legend()`) and the
evidence snippet that produced each mark. Consumed by `update_repo_md.py` to
maintain `docs/Repo.md`.

## Repo.md table formats

`docs/Repo.md` may carry either a plain Markdown table or the HTML table used by
the Repo page (grouped `Karmada Integration` header + `a2`/`a3`/`a5` columns). All
scripts read/write it through `repo_table.py`, which keeps the current format
and preserves the manually maintained `a2`/`a3`/`a5` cells; the workflow's repo list
comes from `list_repos.py`, so neither depends on the Markdown link syntax.

## Tests

`update_repo_md.py` behaviour is covered by `test_update_repo_md.py`; cross-file
consistency (dimension order across `repos.txt` / the audit script / `repo_table.py`,
legend and badge enums) is covered by `test_consistency.py`. Run from repo root:

```bash
python -m pytest -q scripts/ci-audit
```
