# GitHub Actions Integration Guide

We implement GitHub Action tasks on Ascend cluster nodes based on [ARC](https://github.com/actions/actions-runner-controller/).

## Runner Pod Types and Naming Methods

Ascend clusters create ARC runners that launch **Job Pods** for GitHub Actions jobs. The labels below all come from current deployment (except the noted 310P legacy pools, they are registered in `argocd/runner-values/` GHA tiers). **Always put one complete label in `runs-on`** (or a valid label array), never a shorthand list. The [Cluster & Runner Map](Cluster-runner-map.md) covers **only `argocd/runner-values/` GHA scale sets** (not `rawChart` or legacy `projects/` / `other/` pools); verify legacy labels on GitHub's Runner scale sets page as explained below.

| Type | Arch | Config | Ready-to-use label example | Other common tiers in series |
|---|---|---|---|---|
| Atlas 300I DUO 280T | arm64 | 310P3 | `linux-aarch64-310p-1` | `linux-aarch64-310p-2`, `linux-aarch64-310p-4`, `linux-aarch64-310p-8` |
| Atlas A3 mixed | arm64 | 910C | `linux-aarch64-a3-2` | `linux-aarch64-a3-4`, `linux-aarch64-a3-8`, `linux-aarch64-a3-16` |
| Atlas 800I A3 560T | arm64 | 910C | `linux-aarch64-a3-800i-2` | `linux-aarch64-a3-800i-4`, `linux-aarch64-a3-800i-8`, `linux-aarch64-a3-800i-16` |
| Atlas 800T A3 752T | arm64 | 910C | `linux-aarch64-a3-800t-2` | `linux-aarch64-a3-800t-4`, `linux-aarch64-a3-800t-8`, `linux-aarch64-a3-800t-16` |
| Atlas A2 mixed | arm64 | 910B 系列 | `linux-aarch64-a2-1` | `linux-aarch64-a2-2`, `linux-aarch64-a2-4`, `linux-aarch64-a2-8` |
| Atlas 800T A2 (910B3) | arm64 | 910B3 | `linux-aarch64-a2b3-1` | `linux-aarch64-a2b3-2`, `linux-aarch64-a2b3-4`, `linux-aarch64-a2b3-8` |
| Atlas 800I A2 (910B4) | arm64 | 910B4 | `linux-aarch64-a2b4-1` | `linux-aarch64-a2b4-2`, `linux-aarch64-a2b4-4`, `linux-aarch64-a2b4-8` |
| Atlas A5 (Ascend950DT) | arm64 | 950DT | `linux-aarch64-a5-2` | `linux-aarch64-a5-1`, `linux-aarch64-a5-4`, `linux-aarch64-a5-8` |
| Atlas A5 (Ascend950PR, sh-002 etc.) | amd64 | 950PR | `linux-amd64-a5-2` | `linux-amd64-a5-1`, `linux-amd64-a5-4`, `linux-amd64-a5-8` |
| Atlas A3 aiframe pool | arm64 | 910C | `linux-aarch64-a3-2-aiframe` | 2-card tier only |
| Atlas A3 mind-third pool | arm64 | 910C | `linux-aarch64-a3-2-mind-third` | 2-card tier only |
| CPU Builder (x86) | amd64 | CPU | `linux-amd64-cpu-4` | `linux-amd64-cpu-2`, `linux-amd64-cpu-8` |
| CPU Builder (ARM) | arm64 | CPU | `linux-aarch64-cpu-4` | `linux-aarch64-cpu-8`, `linux-aarch64-cpu-16` |

- There is no general `linux-aarch64-a2b2-{1,2,4,8}` label for 910B2; 910B2 is normally reached through general `linux-aarch64-a2-*` pools or project-specific labels.
- `linux-aarch64-a3-800i-{2,4,8}-aiframe` and `...-mind` do not exist. Only `linux-aarch64-a3-2-aiframe` and `linux-aarch64-a3-2-mind-third` exist, both for 2-card tiers.
- `linux-aarch64-310p-1`, `linux-aarch64-310p-2`, `linux-aarch64-310p-4` and `linux-aarch64-310p-8` come from the default Helm `releaseName` labels of legacy `projects/vllm-project/vllm-ascend/linux-aarch64-310p-*` Applications and are outside the `runner-values`-only Cluster Map / problem-report label map. Check their status and access in **Settings → Actions → Runners → Runner scale sets** (scale-set names match the labels) or with the infrastructure team; their Application destination cluster is gy-003 (`openmerlin-guiyang-003`). Seeing "unknown cluster" after typing one manually in the report page only means the legacy label is not in the map, not that the label is invalid.

### Job Container Resource Reference (Not Fixed Runner Container Quotas)

The values below are typical CPU/memory limits of the **`$job` container inside a Job PodTemplate**, **not** the ARC Runner container's own quota, and they do not scale strictly proportionally with NPU card count. Project and scale-set profiles override them (for example, some A2 4-card pools use 64C/256Gi). Check the target pool template or runtime cgroup limits (`nproc`, `free -h`, cgroup CPU/memory limits) before sizing parallel builds.

| Label example | NPU cards | Typical job container CPU (cores) | Typical job container memory | Common cross-pool variants |
|---|---|---|---|---|
| `linux-aarch64-310p-1` | 1 | 11 | 40Gi | Some pools use 64Gi |
| `linux-aarch64-310p-2` | 2 | 22 | 80Gi | Some pools use 128Gi |
| `linux-aarch64-310p-4` | 4 | 44 | 160Gi | Mainstream reference value |
| `linux-aarch64-a2-1` | 1 | 23 | 64Gi | Some pools use 16C etc. |
| `linux-aarch64-a2-2` | 2 | 46 | 128Gi | Some pools use 32C/128Gi |
| `linux-aarch64-a2-4` | 4 | 92 | 256Gi | Some pools use 64C/256Gi |
| `linux-aarch64-a2-8` | 8 | 184 | 512Gi | Some pools use 128C or 156C |
| `linux-aarch64-a3-800i-2` | 2 | 32 | 128Gi | Some pools use 39C/64Gi or 39C/192Gi |
| `linux-aarch64-a3-800i-4` | 4 | 64 | 256Gi | Some pools use 78C/128Gi or 78C/384Gi |
| `linux-aarch64-a3-800i-8` | 8 | 128 | 512Gi | Some pools use 156C/256Gi or 156C/768Gi |
| `linux-aarch64-a3-800i-16` | 16 | 304 | 1024Gi | Some pools use 312C/512Gi or more memory |
| `linux-aarch64-a5-2` | 2 | 64 | 256Gi | Some pools use 82C/256Gi or 82C/384Gi |
| `linux-aarch64-a5-4` | 4 | 128 | 512Gi | Some pools use 164C etc. |
| `linux-aarch64-a5-8` | 8 | 256 | 1024Gi | Some pools use 328C/1024Gi or 360C/1350Gi |
| `linux-amd64-cpu-2` | 0 | 2 | 4Gi | Varies by pool |
| `linux-amd64-cpu-4` | 0 | 4 | 8Gi | Some pools use 4C/16Gi |
| `linux-aarch64-cpu-4` | 0 | 4 | 8Gi | Buildkit/project pools may override |
| `linux-aarch64-cpu-24` | 0 | 24 | 96Gi | Ascend/pytorch gy-005 project pool example |

> **Writable layer and shared cache mounts**: deployment templates do **not** enforce a uniform `100GiB ephemeral-storage` limit (some set smaller storage requests; 100Gi values in manifests are typically SFS PVC capacities). `/tmp` generally lives on the container writable layer. In most templates the entire `/root/.cache` is mounted read-write on shared SFS/PVC, so `huggingface/` and `modelscope/` underneath are typically shared and writable—not local ephemeral storage or read-only; only a subset of templates mounts those two subdirectories `readOnly: true`. Clean up large job-specific artifacts before your job finishes, but do not delete shared cache directories.
### Runner Naming Convention

The naming convention for runner pod is composed of the following parts:

```
linux-aarch64-a2-x
^     ^       ^  ^
|     |       |  |
|     |       |  Number of NPUs Available
|     |       NPU Designator
|     Architecture
Operating System
```

## Onboarding Flowchart

```
                       Start
                         │
                         ▼
┌───────────────────────────────────────────────────────┐
│ Step 1: Choose Installation Scope and Authentication │
│ You: Determine organization or repository level       │
│ You: Choose GitHub App or PAT authentication         │
│ Acceptance: Installation plan clarified              │
└────────────────────────┬──────────────────────────────┘
                         │
                         ▼
┌───────────────────────────────────────────────────────┐
│ Step 2: Prepare Permissions                           │
│ You: Obtain organization or repository admin          │
│ Acceptance: Necessary permissions ready               │
└────────────────────────┬──────────────────────────────┘
                         │
                         ├─────────┬─────────┬─────────┐
                         │         │         │         │
                         ▼         ▼         ▼         ▼
                    ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐
                    │Org+App │ │Repo+App│ │Org+PAT │ │Repo+PAT│
                    └────────┘ └────────┘ └────────┘ └────────┘
                         │         │         │         │
                         └─────────┴─────────┴─────────┴─────────┘
                         │
                         ▼
┌───────────────────────────────────────────────────────┐
│ Step 3: Install GitHub App or Create PAT              │
│ You: Execute installation or creation                 │
│ Acceptance: App installed or PAT generated            │
└────────────────────────┬──────────────────────────────┘
                         │
                         ▼
┌───────────────────────────────────────────────────────┐
│ Step 4: Contact Us for Activation                     │
│ PAT only: Send email with org/repo and token          │
│ GitHub App: We assist directly after installation     │
│ Acceptance: Runner deployment confirmed               │
└────────────────────────┬──────────────────────────────┘
                         │
                         ▼
┌───────────────────────────────────────────────────────┐
│ Step 5: Validate Runner Availability                  │
│ You: Check Runner status in Settings                  │
│ Acceptance: Runner status shows Online                │
└────────────────────────┬──────────────────────────────┘
                         │
                         ▼
┌───────────────────────────────────────────────────────┐
│ Step 6: Use Runner in Workflow                        │
│ You: Write workflow and specify Runner label          │
│ Acceptance: Workflow runs successfully                │
└────────────────────────┬──────────────────────────────┘
                         │
                         ▼
                Integration Complete
```

## Installation

We introduce installation methods based on scope (organization/repository) and access permissions (GitHub App/PAT). You can choose one method or combine multiple methods.
If installing to organization, runners can be reused across repositories. Runner groups can limit repository scope. If installing to repository, only that repository can use the runner. We recommend prioritizing repository-level installation over organization-level installation: repository-level installs have a smaller permission boundary, are easier to manage, and align better with the principle of least privilege.
GitHub App is more secure but requires organization admin permissions. If difficult to obtain organization-level approval, you can choose PAT permissions.
If you encounter any issues during installation/usage, please [create a discussion](https://github.com/ascend-gha-runners/docs/discussions).

||Organization|Repository|
|--|--|--|
|GitHub App|[Installation Method](#install-runner-to-organization-via-github-app)|[Installation Method](#install-runner-to-repository-via-github-app)|
|PAT|[Installation Method](#install-runner-to-organization-via-pat)|[Installation Method](#install-runner-to-repository-via-pat)|

---

## Install Runner to Organization via GitHub App

### Prerequisites

Requires organization admin permissions.

### Optional: Install Runner Group { #install-runner-group-app }

Runners installed at organization level are managed by runner groups.
Runner groups have 3 configuration options to control repository workflow access:
1. Repositories: All repositories / Specific repositories
2. Repository access: private / public
3. Workflow: All workflows / Specific workflows
Repositories meeting all 3 configurations can use organization runners.

If no runner group specified, default runner group is used with configuration:
1. Repositories: All repositories
2. Repository access: private
3. Workflow: All workflows

You can use and modify the default runner group. Refer to [Create New Runner Group](https://docs.github.com/en/actions/how-tos/hosting-your-own-runners/managing-self-hosted-runners/managing-access-to-self-hosted-runners-using-groups#creating-a-self-hosted-runner-group-for-an-organization) for instructions. If default runner group is managing runners with different permissions, create custom runner group.

### Install GitHub App

**What you need to do**:

Visit [apps/ascend-runner-mgmt][1] in browser and click `Install`.
![alt text](assets/user-manual-zh/image-3.png)
Select organization, choose `All repositories`, click `Install`.
![alt text](assets/user-manual-zh/image-19.png)

**How to verify**:

- GitHub App installed to target organization

### Activation

**What we do**:

After GitHub App is installed, our team will directly assist with onboarding. No action required from you.

**How to verify**:

- Runner status shows Online in repository Settings → Actions → Runners

---

## Install Runner to Repository via GitHub App

### Prerequisites

Requires organization and repository admin permissions.

### Install GitHub App

**What you need to do**:

Visit [apps/ascend-runner-mgmt][1] in browser and click `Install`.
![alt text](assets/user-manual-zh/image-3.png)
Select organization, choose `Only select repositories`, select target repository, click `Install`.
![alt text](assets/user-manual-zh/image-18.png)

**How to verify**:

- GitHub App installed to target repository

### Activation

**What we do**:

After GitHub App is installed, our team will directly assist with onboarding. No action required from you.

**How to verify**:

- Runner status shows Online in repository Settings → Actions → Runners

---

## Install Runner to Organization via PAT

### Prerequisites

Requires organization admin permissions.

### Optional: Runner Group { #pat-runner-group-org }

Organization-level runners installed via PAT are also governed by Runner Group repository visibility, selected repository and workflow restrictions. See [Optional: Install Runner Group](#install-runner-group-app) for the rules; mention a dedicated group in your onboarding email if needed.

### Create Token

**What you need to do**:

Create token following [GitHub Docs](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#creating-a-personal-access-token-classic).
Select `admin:org` for scopes.
Note token expiration - after expiration, Runner scale set won't display in repository and workflows cannot execute. Regenerate valid token when expired.
![alt text](assets/user-manual-zh/image-23.png)

**How to verify**:

- PAT created and securely saved

### Submit Activation Request for Organization

**What you need to do**:

For token security, send email to `ascendinfra@huawei.com`.
**Email subject template**: `Request Ascend NPU Runners`
**Email content template**:
```yaml
org: my-org
token: ghp_xxx
expire-at: 30days
```

**What we do**:

- Deploy and configure Runner after receiving request

**How to verify**:

- Email sent and confirmation received

---

## Install Runner to Repository via PAT

### Prerequisites

Requires repository admin permissions.

### Create Token

**What you need to do**:

Create token following [GitHub Docs](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#creating-a-personal-access-token-classic).
Select `repo` for scopes.
Note token expiration - after expiration, Runner scale set won't display in repository and workflows cannot execute. Regenerate valid token when expired.

![alt text](assets/user-manual-zh/image-16.png)

**How to verify**:

- PAT created and securely saved

### Submit Activation Request for Repository

**What you need to do**:

For token security, send email to `ascendinfra@huawei.com`.
**Email subject template**: `Request Ascend NPU Runners`
**Email content template**:
```yaml
repo: https://github.com/my-org/my-repo
token: ghp_xxx
expire-at: 30days
```

**What we do**:

- Deploy and configure Runner after receiving request

**How to verify**:

- Email sent and confirmation received

---

## Usage

### View Runner

**What you need to do**:

Whether installed to repository or organization, runners are triggered by repository workflows. Navigate to repository → `Settings` → `Actions` → `Runners`.
- `Runner scale set`: Runners configured for repository
- `Shared with this repository`: Organization runners accessible to repository
- `Status` showing `Online` indicates availability
![alt text](assets/user-manual-zh/image-24.png)

**How to verify Runner availability**:

- Runner status shows **Online** (green dot)

### Use NPU Runners in Workflows

**What you need to do**:

Jobs that need NPU should explicitly set `container.image`. On most NPU pools, omitting `container` falls back to running inside the **runner container** (no NPU allocation or device mounts), rather than receiving an NPU. Also, `job-container-required` (`ACTIONS_RUNNER_REQUIRE_JOB_CONTAINER`) is a **per-scale-set** setting, not implied by a shared `runs-on` label pair. Four gy-006 scale sets set it to `'true'`: Helm `releaseName` values `linux-amd64-cpu-4-buildkit-gy006`, `linux-amd64-cpu-4-buildkit-gy006-test`, `linux-aarch64-cpu-4-buildkit-gy006` and `linux-aarch64-cpu-4-buildkit-gy006-test` (profiles `gy006-os` and `gy006-sglkerneltest`). If one of those specific scale sets picks up a job without `container`, it fails at `InitializeJob` with `Jobs without a job container are forbidden on this runner...` and creates no job pod. **However**, those labels are not exclusive to those four scale sets: `runs-on: [linux-amd64-cpu-4, gy006]` or `[linux-aarch64-cpu-4, gy006]` matches **3 scale sets per architecture** (the 2 fail-closed pools plus `nv-action/vllm-benchmarks`), and `nv-action/vllm-benchmarks` (`linux-amd64-cpu-4-gy006` / `linux-aarch64-cpu-4-gy006` release names, profile `gy006-nv`) explicitly sets `'false'`. Landing on the `nv-action` pool therefore does **not** produce the documented failure. Always specify `container:` explicitly on NPU/buildkit jobs; ask the infrastructure team for dedicated labels if strict fail-closed routing is required.

Pin an SWR image tag (never `latest`), matching the pool architecture and CANN/driver compatibility; the image must run as root and include `git` (replace `your-namespace` with the SWR namespace provided by the infrastructure team):

```yaml
name: Test NPU Runner
on:
  workflow_dispatch:
jobs:
  job_0:
    # Use a cluster label only if your pool/onboarding grants access to it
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

> This example illustrates multi-label routing. Drop the `gy-004` label unless your pool/onboarding confirms it. Verify that the chosen image tag supports the target architecture and CANN/driver stack.

**How to verify Workflow runs correctly**:

- Workflow successfully triggered and running
- Logs show NPU information

---

## FAQ

**Q1: How do I know if my organization has permission to install GitHub App?**

Requires organization Owner permission. If unsure, contact your organization administrator.

**Q2: What if Runner status stays Offline?**

- Check if GitHub App is correctly installed
- Check if PAT is valid and not expired
- Confirm Runner Group permission configuration
- Contact infrastructure team for troubleshooting

**Q3: Workflow keeps waiting for Runner, cannot run?**

- `runs-on` matches the scale set's registered `scaleSetLabels`; it does **not** have to equal the Helm `releaseName` or scale-set name (for example, `releaseName: linux-amd64-a5-1-sh-002` can have labels `linux-amd64-a5-1` and `sh-002`)
- Use a string for one label (such as `runs-on: linux-aarch64-a3-2`), or an array when combining capacity and cluster-routing labels (such as `runs-on: [linux-amd64-cpu-4, gy006]`); every label in the array must match the same scale set
- For `argocd/runner-values/` pools, the label should be filterable on [Cluster & Runner Map](Cluster-runner-map.md) (full labels are in its `data-labels` / problem-report label map, including multi-labels and aliases computed by `repo-chart`; the legacy card page `Cluster.md` does not carry full `data-labels`). Legacy labels such as 310P from `projects/` or `other/` are outside Cluster Map scope: verify them under **Settings → Actions → Runners → Runner scale sets** or in the onboarding label list. Absence from Cluster Map alone does not prove a legacy label is invalid. Do not use removed names such as `a2b2-*` or `800i-*-aiframe`
- Check if Runner status is Online
- Confirm repository has access to Runner (Runner Group configuration)

**Q4: What to do when PAT expires?**

- Regenerate PAT
- Send new Token to infrastructure team via email
- Wait for infrastructure team to update configuration

**Q5: How to share Runner across multiple repositories?**

- Use organization-level installation (install to organization via GitHub App or PAT)
- Control repository access via Runner Group

---

## Feedback & Support

If you encounter any issues during installation/usage, please [create a discussion](https://github.com/ascend-gha-runners/docs/discussions).

When submitting, please provide:
- Project name and Git repository URL
- Issue description and error information
- Installation method used (GitHub App or PAT)

---

[1]: https://github.com/apps/ascend-runner-mgmt
[2]: https://github.com/ascend-gha-runners/org-archive/issues
