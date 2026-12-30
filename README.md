# Ascend GitHub Action Runners

Self-hosted [GitHub Actions](https://docs.github.com/en/actions) and [Buildkite](https://buildkite.com) runners running on **Ascend NPU** (Huawei AI accelerators), offered as a managed CI service for open-source AI/ML projects. Jobs run on real Ascend chips (Atlas 300I DUO / 800 A2 / A3) with the CANN software stack, so you can build and test NPU workloads without owning the hardware — see [which projects already use it](https://ascend-gha-runners.github.io/docs/Repo/).

> Access is **not self-serve**: install the [`ascend-runner-mgmt`](https://github.com/apps/ascend-runner-mgmt) GitHub App (or send a PAT) and contact `ascendinfra@huawei.com` to activate. See the integration guides below.

## Documentation

Rendered site: **https://ascend-gha-runners.github.io/docs/** — 完整页面导航以 `mkdocs.yml` 的 `nav` 为唯一事实源，本文件不手抄页面清单。

### Integration guides

| CI | English | 中文 |
|---|---|---|
| GitHub Actions | [user-manual-gha-en.md](docs/user-manual-gha-en.md) | [user-manual-gha-zh.md](docs/user-manual-gha-zh.md) |
| Buildkite | [user-manual-buildkite-en.md](docs/user-manual-buildkite-en.md) | [user-manual-buildkite-zh.md](docs/user-manual-buildkite-zh.md) |

### Reference

页面入口见在线站点（或 `mkdocs.yml` 的 `nav`）：平台特性（`docs/feature.md`）、已接入仓库列表（`docs/Repo.md`）、设计部署（`docs/ci-infrastructure-deployment-zh.md`）等。

## Feedback

Open a [discussion](https://github.com/ascend-gha-runners/docs/discussions) or an [issue](https://github.com/ascend-gha-runners/docs/issues).
