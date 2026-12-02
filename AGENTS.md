# AGENTS.md

写 issue / PR 前先读 `.claude/skills/ci-incident-triage/SKILL.md`，新建 issue 用 `.github/ISSUE_TEMPLATE/ci-incident-agent.yml`。

## 写 issue

- 标题：`[缺陷]: <集群>/<组件> <一句话现象>`。
- 一条 issue 只对应一个问题/一个根因；多个独立故障拆成多个 issue。
- 正文只写现象，控制在一屏内：现象（含 run/job）、错误信息、影响与环境、关联。
- 不要写“根因是……”。根因、排查过程、长日志放评论。
- 每轮排查发 `## 排查记录 N（时间）`：假设 / 证据 / 结论。
- 根因发 `## 根因` 评论：状态、根因、影响、证据、修复、验证、关联。
- 先搜相关 issue；有匹配就在原 issue 补评论，没有匹配才新建。同一现象/根因不要新开。

## 写 PR

- 标题：`type(scope): 中文摘要`。
- 正文：`Fixes #N` + 变更 + 实际验证 + 风险回滚。
- 不要合并 PR。