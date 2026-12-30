# Ascend GitHub Action Runners

Self-hosted [GitHub Actions](https://docs.github.com/en/actions) and [Buildkite](https://buildkite.com) runners running on **Ascend NPU** (Huawei AI accelerators), offered as a managed CI service for open-source AI/ML projects. Jobs run on real Ascend chips (Atlas 300I DUO / 800 A2 / A3) with the CANN software stack, so you can build and test NPU workloads without owning the hardware — see [which projects already use it](https://ascend-gha-runners.github.io/docs/Repo/).

> Access is **not self-serve**: install the [`ascend-runner-mgmt`](https://github.com/apps/ascend-runner-mgmt) GitHub App (or send a PAT) and contact `ascendinfra@huawei.com` to activate. See the integration guides below.

## Repository map

This repo holds two things: the **published MkDocs site** and the **automation that maintains it**.
Start from the four groups below and drill down only where needed.

- **Site**: `mkdocs.yml` (page structure = `nav`) · `docs/` (pages and assets, incl. `assets/problem-tree.json`) · `drafts/` (unpublished drafts)
- **Automation**: `scripts/` (scripts, libraries, tests and data — index: [`scripts/README.md`](scripts/README.md)) · `.github/` (CI workflows, issue templates) · `.claude/` (agent skills: `ci-incident-triage`, `case-induction`)
- **Generated artifacts**: `case-induction/tree-view.md` (generated worksheet; raw dumps stay outside the repo)
- **Entry points**: `README.md` (humans — this page) · `AGENTS.md` / `CLAUDE.md` (AI agents; `CLAUDE.md` just imports `AGENTS.md`)

Map rule: top level lists groups + pointers only, details live one level down (site → `mkdocs.yml`
`nav`; scripts → `scripts/README.md`; rules → the skills). These maps and `AGENTS.md`'s 仓库地图 cover every
top-level entry, `scripts/README.md` covers every file under `scripts/`; keep both grouped and in sync when
files move — enforced by `scripts/ci-audit/test_consistency.py`.

## Documentation

Rendered site: **https://ascend-gha-runners.github.io/docs/** — the page structure is defined by `mkdocs.yml` (`nav`); this file does not duplicate the page list.

### Integration guides

| CI | English | 中文 |
|---|---|---|
| GitHub Actions | [user-manual-gha-en.md](docs/user-manual-gha-en.md) | [user-manual-gha-zh.md](docs/user-manual-gha-zh.md) |
| Buildkite | [user-manual-buildkite-en.md](docs/user-manual-buildkite-en.md) | [user-manual-buildkite-zh.md](docs/user-manual-buildkite-zh.md) |

### Reference

See the rendered site above (or `mkdocs.yml`'s `nav`) for the full page index.

## Feedback

Open a [discussion](https://github.com/ascend-gha-runners/docs/discussions) or an [issue](https://github.com/ascend-gha-runners/docs/issues).
