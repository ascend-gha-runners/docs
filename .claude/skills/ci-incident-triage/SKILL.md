---
name: ci-incident-triage
description: Use when creating or updating an issue or PR in ascend-gha-runners/docs for a CI incident or root-cause record. Keeps the issue body short and symptom-only, puts investigation in comments, and uses a fixed root-cause comment.
---

# CI Incident Triage

**Issue 一屏能读完。** 正文只写现象；根因、排查过程、长日志都放评论。

## 建 issue

1. 先搜相关 issue：`gh issue list -R ascend-gha-runners/docs --state all --search '<错误码/现象>'`
   - 有匹配：在原 issue 补评论，不新建。
   - 没有匹配：才新建。
2. 用 `.github/ISSUE_TEMPLATE/ci-incident-agent.yml`，标题：
   `[缺陷]: <集群>/<组件> <一句话现象>`
3. 一条 issue 只对应一个问题/一个根因；多个独立故障拆开。
4. 正文只填 4 块：
   - 现象：任务/run/job + 实际 vs 预期
   - 错误信息：错误码/异常类名/关键日志行
   - 影响与环境：首次/最近、范围、集群/runs-on、镜像/CANN/driver
   - 关联：相关 issue/PR（可选）
5. 不要贴整段日志、不要写“根因是……”。已排除项写在第一条排查评论。

## 排查评论

```markdown
## 排查记录 1（2026-12-02 14:30 UTC）

### 假设
...

### 操作 / 证据
- 命令：
- 日志/指标：
- run/job：

### 结论
- 成立 / 不成立 / 待确认
```

结论被推翻就新发 `## 更正：...`，不要改旧评论。

## 根因评论

```markdown
<!-- ascend-ci:root-cause -->
## 根因

- 状态：已定位 / 已修复 / 观察中 / 未定位
- 根因：
- 影响：
- 证据：
- 修复：
- 验证：
- 关联：
```

正文顶部只放 `状态 + 链接`，不复制全文。

## PR

标题 `type(scope): 中文摘要`；正文 `Fixes #N` + 变更 + 实际验证 + 风险回滚。禁止 `gh pr merge`。