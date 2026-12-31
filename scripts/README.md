# scripts/ 总索引

**一句话**：`scripts/` 是仓库全部自动化（审计 / 分发 / 生成 / 校验），按职责分了子目录（见下表）。
**读法**：先看第一层判断该进哪个子目录 → 再按需下钻该目录的 README / skill / 脚本 docstring。
本文件只做导航，不重复规则与阈值；调度与触发细节以 `.github/workflows/` 为准（下表「何时跑」仅作定位线索）。
顶层仓库地图见 [../README.md](../README.md)（人）与 [../AGENTS.md](../AGENTS.md)（agent）。

约定：新增 / 移动 / 删除 `scripts/` 下任何文件时同步更新本文件的二层清单（CI 的
`scripts/ci-audit/test_consistency.py` 校验覆盖度）。

## 第一层：子目录

| 子目录 | 干什么 | 何时跑 | 细则 |
|---|---|---|---|
| `scripts/ci-audit/` | CI 缓存审计 + `docs/Repo.md` 表格维护（含跨文件一致性测试） | `check-cache-audit.yml`（每日 / dispatch）；`ci.yml`（push·PR 单测） | [ci-audit/README.md](ci-audit/README.md) |
| `scripts/issue-router/` | 新 issue 按故障域打 `domain:*` 标签并 assign 负责人 | `auto-assign-domain.yml`（`issues.opened`）；其余手动 | [issue-router/README.md](issue-router/README.md) |
| `scripts/case-induction/` | 决策树校验 / 导出与脱敏门禁 | `ci.yml`（push·PR）；每周案例归纳人工流程 | [../.claude/skills/case-induction/SKILL.md](../.claude/skills/case-induction/SKILL.md) |
| `scripts/cluster-map/` | 部署仓 + 硬件清单 → Cluster 页面 | `check-cache-audit.yml`（每日）；清单人工维护 | 脚本 docstring / yaml 文件头 |
| `scripts/cluster-resources/` | 物理 NPU 快照 → 集群资源页 | `update-cluster-resources.yml`（每日两次）；快照手动刷新 | `--help` |
| `scripts/model-inventory/` | sync-tools ledgers → 模型库页面 | `update-model-library.yml`（每日 / 手动） | `--help` |
| `scripts/problem-labels/` | `Cluster-runner-map.md` → 登记页 runs-on 标签映射 | `check-cache-audit.yml`（每日） | 脚本 docstring |
| `scripts/export-problem-issues/` | 「问题登记」issue 导出报表 / 重建标签映射 | 手动 | `--help` |

## 第二层：文件清单

### `scripts/ci-audit/`

- `scripts/ci-audit/README.md` — 本目录使用说明（repos.txt 格式 / 配置 / 输出 / 测试）
- `scripts/ci-audit/discover_new_repos.py` — 从部署仓发现新接入仓库，补 Repo.md / repos.txt 行（workflow 自动）
- `scripts/ci-audit/list_repos.py` — 从 `docs/Repo.md` 提取审计输入仓库清单（workflow 自动）
- `scripts/ci-audit/check_cache_from_logs.sh` — 扫 run/job 日志 + 部署仓接线（预扫描活跃 tier）→ 审计表；策略见 [../docs/cache-audit-strategy-zh.md](../docs/cache-audit-strategy-zh.md)
- `scripts/ci-audit/deployment_wiring.py` — 经 Helm 渲染 job-template-chart + 精确命名空间 ConfigMap 解析活跃 tier 的 job PodTemplate（需 helm + PyYAML），判 BuildKit/Squid/git-cdn 接线
- `scripts/ci-audit/update_repo_md.py` — 审计结果合并进 Repo.md 表格（repos.txt 默认值兜底）
- `scripts/ci-audit/repo_table.py` — 共享库：表格解析/渲染 + `CACHE_DIMS` / `CACHE_HEADERS` 权威
- `scripts/ci-audit/repos.txt` — 数据：审计仓库清单 + 各维度默认值（语义见文件头注释）
- `scripts/ci-audit/test_update_repo_md.py` — 单测：`update_repo_md.py` 行为
- `scripts/ci-audit/test_deployment_wiring.py` — 单测：部署侧接线解析与活跃仓库发现口径
- `scripts/ci-audit/test_consistency.py` — 单测：跨文件一致性 + 地图/索引覆盖度守卫

### `scripts/issue-router/`

- `scripts/issue-router/README.md` — 本目录使用说明（故障域 / 负责人配置指针）
- `scripts/issue-router/backfill.py` — 建/更新 `domain:*` 标签、存量回填（`--setup-labels` 由 workflow 自动调用）
- `scripts/issue-router/classify_issue.py` — 关键词分流 + 负责人计算（workflow 读事件输出）
- `scripts/issue-router/owners.json` — 数据：故障域 / 负责人 / 轮转 / 阈值（唯一事实源）

### `scripts/cluster-map/`

- `scripts/cluster-map/generate_cluster_map.py` — 部署仓 + 清单 → `docs/Cluster.md`（legacy 卡片）与 `docs/Cluster-runner-map.md`（本地 `DEPLOYMENT_DIR` + `GH_TOKEN`）
- `scripts/cluster-map/cluster-inventory.yaml` — 数据：集群硬件 / 节点清单（人工维护）
- `scripts/cluster-map/test_cluster_generators.py` — 单测：机型选择器、scaleSetLabels/组织池映射、物理卡/调度单元/die 口径

### `scripts/cluster-resources/`

- `scripts/cluster-resources/update_cluster_resources.py` — 快照 + 部署仓 → `docs/cluster-resources.md` 与 `docs/assets/cluster-resources.json`
- `scripts/cluster-resources/refresh_inventory.py` — 手动从 Karmada 成员集群刷新物理快照（需 kubectl + kubeconfig，CI 无此条件）
- `scripts/cluster-resources/inventory.json` — 数据：物理 NPU 快照（由 `refresh_inventory.py` 写）

### `scripts/model-inventory/`

- `scripts/model-inventory/update_model_library.py` — 读 sync-tools ledgers 并核对上游 → `docs/Model-Library.md`

### `scripts/problem-labels/`

- `scripts/problem-labels/update_problem_labels.py` — 由 `docs/Cluster-runner-map.md` 生成 `docs/assets/problem-labels.json`

### `scripts/export-problem-issues/`

- `scripts/export-problem-issues/export_problems.py` — 「问题登记」issue → CSV/MD；`--map-only` 仅重建标签映射

### `scripts/case-induction/`

- `scripts/case-induction/check_problem_tree.py` — 决策树结构 / 链接 / badge 校验（`ci.yml` docs-build；本地提交前）
- `scripts/case-induction/sensitive_check.sh` — 脱敏 / 凭据门禁（正则唯一实现，fail-closed；CI 与本地同脚本，可传路径仅扫生成物）
- `scripts/case-induction/fetch_issues.py` — 拉取上次 dump 后关闭的登记 issue（每周归纳第 1 步，产物在仓库外）
- `scripts/case-induction/export_tree_view.py` — 决策树 → `case-induction/tree-view.md`（改完问题树后第 3 步）

## 相关入口

- 问题登记页与决策树数据：`docs/problem-report.md`、`docs/assets/problem-tree.json`
- CI 门禁：`.github/workflows/ci.yml`（sensitive-check / shellcheck / docs-build / unit-tests）
- 审计策略与实现索引：`docs/cache-audit-strategy-zh.md`
