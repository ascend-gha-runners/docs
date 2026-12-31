# CI 缓存审计策略

本文档说明 [check-cache-audit.yml](https://github.com/ascend-gha-runners/docs/blob/main/.github/workflows/check-cache-audit.yml)
每日审计的检测策略：每个缓存维度**查什么、去哪里查、如何判定**，以及已知局限。
判定逻辑的实现见 `scripts/ci-audit/check_cache_from_logs.sh`；缓存维度与列顺序以 `scripts/ci-audit/repo_table.py` 的 `CACHE_DIMS` 为准。

## 审计要回答的问题

对每个接入 NPU runner 的仓库，回答：**它的 CI 是否实际受益于集群提供的各类缓存**，
从而知道哪些仓库需要接入/修复缓存配置，以及各缓存基础设施的真实利用率。

标记图例（由 `repo_table.legend()` 生成，与 Repo.md 表格下方一致）：

✅ = confirmed in use · ❌ = confirmed NOT in use · - = unknown

## 核心原则：两类缓存，两套检测路径

集群缓存按「配置方在哪一侧」分为两类，这决定了可靠的检测数据源：

### A 类：项目自配型

缓存是否生效取决于**项目仓库自己的配置**，项目 workflow 和 job 日志里都有可见痕迹。

| 维度 | 项目侧配置形态 | 日志侧可见痕迹 |
| :--- | :--- | :--- |
| CCache | 安装并启用 ccache | `cache hit/miss` 统计、`CC=ccache` 等 |
| uv | 使用 uv 命令 | `uv pip/sync` 输出 |
| runs-on/cache | workflow 中引用 `runs-on/cache` | `Cache restored/saved from key` |

**检测路径：扫 job 日志为主**（日志能证明"实际用了"而非"配置了"），workflow 静态扫描仅作 runs-on 的补充。
反面证据（如编译活动但未启用 ccache）用于判 ❌。

### B 类：基建注入型

缓存由 **ascend-ci-deployment 仓库的 runner pod template 注入**，对项目仓库完全透明——
项目 workflow 里不存在任何相关配置，job 日志里也几乎没有直接痕迹。
**扫项目仓库来判定 B 类必然得到错误结论**（这正是 v4 的 bug，见下文）。

| 维度 | 注入方式（部署仓库侧） | 接线位置 |
| :--- | :--- | :--- |
| BuildKit | postStart 执行 `buildkit-acquire`（向 dispatcher 租约独占 worker）+ `docker buildx create --name buildkitd --driver remote --use`；共享 buildkitd 的 PVC 层缓存由服务端 GC 自动管理 | `job-template-chart/files/podtemplate-*`、项目 `config*/` ConfigMap、联邦 `prod-cp-*/pod-templates` |
| Squid | runner/job pod env 注入 `HTTP_PROXY=http://squid-cache.squid.svc.cluster.local:3128`（含 NO_PROXY 与 CA bundle） | 同上 job PodTemplate + scale set `values.yaml` / `scaleSetValues` |
| git-cdn | postStart `git config ... url."http://git-cdn-service.git-cdn...".insteadOf` 透明改写 | job PodTemplate、checkout 容器 postStart 或 values.yaml |

**检测路径：部署仓库接线状态为权威判定 + job 日志运行时证据为补充**：

1. **部署侧（权威，本地预扫描 0 次逐仓 API 调用）**：workflow 先用
   `CACHE_AUDIT_TOKEN` 认证浅克隆私有仓 `opensourceways/ascend-ci-deployment`
   （克隆失败直接中止，不再匿名克隆失败后静默降级），再由
   `scripts/ci-audit/deployment_wiring.py` 预解析该仓**所有活跃 tier** 实际引用的
   job PodTemplate，匹配接线特征（特征串以
   `check_cache_from_logs.sh` 的 `WIRING_BUILDKIT_PATTERN` /
   `WIRING_SQUID_PATTERN` / `WIRING_GITCDN_PATTERN` 常量传入脚本，本页不重写）：
   - BuildKit：见 `WIRING_BUILDKIT_PATTERN`
   - Squid：见 `WIRING_SQUID_PATTERN`
   - git-cdn：见 `WIRING_GITCDN_PATTERN`

   覆盖三类部署形态：
   - `argocd/runner-values/*.yaml`：`jobTemplate` 开启（默认）时必须先用 `helm template`
     渲染 `repo-chart`，取出其生成的 `job-template-chart` Application Helm values，再执行第二次
     `helm template` 得到**已求值条件分支**的 ConfigMap `default.yaml` PodTemplate，按 tier
     `configMapName` / `<labelPrefix>-<key>` 精确匹配。绝不 grep 未渲染的
     `job-template-chart/files/*.yaml`（避免把 `scriptStyle` 等条件排除的 git-cdn 分支算成已接线）；
     Helm 不可用或渲染失败记未解析（`complete=false` → 输出 `-`），不回退到源码正则；
     `skipConfig: true` 等 repo-chart 不产出 config 子 Application 的本地 tier，回退到
     `argocd/` 下直接引用 `job-template-chart` 的静态多源 Application：按精确目标命名空间 +
     tier key / `configPath` 匹配后用其 Helm values 渲染并核对 ConfigMap 名；
     关闭 `jobTemplate` 时按 `configMapName` / `releaseName`（含 `configMapNameFromRelease`）解析 ConfigMap；
   - Karmada 联邦 `manifests/arc-fedsched/prod-cp-*/pod-templates/` 下的 ConfigMap；
   - 经 ArgoCD Application 引用且 `maxRunners != 0` 的 legacy `projects/` 与 `other/`
     `values.yaml`：扫描其 `gha-runner-scale-set` / `pod-spec-patch`，并严格以引用该目录的
     Application `spec.destination.namespace` 作为命名空间、按 ConfigMap `metadata.namespace`
     + `metadata.name` 精确解析 `pod-templates` volume 指向的 ConfigMap。`values.yaml` 顶层通常
     没有 `namespace` 字段，**禁止按裸 `metadata.name` 跨命名空间/跨项目回退**；目标 ns 查不到即记未解析。

   明确排除：有效 `maxRunners: 0` 退役 tier（合并 `baseProfile` 的
   `gha-runner-scale-set.maxRunners`，再被 `tier.scaleSetValues.maxRunners` 覆盖；也排除
   `rawChart` Buildkite 文件）、`sh-001` 退役集群、未被 Application 引用的
   空壳/孤儿目录、以及一次性 `kind: Job`（如 `install-docker-cli-*.yaml`）和非 ConfigMap 文档。
2. **日志侧（运行时补充）**：见下表。注意 B 类的日志证据天然稀疏，找不到不代表没用。

### B 类各维度的日志证据

| 维度 | 正面证据（→✅） | 反面证据（→❌） |
| :--- | :--- | :--- |
| BuildKit | `#0 building with "buildkitd" instance using remote driver`（**实锤**：builder 名固定为 buildkitd、remote driver，可与本地 dind 区分，`BUILDKIT_REMOTE_PATTERN`）；`#5 CACHED` / `=> CACHED`（缓存命中，两种 progress 格式，`BUILDKIT_CACHE_PATTERN`）；`importing/exporting cache`；`#N [internal] load ...`（buildkit 进度格式，弱证据，`BUILDKIT_PROGRESS_PATTERN`） | `Step N/M :`（legacy builder）；`Cannot connect to the Docker daemon` / `docker: command not found`（未接线 runner 上构建无法发生，`BUILDKIT_COUNTER_PATTERN`） |
| Squid | runner 打印的 `Runner is running behind proxy server 'http://squid-cache.squid.svc...'`（`SQUID_LOG_PATTERN`） | —（代理透明，日志无反面证据可言） |
| git-cdn | git 报错/verbose 输出中露出 `git-cdn-service.git-cdn...` 真实 URL（`GITCDN_LOG_PATTERN`） | —（url 改写透明） |

### 判定优先级（B 类）

```
日志运行时正面证据 ✅ > 部署侧已接线 ✅ > 日志反面证据 ❌（仅预扫描不可用或 complete=true） / 部署侧完整解析未接线 ❌ > -
```

- 部署侧「已接线」即判 ✅：**并集语义**——该项目任一活跃 scale set 的 job 模板命中接线特征
  即判该仓库已接线；接线的 scale set 上，`docker build` / `docker buildx build` /
  HTTP 请求 / git clone 自动走共享缓存；
- 部署侧「未接线」判 ❌ 的前置条件是 `complete=true`（该项目全部活跃 tier 的模板均已解析）
  且无一命中；只要有活跃 tier 模板未解析成功就输出 `-`（并在证据列注明部分未解析），
  由 `update_repo_md.py` 保留 Repo.md 旧值，杜绝把真 ✅ 覆盖成假 ❌；
- 部署仓库中找不到该项目活跃 runner tier（如尚未部署、纯组织级池或镜像仓库）判 `-`；
- BuildKit 日志反面证据（如局部日志出现 legacy builder / dockerd 报错）也不能绕过模板完整度保护：
  部署预扫描已执行但该项目 `complete=false`（存在未解析活跃模板）时不判 ❌，输出 `-` 保留旧值。

## 历史：早期版本（v4）的三个系统性 bug（含真实案例）

2026-11-23 的审计 run 数据验证了 v4 的三个系统性错误：

1. **BuildKit 静态扫描找错了对象**：v4 在**项目** workflow 里找
   `cache-from|cache-to|--import-cache|--export-cache|buildcache`。共享 buildkitd
   架构下项目**不需要**这些 flag（缓存服务端自动生效），这组 pattern 检测的是
   "项目往 registry 导出缓存"——另一个概念。
   - 假阳性：`sgl-project/sglang`、`verl-project/verl` 的 workflow 含 registry cache
     配置（其构建 job 实际跑在 GitHub 托管 runner 上）→ 被误标 ✅；
   - 假阴性：最大用户 `vllm-ascend`（裸 `docker buildx build`）无任何匹配 → `-`。
2. **BuildKit 反面证据整个反转**：日志出现 `buildkitd`（builder 名、endpoint、
   `docker buildx ls` 输出）恰是"接着我们的远程 buildkitd"的直接证据，v4 却判
   ❌"用buildkit但无缓存指令"。真实案例：`Ascend/cann-container-image`（已接线，
   日志里有 `#10 [cann-installer 2/7] RUN ...` 构建输出）被误标 ❌。
3. **Squid 日志 pattern 假阳性**：匹配裸 `:3128`/`HTTP_PROXY`，把项目自配代理
   当成我们的缓存。真实案例：`verl-project/uni-agent` 的
   `HTTP_PROXY: "http://100.68.174.87:3128"`（项目自己的代理）被误标 ✅。
   现在日志侧只匹配 squid 的集群内服务名（见 `SQUID_LOG_PATTERN`）。

另注：v4 的 `=> CACHED|CACHED \[` 只覆盖 TTY/auto progress 格式；GHA 里 stdout
是管道，buildx 走 plain progress，命中行是 `#5 CACHED`——v4 漏掉了绝大多数真实
缓存命中。现在两种格式都覆盖（见 `BUILDKIT_CACHE_PATTERN`）。

## 新增 git-cdn 列

B 类第三个维度 git-cdn 此前没有列。表格的缓存维度与列顺序以 `scripts/ci-audit/repo_table.py`
的 `CACHE_DIMS` 为准，本文不再罗列。

## 表格形态与 Karmada Integration 列

Repo 页表格现在有两种形态：历史 Markdown 表，以及带 `Karmada Integration` 分组表头、
末尾追加 a2 / a3 / a5 三列的 HTML 表（`colspan`/`rowspan` 排版需要）。`scripts/ci-audit/repo_table.py`
负责识别形态并**按原形态渲染**；`update_repo_md.py`、`discover_new_repos.py` 都经由它
读写表格，workflow 的仓库清单也改由 `scripts/ci-audit/list_repos.py` 输出，不再依赖
Markdown 链接正则。a2 / a3 / a5 三列人工维护，bot 只原样保留、不覆盖。

## 已知局限

- **并集判定不区分 scale set**：接线判定对项目根目录整体取并集——任一 scale set/config
    命中即判整个仓库 ✅。多 scale set 仓库（如 vllm-ascend 约 120 个 scale set，BuildKit
    接线仅在构建用的 `config-cn12-001` CPU 档）会出现「审计的那个 NPU job 所在 scale set
    实际未接线，但仓库被判 ✅」。审计的是「仓库是否享有接线」，不是「这次 job 是否走了
    接线」；后者以日志运行时证据为准（证据列会注明并集判定）。
- **首建无命中**：冷缓存上的第一次构建没有 `CACHED` 行（缓存只写不读）。
  因此日志证据把"buildkit 进度格式"也算正面证据（只要部署侧接线，就是我们的缓存）。
- **日志不可用**：日志过期/下载失败时，B 类维度靠部署侧接线兜底（这正是权威判定的
  价值——vllm-ascend 长期"log download failed"，v4 只能给 `-`，现在给出确定结论）；
  A 类维度则只能保留旧值（见下）。
- **旧值保持规则**：`update_repo_md.py` 在新结果为 `-` 时保留 Repo.md 旧值。这是
  刻意的（避免一次扫不到就清空），但也意味着历史假阳性会一直留到被新证据推翻——
  B 类维度的部署侧判定恰好提供这种确定性推翻。
- **部署克隆时效**：部署仓库浅克隆是审计时刻的 HEAD；接线变更后最长延迟一个
  审计周期（每日 10:24 CST）。克隆步骤已提前到发现/地图/审计之前并使用认证浅克隆，
  未设 `continue-on-error`：**克隆失败直接中止整个 workflow**，不会进入降级审计或写回
  Repo.md。即使运行中 `deployment_wiring.py` 预扫描或 Helm 渲染失败，相关 B 类维度也只
  输出 `-`（未解析模板）或日志正面证据，绝不因降级产生假 ❌。
- **无 githubConfigUrl 的活跃 values 走目录回退**：仅限已被 Application 引用且
  `maxRunners != 0` 的 `projects/`、`other/` `values.yaml`（如 Buildkite
  `vllm-project/vllm-omni`）按路径中的 `org/repo` 回退；`runner-values` 无 URL 时用
  其 `org`/`repo` 字段；仅目录名存在而无有效 values / runner tier 一律不算活跃。
- **新增仓库发现口径（`discover_new_repos.py`）**：优先扫 `argocd/runner-values/`
  （ApplicationSet `arc-prod-runners` 入口），并合并有 Application 引用、非 `sh-001`、
  `maxRunners != 0` 的 legacy `projects/` 与 `other/` `values.yaml`。
  **`other/` 明确纳入口径**，但必须满足上述活跃 tier 条件。组织级池
  （`githubConfigUrl` 只到 owner、没有 `owner/repo` 两段）不进入仓库清单；
  候选名优先取显式 `githubConfigUrl`，有 `GH_TOKEN` 时经 GitHub API 规范化大小写/改名；
  若 `/repos/{repo}` 返回 404（私有仓对当前 token 不可见或已不可访问），**保留部署配置中的活跃候选**
  并打印告警，不因 token 权限差异丢弃或再次删除；`rawChart: true` 的 Buildkite 专用文件同样不纳入
  GHA 候选，profile 合并后的 `maxRunners: 0` tier 也不算活跃来源；
  legacy `values.yaml` 目录必须被 Application `spec.source(s).path` 精确引用（不做父目录模糊匹配）。
- **progress 格式的歧义**：`#N [x/y]` 进度格式无法区分我们的远程 buildkitd 与
  本地 dind（`building with "buildkitd" ... remote driver` 才能区分）；仅当部署侧
  同时显示未接线时才作为可疑信号记入证据。

## 实现索引

| 文件 | 职责 |
| :--- | :--- |
| `.github/workflows/check-cache-audit.yml` | 每日调度；克隆部署仓库；调审计脚本；回写 Repo.md |
| `scripts/ci-audit/check_cache_from_logs.sh` | 主体：Phase 1 收集 NPU job 候选，Phase 2 聚合日志证据，调用预扫描结果判 B 类接线（`scan_deployment_wiring`） |
| `scripts/ci-audit/deployment_wiring.py` | 一次性索引 ConfigMap、profile/family 与活跃 tier，输出每仓接线、模板解析完整度（`complete`） |
| `scripts/ci-audit/update_repo_md.py` | 把审计结果合并进 Repo.md 表格（各缓存维度 + 按原形态写回） |
| `scripts/ci-audit/repo_table.py` | Repo.md 表格的共享解析 / 渲染（Markdown 与 HTML 双形态，保留 a2/a3/a5 列） |
| `scripts/ci-audit/list_repos.py` | 输出 Repo.md 中登记的仓库清单（workflow 审计输入） |
| `scripts/ci-audit/discover_new_repos.py` | 从 runner-values + 活跃 projects/other values 发现并规范化仓库，清理失效仓库 |
| `scripts/ci-audit/repos.txt` | 仓库清单 + 各维度默认值（列数 / 顺序见 `CACHE_DIMS`） |
