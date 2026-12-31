# GitHub Actions 接入昇腾算力指导

我们基于[ARC](https://github.com/actions/actions-runner-controller/)实现 GitHub Action 任务在昇腾集群节点上执行。

## Runner pod 类型及命名方式

昇腾集群通过 ARC 创建 runner，并由 runner 启动 **Job Pod** 执行 GitHub Actions job。下表标签均来自当前部署（除 310P legacy 池外，其余取自 `argocd/runner-values/` 注册的 GHA 标签）；最后一列是完整可选标签列表（用顿号分隔），每次只在 `runs-on` 里填写一个完整标签，或用数组组合多个需要同时匹配的标签。[Cluster & Runner Map](Cluster-runner-map.md) **只收录 `argocd/runner-values/` 的 GHA scale sets**（不含 `rawChart` 或 legacy `projects/`、`other/` 池），legacy 标签请按下方说明在 GitHub Runner scale sets 页面核对。

| 类型 | 架构 | 配置 | 可直接使用的标签示例 | 同系列其他常见档位 |
|---|---|---|---|---|
| Atlas 300I DUO 280T | arm64 | 310P3 | `linux-aarch64-310p-1` | `linux-aarch64-310p-2`、`linux-aarch64-310p-4`、`linux-aarch64-310p-8` |
| Atlas A3 混用 | arm64 | 910C | `linux-aarch64-a3-2` | `linux-aarch64-a3-4`、`linux-aarch64-a3-8`、`linux-aarch64-a3-16` |
| Atlas 800I A3 560T | arm64 | 910C | `linux-aarch64-a3-800i-2` | `linux-aarch64-a3-800i-4`、`linux-aarch64-a3-800i-8`、`linux-aarch64-a3-800i-16` |
| Atlas 800T A3 752T | arm64 | 910C | `linux-aarch64-a3-800t-2` | `linux-aarch64-a3-800t-4`、`linux-aarch64-a3-800t-8`、`linux-aarch64-a3-800t-16` |
| Atlas A2 混用 | arm64 | 910B 系列 | `linux-aarch64-a2-1` | `linux-aarch64-a2-2`、`linux-aarch64-a2-4`、`linux-aarch64-a2-8` |
| Atlas 800T A2（910B3） | arm64 | 910B3 | `linux-aarch64-a2b3-1` | `linux-aarch64-a2b3-2`、`linux-aarch64-a2b3-4`、`linux-aarch64-a2b3-8` |
| Atlas 800I A2（910B4） | arm64 | 910B4 | `linux-aarch64-a2b4-1` | `linux-aarch64-a2b4-2`、`linux-aarch64-a2b4-4`、`linux-aarch64-a2b4-8` |
| Atlas A5（Ascend950DT） | arm64 | 950DT | `linux-aarch64-a5-2` | `linux-aarch64-a5-1`、`linux-aarch64-a5-4`、`linux-aarch64-a5-8` |
| Atlas A5（Ascend950PR，sh-002 等） | amd64 | 950PR | `linux-amd64-a5-2` | `linux-amd64-a5-1`、`linux-amd64-a5-4`、`linux-amd64-a5-8` |
| Atlas A3 aiframe 池 | arm64 | 910C | `linux-aarch64-a3-2-aiframe` | 仅 2 卡档 |
| Atlas A3 mind-third 池 | arm64 | 910C | `linux-aarch64-a3-2-mind-third` | 仅 2 卡档 |
| CPU Builder（x86） | amd64 | CPU | `linux-amd64-cpu-4` | `linux-amd64-cpu-2`、`linux-amd64-cpu-8` |
| CPU Builder（ARM） | arm64 | CPU | `linux-aarch64-cpu-4` | `linux-aarch64-cpu-8`、`linux-aarch64-cpu-16` |

- 910B2 没有通用的 `linux-aarch64-a2b2-{1,2,4,8}` 标签；通常走通用 `linux-aarch64-a2-*` 池或项目专用标签。
- 不存在 `linux-aarch64-a3-800i-{2,4,8}-aiframe` / `...-mind` 这些标签；aiframe 与 mind-third 分别只有 `linux-aarch64-a3-2-aiframe` 和 `linux-aarch64-a3-2-mind-third`（均为 2 卡档）。
- `linux-aarch64-310p-1`、`linux-aarch64-310p-2`、`linux-aarch64-310p-4`、`linux-aarch64-310p-8` 来自 legacy `projects/vllm-project/vllm-ascend/linux-aarch64-310p-*` Application 的 Helm `releaseName` 默认标签，不在只扫 `runner-values` 的 Cluster Map / 问题登记页标签映射内。可在目标仓库 **Settings → Actions → Runners → Runner scale sets** 中按 scale set 名称（与标签同名）核对状态和权限，或向基础设施团队确认；其 Application 目标集群为 gy-003（`openmerlin-guiyang-003`）。若在登记页手动填短标签看到“对应集群：未知”，原因是这些 legacy 标签未进映射，不代表标签不存在。

### Job 容器资源参考（非 Runner 容器固定配额）

下表数值是 **Job PodTemplate 中名为 `$job` 的 job 容器**的典型 CPU/内存 limits，不是 Runner 容器本身的配额，也不按卡数严格等比例分配。不同项目池、专用 scale set 会在 profile 或 tier 中覆盖这些值（例如部分 A2 4 卡池为 64C/256Gi）。用于估算构建并行度前，请以目标项目池实际模板或作业内 `nproc` / `free -h` / cgroup 限制为准。

| 标签示例 | NPU 卡数 | Job 容器常见 CPU（核） | Job 容器常见内存 | 常见跨池变体 |
|---|---|---|---|---|
| `linux-aarch64-310p-1` | 1 | 11 | 40Gi | 少数池为 64Gi |
| `linux-aarch64-310p-2` | 2 | 22 | 80Gi | 少数池为 128Gi |
| `linux-aarch64-310p-4` | 4 | 44 | 160Gi | 主流参考配置 |
| `linux-aarch64-a2-1` | 1 | 23 | 64Gi | 部分池为 16C 等 |
| `linux-aarch64-a2-2` | 2 | 46 | 128Gi | 部分池为 32C/128Gi |
| `linux-aarch64-a2-4` | 4 | 92 | 256Gi | 部分池为 64C/256Gi |
| `linux-aarch64-a2-8` | 8 | 184 | 512Gi | 部分池为 128C 或 156C |
| `linux-aarch64-a3-800i-2` | 2 | 32 | 128Gi | 部分池为 39C/64Gi 或 39C/192Gi |
| `linux-aarch64-a3-800i-4` | 4 | 64 | 256Gi | 部分池为 78C/128Gi、78C/384Gi |
| `linux-aarch64-a3-800i-8` | 8 | 128 | 512Gi | 部分池为 156C/256Gi、156C/768Gi |
| `linux-aarch64-a3-800i-16` | 16 | 304 | 1024Gi | 部分池为 312C/512Gi 或更高内存 |
| `linux-aarch64-a5-2` | 2 | 64 | 256Gi | 部分池为 82C/256Gi 或 82C/384Gi |
| `linux-aarch64-a5-4` | 4 | 128 | 512Gi | 部分池为 164C 等 |
| `linux-aarch64-a5-8` | 8 | 256 | 1024Gi | 部分池为 328C/1024Gi 或 360C/1350Gi |
| `linux-amd64-cpu-2` | 0 | 2 | 4Gi | 部分池不同 |
| `linux-amd64-cpu-4` | 0 | 4 | 8Gi | 部分池为 4C/16Gi |
| `linux-aarch64-cpu-4` | 0 | 4 | 8Gi | buildkit / 项目池可覆盖 |
| `linux-aarch64-cpu-24` | 0 | 24 | 96Gi | Ascend/pytorch gy-005 项目池示例 |

> **可写层与共享缓存挂载**：部署模板中并没有统一的 `100GiB ephemeral-storage` limit（部分模板只有较小的 storage request，仓内的 100Gi 多为 SFS PVC 容量）。`/tmp` 通常落在容器可写层；大多数模板的 `/root/.cache` 整体挂载到共享 SFS/PVC（可读写），因此其下的 `huggingface/`、`modelscope/` 通常也在共享盘上且可写，只有少数模板把这两个子目录设为只读（部分池会改为本地子路径挂载）。大文件/临时文件请在作业结束前清理，但不要随意删除共享缓存目录。
### Runner pod 命名规范

Runner pod 名称由以下部分组成：

```
linux-aarch64-a2-x
^     ^       ^  ^
|     |       |  |
|     |       |  Number of NPUs Available
|     |       NPU Designator
|     Architecture
Operating System
```

## 接入流程图

```
                       开始
                         │
                         ▼
┌───────────────────────────────────────────────────────┐
│ 步骤 1: 选择安装范围和认证方式                        │
│ 你：确定是组织级还是仓库级安装                        │
│ 你：选择 GitHub App 或 PAT 认证                      │
│ 验收：明确安装方案                                    │
└────────────────────────┬──────────────────────────────┘
                         │
                         ▼
┌───────────────────────────────────────────────────────┐
│ 步骤 2: 准备权限                                       │
│ 你：获取组织或仓库管理权限                            │
│ 验收：具备必要权限                                    │
└────────────────────────┬──────────────────────────────┘
                         │
                         ├─────────┬─────────┬─────────┐
                         │         │         │         │
                         ▼         ▼         ▼         ▼
                    ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐
                    │组织+App│ │仓库+App│ │组织+PAT│ │仓库+PAT│
                    └────────┘ └────────┘ └────────┘ └────────┘
                         │         │         │         │
                         └─────────┴─────────┴─────────┴─────────┘
                         │
                         ▼
┌───────────────────────────────────────────────────────┐
│ 步骤 3: 安装 GitHub App 或创建 PAT                    │
│ 你：按照选择的方案执行安装或创建                      │
│ 验收：App 已安装或 PAT 已生成                        │
└────────────────────────┬──────────────────────────────┘
                         │
                         ▼
┌───────────────────────────────────────────────────────┐
│ 步骤 4: 联系我们激活                                   │
│ PAT 方式：发送邮件提供组织/仓库和 token               │
│ GitHub App 方式：安装后我们直接协助接入               │
│ 验收：Runner 部署确认                                 │
└────────────────────────┬──────────────────────────────┘
                         │
                         ▼
┌───────────────────────────────────────────────────────┐
│ 步骤 5: 验证 Runner 可用                              │
│ 你：在仓库 Settings 查看 Runner 状态                   │
│ 验收：Runner 状态显示 Online                          │
└────────────────────────┬──────────────────────────────┘
                         │
                         ▼
┌───────────────────────────────────────────────────────┐
│ 步骤 6: 在 Workflow 中使用 Runner                     │
│ 你：编写 workflow 并指定 Runner 标签                  │
│ 验收：Workflow 成功运行                               │
└────────────────────────┬──────────────────────────────┘
                         │
                         ▼
                     完成接入
```

## 安装

我们按照安装范围(组织/仓库)和接入权限(GitHub App/PAT)分别介绍安装方式。您可以选择其中一种方式安装，也可以搭配多种方式混合安装。
如果安装到组织，可以在仓库间复用 runner。并且可以通过 runner group 限制仓库范围。如果安装到仓库，只有单个仓库可以使用 runner。建议优先采用仓库级接入、减少组织级接入：仓库级安装权限边界更小、更易管理，也更贴合最小权限原则。
GitHub App 权限更安全，但是需要组织管理者权限。如果觉得很难获取组织层面的许可，可以选择 PAT 权限。
如果您在安装/使用过程中有任何问题，请[提出discussion](https://github.com/ascend-gha-runners/docs/discussions)。

||组织|仓库|
|--|--|--|
|GitHub App|[安装方式](#install-runner-to-organization-via-github-app)|[安装方式](#install-runner-to-repository-via-github-app)|
|PAT|[安装方式](#install-runner-to-organization-via-pat)|[安装方式](#install-runner-to-repository-via-pat)|

---

## 通过 GitHub App 将 runner 安装到组织 { #install-runner-to-organization-via-github-app }

### 准备工作

需要具备组织的管理权限。

### 可选：安装 runner group { #install-runner-group-app }

被安装到组织的 runner 由 runner group 管理。
runner group 有3个配置选项以控制仓库的 workflow 是否可以使用 runner。
1. 仓库：选择组织下所有仓库 / 选择指定仓库。
2. 仓库访问权限：private / public。
3. workflow: 选择所有 workflow / 选择指定 workflow。
同时满足3个配置的仓库可以使用组织的 runner。

如果没有指定 runner group，则使用默认 runner group，其默认配置是：
1. 仓库：选择所有仓库。
2. 仓库访问权限： private。
3. workflow: 选择所有 workflow。

您可以使用并更改默认 runner group 来管理 runner。
如果默认 runner group 已经管理 runner 并且其权限与新 runner 不同，您可以参考[新建 runner group](https://docs.github.com/en/actions/how-tos/hosting-your-own-runners/managing-self-hosted-runners/managing-access-to-self-hosted-runners-using-groups#creating-a-self-hosted-runner-group-for-an-organization)创建自定义 runner group 来管理 runner。

### 安装 GitHub App

**你需要做什么**：

浏览器访问[apps/ascend-runner-mgmt][1]并且点击`Install`。
![alt text](assets/user-manual-zh/image-3.png)
选择组织，选择`All repositories`，点击`Install`。
![alt text](assets/user-manual-zh/image-19.png)

**怎么验证这步完成**：

- GitHub App 已安装到目标组织

### 激活

**我们做什么**：

GitHub App 安装完成后，我们团队将直接协助您完成接入，无需您提交任何申请。

**怎么验证这步完成**：

- 在仓库 Settings → Actions → Runners 中 Runner 状态显示 Online

---

## 通过 GitHub App 将 runner 安装到仓库 { #install-runner-to-repository-via-github-app }

### 准备工作

需要具备组织及仓库的管理权限。

### 安装 GitHub App

**你需要做什么**：

浏览器访问[apps/ascend-runner-mgmt][1]并且点击`Install`。
![alt text](assets/user-manual-zh/image-3.png)
选择组织，选择`Only select repositories`，选择目标仓库，点击`Install`。
![alt text](assets/user-manual-zh/image-18.png)

**怎么验证这步完成**：

- GitHub App 已安装到目标仓库

### 激活

**我们做什么**：

GitHub App 安装完成后，我们团队将直接协助您完成接入，无需您提交任何申请。

**怎么验证这步完成**：

- 在仓库 Settings → Actions → Runners 中 Runner 状态显示 Online

---

## 通过 PAT 将 runner 安装到组织 { #install-runner-to-organization-via-pat }

### 准备工作

需要具备组织的管理权限。

### 可选：Runner Group { #pat-runner-group-org }

PAT 接入组织级 runner 时同样会受 Runner Group 的仓库范围、私有/公开仓库访问权限和 workflow 范围约束；配置规则与上面的[可选：安装 runner group](#install-runner-group-app)相同，如需专用分组请在申请邮件中注明。

### 创建 token

**你需要做什么**：

根据[GitHub Docs](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#creating-a-personal-access-token-classic)创建token。
scopes 选择`admin:org`。
请注意token到期时间，token到期之后仓库不显示 Runner scale set，无法执行 workflow，需要重新生成有效token。
![alt text](assets/user-manual-zh/image-23.png)

**怎么验证这步完成**：

- PAT 已创建并妥善保存

### 提交申请激活组织

**你需要做什么**：

考虑到token保密需求，申请方式是向`ascendinfra@huawei.com`发送邮件。
**邮件主题模板**：`Request Ascend NPU Runners`
**邮件内容模板**：
```yaml
org: my-org
token: ghp_xxx
expire-at: 30days
```

**我们做什么**：

- 收到申请后部署和配置 Runner

**怎么验证这步完成**：

- 邮件已发送并收到确认回复

---

## 通过 PAT 将 runner 安装到仓库 { #install-runner-to-repository-via-pat }

### 准备工作

需要具备仓库的管理权限。

### 创建 token

**你需要做什么**：

根据[GitHub Docs](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#creating-a-personal-access-token-classic)创建token。
scopes 选择`repo`。
请注意token到期时间，token到期之后仓库不显示 Runner scale set，无法执行 workflow，需要重新生成有效token。

![alt text](assets/user-manual-zh/image-16.png)

**怎么验证这步完成**：

- PAT 已创建并妥善保存

### 提交申请激活仓库

**你需要做什么**：

考虑到token保密需求，申请方式是向`ascendinfra@huawei.com`发送邮件。
**邮件主题模板**：`Request Ascend NPU Runners`
**邮件内容模板**：
```yaml
repo: https://github.com/my-org/my-repo
token: ghp_xxx
expire-at: 30days
```

**我们做什么**：

- 收到申请后部署和配置 Runner

**怎么验证这步完成**：

- 邮件已发送并收到确认回复

---

## 使用

### 查看 Runner

**你需要做什么**：

无论是将 runner 安装到仓库还是组织，启动 runner 的都是仓库里的workflow。进入您的仓库，依次点击组织的`Settings, Actions, Runner `。
- `Runner scale set`目录下是配置到仓库的 runner。
- `Shared with this repository`目录下是仓库可以访问的组织 runner。
- `Status`为`Online`表示可以使用。
![alt text](assets/user-manual-zh/image-24.png)

**怎么验证 Runner 可用**：

- Runner 状态显示为 **Online**（绿色圆点）

### 在 workflow 中使用 NPU Runners

**你需要做什么**：

想使用 NPU 的 job 应显式指定 `container.image`：大多数 NPU 池在不写 `container` 时会回退到 **Runner 容器内执行**（没有 NPU 挂载/资源，而不是自动获得 NPU）。另外，`job-container-required`（`ACTIONS_RUNNER_REQUIRE_JOB_CONTAINER`）是 **scale set 级**开关，不能只看 `runs-on` 标签对判断。gy-006 中设为 `'true'` 的 4 个池的 Helm `releaseName` 是 `linux-amd64-cpu-4-buildkit-gy006`、`linux-amd64-cpu-4-buildkit-gy006-test`、`linux-aarch64-cpu-4-buildkit-gy006`、`linux-aarch64-cpu-4-buildkit-gy006-test`（profiles `gy006-os` 与 `gy006-sglkerneltest`）：当 job 被这几个池中的某一个实际接单且未写 `container` 时，会在 `InitializeJob` 失败并提示 `Jobs without a job container are forbidden on this runner...`，不创建 job pod。**注意**：这组标签并没有作为 `scaleSetLabels` 唯一绑定到这 4 个池——`runs-on: [linux-amd64-cpu-4, gy006]` 或 `[linux-aarch64-cpu-4, gy006]` 在每种架构下各匹配 **3 个** scale set（上述 2 个 fail-closed 池 + `nv-action/vllm-benchmarks` 的池），其中 `nv-action/vllm-benchmarks`（releaseName `linux-{amd64,aarch64}-cpu-4-gy006` 对应 amd64/arm64 池，profile `gy006-nv`）显式设了 `'false'`。因此这组双标签写法落到 `nv-action` 池时不会按上述方式失败，不能用该标签数组保证触发 fail-closed。最稳妥做法是所有 NPU / buildkit job 都显式写 `container:`；需要严格隔离 fail-closed 池时请让基础设施团队分配独立标签。

镜像请选用 SWR 上固定 tag（不要使用 `latest`），并按池子的 CPU 架构/CANN 版本选择对应镜像；基础镜像须可 root 运行并自带 `git`（将 `your-namespace` 替换为基础设施团队提供给你的 SWR 命名空间；固定 tag 规则可参考部署仓 `docs/job-container-required.md`）：

```yaml
name: Test NPU Runner
on:
  workflow_dispatch:
jobs:
  job_0:
    # 单标签可命中多个带该 scaleSetLabel 的池；需要锁定集群时加集群标签
    runs-on: [linux-aarch64-a3-2, gy-004]
    container:
      image: swr.cn-southwest-2.myhuaweicloud.com/your-namespace/cann:9.0.0-a3-ubuntu22.04-py3.12
    defaults:
      run:
        shell: bash
    steps:
      - name: Show NPU info
        run: |
          npu-smi info
```

> 上例展示多标签写法；若你的组织未获授权使用 `gy-004` 集群标签，去掉第二个标签并改用接入方确认的 `scaleSetLabels`。选择镜像时请确认 tag 支持目标集群架构与 NPU 驱动/CANN 版本。

**怎么验证 Workflow 正常运行**：

- Workflow 成功触发并运行
- 日志中能看到 NPU 信息

---

## 常见问题

**Q1：如何知道我的组织是否有权限安装 GitHub App？**

需要组织的 Owner 权限。如果不确定，请联系你的组织管理员。

**Q2：Runner 状态一直是 Offline 怎么办？**

- 检查 GitHub App 是否正确安装
- 检查 PAT 是否有效且未过期
- 确认 Runner Group 权限配置是否正确
- 联系基础设施团队排查

**Q3：workflow 一直在等待 Runner，无法运行？**

- `runs-on` 匹配的是 scale set 注册的 `scaleSetLabels`，**不要求等于 Helm `releaseName` / scale set 名称**（例如 `releaseName: linux-amd64-a5-1-sh-002` 的 scale set 标签可以是 `linux-amd64-a5-1` 和 `sh-002`）
- 单标签写字符串（如 `runs-on: linux-aarch64-a3-2`）；需要同时满足容量标签与集群路由标签时写数组（如 `runs-on: [linux-amd64-cpu-4, gy006]`），数组中的所有标签都必须被同一个 scale set 匹配
- 对 `argocd/runner-values/` 池，标签应能在 [Cluster & Runner Map](Cluster-runner-map.md) 的过滤框中筛到（完整标签在其 `data-labels` / 问题登记页标签映射里，包括由 `repo-chart` 默认规则生成的多标签与别名；旧卡片页 `Cluster.md` 不含完整 `data-labels`）；310P 等 legacy `projects/`、`other/` 标签不在 Cluster Map 覆盖范围，请到 GitHub **Settings → Actions → Runners → Runner scale sets**（或接入方标签清单）核对。Cluster Map 搜不到本身不能证明 legacy 标签不存在；同时不要填写已删除的 `a2b2-*`、`800i-*-aiframe` 等历史名称
- 检查 Runner 状态是否为 Online
- 确认仓库有权访问该 Runner（Runner Group 配置）

**Q4：PAT 过期了怎么办？**

- 重新生成 PAT
- 通过邮件将新 Token 发送给基础设施团队
- 等待基础设施团队更新配置

**Q5：如何在多个仓库间共享 Runner？**

- 使用组织级安装（通过 GitHub App 或 PAT 安装到组织）
- 通过 Runner Group 控制哪些仓库可以访问 Runner

---

## 反馈与支持

如果您在安装/使用过程中有任何问题，请[提出discussion](https://github.com/ascend-gha-runners/docs/discussions)。

提交时，请提供以下信息：
- 项目名称和 Git 仓库地址
- 问题描述和错误信息
- 使用的安装方式（GitHub App 或 PAT）

---

[1]: https://github.com/apps/ascend-runner-mgmt
[2]: https://github.com/ascend-gha-runners/org-archive/issues
