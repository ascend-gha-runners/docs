# AGENTS.md

## 仓库地图

昇腾 NPU 自托管 runner 的 CI 服务文档站（MkDocs → GitHub Pages）+ 维护它的自动化。
先看下面 4 组定位，再按指针下钻（不要平铺列举）：

- **站点**：`mkdocs.yml`（发布结构以 `nav` 为唯一事实来源）· `docs/`（页面与静态资源；`assets/problem-tree.json` 为决策树数据，`javascripts/` `stylesheets/` 为页面资源）· `drafts/`（未发布草稿，不在站点导航里）
- **自动化**：`scripts/`（脚本 / 库 / 测试 / 数据，索引 `scripts/README.md`；生成或更新的 docs 内容以脚本输出为准）· `.github/`（CI workflows 与 issue 模板 `ISSUE_TEMPLATE/ci-incident-agent.yml`）· `.claude/`（skills：`ci-incident-triage`、`case-induction`）
- **入库产物**：`case-induction/tree-view.md`（由 `scripts/case-induction/export_tree_view.py` 生成；dump/review 不入库，CI sensitive-check 拦）
- **入口**：`README.md`（给人，含 Repository map）· `AGENTS.md` / `CLAUDE.md`（给 agent，后者仅 `@AGENTS.md` 导入）

**地图原则**：顶层只给分组 + 指针，细节逐层下钻（站点 → `mkdocs.yml` 的 `nav`；脚本 → `scripts/README.md`；规则 → 各 skill）。本节与 `README.md` 的 Repository map 必须覆盖仓库顶层所有目录 / 入口，`scripts/README.md` 必须覆盖 `scripts/` 下全部文件；新增、移动或删除时同步更新，`scripts/ci-audit/test_consistency.py` 校验覆盖度与层级精简。

## 写 issue / PR / 案例归纳

- 写 issue / PR 前先读 `.claude/skills/ci-incident-triage/SKILL.md`（唯一规则源）；新建 issue 用 `.github/ISSUE_TEMPLATE/ci-incident-agent.yml`。
- 做每周案例归纳 / 回灌决策树、案例库前先读 `.claude/skills/case-induction/SKILL.md`。
