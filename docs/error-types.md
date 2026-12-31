# Job Failure Reference

This page catalogs known job failure scenarios observed across the runner pod lifecycle, with verified GitHub Actions run examples for each case. Use it for troubleshooting or to understand expected behavior.

Expected pod state transitions for a successful run: **Pending → Running → Succeeded** (terminal — pod is then removed)

<!-- ERROR_SUMMARY_TABLE_START -->
| Phase | Category | Error |
| :--- | :--- | :--- |
| — | — | [Normal Flow](#normal-flow) |
| Pending | Image | [InvalidImageName](#invalidimagename) |
| Pending | Image | [ErrImagePull](#errimagepull) |
| Pending | Image | [ErrImagePull: 401 after registry change](#errimagepull-401-unauthorized-after-registry-change) |
| Pending | Image | [Image not synced to SWR (not found)](#image-not-synced-to-swr) |
| Pending | Image | [Image pull failed: registry TLS certificate expired](#image-pull-cert-expired) |
| Pending | Image | [Image pull slow (Initialize containers stuck)](#image-pull-slow) |
| Pending | Image | [Image pull failed: node cannot reach docker.io](#image-pull-no-docker-io) |
| Pending | Scheduling | [Pod evicted for ephemeral-storage](#ephemeral-storage-evicted) |
| Pending | Container Creation | [Secret / ConfigMap config error](#createcontainerconfigerror) |
| Pending | Container Creation | [Container dies immediately (postStart hook exit 137)](#poststart-exit-137) |
| Pending | Container Creation | [novolume mode failures / extra time](#novolume-hook-failures) |
| Pending | Scheduling | [FailedScheduling (nodeSelector)](#failedscheduling-nodeselector) |
| Pending | Scheduling | [FailedScheduling (resource limit)](#failedscheduling-resource-limit) |
| Pending | Scheduling | [FailedBinding](#failedbinding) |
| Pending | Scheduling | [Scheduled onto an arch-mismatched node](#arch-mismatch) |
| Pending | Virtual Node Offloading | [Liqo namespace not offloaded (task stuck)](#liqo-offloading-backoff) |
| Running | Container Runtime | [Container crash](#container-crash) |
| Running | Container Runtime | [OOMKilled](#oomkilled) |
| Running | Container Runtime | [Host memory exhausted (207001)](#host-memory-oom) |
| Running | Container Runtime | [/dev/shm exhausted](#dev-shm-oom) |
| Running | Workflow | [UserScriptError](#userscripterror) |
| Running | Workflow | [kubeconfig / secret points to the wrong cluster](#kubeconfig-wrong-cluster) |
| Running | Workflow | [Artifact / log upload failed (whitelist)](#upload-artifact-whitelist) |
| Running | Workflow | [Install / build OOM (parallelism too high)](#compile-oom-threads) |
| Running | Workflow | [Dependency cache errors (pypi / rust)](#dependency-cache-error) |
| Running | Workflow | [Abnormally slow steps (model load / checkout)](#ci-slow) |
| Running | Workflow | [checkout / submodule fetch failed (stream break early EOF / DNS resolution)](#checkout-submodule-fetch-failed) |
| Running | Workflow | [Dependency artifact 404 (upstream release asset removed)](#dependency-artifact-404) |
| Running | Workflow | [pip cached wheel file missing (concurrent writes to shared disk)](#pip-cache-wheel-missing) |
| Running | Task Hang | [Task hang / timeout (engine process stuck)](#vllm-v1-streaming-hang) |
| Running | Build | [BuildKit cache corrupt (parent snapshot not found)](#buildkit-cache-corrupt) |
| Running | Build | [buildkitd evicted by disk pressure (graceful_stop)](#buildkitd-evicted-graceful-stop) |
| Running | Communication | [HCCL Port Already Bound](#hccl-port-already-bound) |
| Running | Communication | [HCCL init failed (950PR missing /etc/hccl_rootinfo.json)](#hccl-rootinfo-missing) |
| Running | Communication | [KV transfer endpoint mismatch (HIXL EndpointMatcher)](#hixl-endpoint-matcher) |
| Running | Environment | [Model Cache Missing / Incomplete](#incomplete-model-snapshot) |
| Running | Environment | [NPU card-count convention mismatch (dual-chip package)](#npu-card-count-convention) |
| Running | Operator | [NPU operator / kernel error (EZ3002 / 500002)](#npu-operator-kernel-error) |
| Running | Storage | [Container writable layer (temp disk) quota exhausted](#container-writable-layer-quota) |
| Platform | Node Resource | [Node NPU occupied by an out-of-band process / container](#npu-occupied-by-external) |
| Platform | Storage | [Shared disk full / stale lock file](#shared-storage-lock-and-space) |
| Platform | Storage | [Shared disk file locks unavailable (NFSv3 NLM down / ENOLCK)](#nfs-lock-unavailable) |
| Platform | Node | [Node abnormal after maintenance (shared disk not mounted / whitelist missing)](#node-after-maintenance) |
| Platform | Control Plane | [Control plane API transient outage (ECONNREFUSED / 403 during cleanup)](#apiserver-transient-window) |
| Platform | Node | [Node DNS failure / clock skew](#node-infra-abnormal) |
| Platform | Node | [Node hardware failure (NPU hang / NotReady)](#node-hardware-failure) |
| Platform | Autoscaling | [Scale-out failure / unhealthy elastic node](#elastic-scale-out-failed) |
| Platform | Autoscaling | [Elastic node drift-evicted (exit 130)](#karpenter-drift-interruption) |
| Platform | Runner | [Runner slots held by stuck EphemeralRunners](#ephemeralrunner-stuck) |
| Platform | Runner | [Runner version too old (GitHub minimum bumped)](#runner-version-eol) |
| Platform | Scheduling | [Federated scheduling anomaly (pods piled on one cluster / members idle)](#fedsched-break-glass) |
| Platform | Scheduling | [Long queue with idle NPU nodes (dual-scheduler reservation conflict)](#dual-scheduler-reservation) |
| Platform | Image | [Listeners ImagePullBackOff at scale (registry proxy failure)](#arc-listener-image-pull) |
| Platform | Control Plane | [EphemeralRunner Running but no Pod (admission webhook backend unavailable)](#admission-webhook-unavailable) |
| Platform | Node | [Pod stuck Terminating (driver D state / cgroup deletion failure)](#pod-terminating-dstate) |
<!-- ERROR_SUMMARY_TABLE_END -->

---

## Normal Flow

Manually trigger the correct workflow with a valid, pullable image. Pod transitions: Pending → Running → Succeeded.

![Successful run showing pod transitions from Pending to Running to Succeeded](assets/error-types/normal-flow.png)

> **Ref:**
> [linux-aarch64-test-hook · ascend-gha-runners/add-node-check@22e524c](https://github.com/ascend-gha-runners/add-node-check/actions/runs/28346510462)

---

## Pending Phase

### Image Errors

#### InvalidImageName

Invalid image name format.

![Pod stuck in Pending with InvalidImageName reason in GitHub Actions log](assets/error-types/invalid-image-name.png)

> **Ref:**
> [linux-aarch64-test-hook_invalid-image-name · ascend-gha-runners/add-node-check@22e524c](https://github.com/ascend-gha-runners/add-node-check/actions/runs/29319721644)

#### ErrImagePull

Image does not exist.

![Pod stuck in Pending with ErrImagePull and ImagePullBackOff in GitHub Actions log](assets/error-types/err-image-pull.png)

> **Ref:**
> [linux-aarch64-test-hook_err-image-pull · ascend-gha-runners/add-node-check@22e524c](https://github.com/ascend-gha-runners/add-node-check/actions/runs/29319718531)

#### ErrImagePull: 401 Unauthorized After Registry Change

Image pulls fail with `401 Unauthorized` after the registry address was changed (e.g., `swr.<region-a>` → `swr.<region-b>`) — the runner's existing secret has no pull permission for the new registry. Before switching registries, confirm with the infrastructure team whether the new registry is public or credentials exist, or make the image public.

> **Ref:**
> [#250](https://github.com/ascend-gha-runners/docs/issues/250)

#### Image not synced to SWR (not found) { #image-not-synced-to-swr }

Build / image pull fails with `failed to resolve source metadata ... not found` (issue #223). After the upstream image source changed (e.g., `quay.io/ascend` → `quay.io/atlas-ci`), the SWR redirect repository address was not updated. Check the source→SWR mapping in sync-tools `image-sync.json`, update the SWR redirect address accordingly, then re-run.

> **Ref:**
> [#223](https://github.com/ascend-gha-runners/docs/issues/223)

#### Image pull failed: registry TLS certificate expired { #image-pull-cert-expired }

Many clusters and runner sets fail with `ImagePullBackOff` / `ErrImagePull` in the same time window, the "Initialize containers" step fails and every later step is skipped, and the kubelet event carries the decisive line `Get "https://swr.<region>.myhuaweicloud.com/v2/": x509: certificate has expired or is not yet valid` (issue #334). The registry endpoint's server-side TLS certificate expired and the cloud-side reissue lagged; workflow, image content and runner are all fine. Confirm the `x509` line in kubelet events first (do not suspect the image name or pull credentials), check whether the failure is cross-cluster and cross-tenant at once (a platform-level event), then **Re-run failed jobs** after the certificate is renewed — no configuration change is needed. If a run mixes certificate failures with genuine test failures, separate them by message and only re-run the former.

> Follow-up (#334): the cloud side finished remediation on 11-11 and added certificate-expiry monitoring; the retrospective found that the existing expiry sweep did not cover SWR domains, so mirror registry domains must be added to the sweep list.

> **Ref:**
> [#334](https://github.com/ascend-gha-runners/docs/issues/334)

#### Image pull slow (Initialize containers stuck) { #image-pull-slow }

The pod sits at **Initialize containers** for a long time: the image has no cache on a node of the target architecture and pulls very slowly (issue #271); sometimes container initialization simply hangs (issue #121). There are two more "stuck but not slow-to-download" forms (issue #308): ① containerd 1.6 deadlocks when multiple pods on one node concurrently pull the same image — the local copy is already complete with **zero traffic** and no `ErrImagePull`/`BackOff` event, and it recovers instantly after restarting containerd; ② kubelet's `serializeImagePulls` serializes image pulls node-wide, so one slow image at the head of the queue stalls even locally-present images. The image address is not cached on the CI side (e.g., a direct `ghcr.io` pull), containerd 1.6 has a concurrent-pull deadlock defect, and kubelet's `serializeImagePulls` is enabled by default. First tell the three states apart — "slow download / fetch deadlock / kubelet queueing" (check whether containerd received a PullImage, registry connection count, and ingest-dir growth rate). For slow downloads, switch to a domestic accelerator mirror (e.g., `ghcr.nju.edu.cn`) or ask the CI side to sync the image to the SWR mirror; for a fetch deadlock, restart containerd on that node; for kubelet head-of-line blocking, set `serializeImagePulls: false` explicitly; then re-run.

> **Ref:**
> [#271](https://github.com/ascend-gha-runners/docs/issues/271)
> [#121](https://github.com/ascend-gha-runners/docs/issues/121)
> [#308](https://github.com/ascend-gha-runners/docs/issues/308)

#### Image pull failed: node cannot reach docker.io { #image-pull-no-docker-io }

A federated-pool label (e.g. `linux-aarch64-a2-swift-fed-1`) lands on wlcb-001 and keeps failing with `Back-off pulling image "ascendai/cann:..."` / `ImagePullBackOff (failed for 300s, exceeding the 300s grace period)`; the pod stays Pending for 5m32s and exits 1. The same image succeeds on hk-001 (`linux-aarch64-a2-1`) in the same day (issue #349). The wlcb-001 node cannot reach docker.io (direct TLS handshake reset, cluster squid timeout) while hk-001 can; federated members have inconsistent registry egress. With `imagePullPolicy: Always` pre-pulling on the node does not help. Confirm the failure only hits some members, switch the workflow image to the **same SWR copy** (same digest, e.g. `swr.<region>.myhuaweicloud.com/<namespace>/cann:...`), then re-run; long-term the platform side should unify federated-member registry egress.

> **Ref:**
> [#349](https://github.com/ascend-gha-runners/docs/issues/349)

#### Pod evicted for ephemeral-storage { #ephemeral-storage-evicted }

Workflow pods of the cn12-001 `linux-*-cpu-4` image-build pool are repeatedly **Evicted** by kubelet during `Initialize containers`, before any job work starts; the event reports `The node was low on resource: ephemeral-storage` (issue #373). The node's 98Gi disk hosts both kubelet nodefs and the containerd image store, and the schedulable bookkeeping does not subtract on-disk image layers; stacking several build pods on one hot node crosses the eviction threshold (9.79Gi) while GC cannot free images still in use. Check the pod event for Evicted + ephemeral-storage, **Re-run failed jobs**, and report repeated occurrences to the CI side (mitigated by expanding the disk 98G→197G, soft spreading build pools, adding a 30Gi ephemeral-storage request, and adding disk alerts).

> **Ref:**
> [#373](https://github.com/ascend-gha-runners/docs/issues/373)

### Container Creation Errors

#### Secret / ConfigMap config error (CreateContainerConfigError / MountVolume.SetUp failed) { #createcontainerconfigerror }

Two forms: the pod is stuck at **Pending** with **`CreateContainerConfigError`** (referencing a non-existent Secret); or the runner pod is stuck at **`ContainerCreating`** with a kubelet event **`MountVolume.SetUp failed for volume ...: configmap ... not found`** (a required ConfigMap is missing, issue #313). The workflow references a non-existent Secret, or a ConfigMap the pod depends on (e.g. a pod template config) was deleted by mistake (a borrowed reference was removed while cleaning up old label config). Check the Secret name and confirm it exists in the right namespace; for **`configmap ... not found`**, ask the infrastructure team to restore the deleted ConfigMap and re-run (#313).

![Pod stuck in Pending with CreateContainerConfigError due to missing Secret](assets/error-types/create-container-config-error.png)

> **Ref:**
> [linux-aarch64-test-hook · ascend-gha-runners/add-node-check@22e524c](https://github.com/ascend-gha-runners/add-node-check/actions/runs/28346768522)
> [#313](https://github.com/ascend-gha-runners/docs/issues/313)

#### Container dies immediately (postStart hook exit 137) { #poststart-exit-137 }

The workflow pod dies on startup with `container "job": Error (exit code 137)` — the "Likely OOM" hint is misleading — while kubelet logs `Failed to execute PostStartHook: ... failed to drain exec process io in 2s` (issue #257). The image's `/bin/sh` is **dash**, and `npu-smi info &> /dev/null` in the hook uses the **bash** `&>` operator; dash parses it as "run in background" instead of a redirection, so `npu-smi` inherits the exec stdout/stderr pipe. containerd has a hard-coded 2s drain timeout, so the hook is judged failed and kubelet SIGKILLs the container (hence exit 137, not OOM). Fix: use the POSIX form `> /dev/null 2>&1`, avoid background / long-running processes in postStart, and move the NPU readiness wait out of postStart into the test setup script.

> **Ref:**
> [#257](https://github.com/ascend-gha-runners/docs/issues/257)

#### novolume mode failures / extra time { #novolume-hook-failures }

Several symptoms appear under novolume mode: the copy + hash check after each checkout step fails and retries repeatedly (PostCheckout takes ~11min, issue #144); a `uses:` local / composite action can't find its script inside the container (`can't open file ... No such file or directory`, issue #146); Initialize containers fails (ARC 0.13.0 + novolume, issue #42 / #44); and each step takes ~30s extra (upstream runner-container-hooks#274, issue #66). Root cause is upstream runner-container-hooks novolume defects — the Job Pod volume path is `/__w` while the runner side uses `/home/runner/_work`; `runScriptStep` doesn't sync `_actions/`; `execCpFromPod`'s tar extract doesn't clear the target dir and the status callback resolves too early, so hash validation always fails. Rewrite `uses:` steps as `run:`, remove redundant setup steps, and upgrade ARC / runner-container-hooks to a version containing the fix.

> **Ref:**
> [#42](https://github.com/ascend-gha-runners/docs/issues/42)
> [#44](https://github.com/ascend-gha-runners/docs/issues/44)
> [#144](https://github.com/ascend-gha-runners/docs/issues/144)
> [#146](https://github.com/ascend-gha-runners/docs/issues/146)

### Scheduling Errors

#### FailedScheduling (nodeSelector)

`nodeSelector` mismatch — no node satisfies the label constraints.

![Pod stuck in Pending with FailedScheduling due to nodeSelector mismatch](assets/error-types/failed-scheduling-node-selector.png)

> **Ref:**
> [linux-aarch64-test-hook · ascend-gha-runners/add-node-check@b4b3d9d](https://github.com/ascend-gha-runners/add-node-check/actions/runs/29317874137)

#### FailedScheduling (resource limit) { #failedscheduling-resource-limit }

Resource request exceeds node limit (422 scenario); or the pod is rejected outright by the node (`OutOfcpu`): `Pod was rejected: Node didn't have enough resource: cpu, requested: 8000, used: 29895, capacity: 31850` (issue #248). The requested NPU cards / resources exceed the node limit for that label, or the node's CPU is already saturated by other workloads so the new pod's CPU request can't be met (issue #248). Lower the requested cards / resources or switch to a larger label; for `OutOfcpu`, wait for the node to free up or use another label; check labels and machine specs in [Cluster](/docs/Cluster/).

![Pod stuck in Pending with FailedScheduling due to resource request exceeding node limit](assets/error-types/failed-scheduling-resource.png)

> **Ref:**
> [linux-aarch64-test-hook · ascend-gha-runners/add-node-check@b4b3d9d](https://github.com/ascend-gha-runners/add-node-check/actions/runs/29317502668)
> [#248](https://github.com/ascend-gha-runners/docs/issues/248)

#### FailedBinding

PVC does not exist.

![Pod stuck in Pending with FailedBinding due to missing PVC](assets/error-types/failed-binding-pvc.png)

> **Ref:**
> [linux-aarch64-test-hook · ascend-gha-runners/add-node-check@b4b3d9d](https://github.com/ascend-gha-runners/add-node-check/actions/runs/29318217127)

#### Scheduled onto an arch-mismatched node { #arch-mismatch }

The workflow pod fails to init / run — a lint job reports `ModuleNotFoundError: No module named 'rpds.rpds'` (dependency unavailable on aarch64, issue #40 / #46), or an arm image can't initialize on an amd64 CPU runner (issue #50). The workflow pod isn't restricted to a node, so a CPU / lint job lands on an NPU (aarch64) node, or the image architecture doesn't match the node. Confirm the node architecture the job actually landed on, pin CPU / lint jobs to a matching **amd64 label + nodeSelector**, and use an image with a matching architecture.

> **Ref:**
> [#40](https://github.com/ascend-gha-runners/docs/issues/40)
> [#46](https://github.com/ascend-gha-runners/docs/issues/46)
> [#50](https://github.com/ascend-gha-runners/docs/issues/50)

### Virtual Node Offloading Errors

#### Liqo namespace not offloaded (task stuck) { #liqo-offloading-backoff }

Task stays **Waiting**, the runner pod is in **`OffloadingBackOff`** and never starts on the target remote cluster; NamespaceOffloading stays in **`CreationLoopBackOff`** (issue #205). A pre-existing namespace on the remote cluster lacks the Liqo takeover markers, so Liqo refuses to reflect pods (`ReflectionDisabled`). Add the same markers used by other clusters (`label liqo.io/remote-cluster-id`, annotations `liqo.io/managed-by-namespace-map` / `liqo.io/original-name`) — non-destructive, no changes to PVC/SA/namespace content — then it recovers; pin the markers into the deployment repo kustomization to avoid drift.

> **Ref:**
> [#205](https://github.com/ascend-gha-runners/docs/issues/205)

---

## Running Phase

### Container Runtime Errors

#### Container crash

Exit non-zero — container exits immediately after start.

![GitHub Actions log showing container exiting with non-zero exit code immediately after start](assets/error-types/container-crash-exit.png)

> **Ref:**
> [linux-aarch64-test-hook · ascend-gha-runners/add-node-check@b4b3d9d](https://github.com/ascend-gha-runners/add-node-check/actions/runs/28562662088)

#### OOMKilled

Out of memory — container killed by the kernel OOM killer.

![GitHub Actions log showing container terminated with OOMKilled status](assets/error-types/oomkilled.png)

> **Ref:**
> [linux-aarch64-test-hook · ascend-gha-runners/add-node-check@b4b3d9d](https://github.com/ascend-gha-runners/add-node-check/actions/runs/28570845291)

#### Host memory exhausted (aclrtMallocHostWithCfg 207001) { #host-memory-oom }

The process exits in the Running phase with `torch.OutOfMemoryError: allocate_host_memory_slowpath`, backed by `aclrtMallocHostWithCfg ... error code is 207001` and `Memory_Allocation_Failure(EL0004)` (issues #264 / #272). This is **not** Kubernetes `OOMKilled` (the container limit was not exceeded) — the **node's host memory** is insufficient. The same error code also has a **false-alarm** form (issue #300): the node still has plenty of reclaimable memory, and `devmm` treats `get_user_pages_fast` returning 0 pages as fatal. There are three root causes, judged separately: (a) **genuine exhaustion** — the test case's host-side allocation (pinned memory, KV cache, etc.) exceeds available node memory: #272 had high concurrency and an oversized hicache size, #264 was an under-resourced a2b3-8 node; (b) **leftover pinned pages** (#276) — verl with CPU offload + pin fails while non-pinned cases in the same runner group pass, because pinned pages left by earlier tasks on the host were never released; (c) **driver false alarm** (#300, still open) — 600–720s stress runs (12 threads of `aclrtMallocHost` + pin loops + dirtying 8GB of anonymous pages) produced **zero failures** and no new `dmesg` devmm counts, so not every occurrence is real exhaustion. First tell host memory (207001) apart from container `OOMKilled`; reduce the test case's concurrency / hicache size (#272 was fixed this way); if resources are still short, use a larger label (#264 switched to a3-800i-8 and raised the memory limit); add a **host-memory cleanup** step before container creation (#276 fixed it in practice, PR ascend-ci-deployment#2442 — harmless when a 16-card job owns the whole node); if reclaimable memory is plentiful and `dmesg` shows no new devmm counts, treat it as a **driver false alarm** (#300) and stop raising memory limits — hand the node, job links and devmm counts to the infrastructure side for joint driver/application triage; then re-run.

> **Ref:**
> [#264](https://github.com/ascend-gha-runners/docs/issues/264)
> [#272](https://github.com/ascend-gha-runners/docs/issues/272)
> [#276](https://github.com/ascend-gha-runners/docs/issues/276)
> [#300](https://github.com/ascend-gha-runners/docs/issues/300)

#### /dev/shm exhausted { #dev-shm-oom }

Multimodal test cases (e.g., qwen2.5-VL) hit `/dev/shm` OOM on small-card runners (e.g., 2 cards) and only pass on a larger flavor (issue #27). The runner pod's `/dev/shm` is too small by default. The platform has raised it to 1Gi; if still insufficient, use a label with a larger `/dev/shm` or reduce the test case's concurrency / memory usage.

> **Ref:**
> [#27](https://github.com/ascend-gha-runners/docs/issues/27)

### Workflow Errors

#### UserScriptError

User script step exited with non-zero code. K8s pod reason: `Error`. Unlike container crash, the runner container started successfully and workflow steps executed — the failure is in the script logic itself.

![GitHub Actions log showing user script failure with non-zero exit code](assets/error-types/user-script-error.png)

> **Ref:**
> [linux-aarch64-test-hook_user-script-error · ascend-gha-runners/add-node-check@3cd45c8](https://github.com/ascend-gha-runners/add-node-check/actions/runs/29319724802)

#### kubeconfig / secret points to the wrong cluster { #kubeconfig-wrong-cluster }

kubectl / the client inside the task can't reach the API: `dial tcp <internal-ip>:5443: i/o timeout`, `Unable to connect to the server` (issue #293). The **kubeconfig in the repository secret points to a non-target cluster** (in this case the Hong Kong cluster) — a user-side configuration error. Check whether the kubeconfig's `server` address in the secret is the target cluster; obtain the correct kubeconfig for the target cluster from the infrastructure team (prefer the **internal server address**); update the secret and re-run (#293 passed after the update).

> **Ref:**
> [#293](https://github.com/ascend-gha-runners/docs/issues/293)

#### Artifact / log upload failed (whitelist) { #upload-artifact-whitelist }

Artifact / log upload reports `Upload progress stalled`, then the container hook fails (`Executing the custom container implementation failed`, exit code 1) (issue #197). The upload target URL was not added to the network whitelist. Ask the infrastructure team to whitelist the target domain (one-off, persists afterwards), then re-run.

> **Ref:**
> [#197](https://github.com/ascend-gha-runners/docs/issues/197)

#### Install / build OOM (parallelism too high) { #compile-oom-threads }

During source compile / install, processes are killed en masse and installation fails (suspected OOM, issue #112); after switching the runner label the card count is parsed incorrectly (e.g. `a3-800i` greedily parsed as `800`, issue #247). The build script derives the thread count from a **wrong core count** (the real per-card CPU is 23, but the script computes 192 and runs at 192×2 concurrency), exceeding what the node can bear; the card-count regex matches greedily. Set the compile thread count **explicitly** in the CI environment variables instead of relying on the script's auto-computation; fix the regex that parses the card count from the label (e.g. `s/.*a3-(800i-)?([0-9]+).*/\2/`); and set parallelism according to the node's real CPU.

> **Ref:**
> [#112](https://github.com/ascend-gha-runners/docs/issues/112)
> [#247](https://github.com/ascend-gha-runners/docs/issues/247)

#### Dependency cache errors (pypi / rust) { #dependency-cache-error }

Installing dependencies reports **`read timeout`**, **`Download failed because not enough bytes were received`**, or **`HTTP status server error (503)`** (issues #32 / #98 / #113 / #117); or dependency download takes over 2h (rust dependencies going to the official source, issue #89); or a package **hash mismatch**: `THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE` (issue #208); or cargo fails pulling crates.io through the proxy with a timeout (issue #274). The pypi cache service (nginx) upstreams to Huawei Cloud — when sync is delayed or rate-limited the cache itself can't get packages; ordinary cache MISSes go back to Huawei Cloud and fall back to `pypi.org` / `files.pythonhosted.org` only on upstream 404, not on every MISS; keepalive and `proxy_read_timeout` are misconfigured; and rust-like dependencies bypass the cache and the domestic network can't reach the official source. A hash mismatch usually means the **mirror site hasn't synced** or the **cache service version is old** (issue #208 traced it to the download-r2 mirror not being synced and an outdated nginx); a second class of hash failure is unrelated to how fresh the cached metadata is (issue #317): the cache served a **gzip variant** to a pip client that only asked for `identity`, so the metadata itself was new — the tell is different representations of the same URL in the cache's access log; fixed by PR ascend-ci-deployment#**2417** at the **Squid** layer (`acl pip_metadata urlpath_regex -i ...` plus `cache deny pip_metadata` / `collapsed_forwarding_access deny pip_metadata`, not nginx `dstdomain`). PR #2375 was a separate `hc_repo` mutable-metadata TTL / `cache deny` incident (origin of the comment that squid 7 `dstdomain` does not support `-i`); do not confuse the two; crates.io proxy timeouts are a **proxy stability** issue (issue #274). Determine whether the error comes from the nginx cache service itself or from the official source reached via 404 fallback; for a **hash mismatch** first tell "metadata not synced" from "wrong variant" per #317, then ask the CI side to refresh the mirror / update the cache service (or fix the cache's variant handling) and **don't keep retrying** (issues #208 / #317); for **cargo / crates.io timeouts** re-run failed jobs first and report repeated timeouts to the CI side (issue #274); tune the cache service (disable keepalive, raise `proxy_read_timeout`, shorten lock lifetime); switch the forwarding mirror to a CDN-accelerated domain; and point community dependencies (e.g. rust) at a domestic mirror.

> **Ref:**
> [#32](https://github.com/ascend-gha-runners/docs/issues/32)
> [#89](https://github.com/ascend-gha-runners/docs/issues/89)
> [#98](https://github.com/ascend-gha-runners/docs/issues/98)
> [#113](https://github.com/ascend-gha-runners/docs/issues/113)
> [#117](https://github.com/ascend-gha-runners/docs/issues/117)
> [#208](https://github.com/ascend-gha-runners/docs/issues/208)
> [#274](https://github.com/ascend-gha-runners/docs/issues/274)

#### Dependency artifact 404 (upstream release asset removed) { #dependency-artifact-404 }

The dependency-install step returns **404** four times in a row, every later test step is skipped and `ci-gate` goes red; several matrix entries fail together in the same run and the PR's code changes are irrelevant. The workflow pins an upstream GitHub release asset (e.g. a fixed FLA wheel) that the publisher deleted or renamed, so the download URL is dead — this is not a cache miss, network problem or runner fault, and opening the same URL in a browser also returns 404. Distinguish "asset removed upstream" (404 externally) from cache / whitelist issues, repin to a version or commit that still exists (or use a stable internal mirror), and check every matrix entry that reuses the same pin. Re-running does not help — the workflow must change.

> Follow-up (#332): the asset owner had notified the business team the day before it disappeared, and the business side stopped pinning it (PR vllm-ascend#21203) — this is **not an infrastructure problem**.

> **Ref:**
> [#332](https://github.com/ascend-gha-runners/docs/issues/332)

#### pip cached wheel file missing (concurrent writes to shared disk) { #pip-cache-wheel-missing }

While installing build dependencies pip selects a cached wheel and then fails to open it: **`No such file or directory: '/root/.cache/pip/wheels/60/2a/1f/.../arctic_inference-0.1.1-cp312-cp312-linux_aarch64.whl'`** (issue #353). This cache is not provided by the platform; the business side mounts the same shared disk from multiple machines and writes concurrently, losing the file — they need to investigate the concurrency cause themselves. Confirm it only happens with concurrent multi-machine tasks sharing the disk; use per-task cache / temp directories or add a write lock; then re-run.

> **Ref:**
> [#353](https://github.com/ascend-gha-runners/docs/issues/353)

#### Abnormally slow steps (model load / checkout) { #ci-slow }

Loading a 70G model takes about **1100s** (issue #13); checkout is occasionally very slow (issue #202). Storage bandwidth is insufficient (issue #13 reached 1GB/s after moving the model to local storage); checkout's network traffic goes out the same IP used by model downloads and gets saturated (issue #202). Check whether model-load / checkout times are clearly abnormal; upgrade storage / split the traffic (keep checkout and model downloads off the same egress); and contact the infrastructure team for infrastructure-level issues.

> **Ref:**
> [#13](https://github.com/ascend-gha-runners/docs/issues/13)
> [#202](https://github.com/ascend-gha-runners/docs/issues/202)

#### checkout / submodule fetch failed (stream break early EOF / DNS resolution failure) { #checkout-submodule-fetch-failed }

During checkout or a dependency-prepare step, `git clone` / submodule pull reports **`RPC failed; curl 18 transfer closed`** + **`early EOF`** (#304), or a submodule clone reports a DNS resolution failure **`Could not resolve host`** (#311), so the job fails at the fetch-dependency stage. Two distinct causes: (a) the source site (e.g. gitcode) git smart-http backend truncates / intermittently stops responding mid-stream to the full-pack response, and the single clone has no retry; (b) the cluster git-proxy domain coverage has a gap, and some repositories' checkout requests land on an uncovered mirror, causing DNS resolution failure. Tell "mid-stream truncation (early EOF)" apart from "DNS resolution failure"; for source-side truncation, add `--depth 1` + retry to the clone or reuse the top-level submodule (actions/checkout retries on its own) and report the issue upstream; for DNS coverage gaps, ask the infrastructure team to complete the git-proxy domain coverage and re-run.

> **Ref:**
> [#304](https://github.com/ascend-gha-runners/docs/issues/304)
> [#311](https://github.com/ascend-gha-runners/docs/issues/311)

### Build Errors

#### BuildKit cache corrupt (parent snapshot not found) { #buildkit-cache-corrupt }

Image build reports **`ERROR: failed to solve: failed to compute cache key: parent snapshot sha256:... does not exist: not found`**, and the same script fails on only **some agents / machines** (issue #291). The agent's **local buildx cache layer chain is corrupted** (an interrupted historical build or a full disk truncated the cache export), so every build fails once the parent snapshot is gone; after clearing the cache, the cold build also exposed hidden issues such as an invalid cache-service address and security groups not allowing traffic. Re-run to confirm the failure is **pinned to certain agents / machines**; ask the CI side to **clear and rebuild that agent's buildx cache**; if the cold build exposes an invalid cache-service address / blocked network, fix that too; then re-run.

> **Ref:**
> [#291](https://github.com/ascend-gha-runners/docs/issues/291)

#### buildkitd evicted by disk pressure (graceful_stop) { #buildkitd-evicted-graceful-stop }

`buildctl build` reports **`error: failed to receive status: rpc error: code = Unavailable desc = closing transport due to: connection error: desc = "error reading from server: EOF", received prior goaway: code: NO_ERROR, debug data: "graceful_stop"`** during image push / teardown, and the step fails — it looks like network jitter (issue #348). `received prior goaway` means the server sent `GOAWAY(NO_ERROR, graceful_stop)` first: **buildkitd itself called GracefulStop (got SIGTERM)**. It was evicted by node `ephemeral-storage` (the container declares no ephemeral-storage request, so it is evicted first), while its GC thresholds (100/200GB reserved + 300/400GB max, set for a 491GB disk) never trigger on a 98GiB node; the disk fills and eviction loops. Treat `received prior goaway ... graceful_stop` as a server-initiated shutdown (not network jitter or a grpc bug); check node `DiskPressure` / `Evicted` events and buildkitd pod recreation; report to the CI side to fix GC thresholds / disk size / eviction policy, then re-run (this time rolled back to the original node and added a monitor that disk policies must not exceed the node disk size).

> **Ref:**
> [#348](https://github.com/ascend-gha-runners/docs/issues/348)

### Task Hang / Timeout

#### Task hang / timeout (engine process stuck) { #vllm-v1-streaming-hang }

Task runs for hours with no output and is cancelled on timeout; the pod shows **Running** but logs stop updating (issue #216: cancelled after a 4h5m timeout). The vLLM v1 engine core crashed / deadlocked mid streaming inference (16-card worker with speculative decoding + DP×TP + expert parallel), so the output queue gets neither tokens nor a proper finish and the client blocks forever on `await q.get()`. The Running pod only means the runner container is alive — it is a **business-code / test-case issue**. Check whether the log stack ends at `async_llm.py` `q.get()` or `output_processor.py` `raise output`; reproduce with the launch params; if you don't need to keep waiting, cancel from the GitHub Actions page and re-run.

> **Ref:**
> [#216](https://github.com/ascend-gha-runners/docs/issues/216)

### Communication Errors

#### HCCL Port Already Bound

Multi-node job fails in Running phase with `Communication_Error_Bind_IP_Port(EI0019): ... The IP address ... and port 60000 have already been bound.` — the port is occupied by another process or the service process was started multiple times on one device. Check port occupancy; adjust via `HCCL_IF_BASE_PORT` or `sysctl -w net.ipv4.ip_local_reserved_ports`; fix the test case and re-run.

> **Ref:**
> [#219](https://github.com/ascend-gha-runners/docs/issues/219)

#### HCCL init failed (950PR missing /etc/hccl_rootinfo.json) { #hccl-rootinfo-missing }

A multi-card A5 job fails at the first torch collective (e.g. `dist.all_reduce`): `hcclCommInitRootInfoConfig` **error code 4 (INTERNAL)** + `EI0015 Communication_Error_Ranktable_Detect: RootInfoDetect failed`; when it worsens one card hits **error code 19 (HCCL_E_NPU_WORK)** and the other ranks report `EI0006 Communication_Error_Get_Socket ... some NPUs in the cluster are abnormal` after ~120s; host `npu-smi` health / ECC / pcie are all OK (issue #275). 950PR intra-node connectivity uses the UB mesh (no rank table), the container netns cannot see board-port EIDs / topology, so HCCL falls back to the static description `/etc/hccl_rootinfo.json`; **new A5 nodes lack this file / do not mount it into the container**, leaving RootInfoDetect with no data source. Its machine-specific field is `net_instance_id` (the host endvnic MAC), so generate / verify it per machine. Check the file exists on the host and is mounted into the pod; on new A5 nodes follow the onboarding checklist to generate / verify per machine; re-schedule and verify, and ask the platform side to add this to the A5 node onboarding checklist.

> **Ref:**
> [#275](https://github.com/ascend-gha-runners/docs/issues/275)

#### KV transfer endpoint mismatch (HIXL EndpointMatcher) { #hixl-endpoint-matcher }

An A5-4 PD-disaggregated case starts services and loads the model fine, the first prefill returns 200, then decode returns 500 in KV transfer:

```text
EndpointMatcher::MatchEndpoints(local_endpoint_list, remote_endpoint_list, ...) failed  (hixl_client.cc:72)
Failed to create HixlClient, remote_engine:<ip>:20381
Mooncake KV transfer failed / TransferSync read failed
```

Per issue #377, the business test splits a 4-card machine into two P/D groups (2 cards each); each group discovers endpoints independently and only sees its own 2 cards, so cross-group HIXL endpoints are missing and bidirectional matching fails — **not an infrastructure config issue** (injected communication env vars in deployment were distractors and were reverted; the environment with official defaults still reproduces). Confirm the same PD-disaggregated case reproduces stably; tell the business side to use official A5 defaults (A5 only needs `ASCEND_LOCAL_COMM_RES={"version":"1.3"}`, no `protocol_desc` / extra GLOBAL env) and to generate complete communication resources with a four-card-visible probe before loading per-group resources by physical card id (the vllm-ascend PR #22314 pattern); then re-run.

> **Ref:**
> [#377](https://github.com/ascend-gha-runners/docs/issues/377)

### Environment Errors

#### Model Cache Missing / Incomplete { #incomplete-model-snapshot }

Running phase fails with model-cache errors in four forms: **incomplete** — `huggingface_hub.errors.IncompleteSnapshotError: The cached snapshot ... is incomplete: N file(s) are missing` (issue #242); **missing** — `huggingface_hub.errors.LocalEntryNotFoundError: Cannot find an appropriate cached snapshot folder ... outgoing traffic has been disabled` (issue #220), or a missing shard (issue #200); **version-incompatible** — loading weights raises `KeyError: 'wkv.weight_offset'` and similar missing keys (issue #268), usually because a **stale older cache** doesn't match the current code's index structure; or **redundant / mixed shards** — loading reports an abnormal shard count (e.g. should be 74/75 shards but 149 appear), i.e. old and new model shards are mixed in the cache directory (issue #222). The cluster the task actually landed on has no such model cache, an incomplete one, or an old-version one (with `local_files_only=True` preventing online completion); or the cache directory retains old-version shards that weren't cleaned up and are mixed with the new version. Identify the missing model/files from the error, verify the cache on that cluster, for **KeyError**-style version mismatches check that the cache version matches the current code and **clear the old cache then re-download** (issue #268 recovered this way); for an **abnormal shard count**, delete the duplicate / old-version shards and re-run, and recommend periodically validating model completeness and redundancy (issue #222); ask the infrastructure team to complete / re-download missing caches, then re-trigger the workflow.

> **Ref:**
> [#242](https://github.com/ascend-gha-runners/docs/issues/242)
> [#220](https://github.com/ascend-gha-runners/docs/issues/220)
> [#200](https://github.com/ascend-gha-runners/docs/issues/200)
> [#268](https://github.com/ascend-gha-runners/docs/issues/268)
> [#222](https://github.com/ascend-gha-runners/docs/issues/222)

#### NPU card-count convention mismatch (dual-chip package) { #npu-card-count-convention }

The job **looks green but actually skipped work**, logging only `skip: insufficient NPU: 2 visible < 4 required`, even though the step container did request and receive four `huawei.com/ascend-1980` units (issue #337). There are three "card count" conventions, and they diverge only on dual-chip packages (A3 910C, Atlas 300I DUO 310P): Kubernetes scheduling units (`huawei.com/ascend-1980`) = 16 per 8-card node; CANN devices (`/dev/davinciN`, `ASCEND_RT_VISIBLE_DEVICES`) = 16; `npu-smi info -l` physical NPU packages = 8 (each with `Chip Count: 2`). One package equals two scheduling units and two davinci devices; single-chip packages (910B series) make all three equal, which is why this stayed hidden. Always count by scheduling units / CANN devices in self-checks (read `ASCEND_RT_VISIBLE_DEVICES` or the `huawei.com/ascend-1980` limit), convert explicitly when describing physical cards (`npu-smi count = scheduling units / 2`), and when a job is green but the tests did not run, grep the log for `skip:` instead of trusting the conclusion.

> Platform wording note (#337): a3 is delivered as **4 die / 2 physical cards**, while the business side counts "cards" differently — this is a wording/alignment problem, not a misconfiguration.

> **Ref:**
> [#337](https://github.com/ascend-gha-runners/docs/issues/337)

### Operator / Kernel Errors

#### NPU operator / kernel error (Unsupported_Operator EZ3002 / GE build 500002) { #npu-operator-kernel-error }

The model load / initialization crashes in the Running phase with **`Unsupported_Operator(EZ3002): Optype [TransData] ...`** plus **`build op model failed, result = 500002`**; several jobs in the same workflow fail almost all together with the same operator signature. Root cause (per issue #318): the business side introduced a new operator package / produced an image content change, so the graph engine (GE) hits a `TransData` `groups=1` path with no available kernel while moving small tensors in eager mode — a business / image problem, not an infrastructure problem. Confirm whether a whole batch of jobs fails on the same operator signature (the signature of an environment / image problem); diff the images between the red and green runs (vLLM-Ascend commit / CANN package version); and ask the business side to check its newly introduced operator package or image version, roll back / fix, and re-run.

> **Ref:**
> [#318](https://github.com/ascend-gha-runners/docs/issues/318)

### Storage / Temp Disk Errors

#### Container writable layer (temp disk) quota exhausted (EDQUOT / Disk quota exceeded) { #container-writable-layer-quota }

Reports **`Disk quota exceeded (os error 122)`** (EDQUOT) or **`no space left on device`** during the Running phase, while the shared disk / cluster still has space and the other jobs in the same run succeed.

**Root cause** (per issue #324): a job container's **overlay writable layer has a per-container capacity cap** (~100GiB on the pool in #324; Kubernetes templates usually do not set a uniform `ephemeral-storage` limit). A job with **continuous writes** that does not clean up intermediate steps fills the quota — e.g. pytest's `model.save_pretrained()` writes several GB per case with no cleanup within the session. On the pool in #324, the rest of `/root/.cache` (outside its read-only subdir mounts) and `/tmp` live on that same writable layer (unlike the `/__w` volume), so moving from `/tmp` there does not change filesystems. Mount layouts vary across pools: in most pools `/root/.cache` as a whole is mounted read-write on shared SFS/PVC, in which case `/root/.cache/temp` consumes shared-disk space instead (verify with `df -h` / `/proc/mounts`) and the shared-disk quota is what fills up.

**Resolution**:

1. First tell **container writable-layer quota (EDQUOT / Errno 122)** apart from **shared disk full / quota (Errno 28 / ENOSPC)**;
2. For jobs with continuous writes, clean up temp files at intermediate steps (end of each step / test case) to avoid accumulation;
3. If the target path is confirmed to be on the container writable layer (as `/root/.cache/temp` was on the #324 pool), moving there shares `/tmp`'s filesystem and is ineffective;
4. When large files are unavoidable, point the temp dir at a volume with more space on the pod (e.g. `/__w`), cap the total, and clean up when done.

> **Ref:**
> [#324](https://github.com/ascend-gha-runners/docs/issues/324)

---

## Platform / Cluster Errors

### Node Resource Occupied

#### NPU occupied by an external process / out-of-band container { #npu-occupied-by-external }

After the runner is scheduled, the task fails during init or run — reporting **`dcmi model initialized failed, because the device is used. ret is -8020`** (issues #11 / #47) or **`davinci[davinci0] already in use`** (issue #43); or tests randomly hit NPU OOM / startup reports HBM not released (issues #101 / #225 / #231). Someone occupies the NPU on the node with bare docker / a local process; the device-plugin's allocation ledger only tracks k8s pods and is **unaware of out-of-band occupation**, so it still assigns the card to CI tasks. Mixing the default-scheduler and volcano on the same cluster also produces "card already occupied" (issue #43). When `npu-smi` inside the pod shows no occupying process, check the real holder of `/dev/davinci*` on the host (hostPID + `nsenter -t 1 -m`); clean up the out-of-band container / process; tighten the machine-reclamation process (confirm no container leftovers before handing back); standardize on the volcano scheduler cluster-wide; and add fail-fast on the test side (check available HBM before running a case and report an environment error below the threshold).

> **Ref:**
> [#11](https://github.com/ascend-gha-runners/docs/issues/11)
> [#43](https://github.com/ascend-gha-runners/docs/issues/43)
> [#47](https://github.com/ascend-gha-runners/docs/issues/47)
> [#225](https://github.com/ascend-gha-runners/docs/issues/225)

### Storage Errors

#### Shared disk out of space / stale lock files { #shared-storage-lock-and-space }

Reports **`OSError: [Errno 122] Disk quota exceeded`** (issues #191 / #221) or **`failed to create temp dir ... no space left on device`** (issue #252); or **`OSError: [Errno 116] Stale file handle`** (issue #72), with multi-card tasks stuck forever at engine init (FileBaton stale lock, logs stop updating, issue #187). The shared / cache disk quota or space is exhausted (a new cluster didn't reserve model-cache space; the a5 image is larger and the buildkit retention threshold is too low); and the shared storage's "file exists means locked" mechanism (torch FileBaton, modelscope filelock) **leaves a stale lock file** after the holding process is SIGKILLed, with no timeout / stale detection. Distinguish quota (`Errno 122` / EDQUOT) from disk full (`Errno 28` / ENOSPC); clean the cache / expand the shared disk and reserve model-cache space for new clusters; adjust the buildkit retention threshold and add disk alerts; when a task hangs, use py-spy to dump the stack and confirm whether it is stuck in `wait()` in `torch/utils/file_baton.py`, then delete the stale lock (`find /root/.cache/torch_extensions -name lock -mmin +60 -delete`); and add stale-lock cleanup to the CI startup step while precompiling the relevant C++ extensions into the image long-term.

> **Ref:**
> [#72](https://github.com/ascend-gha-runners/docs/issues/72)
> [#187](https://github.com/ascend-gha-runners/docs/issues/187)
> [#191](https://github.com/ascend-gha-runners/docs/issues/191)
> [#221](https://github.com/ascend-gha-runners/docs/issues/221)
> [#252](https://github.com/ascend-gha-runners/docs/issues/252)

> Note: `Errno 122` (EDQUOT) can also come from the **container writable layer (temp disk) quota** being exhausted rather than the shared disk — see [Container writable layer (temp disk) quota exhausted](#container-writable-layer-quota) for how to tell them apart.

#### Shared disk file locks unavailable (NFSv3 NLM down / ENOLCK) { #nfs-lock-unavailable }

Two shapes, both easy to misdiagnose: (a) `uv pip install` / pip fails to take its cache lock with `failed to lock '/root/.cache/uv/.lock': No locks available (os error 37)` (`ENOLCK`) and `set -e` aborts the job (issue #339); (b) a step hangs for **exactly** `timeout-minutes` (e.g. 600s) and is then killed, leaving only `Executing the custom container implementation failed`, while the test assertions had already passed (issue #341). The shared cache disk is a static NFS mount using **NFSv3**, and the NFS host's **NLM (nlockmgr) is not registered / its rpcbind-registered port does not match the port statd actually listens on**. Data I/O is perfectly fine — a 500MB+ download succeeds — only the file-lock protocol is broken. Verify with `rpcinfo -p` on the NFS host that program `100021` exists and the port matches statd; as a workaround use an unlocked local cache or mount with `nolock`; as a permanent fix switch the mount to **NFSv4.1**, where locks are handled by protocol state and no longer depend on NLM / rpcbind. When every step takes exactly `timeout-minutes`, suspect the shared-disk lock before a business-level hang.

> **Ref:**
> [#339](https://github.com/ascend-gha-runners/docs/issues/339)
> [#341](https://github.com/ascend-gha-runners/docs/issues/341)

### Control Plane

#### Control plane API transient outage (ECONNREFUSED / 403 during cleanup) { #apiserver-transient-window }

The job fails suddenly during cleanup with **`FetchError: request to https://<internal-ip>/apis/authorization.k8s.io/v1/selfsubjectaccessreviews failed, reason: connect ECONNREFUSED`**, or the same request returns **`403 forbidden`**; **multiple PRs / repositories go red in the same time window** and a re-run passes (issue #274). During the managed apiserver backend rotation window the **forwarding rules weren't switched atomically** and the new instance's **RBAC cache hadn't finished syncing**; the container hook's pre-flight request is **single-shot with no retry**, amplifying a sub-second blip into a job failure. Confirm whether **several CI runs failed in the same window** and whether a re-run passes; just **re-run failed jobs**; do **not** change RBAC / ServiceAccount permissions because of this; report repeated occurrences to the CI side (hook pre-flight retries are in progress).

> **Ref:**
> [#274](https://github.com/ascend-gha-runners/docs/issues/274)

### Node Abnormalities

#### Node abnormal after maintenance (shared disk not mounted / whitelist missing) { #node-after-maintenance }

After a node is powered down and back up / maintained, two problems appear: CI **can't find the model**, and after the mount is restored the node **can't reach `api.github.com`** so it receives no jobs (issue #284). The **shared disk wasn't remounted** after maintenance, and the lab firewall **whitelist doesn't allow the domains CI needs**. Check whether the node's **shared disk is mounted** (CI can't find the model); confirm the node's **outbound whitelist** to GitHub / dependency sources is complete; restore the mount and complete the whitelist, then re-run.

> **Ref:**
> [#284](https://github.com/ascend-gha-runners/docs/issues/284)

#### Node DNS resolution failure / clock skew { #node-infra-abnormal }

Runner logs report **`Could not resolve host: pipelinesghubeus11.actions.githubusercontent.com`** / **`Socket Error: TryAgain`** (issues #48 / #88), and the task queues forever without executing; or the install phase reports `No module named 'deep_ep'` (torch_npu download failed, issue #49); or the runner can't register and ARC fails to authenticate to GitHub (issue #99); or the task can't resolve a cluster service: `Could not resolve host: rayjob-submitter.ci-system.svc.cluster.local` (issue #270). The node's **DNS resolver plugin is faulty**, so the runner pod can't reach GitHub central services / download dependencies; or the node **has no NTP configured** and clock skew causes authentication failures; or the **target cluster doesn't deploy the required service / the service config doesn't match the cluster** (issue #270: the cluster lacked the ray service, and after the disk path changed the ray service still pointed at the old path, reporting `FailedMount ... hostPath type check failed`). Verify resolution with `curl -v` / `nslookup` inside the runner pod and check whether the node clock is skewed; if a **service domain fails to resolve**, confirm the target cluster actually deploys that service and that the node paths in its config match the cluster (issue #270 recovered after fixing the ray config); confirm it is a node-level fault; replace the node; and investigate / fix the DNS plugin or configure NTP.

> **Ref:**
> [#48](https://github.com/ascend-gha-runners/docs/issues/48)
> [#49](https://github.com/ascend-gha-runners/docs/issues/49)
> [#88](https://github.com/ascend-gha-runners/docs/issues/88)
> [#99](https://github.com/ascend-gha-runners/docs/issues/99)
> [#270](https://github.com/ascend-gha-runners/docs/issues/270)

#### Node hardware failure (NPU hang / NotReady) { #node-hardware-failure }

The node **hard-hangs entirely** and is force-reset out-of-band by the cloud platform about 5 minutes later; pods are evicted and the CI task fails; `NodeNotReady`; and after reboot the NPU PCIe I/O error persists (issue #152). The Ascend NPU subsystem failed (e.g. ACLGraph capture on a 310P adds load to an already-abnormal NPU, triggering a full-machine hard hang). Confirm from node logs whether it is a full-machine hard hang + out-of-band reset; the node needs a **hardware-level NPU reset** and a reboot usually doesn't help; check whether the same model in the same cluster is similarly abnormal; add a pre-flight NPU health check in CI and skip or reschedule to another node; and report to Huawei to investigate firmware / hardware.

> **Ref:**
> [#152](https://github.com/ascend-gha-runners/docs/issues/152)

### Elastic Scaling

#### Elastic scale-out failed / elastic node unhealthy { #elastic-scale-out-failed }

Pods stay Pending for a long time but Karpenter doesn't scale out; after the NodePool is set **`NodeRegistrationHealthy=False`** it stops retrying; or it reports no stock (issue #226); and the runner template **hardcodes `nodeName`** to bypass the scheduler, so the pod goes straight to `phase: Failed` when the node is full (issue #255). ① The Karpenter fork's unhealthy flag has no auto-recovery; ② a single model + single-AZ subnet has no fault tolerance; ③ billing / account flapping; ④ the deployment config hardcodes `nodeName`. Clear the NodePool's `NodeRegistrationHealthy=False`; keep at least 2 same-tier models in the list and attach multiple AZ subnets to the NodeClass; remove the `nodeName` hard binding in favor of `nodeSelector: kubernetes.io/arch`; and alert on `NodeRegistrationHealthy=False` and Pending timeouts.

> **Ref:**
> [#226](https://github.com/ascend-gha-runners/docs/issues/226)
> [#255](https://github.com/ascend-gha-runners/docs/issues/255)

#### Elastic node drift-evicted (task interrupted, exit 130) { #karpenter-drift-interruption }

Tasks are interrupted without warning mid-run; multiple jobs exit **`130`** in the same second with **`received a shutdown signal`** + **`custom container implementation failed`**, and the log tail has no test-case failure stack. Root cause (per issue #309): an elastic node (Karpenter) was judged drifted, deleted directly with no replacement node, killing the running tasks. Recognize exit 130 + shutdown signal as an infrastructure interruption, not a PR / test-case problem; just re-run failed jobs; the platform has added an anti-drift annotation to runners to prevent false deletion — report it to the infrastructure team if it recurs.

> **Ref:**
> [#309](https://github.com/ascend-gha-runners/docs/issues/309)

### Runner Management

#### Runner slots occupied by stuck EphemeralRunners { #ephemeralrunner-stuck }

The task stays at **`Waiting for a runner to pick up this job`** for a long time and the runner set has no free slot; `kubectl get ephemeralrunner` shows EphemeralRunners whose job already ended still stuck in **`Running`**; and failed ERs with `TooManyPodFailures` are not cleaned up (issues #15 / #39 / #41 / #53 / #54 / #56 / #88). Root cause (per issue #53): ARC upstream #4148 — after node drain / pod termination the GitHub-side runner is gone, but the K8s EphemeralRunner stays `Running`, **filling the concurrency slots** and causing a scheduling jam; it recurs more often after introducing Liqo virtual nodes. Check whether EphemeralRunners have a stale `Running` and manually delete the zombie ERs to recover; upgrade ARC to **0.13.1** or above; alert on EphemeralRunners over 12h; and use a scheduled script to clean up runners that don't exit normally.

> **Ref:**
> [#53](https://github.com/ascend-gha-runners/docs/issues/53)
> [#56](https://github.com/ascend-gha-runners/docs/issues/56)

#### Runner version too old (GitHub raised the minimum version) { #runner-version-eol }

After GitHub announces a raised minimum version for self-hosted runners, runners **can't register / workflows don't start** (issues #61 / #116). GitHub Actions raised the minimum runner version (e.g. 2.329.0, 2.333.0) and the platform-side runner image is too old. Track the minimum runner version required in the GitHub changelog; replace / upgrade all runner versions before GitHub's deadline; and set up a regular upgrade mechanism.

> **Ref:**
> [#61](https://github.com/ascend-gha-runners/docs/issues/61)
> [#116](https://github.com/ascend-gha-runners/docs/issues/116)

### Federated Scheduling

#### Federated scheduling anomaly (pods piled on one cluster / members idle) { #fedsched-break-glass }

ARC runner pods of the A3 federations (a3-800i / a3-n / a3-560t) all pile onto **cn12-001** while mind-third-ci gets zero; many runner pods Pending on cn12 (`0/47 nodes are available: No node has enough available NPU slots`), CI queues, while mind / aiframework sit idle; member clusters are Ready with no taints (issue #365). The a3-560t dispatcher hung (`tick failed ... err="live: incomplete logical reservation recovery scope"`), the watchdog raised the break-glass native `karmada-scheduler-arc`, which has no estimator and places by static total capacity — inevitably picking the largest cluster cn12 — and keeps stealing new RB of other healthy federations in the race. Confirm multiple federations pile onto one cluster while other members are idle (platform scheduling event); report to the CI side to clean up the hung dispatcher / mis-bound RB (after dispatcher recovery the watchdog scales `karmada-scheduler-arc` back to 0); then re-run. The platform side plans to improve break-glass placement and watchdog granularity.

> **Ref:**
> [#365](https://github.com/ascend-gha-runners/docs/issues/365)

#### Long queue with idle NPU nodes (dual-scheduler reservation conflict) { #dual-scheduler-reservation }

A sh-001 A5 8-card job queues for 5.5–9 hours while 2 nodes show zero NPU requests, are Ready, untainted, with allocatable NPU=8; pending cards stay at 28–34; an LWS multi-node task and an unexpired PodGroup coexist (issues #403 / #402). The cluster uses both **volcano** (workflow scheduling; the LWS-created PodGroup reserves 2 whole 950DT nodes via the gang plugin) and **npu-scheduler** (runner and LWS pods reserve cards); they do not see each other. The stuck LWS multi-node task keeps the PodGroup alive and volcano reserves whole nodes while npu-scheduler sees runner reservations, looping until the multi-node task times out. Confirm an unexpired LWS PodGroup coexists with idle nodes; wait for the multi-node task to time out / finish or be cleaned up; report to the platform side to push LWS to drop PodGroup scheduling or bridge the two schedulers (no complete fix yet; few machines + many multi-node tasks amplify it).

> **Ref:**
> [#403](https://github.com/ascend-gha-runners/docs/issues/403)
> [#402](https://github.com/ascend-gha-runners/docs/issues/402)

### Registry Proxy

#### Listeners ImagePullBackOff at scale (registry proxy failure) { #arc-listener-image-pull }

Multiple runner labels on one cluster stay queued; up to 87 listener pods under `arc-systems` are ImagePullBackOff with `unexpected status from HEAD request to .../gha-runner-scale-set-controller/manifests/0.14.2: 502 Bad Gateway` (issue #396). The registry proxy `ghcr.nju.edu.cn` returns 502; new nodes have no listener image cache and after the controller rebuild all new listeners fail to pull, so CPU / NPU pools cannot accept jobs; at the time of the incident, that cluster's controller was still using the chart-default nju image without an SWR fallback (current `manifests/arc-controller-0.14.2/values.yaml` uses a multi-arch SWR image, which listeners inherit). Check listener pods for ImagePullBackOff and the registry error; this is a platform-side incident — standard chart values now use the multi-arch SWR image; if a cluster still pulls nju, check for historical/custom values overrides and report to the CI side to clean them up, then wait for recovery; then re-run.

> **Ref:**
> [#396](https://github.com/ascend-gha-runners/docs/issues/396)

### Control Plane

#### EphemeralRunner Running but no Pod (admission webhook backend unavailable) { #admission-webhook-unavailable }

Jobs stay queued; namespaces labeled `liqo.io/scheduling-enabled=true` have 0 pods cluster-wide while ARC shows EphemeralRunner CR `phase=Running`, `ready=true`; admission reports:

```text
failed calling webhook "pod.mutate.liqo.io": failed to call webhook:
Post "https://liqo-webhook.liqo.svc:9443/mutate-core-v1-pod?timeout=10s":
dial tcp <clusterIP>:9443: connect: connection refused
```

and all 5 liqo Deployments are ImagePullBackOff (issue #398). A `ghcr.nju.edu.cn` registry proxy failure made the whole liqo stack fail to pull, leaving `liqo-webhook` without Ready endpoints; `pod.mutate.liqo.io` has `failurePolicy: Fail`, blocking pod creation in the affected namespaces so ARC cannot create runner pods — the stuck Running EphemeralRunners are only a symptom. Check the mismatch between EphemeralRunner CRs and Pods plus the admission error; report to the CI side to switch the registry to SWR / upstream and add a `failurePolicy: Ignore` fallback; after recovery ARC creates the pods automatically (no need to delete CRs), then re-run.

> **Ref:**
> [#398](https://github.com/ascend-gha-runners/docs/issues/398)

### Node Abnormalities (cont.)

#### Pod stuck Terminating (driver D state / cgroup deletion failure) { #pod-terminating-dstate }

After a job ends its Pod stays `Terminating` for 6–10 hours; kubelet retries `failed to delete cgroup paths ... device or resource busy` every ~10s; the NPU held by the old Pod is not released and replacement Pods stay Pending; `/proc/<pid>/stack` shows processes in D state stuck at `__synchronize_srcu` (Ascend driver exit path) (issue #408). Per the issue #408 conclusion: the job ran over 6h and was cancelled, the log-collection teardown window is only 5 minutes with strict bounds; with large logs it cannot finish in 5 minutes, so the delete never really runs and orphan resources remain; the stuck driver exit path makes cgroup deletion impossible and the node needs a reboot. The business side has worked around it; the ultimate fix needs the business side to change its log-collection / reclamation strategy. Check the Terminating duration and kubelet cgroup errors; tell the business side to adjust log collection / reclamation; reboot the node to recover (force delete only removes API objects, NPUs remain held); the platform side will add Terminating anomaly monitoring.

> **Ref:**
> [#408](https://github.com/ascend-gha-runners/docs/issues/408)

---

## Support

If you encounter an issue not listed on this page, please [create a discussion](https://github.com/ascend-gha-runners/docs/discussions) or contact the infrastructure team.

---

**Document version:** v2.7
**Last updated:** 2026-12-21
