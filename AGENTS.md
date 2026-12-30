# AGENTS.md

## 仓库地图

- MkDocs 文档站（昇腾 NPU 自托管 runner 的 CI 服务文档）：发布到 GitHub Pages；发布结构以 `mkdocs.yml` 的 `nav` 为唯一事实来源。
- docs/：站点页面与静态资源；`assets/problem-tree.json` 为决策树数据。
- scripts/：按子目录划分的自动化脚本；其中一部分会生成或更新 docs/ 里的页面和数据文件，这些内容以脚本输出为准。
- .claude/skills/：ci-incident-triage、case-induction 两个 skill。
- case-induction/：仅 tree-view.md 入库（scripts/case-induction 从决策树生成）；dump/review 原始数据放仓库外本地，入库会被 CI sensitive-check 拦下。
- drafts/：未发布的设计草稿目录，不在站点导航里；线上手册以 docs/ 下已发布的页面为准。

写 issue / PR 前先读 `.claude/skills/ci-incident-triage/SKILL.md`，新建 issue 用 `.github/ISSUE_TEMPLATE/ci-incident-agent.yml`。
做每周案例归纳 / 回灌决策树、案例库前先读 `.claude/skills/case-induction/SKILL.md`。

## 写 issue / PR

规则以 `.claude/skills/ci-incident-triage/SKILL.md` 为准（issue 只写现象、根因与排查放评论、先搜后建；PR 标题与正文格式、不合并 PR）。本文件不再复述这些细则。