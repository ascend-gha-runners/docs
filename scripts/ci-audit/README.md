# CI Cache Audit Script

> 脚本总索引见 [../README.md](../README.md)。

Scan GitHub repositories integrated with our NPU runners and determine whether
their CI actually benefits from the cluster's caches (dimensions:
`repo_table.CACHE_DIMS`).

Detection strategy — which cache classes exist, what evidence is looked up and
where, how marks are decided, and known limitations — is documented in
[docs/cache-audit-strategy-zh.md](../../docs/cache-audit-strategy-zh.md) and is
not repeated here.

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
   # with the deployment repo available (enables infra-wiring detection;
   # ascend-ci-deployment is private, so authenticate with a token):
   # Requires helm CLI (job-template-chart is rendered with helm before matching).
   pip install pyyaml
   helm version --short
   git clone --depth 1 \
     "https://x-access-token:${GH_TOKEN}@github.com/opensourceways/ascend-ci-deployment.git" \
     /tmp/deploy
   DEPLOY_REPO_DIR=/tmp/deploy GH_TOKEN=... \
     ./check_cache_from_logs.sh repos.txt
   ```

## Configuration

Defaults live in `check_cache_from_logs.sh` as shell assignments (`VAR=${VAR:-default}`
for the scan caps; `AUDIT_TOKENS` falls back to `GH_TOKEN`) — not duplicated here.

| Variable | Description |
| :--- | :--- |
| `DEPLOY_REPO_DIR` | Local clone of ascend-ci-deployment; pre-scanned by `deployment_wiring.py` (requires PyYAML and Helm CLI; job-template-chart Helm-rendered) across active runner-values/legacy/federated templates. Unset = degrade to log-only detection; incomplete template resolution emits `-` rather than false ❌ |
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
