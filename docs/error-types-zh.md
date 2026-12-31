# 任务失败案例参考

本页收录 runner pod 生命周期中已知的任务失败场景，每个案例附已核实的 GitHub Actions 运行示例，供排障定位参考。

成功运行的 pod 状态流转：**Pending → Running → Succeeded**（终态，pod 随后被移除）

<!-- ERROR_SUMMARY_TABLE_START -->
| 阶段 | 分类 | 错误 |
| :--- | :--- | :--- |
| — | — | [正常流程](#normal-flow) |
| Pending | 镜像 | [镜像名非法](#invalidimagename) |
| Pending | 镜像 | [镜像拉取失败](#errimagepull) |
| Pending | 镜像 | [更换仓库后镜像拉取报 401](#errimagepull-401-unauthorized-after-registry-change) |
| Pending | 镜像 | [镜像未同步到 SWR（not found）](#image-not-synced-to-swr) |
| Pending | 镜像 | [镜像拉取失败：仓库证书过期（ImagePullBackOff）](#image-pull-cert-expired) |
| Pending | 镜像 | [镜像拉取慢（Initialize containers 卡住）](#image-pull-slow) |
| Pending | 镜像 | [镜像拉取失败：节点访问不了 docker.io](#image-pull-no-docker-io) |
| Pending | 调度 | [Pod 被 ephemeral-storage 驱逐](#ephemeral-storage-evicted) |
| Pending | 容器创建 | [Secret / ConfigMap 配置错误](#createcontainerconfigerror) |
| Pending | 容器创建 | [容器启动即死（postStart 钩子 exit 137）](#poststart-exit-137) |
| Pending | 容器创建 | [novolume 模式失败 / 额外耗时](#novolume-hook-failures) |
| Pending | 调度 | [调度失败：nodeSelector 不匹配](#failedscheduling-nodeselector) |
| Pending | 调度 | [调度失败：资源超限](#failedscheduling-resource-limit) |
| Pending | 调度 | [调度失败：PVC 不存在](#failedbinding) |
| Pending | 调度 | [调度到架构不匹配的节点](#arch-mismatch) |
| Pending | 虚拟节点接管 | [Liqo namespace 未接管导致任务卡死](#liqo-offloading-backoff) |
| Running | 容器运行时 | [容器崩溃](#container-crash) |
| Running | 容器运行时 | [内存不足（OOMKilled）](#oomkilled) |
| Running | 容器运行时 | [host 内存不足（207001）](#host-memory-oom) |
| Running | 容器运行时 | [/dev/shm 不足](#dev-shm-oom) |
| Running | Workflow | [用户脚本报错](#userscripterror) |
| Running | Workflow | [kubeconfig / secret 指向错误集群](#kubeconfig-wrong-cluster) |
| Running | Workflow | [上传日志 / 产物失败（需加网络白名单）](#upload-artifact-whitelist) |
| Running | Workflow | [安装 / 编译阶段 OOM（并行度过高）](#compile-oom-threads) |
| Running | Workflow | [依赖缓存异常（pypi / rust）](#dependency-cache-error) |
| Running | Workflow | [任务耗时异常（模型加载 / checkout）](#ci-slow) |
| Running | Workflow | [checkout / 子模块拉取失败（断流 early EOF / DNS 解析失败）](#checkout-submodule-fetch-failed) |
| Running | Workflow | [依赖工件下载 404（上游 release 资产已下线）](#dependency-artifact-404) |
| Running | Workflow | [pip 缓存 wheel 文件丢失（多机并发写共享盘）](#pip-cache-wheel-missing) |
| Running | 任务卡死 | [任务长时间卡住 / 超时（引擎进程挂起）](#vllm-v1-streaming-hang) |
| Running | 构建 | [构建缓存损坏（BuildKit parent snapshot）](#buildkit-cache-corrupt) |
| Running | 构建 | [buildkitd 被磁盘驱逐（graceful_stop）](#buildkitd-evicted-graceful-stop) |
| Running | 通信 | [HCCL 通信端口被占用](#hccl-port-already-bound) |
| Running | 通信 | [HCCL 建链失败（950PR 缺 /etc/hccl_rootinfo.json）](#hccl-rootinfo-missing) |
| Running | 通信 | [KV 传输端点匹配失败（HIXL EndpointMatcher）](#hixl-endpoint-matcher) |
| Running | 环境 | [模型缓存缺失 / 不完整](#incomplete-model-snapshot) |
| Running | 环境 | [NPU 卡数口径不一致（双 chip 封装，自检误判卡数不足）](#npu-card-count-convention) |
| Running | 算子 | [NPU 算子 / 内核层报错（EZ3002 / 500002）](#npu-operator-kernel-error) |
| Running | 存储 | [容器可写层（临时盘）配额耗尽](#container-writable-layer-quota) |
| 平台 | 节点资源 | [节点 NPU 被外部进程 / 带外容器占用](#npu-occupied-by-external) |
| 平台 | 存储 | [共享盘空间不足 / 锁文件残留](#shared-storage-lock-and-space) |
| 平台 | 存储 | [共享盘文件锁不可用（NFSv3 NLM 无响应 / ENOLCK）](#nfs-lock-unavailable) |
| 平台 | 节点异常 | [节点维护后异常（共享盘未挂载 / 白名单缺失）](#node-after-maintenance) |
| 平台 | 控制面 | [控制面 API 瞬断（ECONNREFUSED / 403）](#apiserver-transient-window) |
| 平台 | 节点异常 | [节点 DNS 解析异常 / 时钟偏移](#node-infra-abnormal) |
| 平台 | 节点异常 | [节点硬件故障（NPU 挂死 / NotReady）](#node-hardware-failure) |
| 平台 | 弹性伸缩 | [弹性扩容失败 / 弹性节点不健康](#elastic-scale-out-failed) |
| 平台 | 弹性伸缩 | [弹性节点被 drift 驱逐（exit 130）](#karpenter-drift-interruption) |
| 平台 | Runner | [Runner 名额被残留 EphemeralRunner 占用](#ephemeralrunner-stuck) |
| 平台 | Runner | [Runner 版本过旧（GitHub 提升最低版本）](#runner-version-eol) |
| 平台 | 调度 | [联邦调度异常（任务堆到单一集群 / 成员闲置）](#fedsched-break-glass) |
| 平台 | 调度 | [排队很久但部分节点 NPU 空闲（双调度器预留冲突）](#dual-scheduler-reservation) |
| 平台 | 镜像 | [listener 批量 ImagePullBackOff（镜像代理故障）](#arc-listener-image-pull) |
| 平台 | 控制面 | [EphemeralRunner 已 Running 但无 Pod（准入 Webhook 不可用）](#admission-webhook-unavailable) |
| 平台 | 节点异常 | [Pod 长期 Terminating（驱动 D 状态 / cgroup 删除失败）](#pod-terminating-dstate) |
<!-- ERROR_SUMMARY_TABLE_END -->

---

## 正常流程 { #normal-flow }

手动触发正确的 workflow、镜像可拉取时，Pod 状态依次经历 Pending → Running → Succeeded（终态，pod 随后被移除）。

![成功运行：pod 从 Pending 到 Running 再到 Succeeded](assets/error-types/normal-flow.png)

> **Ref:**
> [linux-aarch64-test-hook · ascend-gha-runners/add-node-check@22e524c](https://github.com/ascend-gha-runners/add-node-check/actions/runs/28346510462)

---

## Pending 阶段（排队）

### 镜像错误

#### 镜像名非法（InvalidImageName） { #invalidimagename }

**现象**：Pod 卡在 **Pending**，K8s reason 为 **`InvalidImageName`**，容器无法创建。

**根因**：workflow 中填写的镜像名格式错误（含非法字符或格式不完整）。

**解决**：[AI] 核对 `container.image` 的镜像名拼写与格式（仓库地址 / 名称 / tag 完整、无非法字符），修正后重新触发 workflow。

![Pod 卡在 Pending，原因 InvalidImageName](assets/error-types/invalid-image-name.png)

> **Ref:**
> [linux-aarch64-test-hook_invalid-image-name · ascend-gha-runners/add-node-check@22e524c](https://github.com/ascend-gha-runners/add-node-check/actions/runs/29319721644)

#### 镜像拉取失败（ErrImagePull） { #errimagepull }

**现象**：Pod 卡在 **Pending**，报 **`ErrImagePull` / `ImagePullBackOff`**，镜像始终拉取不到。

**根因**：镜像不存在、名称或版本写错，或私有镜像缺拉取凭证。

**解决**：[AI] 核对镜像名与 tag 真实存在；若是私有镜像，确认镜像仓库凭证（imagepullsecret）已配置；修正后重新触发。

![Pod 卡在 Pending，报 ErrImagePull / ImagePullBackOff](assets/error-types/err-image-pull.png)

> **Ref:**
> [linux-aarch64-test-hook_err-image-pull · ascend-gha-runners/add-node-check@22e524c](https://github.com/ascend-gha-runners/add-node-check/actions/runs/29319718531)

#### 更换仓库后镜像拉取报 401 { #errimagepull-401-unauthorized-after-registry-change }

**现象**：拉取镜像失败，报 **`401 Unauthorized`**。报错示例（issue #250）：

> `failed to pull and unpack image "swr.<region>.myhuaweicloud.com/<internal-registry>/vllm-ascend:nightly-ci-main-a5": ... failed to authorize: failed to fetch anonymous token: unexpected status: 401 Unauthorized`

**根因**（按 issue #250 定位结论）：业务方把镜像仓库地址从一个 SWR 区域（`swr.<region-a>.myhuaweicloud.com`）改到另一个 SWR 区域（`swr.<region-b>.myhuaweicloud.com`），但 **runner 原本配置的 secret 没有新仓库的拉取权限**，导致 401。

**解决**（按 issue #250 处理过程与建议）：

1. 本次处理：与业务方沟通，**把对应地址的镜像公开**；
2. 长期建议：业务方修改仓库地址前，**先与基础设施方确认对应地址是公开还是私有、当前有没有权限拉取**。

> **Ref:**
> [#250](https://github.com/ascend-gha-runners/docs/issues/250)

#### 镜像未同步到 SWR（not found） { #image-not-synced-to-swr }

**现象**：构建 / 拉取镜像时报 **`failed to resolve source metadata ... not found`**（issue #223）。

> `error: failed to solve: swr.<region>.myhuaweicloud.com/<internal-registry>/vllm-ascend/vllm-ascend:v0.28.0-fd81546-a3: not found`

**根因**（按 issue #223 定位结论）：镜像源变更（如 `quay.io/ascend` → `quay.io/atlas-ci`）后，**SWR 重定向仓库地址未同步更新**，按旧地址拉取时找不到镜像。

**解决**：

1. 对照 sync-tools 的 `image-sync.json` 确认镜像源与 SWR 地址映射；
2. **同步更新 SWR 重定向地址**（如 `.../vllm-ascend` → `.../vllm-ascend-ci`）；
3. 重跑 workflow。

> **Ref:**
> [#223](https://github.com/ascend-gha-runners/docs/issues/223)

#### 镜像拉取失败：仓库 TLS 证书过期 { #image-pull-cert-expired }

**现象**：多个集群、多个 runner set 在同一时间窗集中报 `ImagePullBackOff` / `ErrImagePull`，step「Initialize containers」失败后其余步骤全部 skip；kubelet 事件里有一句决定性的错误：

```text
Failed to pull image "...":
Get "https://swr.<region>.myhuaweicloud.com/v2/": x509: certificate has expired or is not yet valid:
current time 2026-11-09T10:55:32+08:00 is after 2026-11-09T02:26:14Z
```

**根因**：镜像仓库入口的服务端 TLS 证书到期，云侧换发 / 灰度滞后。workflow、镜像内容、runner 都没有问题。

**解决**：

1. 先看 kubelet 事件里是不是 `x509: certificate has expired`，不要先怀疑镜像名或拉取凭据；
2. 确认影响面是否**跨集群、跨租户同时发生**（同一时间窗一起红 = 平台级事件）；
3. 等云侧证书换发完成后 **Re-run failed jobs**，不需要改任何配置；
4. 同一次运行里若既有证书失败、又有真实用例失败，按报错区分，只重跑前者。

> 补充（#334 后续）：云侧已于 11-11 完成整改并加上证书到期监控；复盘结论是原巡检未覆盖 SWR 域名，需把镜像仓库域名补进巡检清单。

> **Ref:**
> [#334](https://github.com/ascend-gha-runners/docs/issues/334)

#### 镜像拉取慢（Initialize containers 长时间卡住） { #image-pull-slow }

**现象**：Pod 停在 **Initialize containers** 阶段很久不前进，镜像在目标架构节点上没有缓存、拉取很慢（issue #271）；有时容器初始化一直卡住（issue #121）。另有两种「卡住但非下载慢」形态（issue #308）：① containerd 1.6 同节点多 pod 并发拉同一镜像时触发 pull 死锁——本地已拉完整、**0 流量**、无 ErrImagePull / BackOff 事件，重启 containerd 后秒恢复；② kubelet `serializeImagePulls` 让单节点镜像拉取全局串行，一个慢镜像占住队头把本地已有镜像也压死。

**根因**：使用了未在 CI 侧缓存的镜像地址（如 `ghcr.io` 直连，见 issue #271 的 `ghcr.io/<vendor>/areal_npu:v1.0.5-a2`），拉取速度慢甚至超时；containerd 1.6 并发拉取存在死锁缺陷；kubelet `serializeImagePulls` 默认开启导致单节点拉取串行排队。

**解决**：

1. 先区分「下载慢 / fetch 死锁 / kubelet 排队」三态（看 containerd 是否收到 PullImage、到 registry 连接数、ingest 目录增速）；
2. 下载慢：改用国内加速镜像源（如 ghcr 南京源 `ghcr.nju.edu.cn/...`），或请 CI 侧用 sync-tools 同步到 SWR 镜像站后改用该镜像；
3. fetch 死锁：重启该节点的 containerd 秒恢复；
4. kubelet 队头阻塞：对节点显式 `serializeImagePulls: false`；
5. 重跑 workflow。

> **Ref:**
> [#271](https://github.com/ascend-gha-runners/docs/issues/271)
> [#121](https://github.com/ascend-gha-runners/docs/issues/121)
> [#308](https://github.com/ascend-gha-runners/docs/issues/308)

#### 镜像拉取失败：节点访问不了 docker.io（联邦成员出口不一致） { #image-pull-no-docker-io }

**现象**：联邦池标签（如 `linux-aarch64-a2-swift-fed-1`）落到 wlcb-001 后持续 `Back-off pulling image "ascendai/cann:8.3.rc2-910b-ubuntu22.04-py3.11"`，`ImagePullBackOff (failed for 300s, exceeding the 300s grace period)`，Pod Pending 5m32s 后 exit 1；同日 07:48 同镜像在 hk-001 的 `linux-aarch64-a2-1` 上运行成功（issue #349）。

**根因**：wlcb-001 节点访问 docker.io 不通（直连 TLS handshake 被 reset，走集群 squid 超时），而 hk-001 可通；联邦成员镜像出口能力不一致。`imagePullPolicy: Always` 下即使节点有缓存也要校验 manifest，因此在 wlcb-001 节点上预热同样无效。

**解决**：

1. 确认失败是否只发生在部分成员集群（同标签其它成员 / 同日同镜像是否成功）；
2. 把 workflow 中的 docker.io 镜像改为 **SWR 同源地址**（同一 SWR 镜像仓库路径下的同名镜像，digest 一致，如 `swr.<region>.myhuaweicloud.com/<namespace>/cann:8.3.rc2-910b-ubuntu22.04-py3.11`），无需改标签或 scale set；
3. 重跑验证；长期由平台侧统一联邦成员镜像出口（配置 mirror / 代理，或规范联邦池统一走 SWR）。

> **Ref:**
> [#349](https://github.com/ascend-gha-runners/docs/issues/349)

#### Pod 被 ephemeral-storage 驱逐（节点 nodefs/imageFs 同盘不足） { #ephemeral-storage-evicted }

**现象**：cn12-001 `linux-*-cpu-4` 镜像构建 runner 池的 workflow Pod 在 `Initialize containers` 阶段反复被 kubelet **Evicted**，job 未跑先失败；事件报 `The node was low on resource: ephemeral-storage`（issue #373）。

**根因**：节点 98Gi 盘同时承载 kubelet nodefs 与 containerd image store，调度账面 allocatable 未扣已落盘镜像层；多个构建 Pod 叠在同一热节点后可用量击穿驱逐线（9.79Gi），且 GC 无法释放仍在引用的镜像。

**解决**：

1. 查 Pod 事件是否为 Evicted 且原因为 `ephemeral-storage`（Initialize containers 阶段失败、无业务日志）；
2. 直接 **Re-run failed jobs**；
3. 反复出现时反馈 CI 侧（已通过节点盘扩容 98G→197G + 构建池软打散 + `ephemeral-storage` request 30Gi 缓解，并补磁盘告警）。

> **Ref:**
> [#373](https://github.com/ascend-gha-runners/docs/issues/373)

### 容器创建错误

#### Secret / ConfigMap 配置错误（CreateContainerConfigError / MountVolume.SetUp failed） { #createcontainerconfigerror }

**现象**：两类形态——Pod 卡在 **Pending**，报 **`CreateContainerConfigError`**（引用了不存在的 Secret）；或 runner pod 卡 **`ContainerCreating`**，kubelet 事件报 **`MountVolume.SetUp failed for volume ...: configmap ... not found`**（依赖的 ConfigMap 缺失，issue #313）。

**根因**：workflow 引用了不存在的 Secret；或 pod 依赖的 ConfigMap（如 pod 模板配置）被误删（清理旧标签配置时误删借用关系）。

**解决**：

1. 核对引用的 Secret 名称拼写，确认该 Secret 已在对应命名空间创建；
2. 若报 **ConfigMap not found**：反馈基础设施方补齐被误删的 ConfigMap 后重跑（#313）。

![Pod 卡在 Pending，报 CreateContainerConfigError（Secret 缺失）](assets/error-types/create-container-config-error.png)

> **Ref:**
> [linux-aarch64-test-hook · ascend-gha-runners/add-node-check@22e524c](https://github.com/ascend-gha-runners/add-node-check/actions/runs/28346768522)
> [#313](https://github.com/ascend-gha-runners/docs/issues/313)

#### 容器启动即死：postStart 钩子 exit 137 { #poststart-exit-137 }

**现象**：workflow pod 启动即死，GitHub 侧报 `container "job": Error (exit code 137)`（提示 "Likely OOM" 有误导性）；kubelet 日志报 `Failed to execute PostStartHook: ... failed to drain exec process io in 2s`（issue #257）。

**根因**（按 issue #257 定位结论）：镜像的 `/bin/sh` 指向 **dash**，钩子里 `npu-smi info &> /dev/null` 的 `&>` 是 **bash 语法**；dash 会把它解析为「后台执行」而不是重定向，导致 `npu-smi` 继承了 exec 的 stdout/stderr 管道。containerd 对 exec drain 有 **2s 硬编码超时**，超时即判钩子失败，kubelet 随之连坐 SIGKILL 容器（故 exit 137，并非 OOM）。

**解决**：

1. 把钩子里的 `&> /dev/null` 改成 POSIX 写法 `> /dev/null 2>&1`；
2. 不要在 postStart 里留后台 / 长驻进程（会继承 exec 管道 fd）；
3. 长期把 NPU 就绪等待从 postStart 挪到测试 setup 脚本。

> **Ref:**
> [#257](https://github.com/ascend-gha-runners/docs/issues/257)

#### novolume 模式（runner-container-hooks）失败与额外耗时 { #novolume-hook-failures }

**现象**：novolume 模式下出现多种异常：

- 每个 checkout step 后 copy + hash 校验失败、反复重试（PostCheckout 耗时约 11min，issue #144）；
- `uses:` 本地 / 复合 action 在容器内找不到脚本，报 `can't open file ... No such file or directory`（issue #146）；
- Initialize containers 阶段失败（升级 ARC 0.13.0 + novolume 组合，issue #42 / #44）；
- 每个 step 额外多约 30s（上游 runner-container-hooks#274，issue #66）。

**根因**：上游 runner-container-hooks 的 **novolume 实现缺陷**——Job Pod 卷挂载路径为 `/__w` 而 runner 侧为 `/home/runner/_work`，路径映射不一致；`runScriptStep` 不同步 `_actions/` 目录；`execCpFromPod` 的 tar extract 不清空目标目录，加上 status callback 过早 resolve，导致 hash 校验必然失败。

**解决**：

1. 把 `uses:` 步骤改写为 `run:`（或内联脚本），绕过路径映射解析；
2. 移除多余 setup 步骤，减少 `_temp` 同步量；
3. 升级 ARC / runner-container-hooks 到含修复的版本；
4. 关注上游 runner-container-hooks#337 / #274。

> **Ref:**
> [#42](https://github.com/ascend-gha-runners/docs/issues/42)
> [#44](https://github.com/ascend-gha-runners/docs/issues/44)
> [#66](https://github.com/ascend-gha-runners/docs/issues/66)
> [#144](https://github.com/ascend-gha-runners/docs/issues/144)
> [#146](https://github.com/ascend-gha-runners/docs/issues/146)

### 调度错误

#### 调度失败：nodeSelector 不匹配 { #failedscheduling-nodeselector }

**现象**：Pod 卡在 **Pending**，报 **`FailedScheduling`**。

**根因**：没有满足 `nodeSelector` 标签约束的节点。

**解决**：[AI] 检查 `runs-on` / `nodeSelector` 是否有匹配的节点；前往 [Cluster 文档](/docs/Cluster/) 核对标签与机器规格。

![Pod 卡在 Pending，FailedScheduling（nodeSelector 不匹配）](assets/error-types/failed-scheduling-node-selector.png)

> **Ref:**
> [linux-aarch64-test-hook · ascend-gha-runners/add-node-check@b4b3d9d](https://github.com/ascend-gha-runners/add-node-check/actions/runs/29317874137)

#### 调度失败：资源超限 { #failedscheduling-resource-limit }

**现象**：Pod 卡在 **Pending**，报 **`FailedScheduling`**（422 场景）；或 Pod 被节点直接拒绝（**`OutOfcpu`**）：`Pod was rejected: Node didn't have enough resource: cpu, requested: 8000, used: 29895, capacity: 31850`（issue #248）。

**根因**：申请的 NPU 卡数 / 资源超过该标签节点的上限；或节点 **CPU 已被其他负载占满**，新 Pod 的 CPU 请求无法满足（issue #248）。

**解决**：[AI] 降低申请的卡数 / 资源，或更换更大规格的标签；若报 **OutOfcpu**，等待节点资源释放后重跑，或改用其它标签；前往 [Cluster 文档](/docs/Cluster/) 核对标签与机器规格。

![Pod 卡在 Pending，FailedScheduling（资源超限）](assets/error-types/failed-scheduling-resource.png)

> **Ref:**
> [linux-aarch64-test-hook · ascend-gha-runners/add-node-check@b4b3d9d](https://github.com/ascend-gha-runners/add-node-check/actions/runs/29317502668)
> [#248](https://github.com/ascend-gha-runners/docs/issues/248)

#### 调度失败：PVC 不存在（FailedBinding） { #failedbinding }

**现象**：Pod 卡在 **Pending**，报 **`FailedBinding`**。

**根因**：workflow 引用的 PVC 不存在。

**解决**：[AI] 核对 PVC 名称、确认 PVC 已在对应命名空间创建；修正后重新触发。

![Pod 卡在 Pending，FailedBinding（PVC 缺失）](assets/error-types/failed-binding-pvc.png)

> **Ref:**
> [linux-aarch64-test-hook · ascend-gha-runners/add-node-check@b4b3d9d](https://github.com/ascend-gha-runners/add-node-check/actions/runs/29318217127)

#### 调度到架构不匹配的节点 { #arch-mismatch }

**现象**：workflow pod 初始化 / 执行失败——lint 任务报 `ModuleNotFoundError: No module named 'rpds.rpds'`（依赖在 aarch64 上不匹配，issue #40 / #46）；或 arm 架构镜像在 amd64 CPU runner 上无法初始化（issue #50）。

**根因**：workflow pod 未限制调度节点，**CPU / lint 任务被调度到 NPU（aarch64）节点**，或容器镜像架构与节点架构不一致。

**解决**：

1. 确认任务实际调度到的节点架构；
2. 为 CPU / lint 任务指定匹配的 **amd64 标签与 nodeSelector**；
3. 使用与节点架构一致的镜像。

> **Ref:**
> [#40](https://github.com/ascend-gha-runners/docs/issues/40)
> [#46](https://github.com/ascend-gha-runners/docs/issues/46)
> [#50](https://github.com/ascend-gha-runners/docs/issues/50)

### 虚拟节点接管错误

#### Liqo namespace 未接管导致任务卡死（OffloadingBackOff） { #liqo-offloading-backoff }

**现象**：任务长时间 **Waiting**，runner pod 处于 **`OffloadingBackOff`**，无法在目标远端集群（如 gy004）启动；NamespaceOffloading 一直 **`CreationLoopBackOff`**（issue #205）。

**根因**（按 issue #205 定位结论）：远端集群上**预先存在的 namespace 缺少 Liqo 接管标记**，导致 Liqo 拒绝把 pod 反射到该集群（`ReflectionDisabled`），runner 被卡死。

**解决**（按 issue #205 处理过程，**非破坏性**）：

1. 定位任务卡住的集群与 namespace；
2. 给该 namespace 补上与其它集群一致的 Liqo 接管标记：
   - label `liqo.io/remote-cluster-id=cn12-001`
   - annotation `liqo.io/managed-by-namespace-map=<tenant-namespace>/<cluster>`
   - annotation `liqo.io/original-name=<namespace>`
3. 补完即恢复（**不动任何 PVC / SA / namespace 内容**）；
4. 建议把这段标记**固化进部署仓 kustomization**（新增带 label/annotation 的 namespace.yaml 并加入 resources），避免 namespace 被误删 / 漂移再触发。

> **Ref:**
> [#205](https://github.com/ascend-gha-runners/docs/issues/205)

---

## Running 阶段（运行）

### 容器运行时错误

#### 容器崩溃 { #container-crash }

**现象**：**Running** 阶段，容器启动后**立即退出（exit non-zero）**。

**根因**：启动命令错误或依赖（挂载卷 / Secret 等）未就绪。

**解决**：[AI] 核对启动命令与依赖配置，修正后重跑；仍失败带日志登记。

![容器启动后立即以非零码退出](assets/error-types/container-crash-exit.png)

> **Ref:**
> [linux-aarch64-test-hook · ascend-gha-runners/add-node-check@b4b3d9d](https://github.com/ascend-gha-runners/add-node-check/actions/runs/28562662088)

#### 内存不足（OOMKilled） { #oomkilled }

**现象**：容器被**内核 OOM killer 终止**，状态 **`OOMKilled`**。

**根因**：任务实际内存占用超出申请的 limit。

**解决**：[AI] 在 workflow 中提高内存 limit 后重新触发。

![容器以 OOMKilled 状态终止](assets/error-types/oomkilled.png)

> **Ref:**
> [linux-aarch64-test-hook · ascend-gha-runners/add-node-check@b4b3d9d](https://github.com/ascend-gha-runners/add-node-check/actions/runs/28570845291)

#### host 内存不足（aclrtMallocHostWithCfg 207001） { #host-memory-oom }

**现象**：**Running** 阶段进程退出，日志报 **`torch.OutOfMemoryError: allocate_host_memory_slowpath`**，底层为 **`aclrtMallocHostWithCfg ... error code is 207001`**，并伴随 **`Memory_Allocation_Failure(EL0004)`**（issue #264 / #272）。注意：**不是** K8s 的 `OOMKilled`（容器 limit 未超），而是节点 host 侧内存相关失败。同一报错码还有**误报**形态（issue #300）：节点可回收内存充足，是 devmm 把 `get_user_pages_fast` 返回 0 页当成致命错误。

**根因**（三种，需分开判）：

- **真实不足**（#264 / #272）：用例申请的 **host 内存（pin memory、KV cache 等）超过节点可用内存**——#272 为用例并发较高、hicache size 分配过大；#264 为 a2b3-8 节点资源不足；
- **锁页内存残留 / 碎片**（#276）：verl 开启 CPU offload + pin 后触发，同 runner 组内未开 pin 的用例全部通过，属宿主机此前任务留下的 pinned 页未释放；
- **驱动误报**（#300，未闭环）：`devmm` 把 `get_user_pages_fast` 返回 0 页当致命错误，600~720s 加压实验（12 线程 `aclrtMallocHost` + pin 循环 + 8GB 匿名页打脏）**零失败**，`dmesg` 中 devmm 计数无新增——说明并非每次都是内存真的耗尽。

**解决**：

1. 先从报错区分是 **host 内存（207001）** 还是容器 `OOMKilled`；
2. 降低用例并发、**调小 hicache size** 等 host 内存分配（#272 调整后解决）；
3. 资源仍不足时改用**更大规格的标签**（#264 改用 a3-800i-8，并提高内存限制）；
4. 在容器创建步骤加入**清理宿主内存**的动作（#276 实测解决，PR ascend-ci-deployment#2442）；16 卡任务独占整机的场景下对同节点其它任务无影响；
5. 若节点可回收内存充足、且 `dmesg` 里 devmm 计数没有增长，按**驱动误报**处理（#300），不要再加内存规格：把节点、job 链接与 devmm 计数交给基础设施侧，由驱动 / 业务方联合定位；
6. 重跑验证。

> **Ref:**
> [#264](https://github.com/ascend-gha-runners/docs/issues/264)
> [#272](https://github.com/ascend-gha-runners/docs/issues/272)
> [#276](https://github.com/ascend-gha-runners/docs/issues/276)
> [#300](https://github.com/ascend-gha-runners/docs/issues/300)

#### /dev/shm 不足 { #dev-shm-oom }

**现象**：多模态用例（如 qwen2.5-VL）在 2 卡等小卡数 runner 上因 **`/dev/shm` 空间不足** 而 OOM，必须换更大规格的机器才能跑过（issue #27）。

**根因**：runner pod 的 `/dev/shm` 默认过小。

**解决**：

1. 平台侧已把 runner 的 `/dev/shm` 调大为 1Gi；
2. 若仍不足，改用 `/dev/shm` 更大的标签；
3. 用例侧降低并发 / 显存占用。

> **Ref:**
> [#27](https://github.com/ascend-gha-runners/docs/issues/27)

### Workflow 错误

#### 用户脚本报错（UserScriptError） { #userscripterror }

**现象**：**Running** 阶段，用户脚本 step 以**非零码退出**，K8s pod reason 为 **`Error`**。

**根因**：runner 容器已成功启动、workflow 步骤已执行——失败在脚本逻辑本身。

**解决**：[AI] 属用户脚本问题，按 step 日志定位自行修改，CI 侧不受理。

![用户脚本失败，非零退出码](assets/error-types/user-script-error.png)

> **Ref:**
> [linux-aarch64-test-hook_user-script-error · ascend-gha-runners/add-node-check@3cd45c8](https://github.com/ascend-gha-runners/add-node-check/actions/runs/29319724802)

#### kubeconfig / secret 指向错误集群 { #kubeconfig-wrong-cluster }

**现象**：**Running** 阶段任务内 kubectl / 客户端连不上 API：**`dial tcp <internal-ip>:5443: i/o timeout`**、**`Unable to connect to the server`**（issue #293）。

**根因**（按 issue #293 定位结论）：仓库 secret 中的 **kubeconfig 指向了非目标集群**（本次指向香港集群），业务方配置错误。

**解决**（按 issue #293 处理过程）：

1. 核对 secret 中 kubeconfig 的 **server 地址**是否为目标集群；
2. 向基础设施方获取目标集群正确的 kubeconfig（优先使用**内部 server 地址**）；
3. 更新 secret 后重跑（#293 更新后任务通过）。

> **Ref:**
> [#293](https://github.com/ascend-gha-runners/docs/issues/293)

#### 上传日志 / 产物失败（需加网络白名单） { #upload-artifact-whitelist }

**现象**：上传 artifact / 日志时报 **`Upload progress stalled`**，随后容器 hook 执行失败（`Executing the custom container implementation failed`，exit code 1）（issue #197）。

**根因**（按 issue #197 处理结论）：**上传目标网址未加入网络白名单**，上传被阻断。

**解决**：

1. 确认失败发生在上传 artifact / 日志步骤；
2. 联系基础设施方把上传目标域名**加入网络白名单**（一次性操作，添加后长期有效；多个网址需一并添加）；
3. 重跑 workflow。

> **Ref:**
> [#197](https://github.com/ascend-gha-runners/docs/issues/197)

#### 安装 / 编译阶段 OOM（并行度过高） { #compile-oom-threads }

**现象**：源码编译 / 安装阶段大面积进程被 killed、安装失败（疑似 OOM，issue #112）；更换 runner 标签后卡数被错误解析（如 `a3-800i` 被贪心解析出 `800`，issue #247）。

**根因**：编译脚本按**错误的核心数**推算线程数（实际单卡 CPU 为 23，脚本算出 192，并以 192×2 并发）超出节点可承受；卡数解析正则贪心匹配错误。

**解决**：

1. 在 CI 环境变量**显式指定编译线程数**，不要依赖脚本自动推算；
2. 修正从标签解析卡数的正则（如 `s/.*a3-(800i-)?([0-9]+).*/\2/`）；
3. 按节点实际 CPU 设置并行度。

> **Ref:**
> [#112](https://github.com/ascend-gha-runners/docs/issues/112)
> [#247](https://github.com/ascend-gha-runners/docs/issues/247)

#### 依赖缓存异常（pypi / rust） { #dependency-cache-error }

**现象**：安装依赖报 **`read timeout`**、**`Download failed because not enough bytes were received`**、**`HTTP status server error (503)`**（issue #32 / #98 / #113 / #117）；或依赖下载耗时超过 2h（rust 依赖走官方源，issue #89）；或包 **hash 校验不匹配**：`THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE`（issue #208）；或 cargo 拉取 **crates.io 反代超时**（issue #274）。

**根因**：pypi 缓存服务（nginx）上游走华为云——同步不及时 / 被限速时缓存服务自身也拿不到包；普通 MISS 回源华为云镜像（仅上游返回 404 等配置的回退条件才回退到官方 `pypi.org` / `files.pythonhosted.org`）；keepalive 与 `proxy_read_timeout` 配置不当。rust 等依赖直接走官方源，与国内网络不通。hash 不匹配多为**镜像站未同步 / 缓存服务版本旧**（issue #208 定位为 download-r2 镜像站未同步、nginx 版本过旧）；另有一类 hash 失败与缓存里的元数据新旧无关（issue #317）：缓存把 **gzip 变体**发给了只声明 `identity` 的 pip，元数据本身是新的——判据是缓存侧 access 日志里同一个 URL 出现不同 representation，修复见 PR ascend-ci-deployment#**2417**（在 **Squid** 层新增 `acl pip_metadata urlpath_regex -i` 后缀匹配，并执行 `cache deny pip_metadata` / `collapsed_forwarding_access deny pip_metadata`，不是 nginx `dstdomain`）。PR #2375 则是另一次 `hc_repo` 可变元数据 TTL / `cache deny` 配置事故（`dstdomain` 不支持 `-i` 的注释出处），不要与 #317 混淆；crates.io 反代超时为**代理稳定性**问题（issue #274）。

**解决**：

1. 确认报错来自 nginx 缓存服务本身还是仅在 404 回退后访问官方源；
2. 若报 **hash 校验不匹配**：先按 #317 的判据区分是「元数据未同步」还是「变体发错」（gzip 发给只要 identity 的 pip），前者联系 CI 侧刷新镜像站 / 更新缓存服务，后者按缓存变体配置修复，**不要反复重试**（issue #208 / #317）；
3. 若 **cargo / crates.io 超时**：先 Re-run failed jobs，反复超时反馈 CI 侧（issue #274）；
4. 调整缓存服务配置（关闭 keepalive、增大 `proxy_read_timeout`、缩短锁寿命）；
5. 转发镜像站改用 CDN 加速域名；
6. 社区依赖（如 rust）改用国内镜像站。

> **Ref:**
> [#32](https://github.com/ascend-gha-runners/docs/issues/32)
> [#89](https://github.com/ascend-gha-runners/docs/issues/89)
> [#98](https://github.com/ascend-gha-runners/docs/issues/98)
> [#113](https://github.com/ascend-gha-runners/docs/issues/113)
> [#117](https://github.com/ascend-gha-runners/docs/issues/117)
> [#208](https://github.com/ascend-gha-runners/docs/issues/208)
> [#274](https://github.com/ascend-gha-runners/docs/issues/274)

#### 依赖工件下载 404（上游 release 资产已下线） { #dependency-artifact-404 }

**现象**：安装依赖的步骤连续 4 次 `curl` 返回 **404**，后续用例步骤全部 skip、`ci-gate` 直接红；同一 run 内多个矩阵项一起挂；与本次 PR 的代码改动无关。

**根因**：workflow 里 pin 的上游 GitHub release 资产（如某个 FLA wheel 的固定版本）已被发布方删除或改名，下载地址失效。不是缓存未命中，也不是网络或 runner 问题——用浏览器打开同一个 URL 也是 404。

**解决**：

1. 用 404 的 URL 判断是**上游资产被下线**（外部同样 404），而不是缓存 / 白名单问题；
2. 把 pin 改到仍然存在的版本或提交，或改从稳定的内部镜像源取；
3. 这类 pin 常被多个 device 矩阵项复用，修一处要检查全部使用点；
4. re-run 无效，必须改 workflow。

> 补充（#332 后续）：该资产在失效前一天已通知业务方，业务侧 PR vllm-ascend#21203 改为不再 pin 该资产；判定为**非基础设施问题**。

> **Ref:**
> [#332](https://github.com/ascend-gha-runners/docs/issues/332)

#### pip 缓存 wheel 文件丢失（多机并发写共享盘） { #pip-cache-wheel-missing }

**现象**：安装构建依赖时 pip 选中了一个缓存 wheel，但打开时报 **`No such file or directory: '/root/.cache/pip/wheels/60/2a/1f/.../arctic_inference-0.1.1-cp312-cp312-linux_aarch64.whl'`**（issue #353）。

**根因**：该缓存不是平台侧提供的缓存；业务方多机任务同时挂载同一个共享盘，任务并发写导致文件丢失，需业务侧自行定位是否并发引起。

**解决**：

1. 确认是否仅在多机并发任务共写共享盘时出现；
2. 业务侧改为各自独立缓存 / 临时目录，或对共享盘写入加锁，避免并发写同一路径；
3. 重跑验证。

> **Ref:**
> [#353](https://github.com/ascend-gha-runners/docs/issues/353)

#### 任务耗时异常（模型加载 / checkout） { #ci-slow }

**现象**：模型加载 70G 耗时约 **1100s**（issue #13）；checkout 偶发特别慢（issue #202）。

**根因**：存储带宽不足（issue #13 将模型改放本地存储后达到 1GB/s）；checkout 的网络请求走了模型下载的 IP 被打满（issue #202）。

**解决**：

1. 核对模型加载 / checkout 耗时是否明显异常；
2. 存储侧升级 / 网络侧分流（避免 checkout 与模型下载抢占同一出口）；
3. 属基础设施问题的联系基础设施方。

> **Ref:**
> [#13](https://github.com/ascend-gha-runners/docs/issues/13)
> [#202](https://github.com/ascend-gha-runners/docs/issues/202)

#### checkout / 子模块拉取失败（断流 early EOF / DNS 解析失败） { #checkout-submodule-fetch-failed }

**现象**：checkout 阶段或依赖准备步骤里 `git clone` / 拉 submodule 报 **`RPC failed; curl 18 transfer closed`** + **`early EOF`**（#304），或 submodule clone 报域名解析失败 **`Could not resolve host`**（#311），job 在取依赖阶段失败。

**根因**：两类不同成因——(a) 源站（如 gitcode）git smart-http 后端对全量 pack 流式响应发生服务端截断 / 间歇不应答，命中无重试的单次 clone；(b) 集群 git 代理域名覆盖存在缺口，某些仓库 checkout 请求落到未覆盖的镜像源导致 DNS 解析失败。

**解决**：

1. 按报错区分「传输中途截断（early EOF）」还是「DNS 解析失败」；
2. 源站截断：业务侧给 clone 加 `--depth 1` + 重试、或复用顶层 submodule（actions/checkout 自带重试），同时向源站报障；
3. DNS 覆盖缺口：反馈基础设施方补 git 代理域名覆盖后重跑。

> **Ref:**
> [#304](https://github.com/ascend-gha-runners/docs/issues/304)
> [#311](https://github.com/ascend-gha-runners/docs/issues/311)

### 构建错误

#### 构建缓存损坏（BuildKit parent snapshot 不存在） { #buildkit-cache-corrupt }

**现象**：镜像构建报 **`ERROR: failed to solve: failed to compute cache key: parent snapshot sha256:... does not exist: not found`**，同一脚本只有**部分 agent / 机器**失败（issue #291）。

**根因**（按 issue #291 定位结论）：agent 本地 **buildx 缓存层链损坏**（历史构建中断 / 磁盘写满导致缓存导出截断），父 snapshot 丢失后每次构建必挂；清缓存后的冷构建还暴露了缓存服务地址失效、安全组未放行等隐藏问题。

**解决**（按 issue #291 处理过程）：

1. 重跑确认失败是否**固定在某些 agent / 机器**上；
2. 联系 CI 侧**清理并重建该 agent 的 buildx 缓存**；
3. 若清缓存后冷构建暴露缓存服务地址失效 / 网络未放行，一并修复；
4. 重跑验证。

> **Ref:**
> [#291](https://github.com/ascend-gha-runners/docs/issues/291)

#### buildkitd 被磁盘驱逐（buildctl 报 graceful_stop） { #buildkitd-evicted-graceful-stop }

**现象**：`buildctl build` 在收尾 / 推镜像阶段报 **`error: failed to receive status: rpc error: code = Unavailable desc = closing transport due to: connection error: desc = "error reading from server: EOF", received prior goaway: code: NO_ERROR, debug data: "graceful_stop"`**，step 直接失败，看起来像网络抖动（issue #348）。

**根因**：`received prior goaway` 说明服务端先发了 `GOAWAY(NO_ERROR, graceful_stop)`，即 **buildkitd 自身执行了 GracefulStop（收到 SIGTERM）**。buildkitd 被节点 `ephemeral-storage` 驱逐（容器无 ephemeral-storage request，排驱逐第一），而 GC 阈值按 491GB 盘配置（100/200GB reserved + 300/400GB max）在 98GiB 节点上永不触发；节点磁盘周期性打满导致驱逐循环。

**解决**：

1. 看到 `received prior goaway ... graceful_stop` 按**服务端主动关闭**处理，不要按网络抖动 / grpc bug 降级排查；
2. 查节点 `DiskPressure` / `Evicted` 事件与 buildkitd Pod 重建记录；
3. 反馈 CI 侧修正 GC 阈值 / 盘规格 / 驱逐策略后重跑（本次已回退到原节点，并增加「磁盘策略不能超过节点磁盘大小」的监控）。

> **Ref:**
> [#348](https://github.com/ascend-gha-runners/docs/issues/348)

### 任务卡死 / 超时

#### 任务长时间卡住 / 超时（引擎进程挂起） { #vllm-v1-streaming-hang }

**现象**：任务运行数小时无输出、超时被取消（issue #216：超时 4h5m 后被取消）；pod 显示 **Running** 但日志不再更新。

**根因**（按 issue #216 定位结论）：**vLLM v1 引擎核心进程在流式推理中崩溃 / 死锁**——16 卡 worker 在「投机解码 + DP×TP + 专家并行」推理中挂起，输出队列既无 token 也无收尾，流式客户端永久 `await q.get()`。pod 显示 Running 只是 runner 容器存活，引擎核心已丢失，**属业务代码 / 用例问题**。

**解决**：

1. 查看日志末尾堆栈，若停在 `async_llm.py` 的 `out = q.get_nowait() or await q.get()` 或 `output_processor.py` 的 `raise output`，即可判断为引擎核心挂起（issue #216 结论：之后通过 `await q.get()` 可以快速判断）；
2. 结合启动参数（`--data-parallel-size` / `--tensor-parallel-size`、`--enable-expert-parallel`、`--speculative-config` 等）复现，**属业务代码问题请自行排查**；
3. 无需继续等待可先在 GitHub Actions 页面自行 Cancel，修正后重跑。

> **Ref:**
> [#216](https://github.com/ascend-gha-runners/docs/issues/216)

### 通信错误

#### HCCL 通信端口被占用 { #hccl-port-already-bound }

**现象**：多机任务（如 `DeepSeek-V3_1.yaml` 用例）**Running** 阶段失败，日志报 **`Communication_Error_Bind_IP_Port(EI0019)`**（issue #219）：

> `Cannot bind IF. ip is ***, port is 60000, bind fail. Reason: The IP and port have been bound already.`
> 提示：`maybe the port is occupied by other processes, or there are duplicate startup service processes on the same device`，且 vLLM 实例随之 abort。

**根因**：HCCL 通信端口（如 **60000**）已被其他进程占用，或同一设备上重复启动了服务进程。issue #219 定位为**用户侧用例问题**（业务方用例修改后已无反馈），非 CI 平台问题。

**解决**（按 issue #219 报错中的建议与处理结果）：

1. 检查端口占用情况；
2. 按报错提示，用环境变量 **`HCCL_IF_BASE_PORT`** 调整端口，或用 **`sysctl -w net.ipv4.ip_local_reserved_ports=****-****`** 调整保留端口范围；
3. 检查用例是否在同一设备上**重复启动服务进程**，修正用例后重跑（issue #219 即通过修改业务方用例解决）。

> **Ref:**
> [#219](https://github.com/ascend-gha-runners/docs/issues/219)

#### HCCL 建链失败（950PR 缺 /etc/hccl_rootinfo.json / RootInfoDetect） { #hccl-rootinfo-missing }

**现象**：多卡 A5 作业在第一个 torch 集合通信建链处失败（`dist.all_reduce`）：

- `hcclCommInitRootInfoConfig` **error code 4（INTERNAL）** + `EI0015 Communication_Error_Ranktable_Detect: RootInfoDetect failed`；
- 恶化时单卡 **error code 19（HCCL_E_NPU_WORK）**，其余 rank 等约 120s 后 `EI0006 Communication_Error_Get_Socket ... some NPUs in the cluster are abnormal`；
- 宿主机 `npu-smi` 健康检查 / ECC / pcie 全 OK（issue #275）。

**根因**：950PR 机内 8 卡走 UB mesh（免 ranktable），容器 pod 的 netns 里探测不到板载口 EID / 拓扑，HCCL 回退读取约定的静态拓扑描述文件 `/etc/hccl_rootinfo.json`；**新 A5 节点缺少该文件 / 未挂载进容器**，RootInfoDetect 无数据源直接失败。文件中最机器相关的字段是 `net_instance_id`（本机 endvnic MAC），需逐机生成 / 核对。

**解决**：

1. 在宿主机确认 `/etc/hccl_rootinfo.json` 是否存在，并确认已挂载进 runner pod；
2. 新 A5 节点按接入 checklist 逐机生成 / 核对（参考同机型健康节点的内容与 `net_instance_id`）；
3. 重新调度验证；反馈平台侧把该项加入 A5 机器接入 checklist。

> **Ref:**
> [#275](https://github.com/ascend-gha-runners/docs/issues/275)

#### KV 传输端点匹配失败（HIXL EndpointMatcher） { #hixl-endpoint-matcher }

**现象**：A5-4 PD 分离用例服务正常启动、模型加载完成、首次 prefill 请求 200，KV 传输阶段 decode 500，日志报：

```text
EndpointMatcher::MatchEndpoints(local_endpoint_list, remote_endpoint_list, ...) failed  (hixl_client.cc:72)
Failed to create HixlClient, remote_engine:<ip>:20381
Mooncake KV transfer failed / TransferSync read failed
```

**根因**（按 issue #377 结论）：业务用例把 4 卡机器拆成两个 P/D 组（各看 2 卡），各自独立做端点发现时只看到本组 2 卡，跨组的 HIXL 通信端点缺失、双向匹配失败；**非基础设施配置问题**（deployment 侧注入通信 env 的尝试均为干扰，已回退，环境已是官方默认仍复现）。

**解决**：

1. 确认是否同一 PD 分离用例 / 分组形态稳定复现（本地同型号 14/14 通过、社区 runner 失败）；
2. 反馈业务方按官方 A5 默认配置（A5 只需 `ASCEND_LOCAL_COMM_RES={"version":"1.3"}`，不设 `protocol_desc` / 多余 GLOBAL env）；用例侧改为**四卡全可见探针**生成完整通信资源，再让各组按物理卡号加载对应资源文件（vllm-ascend PR #22314 模式）；
3. 重跑验证。

> **Ref:**
> [#377](https://github.com/ascend-gha-runners/docs/issues/377)

### 环境错误

#### 模型缓存缺失 / 不完整 { #incomplete-model-snapshot }

**现象**：**Running** 阶段报模型缓存相关错误，四种形态：

- 缓存**残缺**：`huggingface_hub.errors.IncompleteSnapshotError: The cached snapshot ... is incomplete: N file(s) are missing`（issue #242）；
- 缓存**缺失**：`huggingface_hub.errors.LocalEntryNotFoundError: Cannot find an appropriate cached snapshot folder ... outgoing traffic has been disabled`（issue #220）；或缓存缺 shard（issue #200：`1 valid / 1 missing`）；
- 缓存**版本不兼容**：加载权重报 `KeyError: 'wkv.weight_offset'` 等键缺失（issue #268），多为**残留旧版本缓存**与当前代码的索引结构不一致；
- 缓存**冗余 / 混放**：模型加载报缓存分片数异常（如应 74/75 个分片却出现 149 个），即缓存目录里**新旧两版模型分片混在一起**（issue #222）。

**根因**：任务实际调度到的集群上**没有该模型缓存**、**缓存缺文件**，或**缓存是旧版本**，离线模式（`local_files_only=True`）下无法在线补齐；或**缓存目录残留旧版本分片未清理，与新版本混放**。

**解决**（按 issue #242 / #220 / #200 / #268 / #222 处理过程）：

1. 从报错确认缺失的模型与文件清单（issue #242 给出的排查地址：https://fayespica.github.io/ascend-image-ci/ ）；
2. 确认任务实际调度到的集群上是否有该模型缓存（缺失与残缺都可能，issue #220 确认 gy005 已有对应模型）；
3. 若报 **KeyError** 等版本不兼容错误：确认缓存版本与当前代码匹配，**清理旧版本缓存后重新下载**（issue #268 清理旧版本模型后任务恢复正常）；
4. 若报**分片数异常**（冗余 / 混放）：**删除重复 / 旧的旧版本分片**后重跑，并建议定时校验模型完整性与冗余（issue #222）；
5. 联系基础设施方**补齐 / 重新下载**缺失的模型缓存（issue #242 i2v 已存在、t2v 缺失，重新下载后解决；issue #200 下载缺少的相关模型）；
6. 补齐后重新触发 workflow。

> **Ref:**
> [#242](https://github.com/ascend-gha-runners/docs/issues/242)
> [#220](https://github.com/ascend-gha-runners/docs/issues/220)
> [#200](https://github.com/ascend-gha-runners/docs/issues/200)
> [#268](https://github.com/ascend-gha-runners/docs/issues/268)
> [#222](https://github.com/ascend-gha-runners/docs/issues/222)

#### NPU 卡数口径不一致（双 chip 封装，自检误判卡数不足） { #npu-card-count-convention }

**现象**：job **显示成功但实际被跳过**，日志里只有一行：

```text
[a3-910c-w8a8-mtp] skip: insufficient NPU: 2 visible < 4 required
```

用户据此认为是"卡没申请够"，但该 step 容器确实申请并拿到了 4 个 `huawei.com/ascend-1980`。

**根因**：同一份算力有三种"卡数"口径，只有双 chip 封装（A3 910C、Atlas 300I DUO 310P）才会不一致：

| 口径 | 一台 8 卡节点（A3 910C） | 谁在用 |
| :--- | :--- | :--- |
| K8s 调度单元 `huawei.com/ascend-1980` | **16** | runner label、pod template 的 requests/limits |
| CANN device（`/dev/davinciN`、`ASCEND_RT_VISIBLE_DEVICES`） | **16** | vLLM / SGLang 的 `tp` / `dp` |
| `npu-smi info -l` 的 NPU 物理封装数 | **8**（每个 `Chip Count: 2`） | 各种自检脚本 |

即 **1 个物理封装 = 2 个调度单元 = 2 个 davinci 设备**。单 chip 封装（910B 系列）三者相等，所以这个差异一直没暴露。

**解决**：

1. 自检脚本一律以**调度单元 / CANN device 数**为准（读 `ASCEND_RT_VISIBLE_DEVICES` 或 `huawei.com/ascend-1980` 的 limits），不要用 `npu-smi` 的 `Total Count`；
2. 必须用物理卡描述时明确换算：`npu-smi 数 = 调度单元数 / 2`；
3. 看到"conclusion 是绿的但用例没跑"时，先搜日志里有没有 `skip:`，不要只看结论。

> 平台侧口径说明（#337）：a3 交付的是 **4 die、实际 2 卡**，与业务侧理解的「卡」未对齐；这属于口径沟通问题，不是配置错误。

> **Ref:**
> [#337](https://github.com/ascend-gha-runners/docs/issues/337)

### 算子 / 内核错误

#### NPU 算子 / 内核层报错（Unsupported_Operator EZ3002 / GE 建图 500002） { #npu-operator-kernel-error }

**现象**：**Running** 阶段模型加载 / 初始化崩溃，报 **`Unsupported_Operator(EZ3002): Optype [TransData] ...`** + **`build op model failed, result = 500002`**；同一 workflow 里多个 job 以同一算子签名几乎全部失败。

**根因**（按 issue #318 定位结论）：业务侧引入新的算子包 / 镜像内容变化，导致图引擎（GE）在 eager 模式下小 tensor 搬运命中 `TransData` `groups=1` 这类无可用内核的路径，属业务 / 镜像问题，非基础设施问题。

**解决**：

1. 确认是否整批 job 同一条算子签名一起失败（环境 / 镜像类问题的特征）；
2. 对比「红」与「绿」run 之间的镜像差异（对应 vLLM-Ascend commit / CANN 包版本）；
3. 反馈业务方核对其新引入的算子包或镜像版本，回退 / 修复后重跑。

> **Ref:**
> [#318](https://github.com/ascend-gha-runners/docs/issues/318)

### 存储 / 临时盘错误

#### 容器可写层（临时盘）配额耗尽（EDQUOT / Disk quota exceeded） { #container-writable-layer-quota }

**现象**：**Running** 阶段写文件报 **`Disk quota exceeded (os error 122)`**（EDQUOT）或 **`no space left on device`**，但共享盘 / 集群侧仍有空间，且同一 run 里其余任务正常。

**根因**（按 issue #324 定位结论）：任务容器的**可写层（overlay 临时盘）有单容器容量上限**（#324 所涉池约 100GiB；Kubernetes 模板通常不设统一的 `ephemeral-storage` limit），任务内有**持续写操作**且不在中间步骤清理时会写满配额——例如 pytest 的 `model.save_pretrained()` 每个用例落盘数 GB、会话内不清理，累计触顶。在 #324 的池上，`/root/.cache` 除只读挂载子目录外的本体与 `/tmp` 同属容器可写层（不同于 `/__w` 卷），把临时目录从 `/tmp` 换到这些路径并不换文件系统。注意各池挂载布局不同：多数池会把 `/root/.cache` 整体读写挂载到共享 SFS/PVC，此时 `/root/.cache/temp` 落在共享盘上而非容器可写层（可用 `df -h` / `/proc/mounts` 现场核对），写满的是共享盘配额。

**解决**：

1. 先从报错区分是**容器可写层配额（EDQUOT / Errno 122）**还是**共享盘满 / 配额（Errno 28 / ENOSPC）**；
2. 任务内有持续写操作时，在**中间步骤**（每个 step / 每个用例结束）主动清理临时文件，避免反复累计；
3. 若确认目标路径仍在容器可写层（如 #324 池上的 `/root/.cache/temp`），换过去与 `/tmp` 同一文件系统、规避无效；
4. 确需写较大文件：把临时目录指到 pod 内有更大空间的卷（如 `/__w`），并控制总量、用完即清。

> **Ref:**
> [#324](https://github.com/ascend-gha-runners/docs/issues/324)

---

## 平台 / 集群错误（集群侧）

### 节点资源被占用

#### 节点 NPU 被外部进程 / 带外容器占用 { #npu-occupied-by-external }

**现象**：runner 调度上后任务在初始化或运行阶段失败——报 **`dcmi model initialized failed, because the device is used. ret is -8020`**（issue #11 / #47）、**`davinci[davinci0] already in use`**（issue #43）；或测试随机 NPU OOM、启动报显存未释放（issue #101 / #225 / #231）。

**根因**：有人在节点上用裸 docker / 本地进程占用 NPU；device-plugin 的分配账本只跟踪 k8s pod，**对带外占用无感知**，仍把该卡分配给 CI 任务。集群混用 default-scheduler 与 volcano 时也会出现「卡已被占用」（issue #43）。

**解决**：

1. pod 内 `npu-smi` 看不到占用进程时，到宿主机（hostPID + `nsenter -t 1 -m`）查 `/dev/davinci*` 的真实持有者；
2. 清理带外容器 / 进程；
3. 规范机器回收流程（确认无容器残留再交回）；
4. 集群统一使用 volcano 调度器；
5. 测试侧 fail-fast：跑用例前查可用 HBM，低于阈值按「环境问题」报错。

> **Ref:**
> [#11](https://github.com/ascend-gha-runners/docs/issues/11)
> [#43](https://github.com/ascend-gha-runners/docs/issues/43)
> [#47](https://github.com/ascend-gha-runners/docs/issues/47)
> [#225](https://github.com/ascend-gha-runners/docs/issues/225)

### 存储错误

#### 共享盘空间不足 / 锁文件残留 { #shared-storage-lock-and-space }

**现象**：报 **`OSError: [Errno 122] Disk quota exceeded`**（issue #191 / #221）、**`failed to create temp dir ... no space left on device`**（issue #252）；或 **`OSError: [Errno 116] Stale file handle`**（issue #72）、多卡任务永久卡在引擎初始化（FileBaton 残留 lock，日志不再更新，issue #187）。

**根因**：共享盘 / 缓存盘配额或空间打满（新集群未预留模型缓存空间；a5 镜像更大，buildkit 保留阈值不足）；共享存储上「文件存在即锁」机制（torch FileBaton、modelscope filelock）在持锁进程被 SIGKILL 后**残留锁文件**，且无超时 / 无 stale 检测。

**解决**：

1. 区分配额（`Errno 122` / EDQUOT）与磁盘满（`Errno 28` / ENOSPC）；
2. 清理缓存 / 扩容共享盘，新集群提前预留模型缓存空间；
3. 调整 buildkit 保留空间阈值并加磁盘告警；
4. 任务卡死时用 py-spy 抓栈确认是否停在 `torch/utils/file_baton.py` 的 `wait()`，删除残留 lock（`find /root/.cache/torch_extensions -name lock -mmin +60 -delete`）；
5. CI 启动步骤加 stale 锁清理；长期把相关 C++ 扩展预编译进镜像。

> **Ref:**
> [#72](https://github.com/ascend-gha-runners/docs/issues/72)
> [#187](https://github.com/ascend-gha-runners/docs/issues/187)
> [#191](https://github.com/ascend-gha-runners/docs/issues/191)
> [#221](https://github.com/ascend-gha-runners/docs/issues/221)
> [#252](https://github.com/ascend-gha-runners/docs/issues/252)

> 注意：`Errno 122`（EDQUOT）也可能来自**容器可写层（临时盘）配额**写满而非共享盘，判据见[容器可写层（临时盘）配额耗尽](#container-writable-layer-quota)。

#### 共享盘文件锁不可用（NFSv3 NLM 无响应 / ENOLCK） { #nfs-lock-unavailable }

**现象**：有两种表现，都容易被误判成别的故障：

- `uv pip install` / pip 取缓存锁时报错，脚本 `set -e` 直接终止：

  ```text
  error: Could not acquire lock
    cause: Could not acquire lock for `/root/.cache/uv` at `/root/.cache/uv/.lock`
    cause: failed to lock `/root/.cache/uv/.lock`: No locks available (os error 37)
  ```

- 每个 job 的某一步**正好卡满 `timeout-minutes`**（如 600s）后被杀，GitHub 只留一句 `Executing the custom container implementation failed`；此时用例断言其实已经全部 PASSED，不是业务失败。

**根因**：共享缓存盘是静态 NFS 挂载且使用 **NFSv3**，而 NFS 宿主机的 **NLM（nlockmgr）未注册 / rpcbind 登记的端口与 statd 实际监听不一致**。数据读写一切正常（下载 500MB+ 无异常），只有文件锁协议不通。

**解决**：

1. 在 NFS 宿主机上 `rpcinfo -p` 确认 `100021`（nlockmgr）是否存在、端口是否与 statd 一致；
2. 临时规避：该路径改用不带锁的本地缓存，或挂载参数加 `nolock`；
3. 根治：把共享盘挂载切到 **NFSv4.1**，锁由协议内置 state 管理，不再依赖 NLM / rpcbind；
4. 看到"每步都恰好等于 `timeout-minutes`"时，优先怀疑共享盘锁，而不是业务死循环。

> **Ref:**
> [#339](https://github.com/ascend-gha-runners/docs/issues/339)
> [#341](https://github.com/ascend-gha-runners/docs/issues/341)

### 控制面

#### 控制面 API 瞬断（cleanup 阶段 ECONNREFUSED / 403） { #apiserver-transient-window }

**现象**：job 收尾（cleanup）阶段突然失败，日志报 **`FetchError: request to https://<internal-ip>/apis/authorization.k8s.io/v1/selfsubjectaccessreviews failed, reason: connect ECONNREFUSED`**，或同一请求返回 **`403 forbidden`**；**同一时间窗口多个 PR / 仓库一起红**，重跑即过（issue #274）。

**根因**（按 issue #274 定位结论）：托管 apiserver 后端轮换窗口内**转发规则未原子切换** / 新实例 **RBAC 缓存未完成同步**；容器钩子的预检请求「单发无重试」，把秒级抖动放大成 job 失败。

**解决**：

1. 确认是否**同一时间窗口多条 CI 同时失败**、重跑能否通过；
2. 直接 **Re-run failed jobs**；
3. **不要**据此修改 RBAC / ServiceAccount 权限；
4. 反复出现时反馈 CI 侧（钩子预检重试已在推进）。

> **Ref:**
> [#274](https://github.com/ascend-gha-runners/docs/issues/274)

### 节点异常

#### 节点维护后异常（共享盘未挂载 / 白名单缺失） { #node-after-maintenance }

**现象**：节点下电再上电 / 维护后出现两类问题：CI **找不到模型**；恢复挂载后又因**无法访问 `api.github.com`** 而接收不到任务（issue #284）。

**根因**（按 issue #284 定位结论）：维护后**共享盘未重新挂载**；实验室防火墙**白名单未放行** CI 所需域名。

**解决**（按 issue #284 处理过程）：

1. 检查该节点**共享盘是否已挂载**（CI 找不到模型）；
2. 确认节点到 GitHub / 依赖源的**出网白名单**齐全；
3. 恢复挂载、补齐白名单后重跑。

> **Ref:**
> [#284](https://github.com/ascend-gha-runners/docs/issues/284)

#### 节点 DNS 解析异常 / 时钟偏移 { #node-infra-abnormal }

**现象**：runner 日志报 **`Could not resolve host: pipelinesghubeus11.actions.githubusercontent.com`**、**`Socket Error: TryAgain`**（issue #48 / #88），任务持续排队无法执行；或安装阶段报 `No module named 'deep_ep'`（torch_npu 下载失败，issue #49）；或 runner 无法注册、arc 向 GitHub 鉴权失败（issue #99）；或任务内访问集群服务报 `Could not resolve host: rayjob-submitter.ci-system.svc.cluster.local`（issue #270）。

**根因**：节点 **DNS 解析插件异常**，runner pod 无法访问 GitHub 中央服务 / 无法下载依赖；或节点**未配置 NTP**，时钟偏移导致鉴权失败；或**目标集群未部署所需服务 / 服务配置与集群实际不一致**（issue #270：集群缺少 ray 服务；磁盘路径调整后 ray 服务仍指向旧路径，报 `FailedMount ... hostPath type check failed`）。

**解决**：

1. 在 runner pod 内用 `curl -v` / `nslookup` 验证解析，并检查节点时间是否偏移；
2. 若是**服务域名解析失败**：确认目标集群是否部署了所需服务，以及服务配置中的节点路径是否与集群实际一致（issue #270 修正 ray 配置后恢复）；
3. 确认为节点级故障；
4. 置换该节点；
5. 排查修复 DNS 插件 / 配置 NTP。

> **Ref:**
> [#48](https://github.com/ascend-gha-runners/docs/issues/48)
> [#49](https://github.com/ascend-gha-runners/docs/issues/49)
> [#88](https://github.com/ascend-gha-runners/docs/issues/88)
> [#99](https://github.com/ascend-gha-runners/docs/issues/99)
> [#270](https://github.com/ascend-gha-runners/docs/issues/270)

#### 节点硬件故障（NPU 挂死 / NotReady） { #node-hardware-failure }

**现象**：节点**整机硬挂死**、约 5 分钟后被云平台带外强制复位，Pod 被驱逐、CI 任务失败；`NodeNotReady`；reboot 后 NPU PCIe I/O error 仍存在（issue #152）。

**根因**：Ascend NPU 子系统故障（如 310P 上 ACLGraph capture 加重已在异常态的 NPU 负载，触发整机硬挂死）。

**解决**：

1. 从节点日志确认是否为整机硬挂死 + 带外复位；
2. 该节点需**硬件级 NPU 重置**，reboot 通常无效；
3. 检查同集群同类机型是否同样异常；
4. CI 加前置 NPU 健康检查，异常节点跳过或调度到其他节点重跑；
5. 报华为侧排查固件 / 硬件。

> **Ref:**
> [#152](https://github.com/ascend-gha-runners/docs/issues/152)

### 弹性伸缩

#### 弹性扩容失败 / 弹性节点不健康 { #elastic-scale-out-failed }

**现象**：Pod 长时间 Pending，但 Karpenter 不扩容；NodePool 被置 **`NodeRegistrationHealthy=False`** 后不再重试；或报无库存（issue #226）；runner 模板**写死 `nodeName`** 绕过调度器，节点满时 pod 直接 `phase: Failed`（issue #255）。

**根因**：① Karpenter fork 的 unhealthy 标记无自动恢复；② 单机型 + 单可用区子网无容错；③ 计费 / 账号抖动；④ 部署配置写死 `nodeName`。

**解决**：

1. 清除 NodePool 的 `NodeRegistrationHealthy=False`；
2. 机型列表至少 2 种同级规格，NodeClass 多挂可用区子网；
3. 解除 `nodeName` 硬绑定，改 `nodeSelector: kubernetes.io/arch`；
4. 对 `NodeRegistrationHealthy=False` 及 Pending 超时加告警。

> **Ref:**
> [#226](https://github.com/ascend-gha-runners/docs/issues/226)
> [#255](https://github.com/ascend-gha-runners/docs/issues/255)

#### 弹性节点被 drift 驱逐（任务被中断 exit 130） { #karpenter-drift-interruption }

**现象**：任务运行中无预兆被中断，多个 job 同一秒一起 exit **`130`** + **`received a shutdown signal`** + **`custom container implementation failed`**，日志末尾没有用例失败堆栈。

**根因**（按 issue #309 定位结论）：弹性节点（Karpenter）被 drift 判定为 drifted，被直接删除且无替换节点，节点上正在跑的任务被腰斩。

**解决**：

1. 认 exit 130 + shutdown signal 为基础设施打断，非 PR / 用例问题；
2. 直接 Re-run failed jobs；
3. 平台侧已给 runner 加 anti-drift 标注防止误删；反复出现再反馈基础设施方。

> **Ref:**
> [#309](https://github.com/ascend-gha-runners/docs/issues/309)

### Runner 管理

#### Runner 名额被残留 EphemeralRunner 占用 { #ephemeralrunner-stuck }

**现象**：任务长时间 **`Waiting for a runner to pick up this job`**，runner set 无空闲 slot；`kubectl get ephemeralrunner` 可见 job 已结束的 EphemeralRunner 仍卡在 **`Running`**；带 `TooManyPodFailures` 的失败 ER 不被清理（issue #15 / #39 / #41 / #53 / #54 / #56 / #88）。

**根因**（按 issue #53 定位结论）：ARC 上游 #4148——node drain / pod 终止后 GitHub 侧 runner 已消失，但 K8s 中 EphemeralRunner 卡 `Running`，**占满并发名额**形成调度堵塞；引入 Liqo 虚拟节点后复发更频繁。

**解决**：

1. 查 EphemeralRunner 是否有残留 `Running`，手动删除僵尸 ER 恢复；
2. 升级 ARC 至 **0.13.1** 及以上；
3. 加 EphemeralRunner 超时 12h 告警；
4. 用定时脚本清理未正常退出的 runner。

> **Ref:**
> [#53](https://github.com/ascend-gha-runners/docs/issues/53)
> [#56](https://github.com/ascend-gha-runners/docs/issues/56)

#### Runner 版本过旧（GitHub 提升最低版本） { #runner-version-eol }

**现象**：GitHub 公告提升 self-hosted runner 最低版本后，runner **无法注册 / workflow 不启动**（issue #61 / #116）。

**根因**：GitHub Actions 提升最低 runner 版本（如 2.329.0、2.333.0），平台侧 runner 镜像版本过旧。

**解决**：

1. 跟踪 GitHub changelog 的最低 runner 版本要求；
2. 在 GitHub 更新前替换 / 升级所有 runner 版本；
3. 建立定期升级机制。

> **Ref:**
> [#61](https://github.com/ascend-gha-runners/docs/issues/61)
> [#116](https://github.com/ascend-gha-runners/docs/issues/116)

### 联邦调度

#### 联邦调度异常（任务堆到单一集群 / 成员闲置） { #fedsched-break-glass }

**现象**：A3 系列联邦（a3-800i / a3-n / a3-560t）的 ARC runner pod **全部堆到 cn12-001，mind-third-ci 零接单**；cn12 上大量 runner Pending（`0/47 nodes are available: No node has enough available NPU slots`），CI 排队，而 mind / aiframework 闲置；成员集群 Ready、无 taint（issue #365）。

**根因**：a3-560t dispatcher 挂死（`tick failed ... err="live: incomplete logical reservation recovery scope"`），watchdog 拉起 break-glass 原生 `karmada-scheduler-arc`；该兜底调度器无 estimator，按成员静态总容量整包投放，必然选择最大集群 cn12，并持续在「原生调度器 vs dispatcher」抢单中把其它健康联邦的新 RB 也绑走。

**解决**：

1. 确认是否多个联邦 Pod 集中单集群、其它成员空转（平台侧调度事件）；
2. 反馈 CI 侧处理挂死 dispatcher / 清理被误绑到 cn12 且 Pending 的 RB；dispatcher 恢复后 watchdog 会自动缩回 `karmada-scheduler-arc`；
3. 恢复后重跑；平台侧后续改进 break-glass 放置策略与 watchdog 触发粒度。

> **Ref:**
> [#365](https://github.com/ascend-gha-runners/docs/issues/365)

#### 排队很久但部分节点 NPU 空闲（双调度器预留冲突 / LWS PodGroup） { #dual-scheduler-reservation }

**现象**：sh-001 A5 8 卡作业排队 5.5–9 小时，同期 2 台节点 NPU 请求持续为 0、节点 Ready 无污点、allocatable NPU=8；pending 卡数长期 28–34；同期存在 LWS 多机任务及未消散的 PodGroup（issue #403 / #402）。

**根因**：集群同时使用 **volcano**（workflow 调度，LWS 创建的 PodGroup 由 gang 插件预留 2 台 950DT 整机）与 **npu-scheduler**（runner 与 LWS pod 预留卡），两者互不感知；LWS 多机任务卡住后 PodGroup 不消散、持续在 volcano 侧预留整机，npu-scheduler 侧又被 runner 预留，形成循环，直到多机任务超时结束。

**解决**：

1. 确认是否存在未消散的 LWS PodGroup 与空闲节点并存；
2. 等待多机任务超时 / 结束或人工清理后可恢复；
3. 反馈平台侧推动 LWS 取消 PodGroup 调度或做双调度器资源打通（当前无彻底方案，机器少 + 多机任务排队长会放大）。

> **Ref:**
> [#403](https://github.com/ascend-gha-runners/docs/issues/403)
> [#402](https://github.com/ascend-gha-runners/docs/issues/402)

### 镜像代理

#### listener 批量 ImagePullBackOff（镜像代理故障） { #arc-listener-image-pull }

**现象**：同一集群多个 runner 标签持续 queued，`arc-systems` 下最多 87 个 listener Pod ImagePullBackOff；报 `unexpected status from HEAD request to .../gha-runner-scale-set-controller/manifests/0.14.2: 502 Bad Gateway`（issue #396）。

**根因**：镜像代理 `ghcr.nju.edu.cn` 返回 502，新节点无 listener 镜像缓存，controller 重建后新 listener 全部拉取失败，CPU / NPU 池失去接单能力；故障发生时该集群 controller 仍使用 chart 默认的 nju 镜像、没有 SWR 兜底（当前 `manifests/arc-controller-0.14.2/values.yaml` 已改为 SWR 多架构镜像，listener 镜像由 controller 继承）。

**解决**：

1. 检查 listener Pod 是否为 ImagePullBackOff 及镜像源错误；
2. 属平台侧故障：现网标准 chart values 已切 SWR 多架构镜像；若仍在拉 nju 镜像，检查集群是否有历史/自定义 values 覆盖镜像并反馈 CI 侧清理，等待恢复；
3. 恢复后重跑。

> **Ref:**
> [#396](https://github.com/ascend-gha-runners/docs/issues/396)

### 控制面

#### EphemeralRunner 已 Running 但无 Pod（准入 Webhook 后端不可用） { #admission-webhook-unavailable }

**现象**：任务持续 queued；带 `liqo.io/scheduling-enabled=true` 的命名空间全集群 0 个 Pod，但 ARC 侧 EphemeralRunner CR 已是 `phase=Running`、`ready=true`；admission 报：

```text
failed calling webhook "pod.mutate.liqo.io": failed to call webhook:
Post "https://liqo-webhook.liqo.svc:9443/mutate-core-v1-pod?timeout=10s":
dial tcp <clusterIP>:9443: connect: connection refused
```

同时 liqo 全栈 5 个 Deployment 镜像 ImagePullBackOff（issue #398）。

**根因**：`ghcr.nju.edu.cn` 镜像代理故障导致 liqo 全栈组件拉取失败、`liqo-webhook` 无 Ready 端点；`pod.mutate.liqo.io` 为 `failurePolicy: Fail`，阻断受影响命名空间的所有 Pod 创建，ARC 建不出 runner Pod；EphemeralRunner 卡 Running 只是连带症状。

**解决**：

1. 查 EphemeralRunner CR 与 Pod 数量是否不一致，以及 admission webhook 报错；
2. 属平台侧故障：反馈 CI 侧把镜像源切到 SWR / 官方源，并给 webhook 增加 `failurePolicy: Ignore` 兜底；
3. 恢复后 ARC 会自动补 Pod，无需手工删 CR；重跑验证。

> **Ref:**
> [#398](https://github.com/ascend-gha-runners/docs/issues/398)

### 节点异常（补充）

#### Pod 长期 Terminating（驱动 D 状态 / cgroup 删除失败） { #pod-terminating-dstate }

**现象**：job 结束后 Pod 一直停在 `Terminating` 6–10 小时；kubelet 每 ~10s 重试 `failed to delete cgroup paths ... device or resource busy`；旧 Pod 占用的 NPU 不释放，替换 Pod 一直 Pending；`/proc/<pid>/stack` 显示进程处于 D 状态卡在 `__synchronize_srcu`（Ascend 驱动退出路径）（issue #408）。

**根因**（按 issue #408 结论）：job 运行超过 6h 被 cancel，日志收集收尾窗口仅 5 分钟且前后限制严格；日志文件很大时 5 分钟内收不完，导致 delete 没有真正执行，形成孤儿资源；驱动退出路径卡死使 cgroup 无法删除，节点需重启恢复。业务侧已规避，根治需业务方修改回收策略。

**解决**：

1. 确认 Pod Terminating 时长与 kubelet cgroup 删除报错；
2. 反馈业务方调整日志收集 / 回收策略（避免大日志在 5 分钟收尾窗口内收不完）；
3. 节点需重启恢复（force delete 只删 API 对象，不释放 NPU）；
4. 平台侧补充 Terminating 异常监控。

> **Ref:**
> [#408](https://github.com/ascend-gha-runners/docs/issues/408)

---

## 支持

遇到本页未收录的问题，请[发起 discussion](https://github.com/ascend-gha-runners/docs/discussions) 或联系基础设施团队。

---

**Document version:** v2.7
**Last updated:** 2026-12-21
