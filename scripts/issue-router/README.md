# issue-router：按故障域自动打标 + 分配负责人

新 issue 进来后，按标题/正文关键词判断故障域，打 `domain:*` 标签并 assign 对应负责人；
没有固定负责人的故障域按 issue 创建时间（UTC+8）星期几轮转。

## 故障域与负责人

| 故障域 | 标签 | 负责人 |
|---|---|---|
| 依赖/缓存/代码获取 | `domain:deps-cache-code` | `ccijunk` |
| 镜像与构建 | `domain:image-build` | `JavaPythonAIForBAT` |
| 调度/资源供给 | `domain:scheduling` | `Goalina` |
| NPU/驱动/通信 | `domain:npu-driver` | 周一至周三 `KadenZhang3321`，周四至周五 `Longwt123`，周末按周一 |
| 平台控制面 | `domain:control-plane` | 同上 |
| 容器初始化/启动 | `domain:container-init` | 同上 |
| 存储/共享盘 | `domain:storage` | 同上 |
| 网络/出口 | `domain:network` | 同上 |
| 周期汇总 | `domain:summary` | 同上 |
| 未分类/其他（低置信） | `domain:unknown` | 同上，留给人工复核 |

配置在 [owners.json](owners.json)，改人只需改这个文件（`weekday_owners` 的键是
Python `weekday()`：0=周一 … 6=周日）。

## 文件

| 文件 | 用途 |
|---|---|
| `owners.json` | 故障域 → 标签/负责人，轮转规则，置信度阈值，跳过规则 |
| `classify_issue.py` | 分类规则 + 负责人计算；可本地调试，也可在 Actions 里读事件 |
| `backfill.py` | 存量回填/建标签；默认 dry-run，`--apply` 才写入 |
| `.github/workflows/auto-assign-domain.yml` | 新 issue 自动打标 + assign |

## 分类逻辑

1. 标题命中 `skip_title_regex`（`[周报指标`、`[自助解决]`、兜底打标验证）→ 不分配。
2. 标题含「问题汇总」→ `domain:summary`。
3. 其余对「标题 + 正文」做加权关键词打分（规则见 `classify_issue.py` 的 `RULES`）：
   - 最高分 ≥ `min_score` 且领先第二名 ≥ `min_margin` → 对应故障域；
   - 否则 → `domain:unknown`，负责人仍按星期轮转，等人工复核改标签。
4. 负责人 = 该故障域的固定负责人；没有固定负责人则按创建时间星期几取
   `weekday_owners`（周六/周日按周一算）。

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