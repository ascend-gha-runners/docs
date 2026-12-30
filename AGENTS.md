# AGENTS.md

## 仓库地图

昇腾 NPU 自托管 runner 的 CI 服务文档站（MkDocs → GitHub Pages）+ 维护它的自动化。先看分组，再按指针下钻：

- **站点**：`mkdocs.yml`（发布结构以 `nav` 为唯一事实来源）· `docs/`（页面与资源；`assets/problem-tree.json` 为决策树数据，`javascripts/` `stylesheets/` 为页面资源）· `drafts/`（未发布草稿）
- **自动化**：`scripts/`（脚本 / 库 / 测试 / 数据，索引见 `scripts/README.md`；生成或更新的 docs 内容以脚本输出为准）· `.github/`（CI workflows 与模板）· `.claude/`（skills：`ci-incident-triage`、`case-induction`）
- **产物与忽略**：`case-induction/`（仅生成的 `tree-view.md` 入库，dump/review 放仓库外，CI sensitive-check 拦）· `.gitignore`（忽略规则）
- **入口**：`README.md`（人）· `AGENTS.md` / `CLAUDE.md`（agent，后者仅 `@AGENTS.md` 导入）

**地图原则**：顶层只给分组 + 指针，细节下钻到 `nav` / `scripts/README.md` / 各 skill。本节与 `README.md` 地图按 `git ls-files` 一级条目口径覆盖全部顶层目录 / 入口（含 `.gitignore`，本地未跟踪文件不计），`scripts/README.md` 二层清单覆盖 `scripts/` 下全部文件且不重不漏；改动时同步更新，`scripts/ci-audit/test_consistency.py` 校验覆盖度与精简度。

## 写 issue / PR / 案例归纳

- 写 issue / PR 前先读 `.claude/skills/ci-incident-triage/SKILL.md`（唯一规则源）；新建 issue 用 `.github/ISSUE_TEMPLATE/ci-incident-agent.yml`。
- 做每周案例归纳 / 回灌决策树、案例库前先读 `.claude/skills/case-induction/SKILL.md`。
