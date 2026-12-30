# issue-router：按故障域自动打标 + 分配负责人

> 脚本总索引见 [../README.md](../README.md)。

新 issue 进来后，按标题/正文关键词判断故障域，打 `domain:*` 标签并 assign 对应负责人；
没有固定负责人的故障域按 issue 创建时间（UTC+8）星期几轮转。

## 故障域与负责人

故障域、标签、固定负责人与星期轮转全部配置在 [owners.json](owners.json)
（唯一事实源，改人只需改它）：`domains[].owner` 为 null 的域按创建时间取
`weekday_owners`，键是 Python `weekday()`：0=周一 … 6=周日。本文件不再手抄名单。

## 文件

| 文件 | 用途 |
|---|---|
| `owners.json` | 故障域 → 标签/负责人，轮转规则，置信度阈值，跳过规则 |
| `classify_issue.py` | 分类规则 + 负责人计算；可本地调试，也可在 Actions 里读事件 |
| `backfill.py` | 存量回填/建标签；默认 dry-run，`--apply` 才写入 |
| `.github/workflows/auto-assign-domain.yml` | 新 issue 自动打标 + assign |

## 分类逻辑

阈值与跳过规则（`owners.json` 的 `min_score` / `min_margin` / `min_score_title` /
`min_margin_title` / `skip_title_regex`）以 `owners.json` 为准；打分流程、关键词表
`RULES` 与标题「问题汇总」等特判以 `classify_issue.py`（含顶部 docstring）为准。
本文件不重复这些数值与规则。

关键词是启发式，**只用于分流，不用于定责**：标签可以随时人工改，负责人跟着标签走。

## 使用

```bash
# 建/更新 domain:* 标签（幂等，首次或改标签名后跑一次）
python3 scripts/issue-router/backfill.py --setup-labels

# 预览：只处理没有 assignee 的 open issue
python3 scripts/issue-router/backfill.py --state open --out /tmp/preview.tsv

# 执行
python3 scripts/issue-router/backfill.py --state open --apply --sleep 1.5

# 本地看单条/多条分类结果与得分
python3 scripts/issue-router/classify_issue.py --issues issues.json --format table
python3 scripts/issue-router/classify_issue.py --issues issues.json --explain --limit 10
```

`--include-assigned` 可以强制处理已有 assignee 的 issue（默认跳过，避免覆盖人工归属）。

## 注意

- `gh` 需要登录（或 `GH_TOKEN`）；Actions 里用内置 `github.token`。
- 被 assign 的人必须是仓库 collaborator，否则 API 会拒绝；换负责人前先在
  Settings → Collaborators 里确认。
- 批量 `--apply` 会发通知，先用 `--out` 核对预览再执行。
- 规则调整后建议对最近 50 条 issue 跑一遍 `--format table` 回归，避免误分流。