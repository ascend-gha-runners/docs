# Buildkite CI Integration Guide

> This document is for open-source community administrators, guiding you through integrating your project with the Buildkite CI system to run CI tasks on Ascend NPU compute resources.

## Architecture Overview

```
┌────────────────────────────────────────────────────────────────────────────────┐
│                        Your Project Repository (GitHub)                        │
│ https://github.com/<org>/<repo>                                                │
│ .buildkite/pipeline.yaml                                                       │
└────────────────────────┬───────────────────────────────────────────────────────┘
                         │ Webhook Trigger
                         ▼
┌────────────────────────────────────────────────────────────────────────────────┐
│                        Buildkite Cloud (buildkite.com)                         │
│   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐     │
│   │  Pipeline   │───▶│   Queue     │───▶│   Agent     │───▶│    Job      │     │
│   │ Define Flow │    │ Task Queue  │    │  Executor   │    │  Run Task   │     │
│   └─────────────┘    └─────────────┘    └──────┬──────┘    └─────────────┘     │
└────────────────────────────────────────────────┼───────────────────────────────┘
                                                 │ Token Registration
                                                 ▼
┌────────────────────────────────────────────────────────────────────────────────┐
│                       Infrastructure Kubernetes Clusters                       │
│   ┌─────────────────────┐              ┌─────────────────────┐                 │
│   │  CN12-001 Cluster   │              │   HK-001 Cluster    │                 │
│   │   Ascend 910A3      │              │   Ascend 910A2B3    │                 │
│   │  queue: ascend-a3   │              │  queue: ascend-a2b3 │                 │
│   └─────────────────────┘              └─────────────────────┘                 │
└────────────────────────────────────────────────────────────────────────────────┘
```

## Onboarding Flowchart

```
                       Start
                         │
                         ▼
┌───────────────────────────────────────────────────────────────────┐
│ Step 1: Generate Buildkite Agent Token                            │
│ You: Create Token on Buildkite website                            │
│ We: Provide Token receiving channel                               │
│ Acceptance: Token securely delivered to infrastructure team       │
└────────────────────────┬──────────────────────────────────────────┘
                         │
                         ▼
┌───────────────────────────────────────────────────────────────────┐
│ Step 2: Create Queue                                              │
│ You: Inform organization creator to create queue                  │
│ We: Provide queue naming conventions, deploy Agent on cluster     │
│ Acceptance: Queue shows green Connected on Buildkite website      │
└────────────────────────┬──────────────────────────────────────────┘
                         │
                         ▼
┌───────────────────────────────────────────────────────────────────┐
│ Step 3: Create Pipeline on Buildkite Website                      │
│ You: Create Pipeline on Buildkite, link to GitHub repository      │
│ We: Provide Pipeline creation guidance                            │
│ Acceptance: Pipeline created, linked to the correct repository    │
│      Set name, default branch, pipeline script file path, etc.    │
└────────────────────────┬──────────────────────────────────────────┘
                         │
                         ▼
┌───────────────────────────────────────────────────────────────────┐
│ Step 4: Configure Webhook                                         │
│ You: Get Webhook URL from Buildkite website                       │
│ We: Provide Webhook configuration guidance                        │
│ Acceptance: Pushing code to repo triggers Pipeline                │
│      Configure Webhook in GitHub repository Settings              │
└────────────────────────┬──────────────────────────────────────────┘
                         │
                         ▼
┌───────────────────────────────────────────────────────────────────┐
│ Step 5: Write Pipeline YAML                                       │
│ You: Write .buildkite/pipeline.yaml using template                │
│ We: Provide template and field descriptions                       │
│ Acceptance: Pipeline syntax correct, parses correctly on website  │
└────────────────────────┬──────────────────────────────────────────┘
                         │
                         ▼
┌───────────────────────────────────────────────────────────────────┐
│ Step 6: Validate Integration                                      │
│ You: Submit code, observe Pipeline run status                     │
│ We: Assist with troubleshooting                                   │
│ Acceptance: Job successfully executes on Ascend NPU               │
└────────────────────────┬──────────────────────────────────────────┘
                         │
                         ▼
               Integration Complete
```

## Detailed Steps

### Step 1: Generate Buildkite Agent Token

**Goal**: Create a Token so that the infrastructure team's Agent can connect to your Buildkite organization.

What you need to do:

1. **Verify your permissions**: You must be an **Admin** or **Organization Creator** of the Buildkite organization.
   - If you are not an admin, contact your project's Buildkite organization creator.
   - To check: Log in to [buildkite.com](https://buildkite.com), navigate to your organization, click **Settings** → **Members**, and see who has the Admin role.

2. **Generate Agent Token**:
   - Log in to [buildkite.com](https://buildkite.com)
   - Navigate to your organization → **Agents** → **Agent tokens**
   - Click **New Agent Token**
   - Fill in the description with naming format: `<project_name>_<cluster_name>`
     - Example: `vllm_omni_cn12_001`, `vllm_omni_hk001`
   - Click **Create Token**
   - **Copy and save the Token immediately** (it is only displayed once and cannot be viewed again after closing)
  ![生成 Agent Token](assets/user-manual-zh/image-29.png)
  ![生成 Agent Token](assets/user-manual-zh/image-25.png)
  ![生成 Agent Token](assets/user-manual-zh/image-26.png)

How to send the Token to us:

For Token security, send email to `ascendinfra@huawei.com`.

How to verify this step is complete:

- You have securely delivered the Token to the infrastructure team.
- The infrastructure team confirms receipt of the Token.

---

### Step 2: Create Queue

**Goal**: Create a queue to route CI tasks to the Ascend NPU cluster for execution.

Queue naming conventions:

| Cluster | NPU Model | Queue Name |
|---------|-----------|------------|
| CN12-001 | Ascend 910A3 | `ascend-a3` |
| HK-001 | Ascend 910A2B3 | `ascend-a2b3` |

> If your project needs to use both clusters simultaneously, you need to create two Tokens and two queues.

What you need to do:

1. Contact your Buildkite organization creator (admin) to create a queue on the Buildkite website:
   - Navigate to organization → **Queues** → **Create Queue**
   - The queue name must use the standard names from the table above (e.g., `ascend-a3`)

2. Inform the infrastructure team with the following details:
   - Project name
   - Git repository URL
   - Target cluster (CN12-001 or HK-001)
   - Corresponding queue name
   - The Token generated in Step 1

What we do:

- The infrastructure team will deploy the Buildkite Agent on the corresponding Kubernetes cluster after receiving the information.
- The Agent will register with Buildkite using your Token and listen for tasks on the specified queue.

How to verify this step is complete:

- Log in to [buildkite.com](https://buildkite.com) → navigate to your organization → **Agents**
- Find the corresponding Queue (e.g., `ascend-a3`)
- Check Agent status: **Connected column shows a green dot** ✅ indicating successful connection
- If it shows gray or red, the Agent is not connected. Contact the infrastructure team for troubleshooting


Queue: ascend-a3

| Agent Name | Version | Queue | Connected |
|------------|---------|-------|-----------|
| agent-abc123 | v3.80.0 | ascend-a3 | 🟢 ← Green = connected |
![创建 Queue](assets/user-manual-zh/image-27.png)
![创建 Queue](assets/user-manual-zh/image-28.png)
---

### Step 3: Create Pipeline on Buildkite Website

**Goal**: Create a Pipeline on the Buildkite website, link it to your GitHub repository, and configure basic settings.

What you need to do:

1. **Create Pipeline**:
   - Log in to [buildkite.com](https://buildkite.com)
   - Navigate to your organization → **Pipelines** → **New Pipeline**
   - Fill in the following configuration:

2. **Pipeline basic configuration**:
   - **Name**: Give your Pipeline a suitable name (e.g., project name + purpose, such as `vllm-npu-ci`)
   - **Repository**: Select or enter your GitHub repository URL (e.g., `https://github.com/<org>/<repo>`)
   - **Default Branch**: Set the default trigger branch (e.g., `main`)
   - **Pipeline Definition Source**: Choose to read Pipeline definition from repository
     - Select **Read pipeline definition from repository**
     - **File path**: Enter the Pipeline script file path, default is `.buildkite/pipeline.yml`

3. **Trigger conditions configuration** (optional):
   - After creating the Pipeline, go to **Settings** → **GitHub**
   - Configure trigger conditions:
     - **Trigger builds on pushes**: Trigger on push
     - **Trigger builds on pull requests**: Trigger on PR
   - You can choose to trigger only on specific branches or when specific files change

![创建 Pipeline](assets/user-manual-zh/image-30.png)
![创建 Pipeline](assets/user-manual-zh/image-31.png)

How to verify this step is complete:

- You can see the newly created Pipeline in the Pipelines list on the Buildkite website
- The Pipeline's **Repository** shows your GitHub repository URL
- The Pipeline's **Source** shows it reads from repository (`.buildkite/pipeline.yml`)

---

### Step 4: Configure Webhook

**Goal**: Enable GitHub repository events (pushes, PRs, etc.) to automatically trigger Buildkite Pipeline.



What you need to do:

1. **Get Webhook URL**:
   - Log in to [buildkite.com](https://buildkite.com)
   - Navigate to your organization → find the Pipeline created in Step 3
   - Go to Pipeline → **Settings** → **GitHub**
   - Find the **Webhook URL** and copy it
   - Format: `https://webhook.buildkite.com/deliver/xxxxxx`

2. **Configure Webhook in GitHub repository**:
   - Open your GitHub repository → **Settings** → **Webhooks** → **Add webhook**
   - **Payload URL**: Paste the Webhook URL from the previous step
   - **Content type**: Select `application/json`
   - **Secret**: Fill in as required by your team; leaving blank is not recommended for production environments
   - **Events**: Select **Let me select individual events**, then check:
     - `Pushes`
     - `Pull requests`
   - Click **Add webhook**
![配置 Webhook](assets/user-manual-zh/image-32.png)
![配置 Webhook](assets/user-manual-zh/image-33.png)
![配置 Webhook](assets/user-manual-zh/image-34.png)

How to verify this step is complete:

- On the GitHub Webhooks page, the newly added Webhook shows a green dot ✅
- Or push a test commit to the repository and check whether a new Build appears on the Buildkite website

---

### Step 5: Write Pipeline YAML

**Goal**: Define your CI task flow, telling Buildkite what tasks to execute and on what resources.

What you need to do:

1. Create a `.buildkite/` directory in your project repository root
2. Create `pipeline.yaml` (or `pipeline.yml`) in that directory
3. Write your Pipeline following the template below

Pipeline template:

Below is a complete example showing a typical flow of building an image and running tests on Ascend NPU:

```yaml
# Top-level env: required so Buildkite can interpolate variables in a step's top-level image: field
env:
  IMAGE_REGISTRY: "swr.cn-southwest-2.myhuaweicloud.com/base_image/opensourceways"
  IMAGE_NAME: "your-project-ci-npu"
  # Placeholder: replace with a BuildKit endpoint that actually exists and is reachable in the build step's cluster.
  # Do NOT copy a nonexistent Service name (e.g. buildkitd-arm64-service); ClusterIP is unreachable across clusters.
  # If your image bundles buildkit-acquire and the cluster has buildkitd-dispatcher (e.g. CN12), you can also acquire a lease endpoint.
  BUILDKITD_ADDR: "tcp://REPLACE_WITH_REACHABLE_BUILDKIT_ENDPOINT:1234"

steps:
  # Step 1: really build and push an image with buildctl (no local dockerd needed)
  - label: ":buildkit: Build and Push NPU Test Image"
    key: image-build
    image: "your-org/buildctl-client:fixed-tag" # Replace with a pinned image containing buildctl
    agents:
      queue: "ascend-a3" # CN12; when switching queues (e.g. HK-001 ascend-a2b3) confirm BuildKit exists in that cluster
      resource_class: "npu-2"
    plugins:
      - kubernetes:
          # KubernetesPlugin.metadata in agent-stack-k8s 0.40.0 (copied to Job and Pod template)
          # It belongs here, not under podSpec / podSpecPatch. Injects mTLS certs and SWR docker config.
          metadata:
            annotations:
              vault.hashicorp.com/agent-init-first: "true"
              vault.hashicorp.com/agent-inject: "true"
              vault.hashicorp.com/agent-pre-populate-only: "true"
              vault.hashicorp.com/role: "buildkitd"
              vault.hashicorp.com/secret-volume-path: "/home/user/.docker/"
              vault.hashicorp.com/agent-service-account-token-volume-name: "token-vol"
              vault.hashicorp.com/tls-skip-verify: "true"
              vault.hashicorp.com/agent-inject-secret-ca.pem: "internal/data/ascend/buildkitd"
              vault.hashicorp.com/agent-inject-secret-cert.pem: "internal/data/ascend/buildkitd"
              vault.hashicorp.com/agent-inject-secret-key.pem: "internal/data/ascend/buildkitd"
              vault.hashicorp.com/agent-inject-secret-config.json: "internal/data/ascend/buildkitd"
              vault.hashicorp.com/agent-inject-template-ca.pem: "{{- with secret \"internal/data/ascend/buildkitd\" -}}{{ .Data.data.RootCA }}{{- end }}"
              vault.hashicorp.com/agent-inject-template-cert.pem: "{{- with secret \"internal/data/ascend/buildkitd\" -}}{{ .Data.data.ClientCaCert }}{{- end }}"
              vault.hashicorp.com/agent-inject-template-key.pem: "{{- with secret \"internal/data/ascend/buildkitd\" -}}{{ .Data.data.ClientCaKey }}{{- end }}"
              vault.hashicorp.com/agent-inject-template-config.json: "{{- with secret \"internal/data/ascend/buildkitd\" -}}{{ .Data.data.dockerConfig }}{{- end }}"
    command: |
      set -euo pipefail
      IMAGE="${IMAGE_REGISTRY}/${IMAGE_NAME}:${BUILDKITE_COMMIT}"
      buildctl --addr "${BUILDKITD_ADDR}" \
        --tlscacert /home/user/.docker/ca.pem \
        --tlscert /home/user/.docker/cert.pem \
        --tlskey /home/user/.docker/key.pem \
        build \
        --frontend dockerfile.v0 \
        --local context=. --local dockerfile=. \
        --output "type=image,name=${IMAGE},push=true"

  # Step 2: run the exact image pushed in step 1 (top-level step image: interpolates top-level env)
  - label: "🧪 NPU Unit Test"
    depends_on: image-build
    key: npu-test
    image: "${IMAGE_REGISTRY}/${IMAGE_NAME}:${BUILDKITE_COMMIT}"
    agents:
      queue: "ascend-a3"
      resource_class: "npu-2"
    command: |
      set -euo pipefail
      pytest -v -s -m 'npu'
```

Key field descriptions:

| Field | Meaning | Example | Description |
|-------|---------|---------|-------------|
| `label` | Task display name | `🧪 NPU Unit Test` | Task name shown on Buildkite website, supports emoji |
| `key` | Unique task identifier | `npu-test` | Used for dependency references between tasks, must be unique within a Pipeline |
| `depends_on` | Dependency on prior task | `image-build` | Specifies which task must complete before this one runs |
| `agents.queue` | **Queue name** | `ascend-a3` | **Required**, specifies which queue to execute the task on, must match the queue name created in Step 2 |
| `agents.resource_class` | **NPU resource spec** | `npu-2` | **Required**, specifies how many NPU cards are needed |
| `image` | Runtime image | `registry/your-image:tag` | Container image used for task execution |
| `command` | Execute command | `pytest -v` | Actual shell command to execute |
| `env` | Environment variables | `KEY: value` | Environment variables passed to the task |
| `if` | Trigger condition | `build.branch == "main"` | Only execute this task when condition is met |
| `plugins.kubernetes.metadata.annotations` | Pod/Job annotations | See template | Copied to Job and Pod template by agent-stack-k8s 0.40.0 (not a `podSpecPatch` field); used for Vault injection, which also requires `agent-inject-secret-*` and templates |

Resource class (resource_class) selection:

| Queue | `resource_class` | NPU cards | CPU (cores) | Memory |
|---|---|---|---|---|
| `ascend-a3`（CN12） | `npu-2` | 2 | 39 | 225Gi |
| `ascend-a3`（CN12） | `npu-4` | 4 | 78 | 450Gi |
| `ascend-a3`（CN12） | `npu-8` | 8 | 156 | 900Gi |
| `ascend-a3`（CN12） | `npu-16` | 16 | 312 | 1800Gi |
| `ascend-a2b3`（HK-001） | `npu-1` | 1 | 23 | 64Gi |
| `ascend-a2b3`（HK-001） | `npu-2` | 2 | 46 | 128Gi |
| `ascend-a2b3`（HK-001） | `npu-4` | 4 | 92 | 256Gi |
| `ascend-a2b3`（HK-001） | `npu-8` | 8 | 184 | 256Gi |
| `ascend-a3-offload` / `ascend-a3-offload-test` | `npu-2` | 2 | 39 | 128Gi |
| `ascend-a3-offload` / `ascend-a3-offload-test` | `npu-4` | 4 | 78 | 256Gi |
| `ascend-a3-offload` / `ascend-a3-offload-test` | `npu-8` | 8 | 156 | 512Gi |
| `ascend-a3-offload` / `ascend-a3-offload-test` | `npu-16` | 16 | 312 | 1024Gi |
| `ascend-310p`（gy-003） | `npu-1` | 1 | 11 | 40Gi |
| `ascend-310p`（gy-003） | `npu-2` | 2 | 22 | 80Gi |
| `ascend-310p`（gy-003） | `npu-4` | 4 | 44 | 160Gi |
| `ascend-a5`（wlcb-002） | `npu-2` | 2 | 82 | 256Gi |
| `ascend-a5`（wlcb-002） | `npu-4` | 4 | 164 | 512Gi |
| `ascend-a5`（wlcb-002） | `npu-8` | 8 | 328 | 1024Gi |

**Match `resource_class` to the exact queue**: values below come from `agent-stack-k8s.config.resource-classes` in `projects/vllm-project/vllm-omni/*/values.yaml`. Do not copy `ascend-a3-offload*` memory values onto the main queues:

- Main queue `ascend-a3` has no `npu-1`; `ascend-a2b3` has no `npu-16` (its `npu-8` is 184C/256Gi, not 512Gi).
- `ascend-310p` (gy-003), `ascend-a5` (wlcb-002), `ascend-a3-offload` and `ascend-a3-offload-test` are also configured queues; confirm your pipeline is authorized for the queue you select.
- Prerequisites for the example YAML: (1) replace the build step `image` with a pinned image containing `buildctl` and provide a working `Dockerfile` at repo root; (2) replace the `BUILDKITD_ADDR` placeholder with a BuildKit endpoint reachable **within the build queue's cluster** (or use your platform-provided lease mechanism): on clusters such as CN12 you can request a lease endpoint via `buildkit-acquire --dispatcher http://buildkitd-dispatcher.buildkitd:8080` (the client binary must be present in the image); note that HK-001 (`ascend-a2b3`) currently configures static `buildkitd` with `replicaCount: 0` and has no `buildkitd-dispatcher` Application, so static Service defaults do not apply there; (3) confirm the Vault role/secrets and SWR push namespace are authorized for your project (the example follows the deployment's existing `internal/data/ascend/buildkitd` credential shape). Prefer a preconfigured builder supplied by the infrastructure team when available.

How to verify this step is complete:

- Commit `pipeline.yaml` to your repository
- On the Buildkite website, navigate to the corresponding Pipeline and verify it parses correctly and displays the Pipeline structure
- No syntax errors are shown

---

### Step 6: Validate Integration

Complete validation flow:

1. **Confirm Agent is connected**
   - Log in to [buildkite.com](https://buildkite.com) → your organization → **Agents**
   - Confirm the Agent under the corresponding Queue shows **green Connected** ✅

2. **Trigger a test run**
   - Push a code change to your repository (or create a PR)
   - Wait a few seconds and check if a new Build appears on the Buildkite website

3. **Observe Pipeline execution**
   - Navigate to the Build → view Pipeline execution flow
   - Confirm the status of each Step:
     - 🟢 Green: Success
     - 🔴 Red: Failed
     - 🟡 Yellow: Running
     - ⚪ Gray: Waiting

4. **Confirm task executed on Ascend NPU**
   - Click any Step to view detailed logs
   - Logs should show NPU-related output (e.g., results from `npu-smi info`)

Validation checklist:

- [ ] Agent Token has been generated and securely delivered to the infrastructure team
- [ ] Queue has been created with a standard name (`ascend-a3` or `ascend-a2b3`)
- [ ] Agent for the corresponding Queue on Buildkite website shows green Connected
- [ ] Pipeline has been created on Buildkite website and linked to the correct GitHub repository
- [ ] Webhook has been configured in the GitHub repository and is functioning properly
- [ ] `.buildkite/pipeline.yml` has been committed to the repository
- [ ] After pushing code, Buildkite automatically triggered a Build
- [ ] Job in the Build successfully executed on Ascend NPU

---

## FAQ

**Q1: How do I find out who my organization creator is?**

Log in to [buildkite.com](https://buildkite.com) → navigate to your organization → **Settings** → **Members**, and look for users with the **Admin** role.

**Q2: What if the Agent connection status is not green?**

- Check whether the Token was correctly delivered to the infrastructure team
- Confirm the Queue name matches the queue that the infrastructure team's deployed Agent is listening on
- Contact the infrastructure team to troubleshoot Agent deployment status

**Q3: No Build was triggered after pushing code?**

- Check whether the GitHub Webhook configuration is correct and if there are recent successful delivery records in the Webhook list
- Confirm the `.buildkite/pipeline.yaml` file path and format are correct
- Check whether the Pipeline's Source Code settings point to the correct repository and branch

**Q4: How to view task execution logs?**

On the Buildkite website → navigate to a specific Build → click any Step → the right panel shows real-time log output.

**Q5: What if my project needs to use multiple clusters simultaneously?**

- Generate independent Agent Tokens for each cluster (e.g., `project_cn12_001`, `project_hk001`)
- Route tasks to different clusters using different `queue` fields in the Pipeline:
  ```yaml
  - label: "Test on A3"
    agents:
      queue: "ascend-a3"
      resource_class: "npu-2"
    command: ...

  - label: "Test on A2B3"
    agents:
      queue: "ascend-a2b3"
      resource_class: "npu-2"
    command: ...
  ```

---

## Feedback & Support

If you encounter any issues during integration, please report them through:

- **Open a discussion**: [https://github.com/ascend-gha-runners/docs/discussions](https://github.com/ascend-gha-runners/docs/discussions)
- When submitting, please provide:
  - Project name and Git repository URL
  - Issue description and error log screenshots
  - Completed steps and where you are stuck

---

*Document version: v2.0*  
*Last updated: 2026-04-28*