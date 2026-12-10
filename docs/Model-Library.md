# Model Library

Model repositories physically present on the CI shared disks, reconciled daily from the [sync-tools](https://github.com/ascend-gha-runners/sync-tools) disk scan and compared with the upstream HuggingFace / ModelScope repositories.

- **Model repositories:** 1146 across 11 clusters
- **Up to date:** 858 · **Upstream updated:** 187 · **Unknown:** 101
- **Source:** `ledger/scan-20261210-48601848577 (overlay on main)`
- **Version check:** HuggingFace exact commit (`refs/main` vs API `sha`); ModelScope download time vs upstream `LastUpdatedTime`

> `✅ up to date` = local copy matches the upstream revision · `⬆️ upstream updated` = upstream has a newer revision than at least one copy on disk · `❓ unknown` = gated/private repo, API error, or the scan ledger has no local revision yet.

> Only entries seen by the latest disk scan are listed; ledger entries that were not found on disk (empty shells, deleted or not-yet-scanned paths) are omitted.

## By cluster

| Cluster | Models | Up to date | Upstream updated | Unknown | Datasets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `hk001` | 616 | 517 | 87 | 12 | 98 |
| `cn12-001` | 460 | 317 | 103 | 40 | 138 |
| `mind3` | 343 | 235 | 65 | 43 | 75 |
| `aiframe` | 323 | 227 | 64 | 32 | 85 |
| `gy004` | 275 | 178 | 55 | 42 | 44 |
| `gy005` | 439 | 301 | 91 | 47 | 161 |
| `gy003` | 439 | 301 | 91 | 47 | 161 |
| `gy001` | 533 | 425 | 96 | 12 | 96 |
| `wlcb001` | 490 | 401 | 78 | 11 | 97 |
| `sh001` | 133 | 92 | 26 | 15 | 34 |
| `sh002` | 9 | 8 | 1 | 0 | 3 |

## Models

| Model | Platform | Clusters | Local revision | Upstream latest | Status | Detail |
| :--- | :---: | :--- | :--- | :--- | :---: | :--- |
| [answerdotai/answerai-colbert-small-v1](https://huggingface.co/answerdotai/answerai-colbert-small-v1) | HF | hk001, gy001, wlcb001 | `934fa8bb` (hk001), `c72aa89b` (gy001, wlcb001) | `934fa8bb` · 2026-08-17 | ⬆️ upstream updated | local commit differs from upstream |
| [nv-community/audio-flamingo-3-hf](https://modelscope.cn/models/nv-community/audio-flamingo-3-hf) | MS | hk001, gy001, wlcb001 | master · 2025-12-23 | master · 2026-04-16 | ⬆️ upstream updated | upstream updated after download |
| [Edge0/Audio8-TTS-Preview-0.6b](https://huggingface.co/Edge0/Audio8-TTS-Preview-0.6b) | HF | gy005, gy003 | `f07040f3` | `20e519d6` · 2026-10-27 | ⬆️ upstream updated | local commit differs from upstream |
| [ZhipuAI/chatglm2-6b](https://modelscope.cn/models/ZhipuAI/chatglm2-6b) | MS | cn12-001, gy004, gy005, gy003 | master · 2025-12-13 | master · 2026-01-20 | ⬆️ upstream updated | upstream updated after download |
| [ModernVBERT/colmodernvbert-merged](https://huggingface.co/ModernVBERT/colmodernvbert-merged) | HF | hk001, gy001, wlcb001 | `60a93ba8` (gy001, wlcb001), `a8b921f1` (hk001) | `a8b921f1` · 2026-08-20 | ⬆️ upstream updated | local commit differs from upstream |
| [vidore/colpali-v1.3-hf](https://huggingface.co/vidore/colpali-v1.3-hf) | HF | hk001, gy001, wlcb001 | `133a9eb0` (hk001), `7d3c8ab1` (gy001, wlcb001) | `133a9eb0` · 2026-08-17 | ⬆️ upstream updated | local commit differs from upstream |
| [athrael-soju/colqwen3.5-4.5B-v3](https://huggingface.co/athrael-soju/colqwen3.5-4.5B-v3) | HF | hk001, gy001, wlcb001 | `a074904b` (gy001, wlcb001), `c4ea4b92` (hk001) | `c4ea4b92` · 2026-08-21 | ⬆️ upstream updated | local commit differs from upstream |
| [athrael-soju/ColUltraVBERT](https://huggingface.co/athrael-soju/ColUltraVBERT) | HF | hk001 | `509adbab` | `486d2f2f` · 2026-10-27 | ⬆️ upstream updated | local commit differs from upstream |
| [nv-community/Cosmos3-Nano](https://modelscope.cn/models/nv-community/Cosmos3-Nano) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-08-31 | master · 2026-11-13 | ⬆️ upstream updated | upstream updated after download |
| [neuralmagic/DeepSeek-Coder-V2-Lite-Instruct-FP8](https://modelscope.cn/models/neuralmagic/DeepSeek-Coder-V2-Lite-Instruct-FP8) | MS | cn12-001 | master · 2025-09-04 | master · 2026-12-08 | ⬆️ upstream updated | upstream updated after download |
| [deepseek-ai/DeepSeek-OCR](https://huggingface.co/deepseek-ai/DeepSeek-OCR) | HF | hk001, cn12-001, gy004, gy005, gy003, gy001, wlcb001 | `968c9031` (cn12-001, gy003, gy004, +1), `9f30c71f` (gy001, hk001, wlcb001) | `9f30c71f` · 2025-11-04 | ⬆️ upstream updated | local commit differs from upstream |
| [unsloth/DeepSeek-V3.1-BF16](https://modelscope.cn/models/unsloth/DeepSeek-V3.1-BF16) | MS | cn12-001, gy005, gy003 | master · 2026-07-30 | master · 2026-07-16 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Eco-Tech/DeepSeek-V4-Flash-0731-w8a8](https://modelscope.cn/models/Eco-Tech/DeepSeek-V4-Flash-0731-w8a8) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-12-03 | master · 2026-12-03 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Eco-Tech/DeepSeek-V4-Pro-0813-w4a8](https://modelscope.cn/models/Eco-Tech/DeepSeek-V4-Pro-0813-w4a8) | MS | gy004, gy005, gy003, sh001 | master · 2026-11-13 | master · 2026-12-03 | ⬆️ upstream updated | upstream updated after download |
| [Eco-Tech/DeepSeek-V4.1-Flash-W4A8](https://modelscope.cn/models/Eco-Tech/DeepSeek-V4.1-Flash-W4A8) | MS | gy005, gy003 | master · 2026-09-29 | master · 2026-10-28 | ⬆️ upstream updated | upstream updated after download |
| [fishaudio/drama-3](https://huggingface.co/fishaudio/drama-3) | HF | hk001, cn12-001, mind3, aiframe, gy001, wlcb001, sh001 | `78e5ab79` (gy001, wlcb001), `b2b5ee99` (aiframe, cn12-001, hk001, +2) | `78e5ab79` · 2026-10-29 | ⬆️ upstream updated | local commit differs from upstream |
| [intfloat/e5-mistral-7b-instruct](https://modelscope.cn/models/intfloat/e5-mistral-7b-instruct) | MS | cn12-001, gy004, gy005, gy003 | master · 2025-12-03 | master · 2026-04-03 | ⬆️ upstream updated | upstream updated after download |
| [baidu/ERNIE-4.5-21B-A3B-PT](https://modelscope.cn/models/baidu/ERNIE-4.5-21B-A3B-PT) | MS | cn12-001, gy004 | master · 2026-08-27 | master · 2026-11-05 | ⬆️ upstream updated | upstream updated after download |
| [LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct](https://modelscope.cn/models/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct) | MS | cn12-001 | master · 2025-12-13 | master · 2026-02-07 | ⬆️ upstream updated | upstream updated after download |
| [black-forest-labs/FLUX.1-dev](https://modelscope.cn/models/black-forest-labs/FLUX.1-dev) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-29 | master · 2026-11-23 | ⬆️ upstream updated | upstream updated after download |
| [black-forest-labs/FLUX.2-dev](https://modelscope.cn/models/black-forest-labs/FLUX.2-dev) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-31 | master · 2026-11-25 | ⬆️ upstream updated | upstream updated after download |
| [neuralmagic/gemma-2-2b-it-FP8](https://modelscope.cn/models/neuralmagic/gemma-2-2b-it-FP8) | MS | cn12-001 | master · 2025-09-04 | master · 2026-12-08 | ⬆️ upstream updated | upstream updated after download |
| [google/gemma-4-26B-A4B-it](https://modelscope.cn/models/google/gemma-4-26B-A4B-it) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-08-25 | master · 2026-07-21 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [google/gemma-4-31B-it](https://modelscope.cn/models/google/gemma-4-31B-it) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-09-11 | master · 2026-07-21 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [google/gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it) | HF | hk001, gy001, wlcb001 | `4adf1574` (hk001), `b324173c` (gy001, wlcb001) | `4adf1574` · 2026-11-03 | ⬆️ upstream updated | local commit differs from upstream |
| [google/gemma-4-E2B-it](https://modelscope.cn/models/google/gemma-4-E2B-it) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2026-07-15 | master · 2026-11-04 | ⬆️ upstream updated | upstream updated after download |
| [google/gemma-4-E4B-it](https://modelscope.cn/models/google/gemma-4-E4B-it) | MS | hk001, cn12-001, aiframe, gy004, gy005, gy003, gy001, wlcb001 | master · 2026-11-12 | master · 2026-11-04 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [ZhipuAI/glm-4-9b-chat](https://modelscope.cn/models/ZhipuAI/glm-4-9b-chat) | MS | cn12-001, gy004, gy005, gy003 | master · 2025-12-13 | master · 2026-01-20 | ⬆️ upstream updated | upstream updated after download |
| [ZhipuAI/GLM-4.1V-9B-Thinking](https://modelscope.cn/models/ZhipuAI/GLM-4.1V-9B-Thinking) | MS | cn12-001 | master · 2025-12-13 | master · 2026-07-22 | ⬆️ upstream updated | upstream updated after download |
| [ZhipuAI/GLM-4.5V](https://modelscope.cn/models/ZhipuAI/GLM-4.5V) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-11 | master · 2026-01-20 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [ZhipuAI/GLM-5](https://modelscope.cn/models/ZhipuAI/GLM-5) | MS | cn12-001 | master · 2026-04-13 | master · 2026-08-11 | ⬆️ upstream updated | upstream updated after download |
| [Eco-Tech/GLM-5-w4a8](https://modelscope.cn/models/Eco-Tech/GLM-5-w4a8) | MS | cn12-001, gy005, gy003 | master · 2026-07-30 | master · 2026-08-10 | ⬆️ upstream updated | upstream updated after download |
| [Eco-Tech/GLM-5.1-w4a8](https://modelscope.cn/models/Eco-Tech/GLM-5.1-w4a8) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-04-28 | master · 2026-08-10 | ⬆️ upstream updated | upstream updated after download |
| [Eco-Tech/GLM-5.1-w8a8c8](https://modelscope.cn/models/Eco-Tech/GLM-5.1-w8a8c8) | MS | gy005, gy003 | master · 2026-08-06 | master · 2026-08-14 | ⬆️ upstream updated | upstream updated after download |
| [RedHatAI/GLM-5.2-speculator.dspark](https://modelscope.cn/models/RedHatAI/GLM-5.2-speculator.dspark) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-12-10 | master · 2026-08-28 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Eco-Tech/GLM-5.2-w8a8](https://modelscope.cn/models/Eco-Tech/GLM-5.2-w8a8) | MS | gy004, gy005, gy003 | master · 2026-09-10 | master · 2026-08-10 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Eco-Tech/GLM-5.2-w8a8c8](https://modelscope.cn/models/Eco-Tech/GLM-5.2-w8a8c8) | MS | cn12-001, gy005, gy003 | master · 2026-09-04 | master · 2026-11-14 | ⬆️ upstream updated | upstream updated after download |
| [Eco-Tech/GLM-5.2-W8A8C8-mxfp8](https://modelscope.cn/models/Eco-Tech/GLM-5.2-W8A8C8-mxfp8) | MS | gy005, gy003, sh001 | master · 2026-09-29 | master · 2026-11-14 | ⬆️ upstream updated | upstream updated after download |
| [Eco-Tech/GLM-5.3-Flash-w8a8](https://modelscope.cn/models/Eco-Tech/GLM-5.3-Flash-w8a8) | MS | hk001, cn12-001, gy004, gy005, gy003, gy001, wlcb001, sh001 | master · 2026-10-31 | master · 2026-10-26 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Eco-Tech/GLM-5.3-Flash-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/GLM-5.3-Flash-w8a8-mxfp8) | MS | gy005, gy003, sh001 | master · 2026-10-29 | master · 2026-11-14 | ⬆️ upstream updated | upstream updated after download |
| [Eco-Tech/GLM-5.3-w4a4c8-mxfp4](https://modelscope.cn/models/Eco-Tech/GLM-5.3-w4a4c8-mxfp4) | MS | sh001 | master · 2026-11-18 | master · 2026-11-24 | ⬆️ upstream updated | upstream updated after download |
| [Eco-Tech/GLM-5.3-w8a8c8](https://modelscope.cn/models/Eco-Tech/GLM-5.3-w8a8c8) | MS | hk001, cn12-001, gy004, gy005, gy003, gy001, wlcb001, sh001 | master · 2026-10-31 | master · 2026-11-14 | ⬆️ upstream updated | upstream updated after download |
| [Eco-Tech/GLM-5.3-W8A8C8-mxfp8](https://modelscope.cn/models/Eco-Tech/GLM-5.3-W8A8C8-mxfp8) | MS | sh001 | master · 2026-11-05 | master · 2026-11-14 | ⬆️ upstream updated | upstream updated after download |
| [unsloth/gpt-oss-20b-BF16](https://modelscope.cn/models/unsloth/gpt-oss-20b-BF16) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-08-25 | master · 2026-10-05 | ⬆️ upstream updated | upstream updated after download |
| [ibm-granite/granite-vision-4.1-4b](https://huggingface.co/ibm-granite/granite-vision-4.1-4b) | HF | hk001 | `12e928af` | `d5c696ea` · 2026-12-02 | ⬆️ upstream updated | local commit differs from upstream |
| [lightonai/GTE-ModernColBERT-v1](https://huggingface.co/lightonai/GTE-ModernColBERT-v1) | HF | hk001, gy001, wlcb001 | `25f6f7bb` (hk001), `cbbe5336` (gy001, wlcb001) | `25f6f7bb` · 2026-08-17 | ⬆️ upstream updated | local commit differs from upstream |
| [Alibaba-NLP/gte-multilingual-base](https://huggingface.co/Alibaba-NLP/gte-multilingual-base) | HF | hk001, gy001, wlcb001 | `6dde5e2e` (hk001), `9bbca17d` (gy001, wlcb001) | `6dde5e2e` · 2026-11-21 | ⬆️ upstream updated | local commit differs from upstream |
| [Alibaba-NLP/gte-multilingual-reranker-base](https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base) | HF | hk001, gy001, wlcb001 | `8215cf04` (gy001, wlcb001), `9ba3cad4` (hk001) | `9ba3cad4` · 2026-11-21 | ⬆️ upstream updated | local commit differs from upstream |
| [jinaai/jina-colbert-v2](https://huggingface.co/jinaai/jina-colbert-v2) | HF | hk001, gy001, wlcb001 | `4552c4dc` (gy001, wlcb001), `a9dc5cd7` (hk001) | `a9dc5cd7` · 2026-08-20 | ⬆️ upstream updated | local commit differs from upstream |
| [jinaai/jina-embeddings-v3](https://modelscope.cn/models/jinaai/jina-embeddings-v3) | MS | gy001 | master · 2025-11-06 | master · 2026-04-10 | ⬆️ upstream updated | upstream updated after download |
| [jinaai/jina-embeddings-v4](https://modelscope.cn/models/jinaai/jina-embeddings-v4) | MS | gy001 | master · 2025-11-06 | master · 2026-04-09 | ⬆️ upstream updated | upstream updated after download |
| [jinaai/jina-reranker-v3](https://huggingface.co/jinaai/jina-reranker-v3) | HF | hk001, gy001, wlcb001 | `10fb694f` (gy001, wlcb001), `d7d7e73b` (hk001) | `d7d7e73b` · 2026-08-10 | ⬆️ upstream updated | local commit differs from upstream |
| [jd-opensource/JoyAI-Video-Edit-Diffusers](https://modelscope.cn/models/jd-opensource/JoyAI-Video-Edit-Diffusers) | MS | gy004, gy005, gy003 | master · 2026-08-19 | master · 2026-10-19 | ⬆️ upstream updated | upstream updated after download |
| [moonshotai/Kimi-K2-Thinking](https://modelscope.cn/models/moonshotai/Kimi-K2-Thinking) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-09-04 | master · 2026-01-30 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [moonshotai/Kimi-K2.5](https://huggingface.co/moonshotai/Kimi-K2.5) | HF | hk001, gy001, wlcb001 | `4d01dfe0` | `94b44e57` · 2026-11-20 | ⬆️ upstream updated | local commit differs from upstream |
| [Eco-Tech/Kimi-K3-DSpark-MLA-NPU](https://modelscope.cn/models/Eco-Tech/Kimi-K3-DSpark-MLA-NPU) | MS | gy005, gy003 | master · 2026-10-26 | master · 2026-12-02 | ⬆️ upstream updated | upstream updated after download |
| [Eco-Tech/Kimi-K3-w4a8-mxfp-quarot](https://modelscope.cn/models/Eco-Tech/Kimi-K3-w4a8-mxfp-quarot) | MS | sh001 | master · 2026-10-09 | master · 2026-11-25 | ⬆️ upstream updated | upstream updated after download |
| [moonshotai/Kimi-Linear-48B-A3B-Instruct](https://modelscope.cn/models/moonshotai/Kimi-Linear-48B-A3B-Instruct) | MS | hk001, cn12-001, gy001, wlcb001 | master · 2026-07-07 | master · 2026-01-08 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [poolside/Laguna-XS.2](https://modelscope.cn/models/poolside/Laguna-XS.2) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-08-29 | master · 2026-09-22 | ⬆️ upstream updated | upstream updated after download |
| [LiquidAI/LFM2-8B-A1B](https://modelscope.cn/models/LiquidAI/LFM2-8B-A1B) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-08-28 | master · 2026-11-09 | ⬆️ upstream updated | upstream updated after download |
| [LiquidAI/LFM2.5-1.2B-Instruct](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct) | HF | hk001, gy001, wlcb001 | `6314d2b7` (gy001, wlcb001), `b9d816ab` (hk001) | `b9d816ab` · 2026-11-03 | ⬆️ upstream updated | local commit differs from upstream |
| [LiquidAI/LFM2.5-1.2B-Instruct](https://modelscope.cn/models/LiquidAI/LFM2.5-1.2B-Instruct) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-08-28 | master · 2026-11-04 | ⬆️ upstream updated | upstream updated after download |
| [inclusionAI/Ling-lite](https://modelscope.cn/models/inclusionAI/Ling-lite) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-11-16 | master · 2025-12-30 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [inclusionAI/LLaDA2.0-mini](https://modelscope.cn/models/inclusionAI/LLaDA2.0-mini) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-29 | master · 2026-04-13 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [nvidia/llama-nemotron-embed-1b-v2](https://huggingface.co/nvidia/llama-nemotron-embed-1b-v2) | HF | hk001, gy001, wlcb001 | `113abe4a` (hk001), `b4caa845` (gy001, wlcb001) | `113abe4a` · 2026-05-20 | ⬆️ upstream updated | local commit differs from upstream |
| [nvidia/llama-nemotron-embed-vl-1b-v2](https://huggingface.co/nvidia/llama-nemotron-embed-vl-1b-v2) | HF | hk001, gy001, wlcb001 | `582e3bf7` (hk001), `6ebd5420` (gy001, wlcb001) | `582e3bf7` · 2026-07-07 | ⬆️ upstream updated | local commit differs from upstream |
| [nvidia/llama-nemotron-rerank-1b-v2](https://huggingface.co/nvidia/llama-nemotron-rerank-1b-v2) | HF | hk001, gy001, wlcb001 | `82876565` (hk001), `8fd3e5d9` (gy001, wlcb001) | `82876565` · 2026-08-26 | ⬆️ upstream updated | local commit differs from upstream |
| [nvidia/llama-nemotron-rerank-vl-1b-v2](https://huggingface.co/nvidia/llama-nemotron-rerank-vl-1b-v2) | HF | hk001, gy001, wlcb001 | `b8a9987b` (hk001), `edc083f4` (gy001, wlcb001) | `b8a9987b` · 2026-10-01 | ⬆️ upstream updated | local commit differs from upstream |
| [llava-hf/LLaVA-NeXT-Video-7B-hf](https://modelscope.cn/models/llava-hf/LLaVA-NeXT-Video-7B-hf) | MS | gy001 | master · 2025-10-25 | master · 2025-11-11 | ⬆️ upstream updated | upstream updated after download |
| [llava-hf/llava-v1.6-mistral-7b-hf](https://modelscope.cn/models/llava-hf/llava-v1.6-mistral-7b-hf) | MS | gy001 | master · 2025-10-25 | master · 2025-12-23 | ⬆️ upstream updated | upstream updated after download |
| [Lightricks/LTX-2](https://modelscope.cn/models/Lightricks/LTX-2) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-31 | master · 2026-10-28 | ⬆️ upstream updated | upstream updated after download |
| [neuralmagic/Meta-Llama-3-8B-Instruct-quantized.w8a8](https://modelscope.cn/models/neuralmagic/Meta-Llama-3-8B-Instruct-quantized.w8a8) | MS | cn12-001 | master · 2025-12-13 | master · 2026-12-08 | ⬆️ upstream updated | upstream updated after download |
| [neuralmagic/Meta-Llama-3.1-70B-Instruct-FP8](https://modelscope.cn/models/neuralmagic/Meta-Llama-3.1-70B-Instruct-FP8) | MS | cn12-001 | master · 2025-09-04 | master · 2026-12-08 | ⬆️ upstream updated | upstream updated after download |
| [neuralmagic/Meta-Llama-3.1-8B-Instruct-FP8](https://modelscope.cn/models/neuralmagic/Meta-Llama-3.1-8B-Instruct-FP8) | MS | cn12-001 | master · 2025-09-04 | master · 2026-12-08 | ⬆️ upstream updated | upstream updated after download |
| [XiaomiMiMo/MiMo-7B-Base](https://huggingface.co/XiaomiMiMo/MiMo-7B-Base) | HF | hk001 | `d892dcc6` | `c47ff187` · 2026-11-27 | ⬆️ upstream updated | local commit differs from upstream |
| [XiaomiMiMo/MiMo-7B-RL](https://modelscope.cn/models/XiaomiMiMo/MiMo-7B-RL) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-12 | master · 2026-11-30 | ⬆️ upstream updated | upstream updated after download |
| [metax-tech/MiMo-V2-Flash-W8A8](https://modelscope.cn/models/metax-tech/MiMo-V2-Flash-W8A8) | MS | cn12-001 | master · 2026-06-22 | master · 2026-07-30 | ⬆️ upstream updated | upstream updated after download |
| [XiaomiMiMo/MiMo-V2.5](https://modelscope.cn/models/XiaomiMiMo/MiMo-V2.5) | MS | cn12-001 | master · 2026-06-24 | master · 2026-12-02 | ⬆️ upstream updated | upstream updated after download |
| [XiaomiMiMo/MiMo-VL-7B-RL](https://modelscope.cn/models/XiaomiMiMo/MiMo-VL-7B-RL) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-11-16 | master · 2026-11-30 | ⬆️ upstream updated | upstream updated after download |
| [opendatalab/MinerU2.5-2509-1.2B](https://modelscope.cn/models/opendatalab/MinerU2.5-2509-1.2B) | MS | hk001, gy001, wlcb001 | master · 2025-11-16 | master · 2026-04-09 | ⬆️ upstream updated | upstream updated after download |
| [inclusionAI/Ming-Image-0.2-Design](https://huggingface.co/inclusionAI/Ming-Image-0.2-Design) | HF | gy005, gy003 | `3538f4c3` | `0d203f80` · 2026-12-01 | ⬆️ upstream updated | local commit differs from upstream |
| [openbmb/MiniCPM-o-2_6](https://modelscope.cn/models/openbmb/MiniCPM-o-2_6) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-11 | master · 2026-11-09 | ⬆️ upstream updated | upstream updated after download |
| [openbmb/MiniCPM-o-4_5](https://huggingface.co/openbmb/MiniCPM-o-4_5) | HF | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | `503e7542` (cn12-001, gy001, hk001, +2), `d59117d1` (gy003, gy005), `eb4141de` (aiframe, mind3) | `fb09628e` · 2026-11-09 | ⬆️ upstream updated | local commit differs from upstream |
| [OpenBMB/MiniCPM-V-4](https://modelscope.cn/models/OpenBMB/MiniCPM-V-4) | MS | cn12-001 | master · 2025-12-13 | master · 2026-11-09 | ⬆️ upstream updated | upstream updated after download |
| [openbmb/MiniCPM-V-4_5](https://modelscope.cn/models/openbmb/MiniCPM-V-4_5) | MS | hk001, gy001, wlcb001 | master · 2025-12-25 | master · 2026-11-09 | ⬆️ upstream updated | upstream updated after download |
| [MiniMax/MiniMax-H3](https://modelscope.cn/models/MiniMax/MiniMax-H3) | MS | mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-31 | master · 2026-11-20 | ⬆️ upstream updated | upstream updated after download |
| [MiniMaxAI/MiniMax-H3](https://huggingface.co/MiniMaxAI/MiniMax-H3) | HF | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | `12253298` (gy003, gy005), `42ed227e` (aiframe, cn12-001, gy001, +4) | `12253298` · 2026-11-24 | ⬆️ upstream updated | local commit differs from upstream |
| [lightx2v/Minimax-h3-Turbo](https://huggingface.co/lightx2v/Minimax-h3-Turbo) | HF | hk001, cn12-001, mind3, aiframe, gy005, gy003, sh001 | `30f485ed` (aiframe, mind3), `3ec17a32` (gy003, gy005), `9bc1f3c0` (cn12-001), `a29e57d1` (hk001, sh001) | `ff0edf44` · 2026-11-24 | ⬆️ upstream updated | local commit differs from upstream |
| [MiniMaxAI/MiniMax-M2](https://huggingface.co/MiniMaxAI/MiniMax-M2) | HF | hk001, gy001, wlcb001 | `04312f0c` (hk001), `757303d4` (gy001, wlcb001) | `2a610462` · 2026-11-19 | ⬆️ upstream updated | local commit differs from upstream |
| [sgl-npu/MiniMax-M2.5-eagel-model-0318](https://modelscope.cn/models/sgl-npu/MiniMax-M2.5-eagel-model-0318) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-10-13 | master · 2026-09-28 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [MiniMax/MiniMax-M3](https://modelscope.cn/models/MiniMax/MiniMax-M3) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-12-10 | master · 2026-11-19 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [MiniMaxAI/MiniMax-Music3](https://huggingface.co/MiniMaxAI/MiniMax-Music3) | HF | gy005, gy003 | `fbdf52fb` | `1b525ccb` · 2026-10-26 | ⬆️ upstream updated | local commit differs from upstream |
| [LBH-123-AI/Minimax_h3_latent_Upscaler](https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler) | HF | hk001, cn12-001, mind3, aiframe, gy005, gy003, sh001 | `3f941d5d` | `85a01870` · 2026-11-10 | ⬆️ upstream updated | local commit differs from upstream |
| [mistralai/Ministral-3-3B-Instruct-2512](https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512) | HF | hk001, gy001, wlcb001 | `cfcb068f` | `d07744a1` · 2026-11-24 | ⬆️ upstream updated | local commit differs from upstream |
| [mistralai/Ministral-3-3B-Instruct-2512-BF16](https://modelscope.cn/models/mistralai/Ministral-3-3B-Instruct-2512-BF16) | MS | gy001 | master · 2025-12-13 | master · 2026-11-25 | ⬆️ upstream updated | upstream updated after download |
| [mistralai/Ministral-3-8B-Instruct-2512-BF16](https://modelscope.cn/models/mistralai/Ministral-3-8B-Instruct-2512-BF16) | MS | gy001 | master · 2025-12-13 | master · 2026-11-25 | ⬆️ upstream updated | upstream updated after download |
| [mistralai/Mistral-7B-Instruct-v0.1](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1) | HF | hk001, gy001, wlcb001 | `b1e7b9fc` (hk001), `ec5deb64` (gy001, wlcb001) | `b1e7b9fc` · 2026-11-24 | ⬆️ upstream updated | local commit differs from upstream |
| [mistralai/Mistral-7B-Instruct-v0.1](https://modelscope.cn/models/mistralai/Mistral-7B-Instruct-v0.1) | MS | gy001 | master · 2025-11-18 | master · 2026-11-30 | ⬆️ upstream updated | upstream updated after download |
| [mistralai/Mistral-7B-Instruct-v0.2](https://modelscope.cn/models/mistralai/Mistral-7B-Instruct-v0.2) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-11 | master · 2026-11-30 | ⬆️ upstream updated | upstream updated after download |
| [neuralmagic/Mistral-7B-Instruct-v0.3-FP8](https://modelscope.cn/models/neuralmagic/Mistral-7B-Instruct-v0.3-FP8) | MS | cn12-001 | master · 2025-09-04 | master · 2026-12-08 | ⬆️ upstream updated | upstream updated after download |
| [mistralai/Mistral-Small-3.1-24B-Instruct-2503](https://modelscope.cn/models/mistralai/Mistral-Small-3.1-24B-Instruct-2503) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-09-11 | master · 2026-11-30 | ⬆️ upstream updated | upstream updated after download |
| [mistralai/Mistral-Small-4-119B-2603](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | HF | hk001, gy001, wlcb001 | `7ecb947b` (hk001), `a11f36be` (gy001, wlcb001) | `7ecb947b` · 2026-11-24 | ⬆️ upstream updated | local commit differs from upstream |
| [mistralai/Mixtral-8x7B-Instruct-v0.1](https://modelscope.cn/models/mistralai/Mixtral-8x7B-Instruct-v0.1) | MS | hk001, cn12-001, gy001, wlcb001 | master · 2026-12-10 | master · 2026-11-30 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [mistralai/Mixtral-8x7B-Instruct-v0.1](https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1) | HF | mind3 | `eba92302` | `602298b3` · 2026-11-24 | ⬆️ upstream updated | local commit differs from upstream |
| [neuralmagic/Mixtral-8x7B-Instruct-v0.1-FP8](https://modelscope.cn/models/neuralmagic/Mixtral-8x7B-Instruct-v0.1-FP8) | MS | cn12-001 | master · 2025-09-04 | master · 2026-12-07 | ⬆️ upstream updated | upstream updated after download |
| [OpenMOSS-Team/MOSS-TTS-Local-Transformer-v1.5](https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Local-Transformer-v1.5) | HF | hk001, cn12-001, mind3, aiframe, gy001, wlcb001, sh001 | `be7766a6` | `d6c6076c` · 2026-11-28 | ⬆️ upstream updated | local commit differs from upstream |
| [openmoss/MOSS-VL-Instruct-0708](https://modelscope.cn/models/openmoss/MOSS-VL-Instruct-0708) | MS | hk001, gy001, wlcb001 | master · 2026-11-18 | master · 2026-11-27 | ⬆️ upstream updated | upstream updated after download |
| [cross-encoder/ms-marco-MiniLM-L-6-v2](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2) | HF | hk001, gy001, wlcb001 | `233902d2` (hk001), `c5ee24cb` (gy001, wlcb001) | `233902d2` · 2026-08-09 | ⬆️ upstream updated | local commit differs from upstream |
| [cross-encoder/ms-marco-MiniLM-L6-v2](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2) | HF | cn12-001, mind3, aiframe, gy004, gy005, gy003 | `c5ee24cb` | `233902d2` · 2026-08-09 | ⬆️ upstream updated | local commit differs from upstream |
| [nvidia/NVIDIA-Nemotron-Parse-v1.1](https://huggingface.co/nvidia/NVIDIA-Nemotron-Parse-v1.1) | HF | hk001, gy001, wlcb001 | `d96d5d0e` | `6c8e17ba` · 2026-10-20 | ⬆️ upstream updated | local commit differs from upstream |
| [omlab/omdet-turbo-swin-tiny-hf](https://huggingface.co/omlab/omdet-turbo-swin-tiny-hf) | HF | hk001 | `7fe93cec` | `0baefcd0` · 2026-12-01 | ⬆️ upstream updated | local commit differs from upstream |
| [xlangai/OpenCUA-7B](https://modelscope.cn/models/xlangai/OpenCUA-7B) | MS | hk001, gy001, wlcb001 | master · 2025-12-13 | master · 2026-02-02 | ⬆️ upstream updated | upstream updated after download |
| [PaddlePaddle/PaddleOCR-VL](https://modelscope.cn/models/PaddlePaddle/PaddleOCR-VL) | MS | hk001, cn12-001, mind3, aiframe, gy001 | master · 2026-10-20 | master · 2026-12-08 | ⬆️ upstream updated | upstream updated after download |
| [PaddlePaddle/PaddleOCR-VL](https://huggingface.co/PaddlePaddle/PaddleOCR-VL) | HF | gy005, gy003 | `7faba727` | `96702227` · 2026-12-08 | ⬆️ upstream updated | local commit differs from upstream |
| [amd/PARD-Llama-3.2-1B](https://huggingface.co/amd/PARD-Llama-3.2-1B) | HF | hk001, gy001, wlcb001 | `7b4425f6` | `f7fbf130` · 2026-06-18 | ⬆️ upstream updated | local commit differs from upstream |
| [AMD/PARD-Llama-3.2-1B](https://modelscope.cn/models/AMD/PARD-Llama-3.2-1B) | MS | hk001, gy001, wlcb001 | master · 2026-03-05 | master · 2026-07-13 | ⬆️ upstream updated | upstream updated after download |
| [amd/PARD-Llama-3.2-1B](https://modelscope.cn/models/amd/PARD-Llama-3.2-1B) | MS | hk001, cn12-001, mind3, gy001, wlcb001, sh001 | master · 2026-09-29 | master · 2026-07-13 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [microsoft/Phi-1.5](https://huggingface.co/microsoft/Phi-1.5) | HF | cn12-001, gy004, gy005, gy003 | `675aa382` | `77aa61ee` · 2025-11-24 | ⬆️ upstream updated | local commit differs from upstream |
| [microsoft/phi-1_5](https://huggingface.co/microsoft/phi-1_5) | HF | cn12-001, gy004, gy005, gy003 | `675aa382` | `77aa61ee` · 2025-11-24 | ⬆️ upstream updated | local commit differs from upstream |
| [LLM-Research/Phi-4-mini-instruct](https://modelscope.cn/models/LLM-Research/Phi-4-mini-instruct) | MS | cn12-001 | master · 2026-06-05 | master · 2026-07-13 | ⬆️ upstream updated | upstream updated after download |
| [LLM-Research/Phi-4-multimodal-instruct](https://modelscope.cn/models/LLM-Research/Phi-4-multimodal-instruct) | MS | cn12-001 | master · 2025-12-13 | master · 2026-07-13 | ⬆️ upstream updated | upstream updated after download |
| [microsoft/Phi-4-multimodal-instruct](https://modelscope.cn/models/microsoft/Phi-4-multimodal-instruct) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-12 | master · 2026-07-15 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [ibm-nasa-geospatial/Prithvi-EO-2.0-300M-TL-Sen1Floods11](https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-2.0-300M-TL-Sen1Floods11) | HF | hk001, gy001, wlcb001 | `918b9f14` (gy001, wlcb001), `91ce9d38` (hk001) | `91ce9d38` · 2026-08-25 | ⬆️ upstream updated | local commit differs from upstream |
| [Qwen/Qwen-Image-2.1](https://huggingface.co/Qwen/Qwen-Image-2.1) | HF | hk001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | `790c9263` (gy001, hk001, wlcb001), `d26bb612` (aiframe, gy003, gy005, +1) | `d26bb612` · 2026-09-30 | ⬆️ upstream updated | local commit differs from upstream |
| [Qwen/Qwen2-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2-1.5B-Instruct) | HF | hk001, gy001, wlcb001 | `2ebb13f1` (hk001), `ba1cf184` (gy001, wlcb001) | `2ebb13f1` · 2026-11-20 | ⬆️ upstream updated | local commit differs from upstream |
| [Qwen/Qwen2-1.5B-Instruct](https://modelscope.cn/models/Qwen/Qwen2-1.5B-Instruct) | MS | gy001 | master · 2025-04-11 | master · 2026-11-20 | ⬆️ upstream updated | upstream updated after download |
| [neuralmagic/Qwen2-57B-A14B-Instruct-FP8](https://modelscope.cn/models/neuralmagic/Qwen2-57B-A14B-Instruct-FP8) | MS | cn12-001 | master · 2025-09-04 | master · 2026-12-08 | ⬆️ upstream updated | upstream updated after download |
| [neuralmagic/Qwen2-72B-Instruct-FP8](https://modelscope.cn/models/neuralmagic/Qwen2-72B-Instruct-FP8) | MS | cn12-001 | master · 2025-09-04 | master · 2026-12-08 | ⬆️ upstream updated | upstream updated after download |
| [neuralmagic/Qwen2-7B-Instruct-FP8](https://modelscope.cn/models/neuralmagic/Qwen2-7B-Instruct-FP8) | MS | cn12-001 | master · 2025-10-15 | master · 2026-12-08 | ⬆️ upstream updated | upstream updated after download |
| [Qwen/Qwen2-VL-2B-Instruct](https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct) | HF | hk001, gy001, wlcb001 | `1860c46f` (gy001, hk001), `895c3a49` (wlcb001) | `1860c46f` · 2026-11-20 | ⬆️ upstream updated | local commit differs from upstream |
| [Qwen/Qwen2-VL-2B-Instruct](https://modelscope.cn/models/Qwen/Qwen2-VL-2B-Instruct) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-09-12 | master · 2026-11-20 | ⬆️ upstream updated | upstream updated after download |
| [Qwen/Qwen2.5-0.5B-Instruct-AWQ](https://modelscope.cn/models/Qwen/Qwen2.5-0.5B-Instruct-AWQ) | MS | gy001 | master · 2025-12-19 | master · 2026-08-07 | ⬆️ upstream updated | upstream updated after download |
| [RedHatAI/Qwen2.5-0.5B-Instruct-quantized.w8a8](https://modelscope.cn/models/RedHatAI/Qwen2.5-0.5B-Instruct-quantized.w8a8) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-11-13 | master · 2026-12-08 | ⬆️ upstream updated | upstream updated after download |
| [neuralmagic/Qwen2.5-3B-quantized.w8a8](https://modelscope.cn/models/neuralmagic/Qwen2.5-3B-quantized.w8a8) | MS | hk001, gy001, wlcb001 | master · 2026-01-20 | master · 2026-12-08 | ⬆️ upstream updated | upstream updated after download |
| [AngelSlim/Qwen3-14B_eagle3](https://modelscope.cn/models/AngelSlim/Qwen3-14B_eagle3) | MS | gy004, gy005, gy003 | master · 2026-03-23 | master · 2026-07-18 | ⬆️ upstream updated | upstream updated after download |
| [Eco-Tech/Qwen3-235B-A22B-Instruct-2507-w8a8-QuaRot](https://modelscope.cn/models/Eco-Tech/Qwen3-235B-A22B-Instruct-2507-w8a8-QuaRot) | MS | cn12-001 | master · 2026-03-26 | master · 2026-04-29 | ⬆️ upstream updated | upstream updated after download |
| [Eco-Tech/Qwen3-235B-A22B-w8a8-QuaRot](https://modelscope.cn/models/Eco-Tech/Qwen3-235B-A22B-w8a8-QuaRot) | MS | cn12-001, mind3, aiframe, gy005, gy003 | master · 2026-09-12 | master · 2026-09-22 | ⬆️ upstream updated | upstream updated after download |
| [Qwen/Qwen3-30B-A3B-Instruct-2507](https://modelscope.cn/models/Qwen/Qwen3-30B-A3B-Instruct-2507) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001 | master · 2026-03-08 | master · 2025-09-17 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [vllm-ascend/Qwen3-30B-A3B-Instruct-2507-quantized.w8a8](https://modelscope.cn/models/vllm-ascend/Qwen3-30B-A3B-Instruct-2507-quantized.w8a8) | MS | hk001, gy001, wlcb001 | master · 2026-01-20 | master · 2026-01-27 | ⬆️ upstream updated | upstream updated after download |
| [cpatonn-mirror/Qwen3-30B-A3B-Thinking-2507-AWQ-4bit](https://modelscope.cn/models/cpatonn-mirror/Qwen3-30B-A3B-Thinking-2507-AWQ-4bit) | MS | gy001 | master · 2026-03-03 | master · 2026-10-26 | ⬆️ upstream updated | upstream updated after download |
| [Eco-Tech/Qwen3-30B-A3B-w4a4-LAOS](https://modelscope.cn/models/Eco-Tech/Qwen3-30B-A3B-w4a4-LAOS) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-11 | master · 2026-04-29 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Eco-Tech/Qwen3-30B-A3B-w8a8](https://modelscope.cn/models/Eco-Tech/Qwen3-30B-A3B-w8a8) | MS | hk001, cn12-001, mind3, aiframe, gy001, wlcb001 | master · 2026-09-07 | master · 2026-03-09 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [RedHatAI/Qwen3-32B-speculator.eagle3](https://modelscope.cn/models/RedHatAI/Qwen3-32B-speculator.eagle3) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001 | master · 2026-10-10 | master · 2026-04-16 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Eco-Tech/Qwen3-32B-w4a4-LAOS](https://modelscope.cn/models/Eco-Tech/Qwen3-32B-w4a4-LAOS) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-07 | master · 2026-04-29 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [RedHatAI/Qwen3-8B-FP8-dynamic](https://huggingface.co/RedHatAI/Qwen3-8B-FP8-dynamic) | HF | hk001 | `05233ce1` | `89080294` · 2026-12-02 | ⬆️ upstream updated | local commit differs from upstream |
| [RedHatAI/Qwen3-8B-quantized.w4a16](https://huggingface.co/RedHatAI/Qwen3-8B-quantized.w4a16) | HF | hk001 | `32527053` | `f3d7aa9c` · 2026-12-02 | ⬆️ upstream updated | local commit differs from upstream |
| [RedHatAI/Qwen3-8B-speculator.eagle3](https://huggingface.co/RedHatAI/Qwen3-8B-speculator.eagle3) | HF | hk001, gy001, wlcb001 | `fd764ef9` | `08610ffa` · 2026-04-08 | ⬆️ upstream updated | local commit differs from upstream |
| [RedHatAI/Qwen3-8B-speculator.eagle3](https://modelscope.cn/models/RedHatAI/Qwen3-8B-speculator.eagle3) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | master · 2026-09-29 | master · 2026-04-14 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [AngelSlim/Qwen3-a3B_eagle3](https://modelscope.cn/models/AngelSlim/Qwen3-a3B_eagle3) | MS | cn12-001, mind3, aiframe, gy005, gy003 | master · 2026-09-16 | master · 2026-07-19 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Qwen/Qwen3-Coder-30B-A3B-Instruct](https://modelscope.cn/models/Qwen/Qwen3-Coder-30B-A3B-Instruct) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-08-25 | master · 2025-12-03 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [vllm-ascend/Qwen3-Next-80B-A3B-Instruct-W8A8](https://modelscope.cn/models/vllm-ascend/Qwen3-Next-80B-A3B-Instruct-W8A8) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-08-25 | master · 2026-04-07 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Qwen/Qwen3-Reranker-0.6B](https://modelscope.cn/models/Qwen/Qwen3-Reranker-0.6B) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-10-31 | master · 2026-08-07 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Qwen/Qwen3-VL-4B-Instruct](https://modelscope.cn/models/Qwen/Qwen3-VL-4B-Instruct) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-11-16 | master · 2026-03-02 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [cpatonn-mirror/Qwen3-VL-4B-Thinking-AWQ-4bit](https://modelscope.cn/models/cpatonn-mirror/Qwen3-VL-4B-Thinking-AWQ-4bit) | MS | gy005, gy003 | master · 2026-03-03 | master · 2026-10-26 | ⬆️ upstream updated | upstream updated after download |
| [Qwen/Qwen3-VL-8B-Instruct](https://modelscope.cn/models/Qwen/Qwen3-VL-8B-Instruct) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +2 | master · 2026-12-10 | master · 2026-03-02 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Qwen/Qwen3-VL-Embedding-2B](https://modelscope.cn/models/Qwen/Qwen3-VL-Embedding-2B) | MS | cn12-001, mind3, aiframe, gy005, gy003, gy001 | master · 2026-12-10 | master · 2026-08-07 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Qwen/Qwen3-VL-Embedding-8B](https://modelscope.cn/models/Qwen/Qwen3-VL-Embedding-8B) | MS | gy001 | master · 2026-01-20 | master · 2026-08-07 | ⬆️ upstream updated | upstream updated after download |
| [Qwen/Qwen3-VL-Reranker-2B](https://modelscope.cn/models/Qwen/Qwen3-VL-Reranker-2B) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-10-31 | master · 2026-08-07 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Qwen/Qwen3-VL-Reranker-8B](https://modelscope.cn/models/Qwen/Qwen3-VL-Reranker-8B) | MS | gy001 | master · 2026-01-20 | master · 2026-08-07 | ⬆️ upstream updated | upstream updated after download |
| [Qwen/Qwen3.5-0.8B](https://modelscope.cn/models/Qwen/Qwen3.5-0.8B) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +2 | master · 2026-11-29 | master · 2026-07-18 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [metax-tech/Qwen3.5-122B-A10B-W8A8](https://modelscope.cn/models/metax-tech/Qwen3.5-122B-A10B-W8A8) | MS | gy001 | master · 2026-04-28 | master · 2026-07-29 | ⬆️ upstream updated | upstream updated after download |
| [Eco-Tech/Qwen3.5-122B-A10B-w8a8-mtp](https://modelscope.cn/models/Eco-Tech/Qwen3.5-122B-A10B-w8a8-mtp) | MS | cn12-001, mind3, aiframe, gy005, gy003 | master · 2026-09-22 | master · 2026-05-21 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Qwen/Qwen3.5-27B](https://modelscope.cn/models/Qwen/Qwen3.5-27B) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, wlcb001 | master · 2026-08-25 | master · 2026-11-20 | ⬆️ upstream updated | upstream updated after download |
| [Eco-Tech/Qwen3.5-27B-w8a8-mtp](https://modelscope.cn/models/Eco-Tech/Qwen3.5-27B-w8a8-mtp) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-11-27 | master · 2026-05-29 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Qwen/Qwen3.5-35B-A3B](https://modelscope.cn/models/Qwen/Qwen3.5-35B-A3B) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-12-10 | master · 2026-11-20 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [RedHatAI/Qwen3.5-35B-A3B-FP8-dynamic](https://modelscope.cn/models/RedHatAI/Qwen3.5-35B-A3B-FP8-dynamic) | MS | sh001 | master · 2026-09-28 | master · 2026-12-09 | ⬆️ upstream updated | upstream updated after download |
| [Eco-Tech/Qwen3.5-35B-A3B-w8a8-mtp](https://modelscope.cn/models/Eco-Tech/Qwen3.5-35B-A3B-w8a8-mtp) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-25 | master · 2026-05-28 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Eco-Tech/Qwen3.5-397B-A17B-w8a8-mtp](https://modelscope.cn/models/Eco-Tech/Qwen3.5-397B-A17B-w8a8-mtp) | MS | cn12-001, mind3, aiframe, gy005, gy003 | master · 2026-12-02 | master · 2026-09-04 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Qwen/Qwen3.6-27B](https://modelscope.cn/models/Qwen/Qwen3.6-27B) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, wlcb001, +1 | master · 2026-10-18 | master · 2026-11-20 | ⬆️ upstream updated | upstream updated after download |
| [Eco-Tech/Qwen3.6-27B-w8a8](https://modelscope.cn/models/Eco-Tech/Qwen3.6-27B-w8a8) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-12-02 | master · 2026-09-14 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Eco-Tech/Qwen3.6-27B-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3.6-27B-w8a8-mxfp8) | MS | sh001 | master · 2026-09-28 | master · 2026-10-14 | ⬆️ upstream updated | upstream updated after download |
| [Qwen/Qwen3.6-35B-A3B](https://modelscope.cn/models/Qwen/Qwen3.6-35B-A3B) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, sh001 | master · 2026-10-18 | master · 2026-11-07 | ⬆️ upstream updated | upstream updated after download |
| [Qwen/Qwen3.8-27B](https://modelscope.cn/models/Qwen/Qwen3.8-27B) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-12-10 | master · 2026-11-07 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Eco-Tech/Qwen3.8-27B-w8a8](https://modelscope.cn/models/Eco-Tech/Qwen3.8-27B-w8a8) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | master · 2026-12-10 | master · 2026-10-28 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Eco-Tech/Qwen3.8-Flash-Next-w8a8-mtp](https://modelscope.cn/models/Eco-Tech/Qwen3.8-Flash-Next-w8a8-mtp) | MS | cn12-001, mind3, aiframe, gy005, gy003 | master · 2026-11-02 | master · 2026-11-05 | ⬆️ upstream updated | upstream updated after download |
| [sensenova/SenseNova-U1.5-8B-MoT](https://modelscope.cn/models/sensenova/SenseNova-U1.5-8B-MoT) | MS | gy004 | master · 2026-11-30 | master · 2026-12-03 | ⬆️ upstream updated | upstream updated after download |
| [istupakov/silero-vad-onnx](https://huggingface.co/istupakov/silero-vad-onnx) | HF | hk001, cn12-001, gy005, gy003, gy001, wlcb001, sh001, sh002 | `8b144768` | `97001b57` · 2026-12-09 | ⬆️ upstream updated | local commit differs from upstream |
| [HuggingFaceTB/SmolVLM-256M-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct) | HF | hk001, gy001, wlcb001 | `7e3e67ed` (gy001, wlcb001), `d039ab0d` (hk001) | `d039ab0d` · 2026-11-13 | ⬆️ upstream updated | local commit differs from upstream |
| [HuggingFaceTB/SmolVLM2-2.2B-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct) | HF | hk001, gy001, wlcb001 | `482adb53` | `be92141c` · 2026-11-12 | ⬆️ upstream updated | local commit differs from upstream |
| [Eco-Tech/Step-3.7-Flash-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Step-3.7-Flash-w8a8-mxfp8) | MS | sh001 | master · 2026-10-27 | master · 2026-11-06 | ⬆️ upstream updated | upstream updated after download |
| [trl-internal-testing/tiny-LlavaForConditionalGeneration](https://huggingface.co/trl-internal-testing/tiny-LlavaForConditionalGeneration) | HF | hk001 | `cd71a22c` | `3738203c` · 2026-12-04 | ⬆️ upstream updated | local commit differs from upstream |
| [nm-testing/TinyLlama-1.1B-Chat-v1.0-W8A8_channel_weight_static_per_tensor-e2e](https://huggingface.co/nm-testing/TinyLlama-1.1B-Chat-v1.0-W8A8_channel_weight_static_per_tensor-e2e) | HF | cn12-001 | `febb1edd` | `685f692f` · 2026-11-06 | ⬆️ upstream updated | local commit differs from upstream |
| [TomoroAI/tomoro-colqwen3-embed-4b](https://huggingface.co/TomoroAI/tomoro-colqwen3-embed-4b) | HF | hk001, gy001, wlcb001 | `bf790bd8` | `13517a29` · 2026-08-21 | ⬆️ upstream updated | local commit differs from upstream |
| [arcee-ai/Trinity-Mini](https://modelscope.cn/models/arcee-ai/Trinity-Mini) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-11-16 | master · 2026-11-18 | ⬆️ upstream updated | upstream updated after download |
| [openbmb/VoxCPM2](https://huggingface.co/openbmb/VoxCPM2) | HF | hk001, cn12-001, mind3, aiframe, gy001, wlcb001, sh001 | `32279eff` (aiframe, cn12-001, hk001, +2), `7936080b` (gy001, wlcb001) | `7936080b` · 2026-11-09 | ⬆️ upstream updated | local commit differs from upstream |
| [voyageai/voyage-4-nano](https://huggingface.co/voyageai/voyage-4-nano) | HF | hk001, gy001, wlcb001 | `5fb34e87` (hk001), `67fabc9b` (gy001, wlcb001) | `587d8d6d` · 2026-11-17 | ⬆️ upstream updated | local commit differs from upstream |
| [Eco-Tech/Wan2.2-T2V-A14B-Diffusers-w8a8](https://modelscope.cn/models/Eco-Tech/Wan2.2-T2V-A14B-Diffusers-w8a8) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-31 | master · 2026-04-29 | ⬆️ upstream updated | timestamp check; upstream updated after download |
| [Qwen/20260806](https://modelscope.cn/models/Qwen/20260806) | MS | hk001, gy001, wlcb001 | master · 2026-08-06 | - | ❓ unknown | HTTP 404 (not found) |
| [Hy3-preview/assets](https://modelscope.cn/models/Hy3-preview/assets) | MS | mind3, aiframe | master · 2026-06-05 | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/benchmark](https://modelscope.cn/models/vllm-ascend/benchmark) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2026-06-17 | - | ❓ unknown | HTTP 404 (not found) |
| [philschmid/code-llama-3-1-8b-text-to-sql-lora](https://modelscope.cn/models/philschmid/code-llama-3-1-8b-text-to-sql-lora) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-14 | - | ❓ unknown | HTTP 404 (not found) |
| [Howeee/DeepSeek-R1-0528-w8a8](https://modelscope.cn/models/Howeee/DeepSeek-R1-0528-w8a8) | MS | gy004, gy005, gy003 | master · 2026-08-03 | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/DeepSeek-V3.1-w4a4c8-mxfp4](https://modelscope.cn/models/Eco-Tech/DeepSeek-V3.1-w4a4c8-mxfp4) | MS | sh001 | master · 2026-09-28 | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/DeepSeek-V3.1-w8a8c8-mxfp8](https://modelscope.cn/models/Eco-Tech/DeepSeek-V3.1-w8a8c8-mxfp8) | MS | sh001 | master · 2026-09-28 | - | ❓ unknown | HTTP 404 (not found) |
| [deepseek-ai/DeepSeek-V4-Flash-BF16](https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Flash-BF16) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-24 | - | ❓ unknown | HTTP 404 (not found) |
| [rednote-hilab/dots.ocr](https://modelscope.cn/models/rednote-hilab/dots.ocr) | MS | cn12-001, mind3, gy004, gy005, gy003 | master · 2026-11-19 | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Eagle3-Qwen3-8B-zh](https://modelscope.cn/models/Qwen/Eagle3-Qwen3-8B-zh) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-03-23 | - | ❓ unknown | HTTP 404 (not found) |
| [InternVL3-78B/examples](https://modelscope.cn/models/InternVL3-78B/examples) | MS | mind3, aiframe | master · 2026-06-04 | - | ❓ unknown | HTTP 404 (not found) |
| [InternVL3_5-8B-hf/examples](https://modelscope.cn/models/InternVL3_5-8B-hf/examples) | MS | mind3, aiframe | master · 2026-06-04 | - | ❓ unknown | HTTP 404 (not found) |
| [algoprog/fact-generation-llama-3.1-8b-instruct-lora](https://modelscope.cn/models/algoprog/fact-generation-llama-3.1-8b-instruct-lora) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-14 | - | ❓ unknown | HTTP 404 (not found) |
| [openmoss/FLUX.2-klein-4B](https://modelscope.cn/models/openmoss/FLUX.2-klein-4B) | MS | gy004 | master · 2026-08-18 | - | ❓ unknown | HTTP 404 (not found) |
| [zai-org/GLM-4.1V-9B-Thinking](https://modelscope.cn/models/zai-org/GLM-4.1V-9B-Thinking) | MS | hk001, cn12-001, gy001, wlcb001 | master · 2026-05-20 | - | ❓ unknown | HTTP 404 (not found) |
| [zai-org/GLM-5.1](https://modelscope.cn/models/zai-org/GLM-5.1) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-12-10 | - | ❓ unknown | HTTP 404 (not found) |
| [zai-org/GLM-5.3-Flash](https://modelscope.cn/models/zai-org/GLM-5.3-Flash) | MS | mind3 | master · 2026-11-11 | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/GLM-5.3-Flash-BF16](https://modelscope.cn/models/Eco-Tech/GLM-5.3-Flash-BF16) | MS | gy005, gy003 | master · 2026-11-10 | - | ❓ unknown | HTTP 404 (not found) |
| [Alibaba-NLP/gme-Qwen2-VL-2B-Instruct](https://modelscope.cn/models/Alibaba-NLP/gme-Qwen2-VL-2B-Instruct) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-01-26 | - | ❓ unknown | HTTP 404 (not found) |
| [eigen-ai-labs/gpt-oss-120b-bf16](https://modelscope.cn/models/eigen-ai-labs/gpt-oss-120b-bf16) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-03-10 | - | ❓ unknown | HTTP 404 (not found) |
| [g30086705/gsm8k](https://modelscope.cn/models/g30086705/gsm8k) | MS | sh001 | master · 2026-11-28 | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/gte-Qwen2-1.5B-instruct](https://modelscope.cn/models/Qwen/gte-Qwen2-1.5B-instruct) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-09-09 | - | ❓ unknown | HTTP 404 (not found) |
| [kmhf/hf-moshiko](https://huggingface.co/kmhf/hf-moshiko) | HF | hk001 | `06e3abeb` | - | ❓ unknown | HTTP 401 (private/gated) |
| [Kimi/Kimi-K2-Thinking](https://modelscope.cn/models/Kimi/Kimi-K2-Thinking) | MS | cn12-001, gy004 | master · 2026-08-03 | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Kimi-K3-DSpark-MLA-NPU-12L](https://modelscope.cn/models/Eco-Tech/Kimi-K3-DSpark-MLA-NPU-12L) | MS | gy005, gy003 | master · 2026-10-26 | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Kimi-K3-w4a8-12L](https://modelscope.cn/models/Eco-Tech/Kimi-K3-w4a8-12L) | MS | gy005, gy003 | master · 2026-10-26 | - | ❓ unknown | HTTP 404 (not found) |
| [CuiZ2007/Kimi-K3-w4a8-experts256](https://modelscope.cn/models/CuiZ2007/Kimi-K3-w4a8-experts256) | MS | cn12-001, mind3, aiframe, gy005, gy003 | master · 2026-11-23 | - | ❓ unknown | HTTP 404 (not found) |
| [CuiZ2007/Kimi-K3-w4a8-mxfp-QuaRot-experts256](https://modelscope.cn/models/CuiZ2007/Kimi-K3-w4a8-mxfp-QuaRot-experts256) | MS | sh001 | master · 2026-11-07 | - | ❓ unknown | HTTP 404 (not found) |
| [g30086705/Kimi-K3.1-Pro-w4a8-mxfp-EP256](https://modelscope.cn/models/g30086705/Kimi-K3.1-Pro-w4a8-mxfp-EP256) | MS | sh001 | master · 2026-11-28 | - | ❓ unknown | HTTP 404 (not found) |
| [meta-llama/Llama-3.1-8B-Instruct](https://modelscope.cn/models/meta-llama/Llama-3.1-8B-Instruct) | MS | cn12-001, aiframe, gy004, gy005, gy003 | master · 2026-08-18 | - | ❓ unknown | HTTP 404 (not found) |
| [pbevan11/llama-3.1-8b-ocr-correction](https://modelscope.cn/models/pbevan11/llama-3.1-8b-ocr-correction) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-14 | - | ❓ unknown | HTTP 404 (not found) |
| [nvidia/llama-3.1-nemoguard-8b-topic-control](https://modelscope.cn/models/nvidia/llama-3.1-nemoguard-8b-topic-control) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-14 | - | ❓ unknown | HTTP 404 (not found) |
| [meta-llama/Llama-3.2-1B-Instruct](https://modelscope.cn/models/meta-llama/Llama-3.2-1B-Instruct) | MS | aiframe, gy004, gy005, gy003 | master · 2026-11-12 | - | ❓ unknown | HTTP 404 (not found) |
| [meta-llama/Llama-4-Scout-17B-16E-Instruct](https://modelscope.cn/models/meta-llama/Llama-4-Scout-17B-16E-Instruct) | MS | cn12-001, gy004, gy005, gy003 | master · 2025-09-30 | - | ❓ unknown | HTTP 404 (not found) |
| [llava-v1.6-34b/llava-1.6v-34b-tokenizer](https://modelscope.cn/models/llava-v1.6-34b/llava-1.6v-34b-tokenizer) | MS | mind3 | master · 2026-03-31 | - | ❓ unknown | HTTP 404 (not found) |
| [e5-mistral-7b-instruct/lora](https://modelscope.cn/models/e5-mistral-7b-instruct/lora) | MS | mind3 | master · 2025-12-02 | - | ❓ unknown | HTTP 404 (not found) |
| [Nutanix/Meta-Llama-3.1-8B-Instruct_lora_4_alpha_16](https://huggingface.co/Nutanix/Meta-Llama-3.1-8B-Instruct_lora_4_alpha_16) | HF | cn12-001, gy004, gy005, gy003 | `a2b27aa7` | - | ❓ unknown | HTTP 401 (private/gated) |
| [Eco-Tech/MiniMax-M2.5-eagel-model-0318](https://modelscope.cn/models/Eco-Tech/MiniMax-M2.5-eagel-model-0318) | MS | cn12-001 | master · 2026-04-28 | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/MiniMax-M2.5-eagel-model-0318](https://modelscope.cn/models/vllm-ascend/MiniMax-M2.5-eagel-model-0318) | MS | hk001, gy001, wlcb001 | master · 2026-04-29 | - | ❓ unknown | HTTP 404 (not found) |
| [sgl-npu/MiniMax-M2.5-eagel-model-0318_bak](https://modelscope.cn/models/sgl-npu/MiniMax-M2.5-eagel-model-0318_bak) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-04-11 | - | ❓ unknown | HTTP 404 (not found) |
| [OpenMOSS-Team/MOVA-360p](https://modelscope.cn/models/OpenMOSS-Team/MOVA-360p) | MS | cn12-001 | master · 2026-04-16 | - | ❓ unknown | HTTP 404 (not found) |
| [all-MiniLM-L12-v2/onnx](https://modelscope.cn/models/all-MiniLM-L12-v2/onnx) | MS | mind3, aiframe | master · 2026-06-05 | - | ❓ unknown | HTTP 404 (not found) |
| [bge-m3/onnx](https://modelscope.cn/models/bge-m3/onnx) | MS | mind3, aiframe | master · 2025-11-22 | - | ❓ unknown | HTTP 404 (not found) |
| [ms-marco-MiniLM-L6-v2/onnx](https://modelscope.cn/models/ms-marco-MiniLM-L6-v2/onnx) | MS | mind3, aiframe | master · 2026-06-05 | - | ❓ unknown | HTTP 404 (not found) |
| [multilingual-e5-small/onnx](https://modelscope.cn/models/multilingual-e5-small/onnx) | MS | mind3, aiframe | master · 2026-06-05 | - | ❓ unknown | HTTP 404 (not found) |
| [all-MiniLM-L12-v2/openvino](https://modelscope.cn/models/all-MiniLM-L12-v2/openvino) | MS | mind3 | master · 2026-06-05 | - | ❓ unknown | HTTP 404 (not found) |
| [ms-marco-MiniLM-L6-v2/openvino](https://modelscope.cn/models/ms-marco-MiniLM-L6-v2/openvino) | MS | mind3 | master · 2026-06-05 | - | ❓ unknown | HTTP 404 (not found) |
| [multilingual-e5-small/openvino](https://modelscope.cn/models/multilingual-e5-small/openvino) | MS | mind3 | master · 2026-06-05 | - | ❓ unknown | HTTP 404 (not found) |
| [DeepSeek-V4-Flash-w8a8-mtp/optional](https://modelscope.cn/models/DeepSeek-V4-Flash-w8a8-mtp/optional) | MS | mind3, aiframe | master · 2026-06-26 | - | ❓ unknown | HTTP 404 (not found) |
| [GLM-5.1-w4a8/optional](https://modelscope.cn/models/GLM-5.1-w4a8/optional) | MS | mind3, aiframe | master · 2026-04-28 | - | ❓ unknown | HTTP 404 (not found) |
| [MiniMax-M2.7-w8a8-QuaRot/optional](https://modelscope.cn/models/MiniMax-M2.7-w8a8-QuaRot/optional) | MS | mind3 | master · 2026-06-26 | - | ❓ unknown | HTTP 404 (not found) |
| [Llama-3.2-11B-Vision-Instruct/original](https://modelscope.cn/models/Llama-3.2-11B-Vision-Instruct/original) | MS | mind3 | master · 2025-12-02 | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/pangu-pro-moe-pruing](https://modelscope.cn/models/vllm-ascend/pangu-pro-moe-pruing) | MS | hk001, gy001, wlcb001 | master · 2025-12-01 | - | ❓ unknown | HTTP 404 (not found) |
| [PaddleOCR-VL/PP-DocLayoutV2](https://modelscope.cn/models/PaddleOCR-VL/PP-DocLayoutV2) | MS | mind3, aiframe | master · 2026-06-04 | - | ❓ unknown | HTTP 404 (not found) |
| [tiny-random/Qwen-Image](https://modelscope.cn/models/tiny-random/Qwen-Image) | MS | cn12-001, mind3, aiframe, gy001 | master · 2026-11-27 | - | ❓ unknown | HTTP 404 (not found) |
| [ChibiQuest/qwen-image-tiny-random](https://modelscope.cn/models/ChibiQuest/qwen-image-tiny-random) | MS | cn12-001, mind3, aiframe | master · 2026-09-23 | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/Qwen2-7B-W8A8](https://modelscope.cn/models/vllm-ascend/Qwen2-7B-W8A8) | MS | hk001, gy001, wlcb001 | master · 2025-09-10 | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/Qwen2.5-0.5B-Instruct-W8A8-new](https://modelscope.cn/models/vllm-ascend/Qwen2.5-0.5B-Instruct-W8A8-new) | MS | hk001, gy001, wlcb001 | master · 2025-06-10 | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen2.5-VL-72B-Instruct-w8a8](https://modelscope.cn/models/Qwen/Qwen2.5-VL-72B-Instruct-w8a8) | MS | gy004 | master · 2026-01-06 | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3-14B-W8A8-Dynamic2](https://modelscope.cn/models/Qwen/Qwen3-14B-W8A8-Dynamic2) | MS | gy004 | master · 2026-03-23 | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3-235B-A22B-Eagle3](https://modelscope.cn/models/Qwen/Qwen3-235B-A22B-Eagle3) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-03-31 | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3-235B-A22B-Instruct-2507-W8A8](https://modelscope.cn/models/Qwen/Qwen3-235B-A22B-Instruct-2507-W8A8) | MS | gy004, gy005, gy003 | master · 2026-03-26 | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/Qwen3-235B-A22B-w8a8-mxfp8-bbf](https://modelscope.cn/models/vllm-ascend/Qwen3-235B-A22B-w8a8-mxfp8-bbf) | MS | sh001 | master · 2026-10-10 | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/Qwen3-235B-A22B-w8a8-mxfp8-bf](https://modelscope.cn/models/vllm-ascend/Qwen3-235B-A22B-w8a8-mxfp8-bf) | MS | sh001 | master · 2026-09-29 | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3-30B-A3B-Instruct-2507-for-delete](https://modelscope.cn/models/Qwen/Qwen3-30B-A3B-Instruct-2507-for-delete) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-01-10 | - | ❓ unknown | HTTP 404 (not found) |
| [Aswinkv07/Qwen3-30B-A3B-Instruct-2507-theo-style-lora](https://modelscope.cn/models/Aswinkv07/Qwen3-30B-A3B-Instruct-2507-theo-style-lora) | MS | gy004, gy005, gy003 | master · 2026-09-09 | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3-30B-A3B-w8a8](https://modelscope.cn/models/Qwen/Qwen3-30B-A3B-w8a8) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-03-05 | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/Qwen3-30B-A3B-W8A8-Pruning](https://modelscope.cn/models/vllm-ascend/Qwen3-30B-A3B-W8A8-Pruning) | MS | hk001, gy001, wlcb001 | master · 2025-07-18 | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3-32B-Eagle3](https://modelscope.cn/models/Qwen/Qwen3-32B-Eagle3) | MS | gy004 | master · 2025-12-13 | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/Qwen3-32B-w8a8-mxfp8-bf](https://modelscope.cn/models/vllm-ascend/Qwen3-32B-w8a8-mxfp8-bf) | MS | sh001 | master · 2026-09-29 | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3-4B-lora-v2](https://huggingface.co/Qwen/Qwen3-4B-lora-v2) | HF | cn12-001 | - | - | ❓ unknown | HTTP 401 (private/gated) |
| [Qwen/Qwen3-4B-lora-v2](https://modelscope.cn/models/Qwen/Qwen3-4B-lora-v2) | MS | cn12-001, mind3, gy004, gy005, gy003 | master · 2026-11-19 | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3-4B-LoRA-ZH-WebNovelty-v0.0](https://modelscope.cn/models/Qwen/Qwen3-4B-LoRA-ZH-WebNovelty-v0.0) | MS | cn12-001, mind3, gy004, gy005, gy003 | master · 2026-11-19 | - | ❓ unknown | HTTP 404 (not found) |
| [YZY/Qwen3-8B](https://modelscope.cn/models/YZY/Qwen3-8B) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-12-10 | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Qwen3-8B-w4a4-QuaRot](https://modelscope.cn/models/Eco-Tech/Qwen3-8B-w4a4-QuaRot) | MS | cn12-001 | master · 2025-12-25 | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3-8B-w4a8](https://modelscope.cn/models/Qwen/Qwen3-8B-w4a8) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2026-06-17 | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3-8B-W8A8](https://modelscope.cn/models/Qwen/Qwen3-8B-W8A8) | MS | mind3, aiframe, gy005, gy003 | master · 2026-11-12 | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3-8B_eagle3](https://modelscope.cn/models/Qwen/Qwen3-8B_eagle3) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-27 | - | ❓ unknown | HTTP 404 (not found) |
| [YZY/Qwen3-8B_eagle3](https://modelscope.cn/models/YZY/Qwen3-8B_eagle3) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-12-10 | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3-a3B_eagle3](https://modelscope.cn/models/Qwen/Qwen3-a3B_eagle3) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2025-12-16 | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/Qwen3-Omni-30B-A3B-Thinking](https://modelscope.cn/models/vllm-ascend/Qwen3-Omni-30B-A3B-Thinking) | MS | hk001, gy001, wlcb001 | master · 2025-10-30 | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Qwen3-VL-235B-A22B-Instruct-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3-VL-235B-A22B-Instruct-w8a8-mxfp8) | MS | sh001 | master · 2026-09-29 | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Qwen3-VL-30B-A3B-Instruct-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3-VL-30B-A3B-Instruct-w8a8-mxfp8) | MS | sh001 | master · 2026-09-29 | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Qwen3-VL-32B-Instruct-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3-VL-32B-Instruct-w8a8-mxfp8) | MS | sh001 | master · 2026-09-29 | - | ❓ unknown | HTTP 404 (not found) |
| [modal-labs/qwen3-vl-8b-eagle3-v0](https://huggingface.co/modal-labs/qwen3-vl-8b-eagle3-v0) | HF | gy005, gy003 | `df0e5d86` | - | ❓ unknown | HTTP 401 (private/gated) |
| [Qwen/Qwen3-VL-8B-Instruct-Eagle3](https://modelscope.cn/models/Qwen/Qwen3-VL-8B-Instruct-Eagle3) | MS | cn12-001, mind3, gy004, gy005, gy003 | master · 2026-11-19 | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Qwen3-VL-8B-Instruct-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3-VL-8B-Instruct-w8a8-mxfp8) | MS | sh001 | master · 2026-09-29 | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Qwen3.5-122B-A10B-w4a4-mxfp4](https://modelscope.cn/models/Eco-Tech/Qwen3.5-122B-A10B-w4a4-mxfp4) | MS | sh001 | master · 2026-09-29 | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Qwen3.5-122B-A10B-w4a8](https://modelscope.cn/models/Eco-Tech/Qwen3.5-122B-A10B-w4a8) | MS | gy005, gy003 | master · 2026-08-07 | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Qwen3.5-122B-A10B-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3.5-122B-A10B-w8a8-mxfp8) | MS | sh001 | master · 2026-09-29 | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Qwen3.5-27B-W8A8](https://modelscope.cn/models/Eco-Tech/Qwen3.5-27B-W8A8) | MS | gy004 | master · 2026-04-01 | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Qwen3.5-397B-A17B-w8a8c8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3.5-397B-A17B-w8a8c8-mxfp8) | MS | sh001 | master · 2026-11-02 | - | ❓ unknown | HTTP 404 (not found) |
| [jamezoon/qwen3.5-4b-mcat-lora](https://modelscope.cn/models/jamezoon/qwen3.5-4b-mcat-lora) | MS | cn12-001, mind3, gy004, gy005, gy003 | master · 2026-11-19 | - | ❓ unknown | HTTP 404 (not found) |
| [Aswinkv07/qwen3.5-4b-neo4j-text2cypher-lora](https://modelscope.cn/models/Aswinkv07/qwen3.5-4b-neo4j-text2cypher-lora) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-11-19 | - | ❓ unknown | HTTP 404 (not found) |
| [hotdogs/qwen3.6-27b-cybersecurity-lora](https://modelscope.cn/models/hotdogs/qwen3.6-27b-cybersecurity-lora) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-11-19 | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Qwen3.6-27B-w8a8-bak](https://modelscope.cn/models/Eco-Tech/Qwen3.6-27B-w8a8-bak) | MS | gy004, gy005, gy003 | master · 2026-08-21 | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Qwen3.6-35B-A3B-w4a8](https://modelscope.cn/models/Eco-Tech/Qwen3.6-35B-A3B-w4a8) | MS | cn12-001, mind3, aiframe, gy005, gy003 | master · 2026-08-06 | - | ❓ unknown | HTTP 404 (not found) |
| [JetLM/SDAR-30B-A3B-Chat](https://modelscope.cn/models/JetLM/SDAR-30B-A3B-Chat) | MS | gy004, gy005, gy003 | master · 2026-07-07 | - | ❓ unknown | HTTP 404 (not found) |
| [JetLM/SDAR-8B-Chat](https://modelscope.cn/models/JetLM/SDAR-8B-Chat) | MS | gy004, gy005, gy003 | master · 2026-07-07 | - | ❓ unknown | HTTP 404 (not found) |
| [hf_data/test-videos](https://modelscope.cn/models/hf_data/test-videos) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-12-07 | - | ❓ unknown | HTTP 404 (not found) |
| [openai/whisper-large-v3](https://modelscope.cn/models/openai/whisper-large-v3) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-14 | - | ❓ unknown | HTTP 404 (not found) |
| [rainney/AEON-DFlash-Qwen3.6-35B-A3B](https://modelscope.cn/models/rainney/AEON-DFlash-Qwen3.6-35B-A3B) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003, sh001 | master · 2026-11-20 | master · 2026-09-14 | ✅ up to date | timestamp check |
| [arcee-ai/AFM-4.5B-Base](https://modelscope.cn/models/arcee-ai/AFM-4.5B-Base) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-12 | master · 2025-09-17 | ✅ up to date | timestamp check |
| [AI-ModelScope/AI21-Jamba-1.5-Mini](https://modelscope.cn/models/AI-ModelScope/AI21-Jamba-1.5-Mini) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2026-07-20 | master · 2025-07-04 | ✅ up to date | timestamp check |
| [sentence-transformers/all-MiniLM-L12-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2) | HF | hk001, gy001, wlcb001 | `a50ef001` | `a50ef001` · 2026-03-31 | ✅ up to date | - |
| [sentence-transformers/all-MiniLM-L12-v2](https://modelscope.cn/models/sentence-transformers/all-MiniLM-L12-v2) | MS | hk001, cn12-001, gy001, wlcb001 | master · 2026-07-30 | master · 2026-04-01 | ✅ up to date | timestamp check |
| [nvidia/Alpamayo2-Super](https://huggingface.co/nvidia/Alpamayo2-Super) | HF | hk001 | `42485540` | `42485540` · 2026-11-30 | ✅ up to date | - |
| [circlestone-labs/Anima-Base-v1.0-Diffusers](https://modelscope.cn/models/circlestone-labs/Anima-Base-v1.0-Diffusers) | MS | gy004 | master · 2026-11-30 | master · 2026-05-23 | ✅ up to date | timestamp check |
| [rhymes-ai/Aria](https://modelscope.cn/models/rhymes-ai/Aria) | MS | hk001, gy001, wlcb001 | master · 2025-10-27 | master · 2025-04-24 | ✅ up to date | timestamp check |
| [nv-community/audio-flamingo-3](https://modelscope.cn/models/nv-community/audio-flamingo-3) | MS | hk001, gy001, wlcb001 | master · 2025-12-23 | master · 2025-11-29 | ✅ up to date | timestamp check |
| [nvidia/audio-flamingo-3-hf](https://huggingface.co/nvidia/audio-flamingo-3-hf) | HF | hk001 | `7d4bae64` | `7d4bae64` · 2026-04-13 | ✅ up to date | - |
| [aurateam/AURA](https://huggingface.co/aurateam/AURA) | HF | gy005, gy003 | `88ee5506` | `88ee5506` · 2026-04-07 | ✅ up to date | - |
| [jeeejeee/baichuan-7b-lora-zero-regex](https://huggingface.co/jeeejeee/baichuan-7b-lora-zero-regex) | HF | hk001, gy001, wlcb001 | `68f6fe7e` | `68f6fe7e` · 2024-10-11 | ✅ up to date | - |
| [baichuan-inc/Baichuan2-13B-Chat](https://modelscope.cn/models/baichuan-inc/Baichuan2-13B-Chat) | MS | gy004, gy005, gy003 | master · 2026-01-15 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [baichuan-inc/Baichuan2-7B-Chat](https://modelscope.cn/models/baichuan-inc/Baichuan2-7B-Chat) | MS | mind3, gy004, gy005, gy003, gy001 | master · 2026-11-12 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [jeeejeee/baichuan7b-text2sql-spider](https://huggingface.co/jeeejeee/baichuan7b-text2sql-spider) | HF | hk001, gy001, wlcb001 | `f47fc8dd` | `f47fc8dd` · 2024-03-19 | ✅ up to date | - |
| [jeeejeee/baichuan7b-zero-init](https://huggingface.co/jeeejeee/baichuan7b-zero-init) | HF | hk001, gy001, wlcb001 | `9fd014b6` | `9fd014b6` · 2024-04-18 | ✅ up to date | - |
| [bartowski/baidu_ERNIE-4.5-21B-A3B-PT-GGUF](https://modelscope.cn/models/bartowski/baidu_ERNIE-4.5-21B-A3B-PT-GGUF) | MS | cn12-001 | master · 2025-09-08 | master · 2025-07-19 | ✅ up to date | timestamp check |
| [suno/bark](https://huggingface.co/suno/bark) | HF | hk001 | `70a8a7d3` | `70a8a7d3` · 2023-10-04 | ✅ up to date | - |
| [facebook/bart-large](https://huggingface.co/facebook/bart-large) | HF | hk001 | `cb48c136` | `cb48c136` · 2022-06-03 | ✅ up to date | - |
| [BAAI/bge-base-en](https://huggingface.co/BAAI/bge-base-en) | HF | hk001, gy001, wlcb001 | `b737bf5d` | `b737bf5d` · 2024-04-17 | ✅ up to date | - |
| [BAAI/bge-base-en-v1.5](https://huggingface.co/BAAI/bge-base-en-v1.5) | HF | hk001, gy001, wlcb001 | `a5beb1e3` | `a5beb1e3` · 2024-02-21 | ✅ up to date | - |
| [BAAI/bge-code-v1](https://huggingface.co/BAAI/bge-code-v1) | HF | hk001, gy001, wlcb001 | `bd678520` | `bd678520` · 2025-05-20 | ✅ up to date | - |
| [BAAI/bge-m3](https://huggingface.co/BAAI/bge-m3) | HF | hk001, gy001, wlcb001 | `5617a9f6` | `5617a9f6` · 2024-07-03 | ✅ up to date | - |
| [BAAI/bge-m3](https://modelscope.cn/models/BAAI/bge-m3) | MS | hk001, cn12-001, mind3, gy004, gy005, gy003, gy001, wlcb001 | master · 2026-12-10 | master · 2024-09-14 | ✅ up to date | timestamp check |
| [BAAI/bge-multilingual-gemma2](https://huggingface.co/BAAI/bge-multilingual-gemma2) | HF | hk001, gy001, wlcb001 | `8365500e` | `8365500e` · 2025-10-13 | ✅ up to date | - |
| [BAAI/bge-reranker-base](https://huggingface.co/BAAI/bge-reranker-base) | HF | hk001, gy001, wlcb001 | `2cfc18c9` | `2cfc18c9` · 2024-06-24 | ✅ up to date | - |
| [BAAI/bge-reranker-v2-gemma](https://huggingface.co/BAAI/bge-reranker-v2-gemma) | HF | hk001, gy001, wlcb001 | `1787044f` | `1787044f` · 2024-03-19 | ✅ up to date | - |
| [BAAI/bge-reranker-v2-m3](https://huggingface.co/BAAI/bge-reranker-v2-m3) | HF | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | `953dc6f6` | `953dc6f6` · 2024-06-24 | ✅ up to date | - |
| [BAAI/bge-reranker-v2-m3](https://modelscope.cn/models/BAAI/bge-reranker-v2-m3) | MS | hk001, cn12-001, mind3, gy004, gy005, gy003, gy001, wlcb001 | master · 2026-12-10 | master · 2024-09-13 | ✅ up to date | timestamp check |
| [google/bigbird-pegasus-large-arxiv](https://huggingface.co/google/bigbird-pegasus-large-arxiv) | HF | hk001 | `c5ae494f` | `c5ae494f` · 2023-01-24 | ✅ up to date | - |
| [CohereForAI/c4ai-command-r-v01](https://modelscope.cn/models/CohereForAI/c4ai-command-r-v01) | MS | cn12-001, mind3, gy004, gy005, gy003 | master · 2026-11-19 | master · 2025-04-16 | ✅ up to date | timestamp check |
| [zai-org/chatglm3-6b](https://huggingface.co/zai-org/chatglm3-6b) | HF | hk001, gy001, wlcb001 | `e9e0406d` | `e9e0406d` · 2024-12-05 | ✅ up to date | - |
| [jeeejeee/chatglm3-text2sql-spider](https://huggingface.co/jeeejeee/chatglm3-text2sql-spider) | HF | hk001, gy001, wlcb001 | `40b67199` | `40b67199` · 2024-03-19 | ✅ up to date | - |
| [Cloudflare/clef-omni](https://huggingface.co/Cloudflare/clef-omni) | HF | hk001 | `189097bd` | `189097bd` · 2026-11-10 | ✅ up to date | - |
| [laion/CLIP-ViT-B-32-laion2B-s34B-b79K](https://huggingface.co/laion/CLIP-ViT-B-32-laion2B-s34B-b79K) | HF | cn12-001 | `1a25a446` | `1a25a446` · 2025-01-22 | ✅ up to date | - |
| [openai/clip-vit-base-patch32](https://huggingface.co/openai/clip-vit-base-patch32) | HF | hk001 | `3d74acf9` | `3d74acf9` · 2024-02-29 | ✅ up to date | - |
| [openai/clip-vit-large-patch14](https://huggingface.co/openai/clip-vit-large-patch14) | HF | cn12-001, mind3, aiframe, gy004, gy005, gy003 | `32bd6428` | `32bd6428` · 2023-09-15 | ✅ up to date | - |
| [AI-ModelScope/clip-vit-large-patch14-336](https://modelscope.cn/models/AI-ModelScope/clip-vit-large-patch14-336) | MS | gy004, gy005, gy003 | master · 2026-03-30 | master · 2024-01-29 | ✅ up to date | timestamp check |
| [philschmid/code-llama-3-1-8b-text-to-sql-lora](https://huggingface.co/philschmid/code-llama-3-1-8b-text-to-sql-lora) | HF | cn12-001, gy004, gy005, gy003 | `141fc3a0` | `141fc3a0` · 2024-08-29 | ✅ up to date | - |
| [Salesforce/codegen-350M-mono](https://huggingface.co/Salesforce/codegen-350M-mono) | HF | hk001 | `d9107f71` | `d9107f71` · 2025-01-31 | ✅ up to date | - |
| [vllm-sr/d3-edge](https://huggingface.co/vllm-sr/d3-edge) | HF | hk001 | `bee5e872` | `bee5e872` · 2026-11-02 | ✅ up to date | - |
| [vllm-sr/d3-edge](https://modelscope.cn/models/vllm-sr/d3-edge) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-11-16 | master · 2026-11-02 | ✅ up to date | timestamp check |
| [vllm-sr/d3-nano](https://huggingface.co/vllm-sr/d3-nano) | HF | hk001 | `8198c9f7` | `8198c9f7` · 2026-11-02 | ✅ up to date | - |
| [vllm-sr/d3-nano](https://modelscope.cn/models/vllm-sr/d3-nano) | MS | hk001, gy001 | master · 2026-11-04 | master · 2026-11-02 | ✅ up to date | timestamp check |
| [AI-ModelScope/dbrx-instruct](https://modelscope.cn/models/AI-ModelScope/dbrx-instruct) | MS | cn12-001, gy004, gy005, gy003 | master · 2025-12-13 | master · 2024-04-21 | ✅ up to date | timestamp check |
| [deepseek-ai/deepseek-coder-1.3b-base](https://huggingface.co/deepseek-ai/deepseek-coder-1.3b-base) | HF | hk001 | `c919139c` | `c919139c` · 2023-11-14 | ✅ up to date | - |
| [deepseek-ai/deepseek-coder-1.3b-base](https://modelscope.cn/models/deepseek-ai/deepseek-coder-1.3b-base) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-12 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [deepseek-ai/deepseek-coder-1.3b-instruct](https://modelscope.cn/models/deepseek-ai/deepseek-coder-1.3b-instruct) | MS | cn12-001, mind3, aiframe, gy005, gy003 | master · 2026-11-20 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct](https://modelscope.cn/models/deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-29 | master · 2024-12-25 | ✅ up to date | timestamp check |
| [deepseek-ai/deepseek-math-7b-instruct](https://modelscope.cn/models/deepseek-ai/deepseek-math-7b-instruct) | MS | gy005, gy003 | master · 2026-09-07 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [DeepSeek-ai/DeepSeek-OCR](https://modelscope.cn/models/DeepSeek-ai/DeepSeek-OCR) | MS | hk001, gy001, wlcb001 | master · 2026-11-25 | master · 2025-11-16 | ✅ up to date | timestamp check |
| [deepseek-ai/DeepSeek-OCR](https://modelscope.cn/models/deepseek-ai/DeepSeek-OCR) | MS | cn12-001, gy001 | master · 2026-01-09 | master · 2025-11-16 | ✅ up to date | timestamp check |
| [deepseek-ai/DeepSeek-OCR-2](https://modelscope.cn/models/deepseek-ai/DeepSeek-OCR-2) | MS | cn12-001, gy004, gy005, gy003, gy001 | master · 2026-09-01 | master · 2026-02-03 | ✅ up to date | timestamp check |
| [deepseek-ai/DeepSeek-R1](https://huggingface.co/deepseek-ai/DeepSeek-R1) | HF | hk001 | `56d4cbbb` | `56d4cbbb` · 2025-03-27 | ✅ up to date | - |
| [deepseek-ai/DeepSeek-R1-0528-Qwen3-8B](https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B) | HF | hk001 | `6e8885a6` | `6e8885a6` · 2025-05-29 | ✅ up to date | - |
| [vllm-ascend/DeepSeek-R1-0528-W8A8](https://modelscope.cn/models/vllm-ascend/DeepSeek-R1-0528-W8A8) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-09-02 | master · 2025-06-26 | ✅ up to date | timestamp check |
| [Eco-Tech/DeepSeek-R1-0528-w8a8-mtp-QuaRot](https://modelscope.cn/models/Eco-Tech/DeepSeek-R1-0528-w8a8-mtp-QuaRot) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-09-03 | master · 2026-04-16 | ✅ up to date | timestamp check |
| [cognitivecomputations/DeepSeek-R1-awq](https://huggingface.co/cognitivecomputations/DeepSeek-R1-awq) | HF | hk001 | `21fb456e` | `21fb456e` · 2025-03-29 | ✅ up to date | - |
| [unsloth/DeepSeek-R1-BF16](https://huggingface.co/unsloth/DeepSeek-R1-BF16) | HF | hk001 | `7d1258fb` | `7d1258fb` · 2025-04-19 | ✅ up to date | - |
| [deepseek-ai/DeepSeek-R1-Distill-Llama-8B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B) | HF | hk001 | `6a6f4aa4` | `6a6f4aa4` · 2025-02-24 | ✅ up to date | - |
| [deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B) | HF | hk001, gy001, wlcb001 | `ad9f0ae0` | `ad9f0ae0` · 2025-02-24 | ✅ up to date | - |
| [deepseek-ai/DeepSeek-R1-Distill-Qwen-7B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B) | HF | cn12-001, mind3, aiframe, gy004, gy005, gy003 | `916b56a4` | `916b56a4` · 2025-02-24 | ✅ up to date | - |
| [deepseek-ai/DeepSeek-R1-Distill-Qwen-7B](https://modelscope.cn/models/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001 | master · 2026-09-12 | master · 2025-02-24 | ✅ up to date | timestamp check |
| [vllm-ascend/DeepSeek-R1-fa3-pruning](https://modelscope.cn/models/vllm-ascend/DeepSeek-R1-fa3-pruning) | MS | hk001, gy001, wlcb001 | master · 2025-07-10 | master · 2025-06-18 | ✅ up to date | timestamp check |
| [vllm-ascend/DeepSeek-R1-w4a8-pruning](https://modelscope.cn/models/vllm-ascend/DeepSeek-R1-w4a8-pruning) | MS | hk001, gy001, wlcb001 | master · 2025-09-03 | master · 2025-06-18 | ✅ up to date | timestamp check |
| [vllm-ascend/DeepSeek-R1-W8A8](https://modelscope.cn/models/vllm-ascend/DeepSeek-R1-W8A8) | MS | cn12-001, mind3, aiframe, gy005, gy003 | master · 2026-09-11 | master · 2025-06-26 | ✅ up to date | timestamp check |
| [deepseek-ai/DeepSeek-V2](https://modelscope.cn/models/deepseek-ai/DeepSeek-V2) | MS | hk001, cn12-001, mind3, gy004, gy005, gy003, gy001, wlcb001 | master · 2026-11-12 | master · 2024-07-26 | ✅ up to date | timestamp check |
| [deepseek-ai/Deepseek-V2-Lite](https://modelscope.cn/models/deepseek-ai/Deepseek-V2-Lite) | MS | hk001, gy001, wlcb001 | master · 2025-08-18 | master · 2024-07-26 | ✅ up to date | timestamp check |
| [deepseek-ai/DeepSeek-V2-Lite](https://modelscope.cn/models/deepseek-ai/DeepSeek-V2-Lite) | MS | cn12-001, mind3, aiframe, gy005, gy003, gy001 | master · 2026-09-01 | master · 2024-07-26 | ✅ up to date | timestamp check |
| [deepseek-ai/DeepSeek-V2-Lite-Chat](https://huggingface.co/deepseek-ai/DeepSeek-V2-Lite-Chat) | HF | hk001, gy001, wlcb001 | `85864749` | `85864749` · 2024-06-25 | ✅ up to date | - |
| [deepseek-ai/DeepSeek-V2-Lite-Chat](https://modelscope.cn/models/deepseek-ai/DeepSeek-V2-Lite-Chat) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | master · 2026-11-06 | master · 2024-07-26 | ✅ up to date | timestamp check |
| [vllm-project/DeepSeek-V2-Lite-Chat-All-LoRA](https://huggingface.co/vllm-project/DeepSeek-V2-Lite-Chat-All-LoRA) | HF | hk001 | `90d19705` | `90d19705` · 2026-10-30 | ✅ up to date | - |
| [wuchen01/DeepSeek-V2-Lite-Chat-All-LoRA](https://huggingface.co/wuchen01/DeepSeek-V2-Lite-Chat-All-LoRA) | HF | hk001, gy001, wlcb001 | `2d66f699` | `2d66f699` · 2025-07-17 | ✅ up to date | - |
| [vllm-ascend/DeepSeek-V2-Lite-W8A8](https://modelscope.cn/models/vllm-ascend/DeepSeek-V2-Lite-W8A8) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +2 | master · 2026-11-18 | master · 2025-05-22 | ✅ up to date | timestamp check |
| [deepseek-ai/DeepSeek-V3](https://huggingface.co/deepseek-ai/DeepSeek-V3) | HF | hk001, gy001, wlcb001 | `e815299b` | `e815299b` · 2025-03-27 | ✅ up to date | - |
| [deepseek-ai/DeepSeek-V3](https://modelscope.cn/models/deepseek-ai/DeepSeek-V3) | MS | cn12-001 | master · 2025-12-13 | master · 2025-02-24 | ✅ up to date | timestamp check |
| [mlx-community/DeepSeek-V3-3bit-bf16](https://modelscope.cn/models/mlx-community/DeepSeek-V3-3bit-bf16) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2025-11-13 | master · 2025-02-06 | ✅ up to date | timestamp check |
| [ZixiQi/DeepSeek-V3-4layers-MTP-FP8](https://huggingface.co/ZixiQi/DeepSeek-V3-4layers-MTP-FP8) | HF | hk001 | `6553d61d` | `6553d61d` · 2025-09-24 | ✅ up to date | - |
| [inference-optimization/DeepSeek-V3-debug-empty](https://huggingface.co/inference-optimization/DeepSeek-V3-debug-empty) | HF | hk001, gy001, wlcb001 | `2964991b` | `2964991b` · 2026-01-23 | ✅ up to date | - |
| [inference-optimization/DeepSeek-V3-debug-empty-NVFP4A16](https://huggingface.co/inference-optimization/DeepSeek-V3-debug-empty-NVFP4A16) | HF | hk001, gy001, wlcb001 | `61a2bfea` | `61a2bfea` · 2026-01-23 | ✅ up to date | - |
| [vllm-ascend/DeepSeek-V3-Pruning](https://modelscope.cn/models/vllm-ascend/DeepSeek-V3-Pruning) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | master · 2026-10-13 | master · 2025-06-30 | ✅ up to date | timestamp check |
| [eagle618/deepseek-v3-random](https://huggingface.co/eagle618/deepseek-v3-random) | HF | hk001 | `b1d566c0` | `b1d566c0` · 2025-08-14 | ✅ up to date | - |
| [vllm-ascend/DeepSeek-V3-W4A8-Pruing](https://modelscope.cn/models/vllm-ascend/DeepSeek-V3-W4A8-Pruing) | MS | hk001, gy001, wlcb001 | master · 2025-12-15 | master · 2025-08-15 | ✅ up to date | timestamp check |
| [vllm-ascend/DeepSeek-V3-W8A8](https://modelscope.cn/models/vllm-ascend/DeepSeek-V3-W8A8) | MS | mind3, aiframe, gy005, gy003, wlcb001 | master · 2026-11-23 | master · 2025-06-26 | ✅ up to date | timestamp check |
| [deepseek-ai/DeepSeek-V3.1](https://huggingface.co/deepseek-ai/DeepSeek-V3.1) | HF | hk001, gy001, wlcb001 | `c0781d03` | `c0781d03` · 2025-09-05 | ✅ up to date | - |
| [deepseek-ai/DeepSeek-V3.1-Base](https://huggingface.co/deepseek-ai/DeepSeek-V3.1-Base) | HF | hk001 | `d3d4eafd` | `d3d4eafd` · 2025-08-26 | ✅ up to date | - |
| [Eco-Tech/DeepSeek-V3.1-Terminus-w8a8-mtp-QuaRot](https://modelscope.cn/models/Eco-Tech/DeepSeek-V3.1-Terminus-w8a8-mtp-QuaRot) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2026-07-14 | master · 2026-04-16 | ✅ up to date | timestamp check |
| [vllm-ascend/DeepSeek-V3.1-W4A8-puring](https://modelscope.cn/models/vllm-ascend/DeepSeek-V3.1-W4A8-puring) | MS | hk001, gy001, wlcb001 | master · 2026-01-20 | master · 2025-09-26 | ✅ up to date | timestamp check |
| [Eco-Tech/DeepSeek-V3.1-w8a8-mtp-QuaRot](https://modelscope.cn/models/Eco-Tech/DeepSeek-V3.1-w8a8-mtp-QuaRot) | MS | cn12-001, mind3, aiframe | master · 2026-10-30 | master · 2026-04-16 | ✅ up to date | timestamp check |
| [deepseek-ai/DeepSeek-V3.2](https://huggingface.co/deepseek-ai/DeepSeek-V3.2) | HF | hk001, gy001, wlcb001 | `a7e62ac0` | `a7e62ac0` · 2025-12-01 | ✅ up to date | - |
| [deepseek-ai/DeepSeek-V3.2](https://modelscope.cn/models/deepseek-ai/DeepSeek-V3.2) | MS | hk001, gy005, gy003, gy001, wlcb001, sh001 | master · 2026-09-28 | master · 2025-12-01 | ✅ up to date | timestamp check |
| [vllm-ascend/DeepSeek-V3.2-4layers](https://modelscope.cn/models/vllm-ascend/DeepSeek-V3.2-4layers) | MS | hk001, gy001, wlcb001 | master · 2026-01-15 | master · 2026-01-08 | ✅ up to date | timestamp check |
| [deepseek-ai/DeepSeek-V3.2-Exp](https://huggingface.co/deepseek-ai/DeepSeek-V3.2-Exp) | HF | hk001 | `194c67e1` | `194c67e1` · 2025-11-18 | ✅ up to date | - |
| [deepseek-ai/DeepSeek-V3.2-Exp](https://modelscope.cn/models/deepseek-ai/DeepSeek-V3.2-Exp) | MS | hk001, cn12-001, gy001, wlcb001 | master · 2026-07-30 | master · 2025-11-18 | ✅ up to date | timestamp check |
| [vllm-ascend/DeepSeek-V3.2-Exp-W8A8](https://modelscope.cn/models/vllm-ascend/DeepSeek-V3.2-Exp-W8A8) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2026-01-19 | master · 2025-09-30 | ✅ up to date | timestamp check |
| [vllm-ascend/DeepSeek-V3.2-W8A8](https://modelscope.cn/models/vllm-ascend/DeepSeek-V3.2-W8A8) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-21 | master · 2025-12-18 | ✅ up to date | timestamp check |
| [vllm-ascend/DeepSeek-V3.2-W8A8-Pruning](https://modelscope.cn/models/vllm-ascend/DeepSeek-V3.2-W8A8-Pruning) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | master · 2026-10-13 | master · 2026-01-15 | ✅ up to date | timestamp check |
| [deepseek-ai/DeepSeek-V4-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash) | HF | hk001 | `60d8d707` | `60d8d707` · 2026-06-22 | ✅ up to date | - |
| [deepseek-ai/DeepSeek-V4-Flash](https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Flash) | MS | cn12-001, mind3, aiframe, sh001, sh002 | master · 2026-12-04 | master · 2026-06-22 | ✅ up to date | timestamp check |
| [deepseek-ai/DeepSeek-V4-Flash-0731](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731) | HF | hk001 | `7872f01b` | `7872f01b` · 2026-08-01 | ✅ up to date | - |
| [deepseek-ai/DeepSeek-V4-Flash-0731](https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Flash-0731) | MS | cn12-001, mind3, aiframe, sh001, sh002 | master · 2026-12-04 | master · 2026-07-31 | ✅ up to date | timestamp check |
| [metax-tech/DeepSeek-V4-Flash-0731-W4A8](https://modelscope.cn/models/metax-tech/DeepSeek-V4-Flash-0731-W4A8) | MS | sh001 | master · 2026-10-29 | master · 2026-10-22 | ✅ up to date | timestamp check |
| [UploadWeight/DeepSeek-V4-Flash-DSpark-w4a8-test](https://modelscope.cn/models/UploadWeight/DeepSeek-V4-Flash-DSpark-w4a8-test) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | master · 2026-12-10 | master · 2026-07-20 | ✅ up to date | timestamp check |
| [deepseek-ai/DeepSeek-V4-Flash-Vision-Exp](https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Flash-Vision-Exp) | MS | cn12-001, mind3, aiframe | master · 2026-12-10 | master · 2026-09-01 | ✅ up to date | timestamp check |
| [gdydems/DeepSeek-V4-Flash-w4a8-mtp](https://modelscope.cn/models/gdydems/DeepSeek-V4-Flash-w4a8-mtp) | MS | cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-12-10 | master · 2026-05-21 | ✅ up to date | timestamp check |
| [Eco-Tech/DeepSeek-V4-Flash-w8a8-mtp](https://modelscope.cn/models/Eco-Tech/DeepSeek-V4-Flash-w8a8-mtp) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-04 | master · 2026-05-07 | ✅ up to date | timestamp check |
| [deepseek-ai/DeepSeek-V4-Pro](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro) | HF | hk001 | `b5968e91` | `b5968e91` · 2026-06-22 | ✅ up to date | - |
| [Eco-Tech/DeepSeek-V4-Pro-w4a8-mtp](https://modelscope.cn/models/Eco-Tech/DeepSeek-V4-Pro-w4a8-mtp) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2026-08-01 | master · 2026-06-03 | ✅ up to date | timestamp check |
| [deepseek-ai/DeepSeek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) | HF | hk001 | `314113f8` | `314113f8` · 2026-10-16 | ✅ up to date | - |
| [deepseek-ai/DeepSeek-V4.1-Flash](https://modelscope.cn/models/deepseek-ai/DeepSeek-V4.1-Flash) | MS | cn12-001, mind3, aiframe, gy005, gy003, sh001 | master · 2026-12-10 | master · 2026-10-16 | ✅ up to date | timestamp check |
| [deepseek-ai/DeepSeek-V4.1-Flash-1017](https://modelscope.cn/models/deepseek-ai/DeepSeek-V4.1-Flash-1017) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003, sh001, sh002 | master · 2026-12-09 | master · 2026-11-10 | ✅ up to date | timestamp check |
| [Eco-Tech/DeepSeek-V4.1-Flash-1017-w4a8](https://modelscope.cn/models/Eco-Tech/DeepSeek-V4.1-Flash-1017-w4a8) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-11-30 | master · 2026-11-09 | ✅ up to date | timestamp check |
| [Eco-Tech/DeepSeek-V4.1-Flash-w4a8](https://modelscope.cn/models/Eco-Tech/DeepSeek-V4.1-Flash-w4a8) | MS | hk001, gy001, wlcb001 | master · 2026-11-23 | master · 2026-10-28 | ✅ up to date | timestamp check |
| [Eco-Tech/DeepSeek-V4.1-Flash-w8a8](https://modelscope.cn/models/Eco-Tech/DeepSeek-V4.1-Flash-w8a8) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | master · 2026-11-23 | master · 2026-09-16 | ✅ up to date | timestamp check |
| [deepseek-ai/deepseek-vl2](https://modelscope.cn/models/deepseek-ai/deepseek-vl2) | MS | cn12-001, gy004, gy005, gy003 | master · 2025-12-13 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [deepseek-ai/deepseek-vl2-small](https://modelscope.cn/models/deepseek-ai/deepseek-vl2-small) | MS | cn12-001, gy004, gy005, gy003 | master · 2025-12-13 | master · 2024-12-18 | ✅ up to date | timestamp check |
| [deepseek-ai/deepseek-vl2-tiny](https://huggingface.co/deepseek-ai/deepseek-vl2-tiny) | HF | hk001 | `66c54660` | `66c54660` · 2024-12-18 | ✅ up to date | - |
| [luccafong/deepseek_mtp_main_random](https://huggingface.co/luccafong/deepseek_mtp_main_random) | HF | hk001 | `66862387` | `66862387` · 2025-02-17 | ✅ up to date | - |
| [wemaster/deepseek_mtp_main_random_bf16](https://modelscope.cn/models/wemaster/deepseek_mtp_main_random_bf16) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | master · 2026-10-13 | master · 2025-04-24 | ✅ up to date | timestamp check |
| [wemaster/deepseek_mtp_main_random_w8a8_part](https://modelscope.cn/models/wemaster/deepseek_mtp_main_random_w8a8_part) | MS | hk001, gy001, wlcb001 | master · 2025-10-29 | master · 2025-05-15 | ✅ up to date | timestamp check |
| [typeform/distilbert-base-uncased-mnli](https://huggingface.co/typeform/distilbert-base-uncased-mnli) | HF | cn12-001, mind3, aiframe | `cfa538a0` | `cfa538a0` · 2023-03-22 | ✅ up to date | - |
| [distilbert/distilgpt2](https://huggingface.co/distilbert/distilgpt2) | HF | hk001, gy001, wlcb001 | `2290a626` | `2290a626` · 2024-02-19 | ✅ up to date | - |
| [allenai/dolma2-tokenizer](https://huggingface.co/allenai/dolma2-tokenizer) | HF | hk001, gy001, wlcb001 | `5292e5d6` | `5292e5d6` · 2024-07-13 | ✅ up to date | - |
| [rednote-hilab/dots.ocr](https://huggingface.co/rednote-hilab/dots.ocr) | HF | mind3 | `c0111ce6` | `c0111ce6` · 2025-10-31 | ✅ up to date | - |
| [fishaudio/drama-3-int4](https://huggingface.co/fishaudio/drama-3-int4) | HF | gy005, gy003 | `a6f58869` | `a6f58869` · 2026-10-14 | ✅ up to date | - |
| [XuGuo699/DreamID-Omni](https://huggingface.co/XuGuo699/DreamID-Omni) | HF | gy005, gy003 | `291f8bc1` | `291f8bc1` · 2026-03-13 | ✅ up to date | - |
| [MrLight/dse-qwen2-2b-mrl-v1](https://huggingface.co/MrLight/dse-qwen2-2b-mrl-v1) | HF | hk001, gy001, wlcb001 | `3fde4464` | `3fde4464` · 2025-02-26 | ✅ up to date | - |
| [vllm-project/dse-qwen2-2b-mrl-v1](https://huggingface.co/vllm-project/dse-qwen2-2b-mrl-v1) | HF | hk001 | `3efc27b8` | `3efc27b8` · 2026-10-30 | ✅ up to date | - |
| [deepseek-ai/dspark_qwen3_8b_block7](https://huggingface.co/deepseek-ai/dspark_qwen3_8b_block7) | HF | hk001, aiframe, gy001, wlcb001 | `03326e50` | `03326e50` · 2026-06-28 | ✅ up to date | - |
| [deepseek-ai/dspark_qwen3_8b_block7](https://modelscope.cn/models/deepseek-ai/dspark_qwen3_8b_block7) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | master · 2026-11-24 | master · 2026-06-29 | ✅ up to date | timestamp check |
| [vllm/e5-base](https://huggingface.co/vllm/e5-base) | HF | hk001, wlcb001 | `63c885ea` | `63c885ea` · 2026-10-30 | ✅ up to date | - |
| [vllm/e5-large](https://huggingface.co/vllm/e5-large) | HF | hk001, wlcb001 | `7ec6efcf` | `7ec6efcf` · 2026-10-30 | ✅ up to date | - |
| [intfloat/e5-mistral-7b-instruct](https://huggingface.co/intfloat/e5-mistral-7b-instruct) | HF | hk001, gy001, wlcb001 | `d62cc441` | `d62cc441` · 2026-04-02 | ✅ up to date | - |
| [intfloat/e5-small](https://huggingface.co/intfloat/e5-small) | HF | hk001, gy001, wlcb001 | `e272f304` | `e272f304` · 2023-08-07 | ✅ up to date | - |
| [vllm-ascend/EAGLE-LLaMA3.1-Instruct-8B](https://modelscope.cn/models/vllm-ascend/EAGLE-LLaMA3.1-Instruct-8B) | MS | hk001, gy001, wlcb001, sh001 | master · 2026-09-29 | master · 2025-05-22 | ✅ up to date | timestamp check |
| [lmsys/EAGLE3-gpt-oss-120b-bf16](https://modelscope.cn/models/lmsys/EAGLE3-gpt-oss-120b-bf16) | MS | cn12-001 | master · 2026-06-15 | master · 2025-11-19 | ✅ up to date | timestamp check |
| [vllm/EAGLE3-LLaMA3.1-Instruct-8B](https://huggingface.co/vllm/EAGLE3-LLaMA3.1-Instruct-8B) | HF | wlcb001 | `3a09899e` | `3a09899e` · 2026-10-30 | ✅ up to date | - |
| [vllm-ascend/EAGLE3-LLaMA3.1-Instruct-8B](https://modelscope.cn/models/vllm-ascend/EAGLE3-LLaMA3.1-Instruct-8B) | MS | hk001, gy001, wlcb001, sh001 | master · 2026-09-29 | master · 2025-05-22 | ✅ up to date | timestamp check |
| [Zjcxy-SmartAI/Eagle3-Qwen3-32B-zh](https://modelscope.cn/models/Zjcxy-SmartAI/Eagle3-Qwen3-32B-zh) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-31 | master · 2025-12-16 | ✅ up to date | timestamp check |
| [PaddlePaddle/ERNIE-4.5-21B-A3B-PT](https://modelscope.cn/models/PaddlePaddle/ERNIE-4.5-21B-A3B-PT) | MS | hk001, cn12-001, gy004, gy005, gy003, gy001, wlcb001 | master · 2026-08-22 | master · 2025-09-27 | ✅ up to date | timestamp check |
| [baidu/ERNIE-4.5-21B-A3B-Thinking](https://huggingface.co/baidu/ERNIE-4.5-21B-A3B-Thinking) | HF | hk001, gy001, wlcb001 | `4341bb42` | `4341bb42` · 2025-11-26 | ✅ up to date | - |
| [PaddlePaddle/ERNIE-4.5-VL-28B-A3B-PT](https://modelscope.cn/models/PaddlePaddle/ERNIE-4.5-VL-28B-A3B-PT) | MS | cn12-001 | master · 2026-07-07 | master · 2026-04-21 | ✅ up to date | timestamp check |
| [PaddlePaddle/ERNIE-Image](https://modelscope.cn/models/PaddlePaddle/ERNIE-Image) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-31 | master · 2026-04-19 | ✅ up to date | timestamp check |
| [tiiuae/Falcon-H1-0.5B-Base](https://huggingface.co/tiiuae/Falcon-H1-0.5B-Base) | HF | hk001 | `59fb76e8` | `59fb76e8` · 2025-07-31 | ✅ up to date | - |
| [tiiuae/falcon-mamba-7b](https://huggingface.co/tiiuae/falcon-mamba-7b) | HF | hk001 | `080ad94b` | `080ad94b` · 2024-12-17 | ✅ up to date | - |
| [tiiuae/falcon-mamba-tiny-dev](https://huggingface.co/tiiuae/falcon-mamba-tiny-dev) | HF | hk001 | `f22d33f7` | `f22d33f7` · 2024-10-13 | ✅ up to date | - |
| [suayptalha/FastLlama-3.2-LoRA](https://modelscope.cn/models/suayptalha/FastLlama-3.2-LoRA) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-12 | master · 2025-05-16 | ✅ up to date | timestamp check |
| [FastVideo/FastVideo-FastH3-Omni-8-Step-V1](https://huggingface.co/FastVideo/FastVideo-FastH3-Omni-8-Step-V1) | HF | gy005, gy003 | `53e0d26a` | `53e0d26a` · 2026-10-20 | ✅ up to date | - |
| [FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers](https://modelscope.cn/models/FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers) | MS | gy004 | master · 2026-11-30 | master · 2025-11-25 | ✅ up to date | timestamp check |
| [black-forest-labs/FLUX.2-klein-4B](https://modelscope.cn/models/black-forest-labs/FLUX.2-klein-4B) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-31 | master · 2026-02-24 | ✅ up to date | timestamp check |
| [black-forest-labs/FLUX.2-klein-9B](https://modelscope.cn/models/black-forest-labs/FLUX.2-klein-9B) | MS | gy004 | master · 2026-11-30 | master · 2026-11-25 | ✅ up to date | timestamp check |
| [unsloth/functiongemma-270m-it](https://huggingface.co/unsloth/functiongemma-270m-it) | HF | hk001 | `79eaaa84` | `79eaaa84` · 2026-01-15 | ✅ up to date | - |
| [LLM-Research/gemma-2-27b-it](https://modelscope.cn/models/LLM-Research/gemma-2-27b-it) | MS | cn12-001 | master · 2025-09-04 | master · 2024-09-03 | ✅ up to date | timestamp check |
| [google/gemma-2-9b](https://modelscope.cn/models/google/gemma-2-9b) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2025-10-28 | master · 2025-04-22 | ✅ up to date | timestamp check |
| [LLM-Research/gemma-3-1b-it](https://modelscope.cn/models/LLM-Research/gemma-3-1b-it) | MS | cn12-001 | master · 2025-12-13 | master · 2025-04-23 | ✅ up to date | timestamp check |
| [google/gemma-3-4b-it](https://modelscope.cn/models/google/gemma-3-4b-it) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-11-16 | master · 2025-04-21 | ✅ up to date | timestamp check |
| [google/gemma-3n-E2B-it](https://modelscope.cn/models/google/gemma-3n-E2B-it) | MS | gy001 | master · 2025-12-14 | master · 2025-07-15 | ✅ up to date | timestamp check |
| [google/gemma-3n-E4B-it](https://modelscope.cn/models/google/gemma-3n-E4B-it) | MS | cn12-001 | master · 2025-12-13 | master · 2025-07-15 | ✅ up to date | timestamp check |
| [Google/gemma-4-26B-A4B-it-assistant](https://modelscope.cn/models/Google/gemma-4-26B-A4B-it-assistant) | MS | sh001 | master · 2026-10-14 | master · 2026-07-15 | ✅ up to date | timestamp check |
| [Eco-Tech/gemma-4-26B-A4B-it-w4a4-mxfp4](https://modelscope.cn/models/Eco-Tech/gemma-4-26B-A4B-it-w4a4-mxfp4) | MS | sh001 | master · 2026-10-16 | master · 2026-10-13 | ✅ up to date | timestamp check |
| [Google/gemma-4-31B-it](https://modelscope.cn/models/Google/gemma-4-31B-it) | MS | sh001 | master · 2026-10-14 | master · 2026-07-21 | ✅ up to date | timestamp check |
| [Google/gemma-4-31B-it-assistant](https://modelscope.cn/models/Google/gemma-4-31B-it-assistant) | MS | sh001 | master · 2026-10-14 | master · 2026-07-16 | ✅ up to date | timestamp check |
| [Eco-Tech/gemma-4-31B-it-w4a4-mxfp4](https://modelscope.cn/models/Eco-Tech/gemma-4-31B-it-w4a4-mxfp4) | MS | sh001 | master · 2026-10-16 | master · 2026-10-13 | ✅ up to date | timestamp check |
| [vllm/gemma4-e2b-it-lora-pokemon](https://huggingface.co/vllm/gemma4-e2b-it-lora-pokemon) | HF | wlcb001 | `761dcd1a` | `761dcd1a` · 2026-10-30 | ✅ up to date | - |
| [zai-org/GLM-4.1V-9B-Thinking](https://huggingface.co/zai-org/GLM-4.1V-9B-Thinking) | HF | hk001, gy001, wlcb001 | `3c1471e5` | `3c1471e5` · 2026-07-22 | ✅ up to date | - |
| [zai-org/GLM-4.5](https://huggingface.co/zai-org/GLM-4.5) | HF | hk001, gy001, wlcb001 | `cbb2c7cf` | `cbb2c7cf` · 2025-08-11 | ✅ up to date | - |
| [ZhipuAI/GLM-4.6V](https://modelscope.cn/models/ZhipuAI/GLM-4.6V) | MS | gy004, gy005, gy003 | master · 2026-08-31 | master · 2026-01-20 | ✅ up to date | timestamp check |
| [ZhipuAI/GLM-4.6V-Flash](https://modelscope.cn/models/ZhipuAI/GLM-4.6V-Flash) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-11 | master · 2026-01-20 | ✅ up to date | timestamp check |
| [zai-org/GLM-4.7](https://huggingface.co/zai-org/GLM-4.7) | HF | hk001 | `602d01ef` | `602d01ef` · 2026-01-29 | ✅ up to date | - |
| [ZhipuAI/GLM-4.7-Flash](https://modelscope.cn/models/ZhipuAI/GLM-4.7-Flash) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-29 | master · 2026-01-29 | ✅ up to date | timestamp check |
| [Eco-Tech/GLM-4.7-W8A8-floatmtp](https://modelscope.cn/models/Eco-Tech/GLM-4.7-W8A8-floatmtp) | MS | cn12-001, mind3, aiframe, gy005, gy003 | master · 2026-09-03 | master · 2026-02-10 | ✅ up to date | timestamp check |
| [sxj731533730/GLM-4.7-W8A8-MTP](https://modelscope.cn/models/sxj731533730/GLM-4.7-W8A8-MTP) | MS | cn12-001 | master · 2026-04-11 | master · 2026-02-08 | ✅ up to date | timestamp check |
| [vllm-ascend/GLM-4.7-W8A8C8](https://modelscope.cn/models/vllm-ascend/GLM-4.7-W8A8C8) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2026-05-08 | master · 2026-04-30 | ✅ up to date | timestamp check |
| [yzgjhdxf/GLM-5-top64-pruned-gsm8k](https://modelscope.cn/models/yzgjhdxf/GLM-5-top64-pruned-gsm8k) | MS | mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-31 | master · 2026-07-27 | ✅ up to date | timestamp check |
| [Eco-Tech/GLM-5.1-w4a4c8-mxfp4](https://modelscope.cn/models/Eco-Tech/GLM-5.1-w4a4c8-mxfp4) | MS | sh001 | master · 2026-09-26 | master · 2026-08-14 | ✅ up to date | timestamp check |
| [Eco-Tech/GLM-5.1-w8a8](https://modelscope.cn/models/Eco-Tech/GLM-5.1-w8a8) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-09-11 | master · 2026-04-29 | ✅ up to date | timestamp check |
| [gdydems/GLM-5.1-w8a8c8](https://modelscope.cn/models/gdydems/GLM-5.1-w8a8c8) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2026-08-04 | master · 2026-06-08 | ✅ up to date | timestamp check |
| [Eco-Tech/GLM-5.1-w8a8c8-MTP](https://modelscope.cn/models/Eco-Tech/GLM-5.1-w8a8c8-MTP) | MS | gy005, gy003 | master · 2026-10-07 | master · 2026-08-19 | ✅ up to date | timestamp check |
| [Eco-Tech/GLM-5.1-w8a8c8-mxfp8](https://modelscope.cn/models/Eco-Tech/GLM-5.1-w8a8c8-mxfp8) | MS | sh001 | master · 2026-09-28 | master · 2026-09-04 | ✅ up to date | timestamp check |
| [ZhipuAI/GLM-5.2](https://modelscope.cn/models/ZhipuAI/GLM-5.2) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-23 | master · 2026-09-01 | ✅ up to date | timestamp check |
| [Eco-Tech/GLM-5.2-DSpark-NPU-0805](https://modelscope.cn/models/Eco-Tech/GLM-5.2-DSpark-NPU-0805) | MS | cn12-001, gy004, sh001 | master · 2026-11-04 | master · 2026-08-18 | ✅ up to date | timestamp check |
| [lxb007981/GLM-5.2-top16-DAPO-17k-Tuned](https://modelscope.cn/models/lxb007981/GLM-5.2-top16-DAPO-17k-Tuned) | MS | cn12-001, mind3, aiframe | master · 2026-09-22 | master · 2026-09-22 | ✅ up to date | timestamp check |
| [Eco-Tech/GLM-5.2-w4a4c8-mxfp4](https://modelscope.cn/models/Eco-Tech/GLM-5.2-w4a4c8-mxfp4) | MS | sh001 | master · 2026-11-04 | master · 2026-10-10 | ✅ up to date | timestamp check |
| [Eco-Tech/GLM-5.2-w4a8](https://modelscope.cn/models/Eco-Tech/GLM-5.2-w4a8) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-08-25 | master · 2026-07-27 | ✅ up to date | timestamp check |
| [Eco-Tech/GLM-5.2-w4a8c8](https://modelscope.cn/models/Eco-Tech/GLM-5.2-w4a8c8) | MS | cn12-001, mind3, aiframe, gy005, gy003 | master · 2026-09-22 | master · 2026-08-10 | ✅ up to date | timestamp check |
| [zai-org/GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash) | HF | hk001 | `46a050be` | `46a050be` · 2026-10-15 | ✅ up to date | - |
| [ZhipuAI/GLM-5.3-Flash](https://modelscope.cn/models/ZhipuAI/GLM-5.3-Flash) | MS | cn12-001, mind3, aiframe | master · 2026-12-10 | master · 2026-10-15 | ✅ up to date | timestamp check |
| [vllm-ascend/GLM-5.3-Flash-W8A8-MXFP8-9L-MTP1](https://modelscope.cn/models/vllm-ascend/GLM-5.3-Flash-W8A8-MXFP8-9L-MTP1) | MS | sh001, sh002 | master · 2026-11-26 | master · 2026-11-25 | ✅ up to date | timestamp check |
| [Eco-Tech/GLM-5.3-w8a8](https://modelscope.cn/models/Eco-Tech/GLM-5.3-w8a8) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-11-13 | master · 2026-08-30 | ✅ up to date | timestamp check |
| [vllm-ascend/GLM-5.3-W8A8C8-MXFP8-1D7M1MTP](https://modelscope.cn/models/vllm-ascend/GLM-5.3-W8A8C8-MXFP8-1D7M1MTP) | MS | gy005, gy003 | master · 2026-11-24 | master · 2026-11-21 | ✅ up to date | timestamp check |
| [zai-org/GLM-ASR-Nano-2512](https://huggingface.co/zai-org/GLM-ASR-Nano-2512) | HF | hk001 | `61ba4e0b` | `61ba4e0b` · 2026-04-07 | ✅ up to date | - |
| [ZhipuAI/GLM-Image](https://modelscope.cn/models/ZhipuAI/GLM-Image) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-31 | master · 2026-01-20 | ✅ up to date | timestamp check |
| [iic/gme-Qwen2-VL-2B-Instruct](https://modelscope.cn/models/iic/gme-Qwen2-VL-2B-Instruct) | MS | cn12-001 | master · 2025-12-03 | master · 2025-09-28 | ✅ up to date | timestamp check |
| [EleutherAI/gpt-j-6b](https://modelscope.cn/models/EleutherAI/gpt-j-6b) | MS | gy004, gy005, gy003 | master · 2026-07-07 | master · 2025-08-15 | ✅ up to date | timestamp check |
| [EleutherAI/gpt-neo-125m](https://huggingface.co/EleutherAI/gpt-neo-125m) | HF | hk001 | `21def018` | `21def018` · 2024-01-31 | ✅ up to date | - |
| [openai/gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b) | HF | hk001, gy001, wlcb001 | `b5c939de` | `b5c939de` · 2025-08-26 | ✅ up to date | - |
| [lmsys/gpt-oss-120b-bf16](https://modelscope.cn/models/lmsys/gpt-oss-120b-bf16) | MS | cn12-001 | master · 2026-08-27 | master · 2025-11-19 | ✅ up to date | timestamp check |
| [openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b) | HF | hk001, gy001, wlcb001 | `6cee5e81` | `6cee5e81` · 2025-08-26 | ✅ up to date | - |
| [vllm/gpt-oss-20b-lora-adapter-text2sql](https://huggingface.co/vllm/gpt-oss-20b-lora-adapter-text2sql) | HF | hk001, wlcb001 | `903a0d6a` | `903a0d6a` · 2026-10-30 | ✅ up to date | - |
| [openai-community/gpt2](https://huggingface.co/openai-community/gpt2) | HF | hk001, gy001, wlcb001 | `607a30d7` | `607a30d7` · 2024-02-19 | ✅ up to date | - |
| [openai-community/gpt2-large](https://huggingface.co/openai-community/gpt2-large) | HF | hk001, gy001, wlcb001 | `32b71b12` | `32b71b12` · 2024-02-19 | ✅ up to date | - |
| [ibm-granite/granite-3.0-1b-a400m-instruct](https://huggingface.co/ibm-granite/granite-3.0-1b-a400m-instruct) | HF | hk001 | `ffec3c35` | `ffec3c35` · 2024-12-19 | ✅ up to date | - |
| [ibm-granite/granite-3.0-3b-a800m-instruct](https://modelscope.cn/models/ibm-granite/granite-3.0-3b-a800m-instruct) | MS | cn12-001 | master · 2025-12-13 | master · 2025-02-08 | ✅ up to date | timestamp check |
| [ibm-granite/granite-3.0-8b-instruct](https://huggingface.co/ibm-granite/granite-3.0-8b-instruct) | HF | hk001, gy001, wlcb001 | `5af56291` | `5af56291` · 2024-12-19 | ✅ up to date | - |
| [ibm-granite/granite-3.1-8b-instruct](https://huggingface.co/ibm-granite/granite-3.1-8b-instruct) | HF | hk001, gy001, wlcb001 | `4009206d` | `4009206d` · 2025-04-16 | ✅ up to date | - |
| [ibm-granite/granite-3.1-8b-instruct](https://modelscope.cn/models/ibm-granite/granite-3.1-8b-instruct) | MS | cn12-001 | master · 2025-12-13 | master · 2025-04-23 | ✅ up to date | timestamp check |
| [ibm-granite/granite-3.3-8b-rag-agent-lib](https://huggingface.co/ibm-granite/granite-3.3-8b-rag-agent-lib) | HF | hk001, gy001, wlcb001 | `0a3d5bd8` | `0a3d5bd8` · 2025-06-28 | ✅ up to date | - |
| [ibm-granite/granite-4.0-1b-speech](https://huggingface.co/ibm-granite/granite-4.0-1b-speech) | HF | hk001 | `bd87ab86` | `bd87ab86` · 2026-04-02 | ✅ up to date | - |
| [ibm-granite/granite-4.0-h-micro](https://modelscope.cn/models/ibm-granite/granite-4.0-h-micro) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-08-28 | master · 2025-11-04 | ✅ up to date | timestamp check |
| [ibm-granite/granite-4.0-h-tiny](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) | HF | hk001, gy001, wlcb001 | `791e0d3d` | `791e0d3d` · 2025-11-03 | ✅ up to date | - |
| [ibm-granite/granite-4.0-micro](https://modelscope.cn/models/ibm-granite/granite-4.0-micro) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-08-28 | master · 2025-11-03 | ✅ up to date | timestamp check |
| [ibm-granite/granite-4.0-tiny-preview](https://huggingface.co/ibm-granite/granite-4.0-tiny-preview) | HF | hk001 | `4ec5f963` | `4ec5f963` · 2025-11-03 | ✅ up to date | - |
| [ibm-granite/granite-4.2-8b](https://huggingface.co/ibm-granite/granite-4.2-8b) | HF | hk001 | `a7042144` | `a7042144` · 2026-10-20 | ✅ up to date | - |
| [ibm-granite/granite-speech-3.3-2b](https://huggingface.co/ibm-granite/granite-speech-3.3-2b) | HF | hk001 | `4ac2f02f` | `4ac2f02f` · 2026-04-07 | ✅ up to date | - |
| [ibm-granite/granite-speech-4.1-2b-plus](https://huggingface.co/ibm-granite/granite-speech-4.1-2b-plus) | HF | hk001 | `e69efe37` | `e69efe37` · 2026-10-21 | ✅ up to date | - |
| [ibm-granite/granite-swash-2b](https://huggingface.co/ibm-granite/granite-swash-2b) | HF | hk001 | `af1e3227` | `af1e3227` · 2026-07-07 | ✅ up to date | - |
| [ibm-granite/granite-swash-3b-a600m](https://huggingface.co/ibm-granite/granite-swash-3b-a600m) | HF | hk001 | `568a94fc` | `568a94fc` · 2026-07-09 | ✅ up to date | - |
| [parasail-ai/GritLM-7B-vllm](https://huggingface.co/parasail-ai/GritLM-7B-vllm) | HF | hk001, gy001, wlcb001 | `d6ec7afe` | `d6ec7afe` · 2024-12-06 | ✅ up to date | - |
| [huihui-ai/grok-2](https://modelscope.cn/models/huihui-ai/grok-2) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-08-18 | master · 2025-08-30 | ✅ up to date | timestamp check |
| [xai-org/grok-2](https://huggingface.co/xai-org/grok-2) | HF | hk001, gy001, wlcb001 | `daf4395a` | `daf4395a` · 2025-11-05 | ✅ up to date | - |
| [thenlper/gte-large](https://huggingface.co/thenlper/gte-large) | HF | hk001, gy001, wlcb001 | `4bef63f3` | `4bef63f3` · 2024-11-15 | ✅ up to date | - |
| [vllm-project/gte-large](https://huggingface.co/vllm-project/gte-large) | HF | hk001 | `454666d9` | `454666d9` · 2026-10-30 | ✅ up to date | - |
| [Alibaba-NLP/gte-modernbert-base](https://huggingface.co/Alibaba-NLP/gte-modernbert-base) | HF | hk001, gy001, wlcb001 | `e7f32e3c` | `e7f32e3c` · 2025-07-04 | ✅ up to date | - |
| [Alibaba-NLP/gte-Qwen2-1.5B-instruct](https://huggingface.co/Alibaba-NLP/gte-Qwen2-1.5B-instruct) | HF | hk001, gy001, wlcb001 | `a9af15a6` | `a9af15a6` · 2025-05-28 | ✅ up to date | - |
| [dengcao/gte-Qwen2-1.5B-instruct](https://modelscope.cn/models/dengcao/gte-Qwen2-1.5B-instruct) | MS | cn12-001 | master · 2025-12-13 | master · 2025-06-15 | ✅ up to date | timestamp check |
| [Alibaba-NLP/gte-reranker-modernbert-base](https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base) | HF | hk001, gy001, wlcb001 | `f7481e60` | `f7481e60` · 2025-07-04 | ✅ up to date | - |
| [iic/gte_Qwen2-1.5B-instruct](https://modelscope.cn/models/iic/gte_Qwen2-1.5B-instruct) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-12 | master · 2025-06-12 | ✅ up to date | timestamp check |
| [NousResearch/Hermes-3-Llama-3.1-8B](https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B) | HF | hk001, gy001, wlcb001 | `896ea440` | `896ea440` · 2024-09-08 | ✅ up to date | - |
| [HiDream-ai/HiDream-O1-Image](https://modelscope.cn/models/HiDream-ai/HiDream-O1-Image) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-11-30 | master · 2026-06-22 | ✅ up to date | timestamp check |
| [HiDream-ai/HiDream-O1-Image-Dev](https://modelscope.cn/models/HiDream-ai/HiDream-O1-Image-Dev) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-11-23 | master · 2026-06-22 | ✅ up to date | timestamp check |
| [HCompany/Holo2-4B](https://huggingface.co/HCompany/Holo2-4B) | HF | hk001, gy001, wlcb001 | `44b12596` | `44b12596` · 2026-03-18 | ✅ up to date | - |
| [tencent/Hunyuan-A13B-Instruct](https://huggingface.co/tencent/Hunyuan-A13B-Instruct) | HF | hk001, gy001, wlcb001 | `290ddb9a` | `290ddb9a` · 2025-08-21 | ✅ up to date | - |
| [Tencent-Hunyuan/Hunyuan-A13B-Instruct](https://modelscope.cn/models/Tencent-Hunyuan/Hunyuan-A13B-Instruct) | MS | hk001, cn12-001, gy001, wlcb001 | master · 2026-07-30 | master · 2025-07-08 | ✅ up to date | timestamp check |
| [tencent/HunyuanImage-3.0](https://huggingface.co/tencent/HunyuanImage-3.0) | HF | gy005, gy003 | `36f21fe7` | `36f21fe7` · 2026-01-28 | ✅ up to date | - |
| [tencent/HunyuanImage-3.0-Instruct](https://huggingface.co/tencent/HunyuanImage-3.0-Instruct) | HF | cn12-001, mind3, aiframe, gy004, sh001 | `2ec2c78b` | `2ec2c78b` · 2026-02-03 | ✅ up to date | - |
| [tencent/HunyuanImage-3.0-Instruct-Distil](https://huggingface.co/tencent/HunyuanImage-3.0-Instruct-Distil) | HF | hk001, cn12-001, mind3, aiframe, gy005, gy003 | `c8ffd072` (aiframe, cn12-001, hk001, +1) | `c8ffd072` · 2026-02-03 | ✅ up to date | timestamp check |
| [Tencent-Hunyuan/HunyuanOCR](https://modelscope.cn/models/Tencent-Hunyuan/HunyuanOCR) | MS | hk001, gy001, wlcb001 | master · 2026-08-12 | master · 2025-11-25 | ✅ up to date | timestamp check |
| [vllm-ascend/HunyuanOCR](https://modelscope.cn/models/vllm-ascend/HunyuanOCR) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2026-08-12 | master · 2026-08-10 | ✅ up to date | timestamp check |
| [tencent/HunyuanVideo-1.5](https://huggingface.co/tencent/HunyuanVideo-1.5) | HF | hk001, cn12-001, mind3, aiframe, gy001, wlcb001, sh001 | `9b49404b` | `9b49404b` · 2025-12-25 | ✅ up to date | - |
| [hunyuanvideo-community/HunyuanVideo-1.5-Diffusers-480p_i2v](https://huggingface.co/hunyuanvideo-community/HunyuanVideo-1.5-Diffusers-480p_i2v) | HF | hk001, cn12-001, mind3, aiframe, gy001, wlcb001 | `5a700ee8` | `5a700ee8` · 2025-12-07 | ✅ up to date | - |
| [hunyuanvideo-community/HunyuanVideo-1.5-Diffusers-480p_t2v](https://huggingface.co/hunyuanvideo-community/HunyuanVideo-1.5-Diffusers-480p_t2v) | HF | cn12-001, mind3, aiframe, gy005, gy003, sh001 | `286be7ce` | `286be7ce` · 2025-12-07 | ✅ up to date | - |
| [Tencent-Hunyuan/Hy3](https://modelscope.cn/models/Tencent-Hunyuan/Hy3) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-08-29 | master · 2026-07-20 | ✅ up to date | timestamp check |
| [tencent/Hy3-preview](https://huggingface.co/tencent/Hy3-preview) | HF | hk001, gy001, wlcb001 | `549c2b3a` | `549c2b3a` · 2026-04-23 | ✅ up to date | - |
| [Tencent-Hunyuan/Hy3-preview](https://modelscope.cn/models/Tencent-Hunyuan/Hy3-preview) | MS | cn12-001, mind3, aiframe, gy001 | master · 2026-11-27 | master · 2026-04-23 | ✅ up to date | timestamp check |
| [HuggingFaceM4/Idefics3-8B-Llama3](https://huggingface.co/HuggingFaceM4/Idefics3-8B-Llama3) | HF | hk001, gy001, wlcb001 | `fddb4ff7` | `fddb4ff7` · 2024-12-02 | ✅ up to date | - |
| [hmellor/Ilama-3.2-1B](https://huggingface.co/hmellor/Ilama-3.2-1B) | HF | hk001, gy001, wlcb001 | `923c85f0` | `923c85f0` · 2025-07-22 | ✅ up to date | - |
| [vllm-ascend/ilama-3.2-1B](https://modelscope.cn/models/vllm-ascend/ilama-3.2-1B) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-08-25 | master · 2025-12-23 | ✅ up to date | timestamp check |
| [vllm/ilama-text2sql-spider](https://huggingface.co/vllm/ilama-text2sql-spider) | HF | hk001, wlcb001 | `3e6ef778` | `3e6ef778` · 2026-10-30 | ✅ up to date | - |
| [vllm-ascend/ilama-text2sql-spider](https://modelscope.cn/models/vllm-ascend/ilama-text2sql-spider) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-08-25 | master · 2025-06-14 | ✅ up to date | timestamp check |
| [Shanghai_AI_Laboratory/internlm-7b](https://modelscope.cn/models/Shanghai_AI_Laboratory/internlm-7b) | MS | gy001 | master · 2025-12-10 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [Shanghai_AI_Laboratory/internlm-chat-7b](https://modelscope.cn/models/Shanghai_AI_Laboratory/internlm-chat-7b) | MS | gy001 | v1.0.3 · 2025-11-18 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [internlm/internlm2-1_8b-reward](https://huggingface.co/internlm/internlm2-1_8b-reward) | HF | hk001, gy001, wlcb001 | `25f35934` | `25f35934` · 2025-03-13 | ✅ up to date | - |
| [Shanghai_AI_Laboratory/internlm2-7b](https://modelscope.cn/models/Shanghai_AI_Laboratory/internlm2-7b) | MS | gy004, gy005, gy003 | master · 2025-12-13 | master · 2025-03-13 | ✅ up to date | timestamp check |
| [Shanghai_AI_Laboratory/internlm2-7b-reward](https://modelscope.cn/models/Shanghai_AI_Laboratory/internlm2-7b-reward) | MS | cn12-001, gy004, gy005, gy003 | master · 2025-12-13 | master · 2025-03-13 | ✅ up to date | timestamp check |
| [internlm/internlm2_5-7b-chat](https://huggingface.co/internlm/internlm2_5-7b-chat) | HF | hk001, gy001, wlcb001 | `eb72b541` | `eb72b541` · 2025-03-13 | ✅ up to date | - |
| [Shanghai_AI_Laboratory/internlm3-8b-instruct](https://modelscope.cn/models/Shanghai_AI_Laboratory/internlm3-8b-instruct) | MS | cn12-001, gy005, gy003, gy001 | master · 2026-11-20 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [OpenGVLab/InternVL2-2B](https://huggingface.co/OpenGVLab/InternVL2-2B) | HF | hk001, gy001, wlcb001 | `e4f6747b` | `e4f6747b` · 2025-03-25 | ✅ up to date | - |
| [OpenGVLab/InternVL2_5-2B](https://modelscope.cn/models/OpenGVLab/InternVL2_5-2B) | MS | cn12-001 | master · 2025-12-13 | master · 2025-04-24 | ✅ up to date | timestamp check |
| [OpenGVLab/InternVL3-78B](https://modelscope.cn/models/OpenGVLab/InternVL3-78B) | MS | cn12-001 | master · 2026-06-05 | master · 2025-09-11 | ✅ up to date | timestamp check |
| [OpenGVLab/InternVL3-8B](https://modelscope.cn/models/OpenGVLab/InternVL3-8B) | MS | gy001 | master · 2025-12-10 | master · 2025-09-11 | ✅ up to date | timestamp check |
| [Eco-Tech/InternVL3_5-241B-A28B-w8a8](https://modelscope.cn/models/Eco-Tech/InternVL3_5-241B-A28B-w8a8) | MS | cn12-001, mind3, aiframe | master · 2026-11-27 | master · 2026-06-19 | ✅ up to date | timestamp check |
| [Eco-Tech/InternVL3_5-38B-w8a8](https://modelscope.cn/models/Eco-Tech/InternVL3_5-38B-w8a8) | MS | cn12-001, mind3, aiframe | master · 2026-11-27 | master · 2026-06-18 | ✅ up to date | timestamp check |
| [OpenGVLab/InternVL3_5-8B](https://modelscope.cn/models/OpenGVLab/InternVL3_5-8B) | MS | cn12-001, gy001 | master · 2026-07-30 | master · 2025-08-30 | ✅ up to date | timestamp check |
| [OpenGVLab/InternVL3_5-8B-hf](https://modelscope.cn/models/OpenGVLab/InternVL3_5-8B-hf) | MS | cn12-001, gy001 | master · 2026-07-30 | master · 2025-09-08 | ✅ up to date | timestamp check |
| [ai21labs/Jamba-tiny-dev](https://huggingface.co/ai21labs/Jamba-tiny-dev) | HF | hk001, gy001, wlcb001 | `ed303361` | `ed303361` · 2024-10-01 | ✅ up to date | - |
| [deepseek-ai/Janus-Pro-1B](https://modelscope.cn/models/deepseek-ai/Janus-Pro-1B) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-11-16 | master · 2025-02-01 | ✅ up to date | timestamp check |
| [deepseek-ai/Janus-Pro-7B](https://modelscope.cn/models/deepseek-ai/Janus-Pro-7B) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-11-16 | master · 2025-02-01 | ✅ up to date | timestamp check |
| [jinaai/jina-embeddings-v3](https://huggingface.co/jinaai/jina-embeddings-v3) | HF | hk001, gy001, wlcb001 | `ab036b02` | `ab036b02` · 2026-04-08 | ✅ up to date | - |
| [jinaai/jina-embeddings-v4-vllm-code](https://modelscope.cn/models/jinaai/jina-embeddings-v4-vllm-code) | MS | gy001 | master · 2025-11-07 | master · 2025-08-20 | ✅ up to date | timestamp check |
| [jinaai/jina-embeddings-v4-vllm-retrieval](https://modelscope.cn/models/jinaai/jina-embeddings-v4-vllm-retrieval) | MS | gy001 | master · 2025-11-07 | master · 2025-09-18 | ✅ up to date | timestamp check |
| [jinaai/jina-embeddings-v5-text-nano](https://huggingface.co/jinaai/jina-embeddings-v5-text-nano) | HF | hk001, gy001, wlcb001 | `8a7f00aa` | `8a7f00aa` · 2026-04-15 | ✅ up to date | - |
| [jinaai/jina-embeddings-v5-text-small](https://huggingface.co/jinaai/jina-embeddings-v5-text-small) | HF | hk001, gy001, wlcb001 | `dd76d535` | `dd76d535` · 2026-04-15 | ✅ up to date | - |
| [jinaai/jina-reranker-m0](https://huggingface.co/jinaai/jina-reranker-m0) | HF | hk001 | `94bfe0ae` | `94bfe0ae` · 2026-04-09 | ✅ up to date | - |
| [jinaai/jina-reranker-v2-base-multilingual](https://huggingface.co/jinaai/jina-reranker-v2-base-multilingual) | HF | hk001, gy001, wlcb001 | `9cfeff2d` | `9cfeff2d` · 2025-10-21 | ✅ up to date | - |
| [jd-opensource/JoyAI-Image-Edit](https://modelscope.cn/models/jd-opensource/JoyAI-Image-Edit) | MS | mind3, aiframe | master · 2026-08-31 | master · 2026-05-07 | ✅ up to date | timestamp check |
| [jd-opensource/JoyAI-Image-Edit-Diffusers](https://modelscope.cn/models/jd-opensource/JoyAI-Image-Edit-Diffusers) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-08-31 | master · 2026-05-09 | ✅ up to date | timestamp check |
| [Kwai-Keye/Keye-VL-8B-Preview](https://huggingface.co/Kwai-Keye/Keye-VL-8B-Preview) | HF | hk001, gy001, wlcb001 | `3d3f8acc` | `3d3f8acc` · 2026-02-10 | ✅ up to date | - |
| [moonshotai/Kimi-K2-Instruct](https://huggingface.co/moonshotai/Kimi-K2-Instruct) | HF | hk001, gy001, wlcb001 | `fd1984e2` | `fd1984e2` · 2026-04-23 | ✅ up to date | - |
| [unsloth/Kimi-K2-Thinking-BF16](https://modelscope.cn/models/unsloth/Kimi-K2-Thinking-BF16) | MS | hk001, gy001, wlcb001 | master · 2025-11-14 | master · 2025-11-07 | ✅ up to date | timestamp check |
| [vllm-ascend/Kimi-K2-Thinking-Pruning](https://modelscope.cn/models/vllm-ascend/Kimi-K2-Thinking-Pruning) | MS | hk001, gy001, wlcb001 | master · 2026-01-20 | master · 2025-12-03 | ✅ up to date | timestamp check |
| [z-lab/Kimi-K2.5-DFlash](https://modelscope.cn/models/z-lab/Kimi-K2.5-DFlash) | MS | cn12-001, mind3, aiframe, gy005, gy003 | master · 2026-09-22 | master · 2026-04-19 | ✅ up to date | timestamp check |
| [z-lab/kimi-k2.5-Dflash](https://modelscope.cn/models/z-lab/kimi-k2.5-Dflash) | MS | sh001 | master · 2026-09-26 | master · 2026-04-19 | ✅ up to date | timestamp check |
| [lightseekorg/kimi-k2.5-eagle3](https://modelscope.cn/models/lightseekorg/kimi-k2.5-eagle3) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-09-16 | master · 2026-04-21 | ✅ up to date | timestamp check |
| [Eco-Tech/Kimi-K2.5-W4A8](https://modelscope.cn/models/Eco-Tech/Kimi-K2.5-W4A8) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-09-15 (aiframe, gy001, gy003, +4), static · 2026-09-15 (cn12-001) | master · 2026-03-09 | ✅ up to date | timestamp check |
| [Eco-Tech/Kimi-K2.5-w4a8](https://modelscope.cn/models/Eco-Tech/Kimi-K2.5-w4a8) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-04-28 | master · 2026-03-09 | ✅ up to date | timestamp check |
| [lightseekorg/kimi-k2.6-eagle3](https://modelscope.cn/models/lightseekorg/kimi-k2.6-eagle3) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +2 | master · 2026-09-26 | master · 2026-04-21 | ✅ up to date | timestamp check |
| [lightseekorg/kimi-k2.6-eagle3-mla](https://modelscope.cn/models/lightseekorg/kimi-k2.6-eagle3-mla) | MS | sh001 | master · 2026-09-26 | master · 2026-06-10 | ✅ up to date | timestamp check |
| [Eco-Tech/Kimi-K2.6-w4a8](https://modelscope.cn/models/Eco-Tech/Kimi-K2.6-w4a8) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-09-21 | master · 2026-04-27 | ✅ up to date | timestamp check |
| [Eco-Tech/Kimi-K2.6-W4A8](https://modelscope.cn/models/Eco-Tech/Kimi-K2.6-W4A8) | MS | cn12-001, mind3, aiframe | master · 2026-09-16 | master · 2026-04-27 | ✅ up to date | timestamp check |
| [Eco-Tech/Kimi-K2.7-Code-w4a8](https://modelscope.cn/models/Eco-Tech/Kimi-K2.7-Code-w4a8) | MS | gy005, gy003 | master · 2026-08-10 | master · 2026-06-17 | ✅ up to date | timestamp check |
| [RadixArk/Kimi-K3-DSpark](https://modelscope.cn/models/RadixArk/Kimi-K3-DSpark) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-11 | master · 2026-08-17 | ✅ up to date | timestamp check |
| [wangdongleix/Kimi-K3-expert16-top8-100B-CountBenchQA](https://modelscope.cn/models/wangdongleix/Kimi-K3-expert16-top8-100B-CountBenchQA) | MS | cn12-001, mind3, aiframe | master · 2026-12-04 | master · 2026-10-14 | ✅ up to date | timestamp check |
| [Eco-Tech/Kimi-K3-w4a8](https://modelscope.cn/models/Eco-Tech/Kimi-K3-w4a8) | MS | gy005, gy003 | master · 2026-10-26 | master · 2026-08-28 | ✅ up to date | timestamp check |
| [sgl-npu/Kimi-K3-W4A8](https://modelscope.cn/models/sgl-npu/Kimi-K3-W4A8) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-08-26 | master · 2026-07-28 | ✅ up to date | timestamp check |
| [Eco-Tech/Kimi-K3.1-Pro-w4a8](https://modelscope.cn/models/Eco-Tech/Kimi-K3.1-Pro-w4a8) | MS | cn12-001, mind3, gy005, gy003 | master · 2026-11-11 | master · 2026-11-04 | ✅ up to date | timestamp check |
| [Ares8364/Kimi-K3.1-Pro-w4a8-e256](https://modelscope.cn/models/Ares8364/Kimi-K3.1-Pro-w4a8-e256) | MS | gy005, gy003 | master · 2026-11-23 | master · 2026-11-18 | ✅ up to date | timestamp check |
| [moonshotai/Kimi-VL-A3B-Instruct](https://modelscope.cn/models/moonshotai/Kimi-VL-A3B-Instruct) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-04-11 | master · 2026-01-30 | ✅ up to date | timestamp check |
| [microsoft/kosmos-2-patch14-224](https://huggingface.co/microsoft/kosmos-2-patch14-224) | HF | hk001 | `e91cfbcb` | `e91cfbcb` · 2023-11-28 | ✅ up to date | - |
| [poolside/Laguna-XS-2.1-NVFP4](https://huggingface.co/poolside/Laguna-XS-2.1-NVFP4) | HF | hk001 | `d32afde8` | `d32afde8` · 2026-07-29 | ✅ up to date | - |
| [microsoft/layoutxlm-base](https://huggingface.co/microsoft/layoutxlm-base) | HF | hk001 | `8e04ebc4` | `8e04ebc4` · 2022-09-16 | ✅ up to date | - |
| [LiquidAI/LFM2-1.2B](https://huggingface.co/LiquidAI/LFM2-1.2B) | HF | hk001 | `40f3da0d` | `40f3da0d` · 2026-08-05 | ✅ up to date | - |
| [LiquidAI/LFM2-ColBERT-350M](https://huggingface.co/LiquidAI/LFM2-ColBERT-350M) | HF | hk001 | `9d727d79` | `9d727d79` · 2026-08-18 | ✅ up to date | - |
| [LiquidAI/LFM2.5-230M](https://huggingface.co/LiquidAI/LFM2.5-230M) | HF | hk001 | `40cb2ad3` | `40cb2ad3` · 2026-08-19 | ✅ up to date | - |
| [LiquidAI/LFM2.5-VL-1.6B](https://modelscope.cn/models/LiquidAI/LFM2.5-VL-1.6B) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-08-29 | master · 2026-07-15 | ✅ up to date | timestamp check |
| [lightonai/LightOnOCR-1B-1025](https://huggingface.co/lightonai/LightOnOCR-1B-1025) | HF | hk001 | `7e3e7b0c` | `7e3e7b0c` · 2026-06-29 | ✅ up to date | - |
| [robbyant/lingbot-world-v2-14b-causal-fast-diffusers](https://huggingface.co/robbyant/lingbot-world-v2-14b-causal-fast-diffusers) | HF | aiframe, gy005, gy003, gy001, wlcb001 | `59cccf49` | `59cccf49` · 2026-07-08 | ✅ up to date | - |
| [inclusionAI/LLaDA-Image](https://modelscope.cn/models/inclusionAI/LLaDA-Image) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-11-23 | master · 2026-09-28 | ✅ up to date | timestamp check |
| [inclusionAI/LLaDA2.0-flash](https://modelscope.cn/models/inclusionAI/LLaDA2.0-flash) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-07-07 | master · 2025-12-30 | ✅ up to date | timestamp check |
| [JackFram/llama-160m](https://huggingface.co/JackFram/llama-160m) | HF | hk001, gy001, wlcb001 | `aca9b687` | `aca9b687` · 2024-01-04 | ✅ up to date | - |
| [vllm-ascend/llama-160m](https://modelscope.cn/models/vllm-ascend/llama-160m) | MS | hk001, gy001, wlcb001 | master · 2025-07-09 | master · 2025-07-09 | ✅ up to date | timestamp check |
| [vllm-project/llama-160m](https://huggingface.co/vllm-project/llama-160m) | HF | hk001 | `b9bbdcad` | `b9bbdcad` · 2026-10-30 | ✅ up to date | - |
| [vllm-ascend/llama-160m-accelerator](https://modelscope.cn/models/vllm-ascend/llama-160m-accelerator) | MS | hk001, gy001, wlcb001 | master · 2025-07-09 | master · 2025-07-09 | ✅ up to date | timestamp check |
| [LLM-Research/Llama-2-7B](https://modelscope.cn/models/LLM-Research/Llama-2-7B) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-12 | master · 2024-09-03 | ✅ up to date | timestamp check |
| [NousResearch/Llama-2-7b-chat-hf](https://modelscope.cn/models/NousResearch/Llama-2-7b-chat-hf) | MS | cn12-001 | master · 2025-12-13 | master · 2024-12-14 | ✅ up to date | timestamp check |
| [vllm-ascend/Llama-2-7b-hf](https://modelscope.cn/models/vllm-ascend/Llama-2-7b-hf) | MS | hk001, gy001, wlcb001 | master · 2025-12-19 | master · 2025-11-10 | ✅ up to date | timestamp check |
| [vllm-ascend/llama-2-7b-sql-lora-test](https://modelscope.cn/models/vllm-ascend/llama-2-7b-sql-lora-test) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2025-12-19 | master · 2025-11-10 | ✅ up to date | timestamp check |
| [vllm-project/llama-2-7b-sql-lora-test](https://huggingface.co/vllm-project/llama-2-7b-sql-lora-test) | HF | hk001 | `e2462d9a` | `e2462d9a` · 2026-10-30 | ✅ up to date | - |
| [yard1/llama-2-7b-sql-lora-test](https://huggingface.co/yard1/llama-2-7b-sql-lora-test) | HF | hk001, gy001, wlcb001 | `0dfa347e` | `0dfa347e` · 2023-11-27 | ✅ up to date | - |
| [AI-ModelScope/Llama-3.1-8B-Instruct](https://modelscope.cn/models/AI-ModelScope/Llama-3.1-8B-Instruct) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-11 | master · 2024-09-26 | ✅ up to date | timestamp check |
| [nvidia/Llama-3.1-Nemotron-Nano-VL-8B-V1](https://huggingface.co/nvidia/Llama-3.1-Nemotron-Nano-VL-8B-V1) | HF | hk001, gy001, wlcb001 | `437f4e28` | `437f4e28` · 2025-12-04 | ✅ up to date | - |
| [LLM-Research/Llama-3.2-11B-Vision-Instruct](https://modelscope.cn/models/LLM-Research/Llama-3.2-11B-Vision-Instruct) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-01-22 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [LLM-Research/Llama-3.2-1B](https://modelscope.cn/models/LLM-Research/Llama-3.2-1B) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-12 | master · 2024-10-24 | ✅ up to date | timestamp check |
| [LLM-Research/Llama-3.2-1B-Instruct](https://modelscope.cn/models/LLM-Research/Llama-3.2-1B-Instruct) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-11-13 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [codelion/Llama-3.2-1B-Instruct-tool-calling-lora](https://huggingface.co/codelion/Llama-3.2-1B-Instruct-tool-calling-lora) | HF | cn12-001, gy004, gy005, gy003 | `0a3a3a1d` | `0a3a3a1d` · 2025-07-18 | ✅ up to date | - |
| [codelion/Llama-3.2-1B-Instruct-tool-calling-lora](https://modelscope.cn/models/codelion/Llama-3.2-1B-Instruct-tool-calling-lora) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-12 | master · 2025-10-22 | ✅ up to date | timestamp check |
| [LLM-Research/Llama-3.2-3B-Instruct](https://modelscope.cn/models/LLM-Research/Llama-3.2-3B-Instruct) | MS | hk001, gy001, wlcb001 | master · 2026-08-22 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [meta-llama/Llama-3.2-3B-Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | HF | hk001, gy001, wlcb001 | `0cb88a4f` | `0cb88a4f` · 2024-10-24 | ✅ up to date | - |
| [vllm-ascend/Llama-3.2-3B-Instruct](https://modelscope.cn/models/vllm-ascend/Llama-3.2-3B-Instruct) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-08-25 | master · 2025-12-22 | ✅ up to date | timestamp check |
| [LLM-Research/Llama-4-Maverick-17B-128E-Instruct-FP8](https://modelscope.cn/models/LLM-Research/Llama-4-Maverick-17B-128E-Instruct-FP8) | MS | cn12-001 | master · 2025-12-13 | master · 2025-05-23 | ✅ up to date | timestamp check |
| [LLM-Research/Llama-4-Scout-17B-16E-Instruct](https://modelscope.cn/models/LLM-Research/Llama-4-Scout-17B-16E-Instruct) | MS | cn12-001 | master · 2025-12-13 | master · 2025-04-10 | ✅ up to date | timestamp check |
| [kingabzpro/Llama-4-Scout-17B-16E-Instruct-Medical-ChatBot](https://huggingface.co/kingabzpro/Llama-4-Scout-17B-16E-Instruct-Medical-ChatBot) | HF | cn12-001, gy004, gy005, gy003 | `b553745e` | `b553745e` · 2025-04-09 | ✅ up to date | - |
| [vllm/llama-68m](https://huggingface.co/vllm/llama-68m) | HF | wlcb001 | `6a1203fa` | `6a1203fa` · 2026-10-30 | ✅ up to date | - |
| [vllm-ascend/llama-68m](https://modelscope.cn/models/vllm-ascend/llama-68m) | MS | hk001, gy001, wlcb001 | master · 2025-07-09 | master · 2025-07-09 | ✅ up to date | timestamp check |
| [huggyllama/llama-7b](https://huggingface.co/huggyllama/llama-7b) | HF | hk001 | `4782ad27` | `4782ad27` · 2024-07-02 | ✅ up to date | - |
| [vllm/llama-7b](https://huggingface.co/vllm/llama-7b) | HF | wlcb001 | `07db800c` | `07db800c` · 2026-10-30 | ✅ up to date | - |
| [hf-internal-testing/llama-tokenizer](https://huggingface.co/hf-internal-testing/llama-tokenizer) | HF | hk001 | `d02ad6cb` | `d02ad6cb` · 2024-07-29 | ✅ up to date | - |
| [Salesforce/Llama-xLAM-2-8B-fc-r](https://huggingface.co/Salesforce/Llama-xLAM-2-8B-fc-r) | HF | hk001, gy001, wlcb001 | `a0efe39a` | `a0efe39a` · 2025-05-06 | ✅ up to date | - |
| [jeeejeee/llama32-3b-text2sql-spider](https://huggingface.co/jeeejeee/llama32-3b-text2sql-spider) | HF | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | `1e3fef0f` | `1e3fef0f` · 2025-11-17 | ✅ up to date | - |
| [vllm-ascend/llama32-3b-text2sql-spider](https://modelscope.cn/models/vllm-ascend/llama32-3b-text2sql-spider) | MS | hk001, gy001, wlcb001 | master · 2026-01-20 | master · 2025-12-22 | ✅ up to date | timestamp check |
| [llava-hf/llava-1.5-7b-hf](https://huggingface.co/llava-hf/llava-1.5-7b-hf) | HF | hk001, gy001, wlcb001 | `b234b804` | `b234b804` · 2025-06-06 | ✅ up to date | - |
| [llava-hf/llava-1.5-7b-hf](https://modelscope.cn/models/llava-hf/llava-1.5-7b-hf) | MS | gy001 | master · 2025-12-14 | master · 2025-06-07 | ✅ up to date | timestamp check |
| [llava-hf/llava-interleave-qwen-0.5b-hf](https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf) | HF | hk001 | `1090956d` | `1090956d` · 2025-01-27 | ✅ up to date | - |
| [lmms-lab/llava-next-72b](https://modelscope.cn/models/lmms-lab/llava-next-72b) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-03-30 | master · 2024-10-06 | ✅ up to date | timestamp check |
| [llava-hf/LLaVA-NeXT-Video-7B-hf](https://huggingface.co/llava-hf/LLaVA-NeXT-Video-7B-hf) | HF | hk001, gy001, wlcb001 | `f417d9ed` | `f417d9ed` · 2025-11-11 | ✅ up to date | - |
| [lmms-lab/llava-onevision-qwen2-0.5b-ov](https://modelscope.cn/models/lmms-lab/llava-onevision-qwen2-0.5b-ov) | MS | cn12-001 | master · 2025-12-13 | master · 2024-10-06 | ✅ up to date | timestamp check |
| [llava-hf/llava-onevision-qwen2-0.5b-ov-hf](https://huggingface.co/llava-hf/llava-onevision-qwen2-0.5b-ov-hf) | HF | hk001, gy001, wlcb001 | `74dd0bf8` | `74dd0bf8` · 2025-06-18 | ✅ up to date | - |
| [llava-hf/llava-onevision-qwen2-0.5b-ov-hf](https://modelscope.cn/models/llava-hf/llava-onevision-qwen2-0.5b-ov-hf) | MS | gy001 | master · 2026-06-08 | master · 2025-06-19 | ✅ up to date | timestamp check |
| [lmms-lab/llava-onevision-qwen2-7b-ov](https://modelscope.cn/models/lmms-lab/llava-onevision-qwen2-7b-ov) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-12 | master · 2024-10-06 | ✅ up to date | timestamp check |
| [AI-ModelScope/llava-v1.6-34b](https://modelscope.cn/models/AI-ModelScope/llava-v1.6-34b) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-04-01 | master · 2024-02-01 | ✅ up to date | timestamp check |
| [llava-hf/llava-v1.6-mistral-7b-hf](https://huggingface.co/llava-hf/llava-v1.6-mistral-7b-hf) | HF | hk001, gy001, wlcb001 | `2424fdd4` | `2424fdd4` · 2025-12-22 | ✅ up to date | - |
| [meituan-longcat/LongCat-Image](https://modelscope.cn/models/meituan-longcat/LongCat-Image) | MS | gy001, wlcb001 | master · 2026-01-16 | master · 2025-12-16 | ✅ up to date | timestamp check |
| [Stancld/longt5-tglobal-large-16384-pubmed-3k_steps](https://huggingface.co/Stancld/longt5-tglobal-large-16384-pubmed-3k_steps) | HF | hk001 | `5d584582` | `5d584582` · 2023-07-13 | ✅ up to date | - |
| [Lightricks/LTX-2.5-Diffusers](https://modelscope.cn/models/Lightricks/LTX-2.5-Diffusers) | MS | gy004 | master · 2026-11-30 | master · 2026-11-30 | ✅ up to date | timestamp check |
| [facebook/m2m100_418M](https://huggingface.co/facebook/m2m100_418M) | HF | hk001 | `55c2e61b` | `55c2e61b` · 2024-02-29 | ✅ up to date | - |
| [mistralai/Magistral-Small-2509](https://huggingface.co/mistralai/Magistral-Small-2509) | HF | hk001, gy001, wlcb001 | `a31cc96a` | `a31cc96a` · 2026-02-23 | ✅ up to date | - |
| [state-spaces/mamba-130m-hf](https://huggingface.co/state-spaces/mamba-130m-hf) | HF | hk001 | `1e76775f` | `1e76775f` · 2024-03-06 | ✅ up to date | - |
| [mistralai/Mamba-Codestral-7B-v0.1](https://modelscope.cn/models/mistralai/Mamba-Codestral-7B-v0.1) | MS | gy001 | master · 2026-05-19 | master · 2025-07-25 | ✅ up to date | timestamp check |
| [microsoft/markuplm-base](https://huggingface.co/microsoft/markuplm-base) | HF | hk001 | `7b1ef356` | `7b1ef356` · 2022-12-15 | ✅ up to date | - |
| [LLM-Research/Meta-Llama-3-8B-Instruct](https://modelscope.cn/models/LLM-Research/Meta-Llama-3-8B-Instruct) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-11 | master · 2025-06-23 | ✅ up to date | timestamp check |
| [vllm-ascend/Meta-Llama-3-8B-Instruct](https://modelscope.cn/models/vllm-ascend/Meta-Llama-3-8B-Instruct) | MS | hk001, gy001, wlcb001 | master · 2025-05-21 | master · 2025-04-18 | ✅ up to date | timestamp check |
| [LLM-Research/Meta-Llama-3.1-70B-Instruct](https://modelscope.cn/models/LLM-Research/Meta-Llama-3.1-70B-Instruct) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-08-18 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [LLM-Research/Meta-Llama-3.1-8B-Instruct](https://modelscope.cn/models/LLM-Research/Meta-Llama-3.1-8B-Instruct) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +2 | master · 2026-09-29 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [RedHatAI/Meta-Llama-3.1-8B-Instruct-FP8-dynamic](https://huggingface.co/RedHatAI/Meta-Llama-3.1-8B-Instruct-FP8-dynamic) | HF | hk001 | `442e7f52` | `442e7f52` · 2026-07-10 | ✅ up to date | - |
| [iridiumine/MiMo-V2-Flash-W8A8](https://modelscope.cn/models/iridiumine/MiMo-V2-Flash-W8A8) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-06-22 | master · 2026-06-22 | ✅ up to date | timestamp check |
| [solinliu/MiMo-V2.5-W8A8](https://modelscope.cn/models/solinliu/MiMo-V2.5-W8A8) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-11-28 | master · 2026-06-16 | ✅ up to date | timestamp check |
| [openbmb/MiniCPM-2B-sft-bf16](https://modelscope.cn/models/openbmb/MiniCPM-2B-sft-bf16) | MS | hk001, gy001, wlcb001 | master · 2026-04-23 | master · 2024-09-07 | ✅ up to date | timestamp check |
| [openbmb/MiniCPM-2B-sft-bf16](https://huggingface.co/openbmb/MiniCPM-2B-sft-bf16) | HF | gy005, gy003 | `4ec16344` | `4ec16344` · 2024-09-07 | ✅ up to date | - |
| [openbmb/MiniCPM-Llama3-V-2_5](https://huggingface.co/openbmb/MiniCPM-Llama3-V-2_5) | HF | hk001, gy001, wlcb001 | `fd7f352f` | `fd7f352f` · 2025-01-15 | ✅ up to date | - |
| [openbmb/MiniCPM-o-2_6](https://huggingface.co/openbmb/MiniCPM-o-2_6) | HF | hk001 | `cf0b69a6` | `cf0b69a6` · 2026-11-09 | ✅ up to date | - |
| [OpenBMB/MiniCPM-o-4_5](https://huggingface.co/OpenBMB/MiniCPM-o-4_5) | HF | hk001 | `fb09628e` | `fb09628e` · 2026-11-09 | ✅ up to date | - |
| [openbmb/MiniCPM-V-2_6](https://modelscope.cn/models/openbmb/MiniCPM-V-2_6) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-09-12 | master · 2025-06-15 | ✅ up to date | timestamp check |
| [openbmb/MiniCPM-V-4](https://huggingface.co/openbmb/MiniCPM-V-4) | HF | hk001 | `c0d840f2` | `c0d840f2` · 2026-11-09 | ✅ up to date | - |
| [OpenBMB/MiniCPM-V-4_5](https://huggingface.co/OpenBMB/MiniCPM-V-4_5) | HF | hk001 | `14a20049` | `14a20049` · 2026-11-09 | ✅ up to date | - |
| [OpenBMB/MiniCPM3-4B](https://modelscope.cn/models/OpenBMB/MiniCPM3-4B) | MS | gy004, gy005, gy003 | master · 2026-01-09 | master · 2025-05-14 | ✅ up to date | timestamp check |
| [OpenBMB/MiniCPM4-0.5B](https://modelscope.cn/models/OpenBMB/MiniCPM4-0.5B) | MS | hk001, gy001, wlcb001 | master · 2026-04-23 | master · 2025-10-20 | ✅ up to date | timestamp check |
| [OpenBMB/MiniCPM4-0.5B](https://huggingface.co/OpenBMB/MiniCPM4-0.5B) | HF | gy005, gy003 | `5253c7fc` | `5253c7fc` · 2025-10-20 | ✅ up to date | - |
| [OpenBMB/MiniCPM5-1B](https://huggingface.co/OpenBMB/MiniCPM5-1B) | HF | hk001 | `ac83f813` | `ac83f813` · 2026-11-09 | ✅ up to date | - |
| [OpenBMB/MiniCPM5-2B](https://huggingface.co/OpenBMB/MiniCPM5-2B) | HF | hk001 | `42433e90` | `42433e90` · 2026-11-09 | ✅ up to date | - |
| [jeeejeee/minicpmv25-lora-pokemon](https://huggingface.co/jeeejeee/minicpmv25-lora-pokemon) | HF | hk001, gy001, wlcb001 | `296306db` | `296306db` · 2024-09-27 | ✅ up to date | - |
| [MiniMaxAI/MiniMax-H3-Image](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image) | HF | hk001, cn12-001, gy005, gy003, gy001, wlcb001, sh001, sh002 | `8ced6006` | `8ced6006` · 2026-11-16 | ✅ up to date | - |
| [MiniMaxAi/MiniMax-M1-40k](https://huggingface.co/MiniMaxAi/MiniMax-M1-40k) | HF | hk001, gy001, wlcb001 | `2d1d1c2f` | `2d1d1c2f` · 2025-07-07 | ✅ up to date | - |
| [cyankiwi/MiniMax-M2-BF16](https://modelscope.cn/models/cyankiwi/MiniMax-M2-BF16) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-11-16 | master · 2025-11-09 | ✅ up to date | timestamp check |
| [vllm-ascend/MiniMax-M2.5-eagle-model-0318](https://modelscope.cn/models/vllm-ascend/MiniMax-M2.5-eagle-model-0318) | MS | hk001, cn12-001, gy005, gy003, gy001, wlcb001 | master · 2026-08-31 | master · 2026-04-27 | ✅ up to date | timestamp check |
| [IamBerbec/MiniMax-M2.5-Eagle3](https://huggingface.co/IamBerbec/MiniMax-M2.5-Eagle3) | HF | gy005, gy003 | `61751989` | `61751989` · 2026-07-22 | ✅ up to date | - |
| [popowww/MiniMax-M2.5-Eagle3](https://modelscope.cn/models/popowww/MiniMax-M2.5-Eagle3) | MS | hk001, cn12-001, gy001, wlcb001 | master · 2026-09-01 | master · 2026-04-22 | ✅ up to date | timestamp check |
| [Eco-Tech/MiniMax-M2.5-w8a8-QuaRot](https://modelscope.cn/models/Eco-Tech/MiniMax-M2.5-w8a8-QuaRot) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-09-15 | master · 2026-03-19 | ✅ up to date | timestamp check |
| [Eco-Tech/MiniMax-M2.7-eagle-model-short](https://modelscope.cn/models/Eco-Tech/MiniMax-M2.7-eagle-model-short) | MS | cn12-001, mind3, aiframe, gy005, gy003 | master · 2026-09-22 | master · 2026-06-04 | ✅ up to date | timestamp check |
| [vllm-ascend/MiniMax-M2.7-W8A8-MXFP8-QuaRot](https://modelscope.cn/models/vllm-ascend/MiniMax-M2.7-W8A8-MXFP8-QuaRot) | MS | sh001 | master · 2026-09-29 | master · 2026-06-22 | ✅ up to date | timestamp check |
| [Eco-Tech/MiniMax-M2.7-w8a8-QuaRot](https://modelscope.cn/models/Eco-Tech/MiniMax-M2.7-w8a8-QuaRot) | MS | cn12-001 | master · 2026-06-26 | master · 2026-06-05 | ✅ up to date | timestamp check |
| [vllm-ascend/MiniMax-M2.7-w8a8-QuaRot](https://modelscope.cn/models/vllm-ascend/MiniMax-M2.7-w8a8-QuaRot) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-11-27 | master · 2026-06-02 | ✅ up to date | timestamp check |
| [vllm-ascend/MiniMax-M2.7-w8a8c8-QuaRot](https://modelscope.cn/models/vllm-ascend/MiniMax-M2.7-w8a8c8-QuaRot) | MS | hk001, gy001, wlcb001 | master · 2026-06-08 | master · 2026-06-03 | ✅ up to date | timestamp check |
| [nv-community/MiniMax-M3-DSpark](https://modelscope.cn/models/nv-community/MiniMax-M3-DSpark) | MS | gy005, gy003 | master · 2026-11-05 | master · 2026-07-23 | ✅ up to date | timestamp check |
| [Inferact/MiniMax-M3-EAGLE3](https://modelscope.cn/models/Inferact/MiniMax-M3-EAGLE3) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-10-09 | master · 2026-06-13 | ✅ up to date | timestamp check |
| [Inferact/MiniMax-M3-EAGLE3-GQA](https://modelscope.cn/models/Inferact/MiniMax-M3-EAGLE3-GQA) | MS | hk001, gy005, gy003, gy001, wlcb001, sh001, sh002 | master · 2026-11-25 | master · 2026-07-15 | ✅ up to date | timestamp check |
| [MiniMax/MiniMax-M3-MXFP8](https://modelscope.cn/models/MiniMax/MiniMax-M3-MXFP8) | MS | sh001, sh002 | master · 2026-11-25 | master · 2026-07-11 | ✅ up to date | timestamp check |
| [Eco-Tech/MiniMax-M3-w8a8](https://modelscope.cn/models/Eco-Tech/MiniMax-M3-w8a8) | MS | cn12-001, gy005, gy003 | master · 2026-08-03 | master · 2026-07-07 | ✅ up to date | timestamp check |
| [Eco-Tech/MiniMax-M3-w8a8-0626](https://modelscope.cn/models/Eco-Tech/MiniMax-M3-w8a8-0626) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-10-09 | master · 2026-07-12 | ✅ up to date | timestamp check |
| [MiniMax/MiniMax-M3.1-Flash](https://modelscope.cn/models/MiniMax/MiniMax-M3.1-Flash) | MS | cn12-001, mind3, aiframe | master · 2026-12-10 | master · 2026-11-05 | ✅ up to date | timestamp check |
| [vllm-ascend/MiniMax-M3.1-Flash-W4A8](https://modelscope.cn/models/vllm-ascend/MiniMax-M3.1-Flash-W4A8) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-11-26 | master · 2026-11-25 | ✅ up to date | timestamp check |
| [MiniMaxAI/MiniMax-VL-01](https://huggingface.co/MiniMaxAI/MiniMax-VL-01) | HF | hk001, gy001, wlcb001 | `308b7993` | `308b7993` · 2025-07-03 | ✅ up to date | - |
| [mistralai/Ministral-8B-Instruct-2410](https://huggingface.co/mistralai/Ministral-8B-Instruct-2410) | HF | hk001, gy001, wlcb001 | `2f494a19` | `2f494a19` · 2025-07-31 | ✅ up to date | - |
| [mistralai/Ministral-8B-Instruct-2410](https://modelscope.cn/models/mistralai/Ministral-8B-Instruct-2410) | MS | gy001 | master · 2026-01-20 | master · 2025-07-31 | ✅ up to date | timestamp check |
| [nv-community/Minitron-8B-Base](https://modelscope.cn/models/nv-community/Minitron-8B-Base) | MS | hk001, gy001, wlcb001 | master · 2026-12-10 | master · 2025-02-15 | ✅ up to date | timestamp check |
| [nvidia/Minitron-8B-Base](https://huggingface.co/nvidia/Minitron-8B-Base) | HF | mind3 | `e2c30f2d` | `e2c30f2d` · 2025-02-14 | ✅ up to date | - |
| [LLM-Research/Mistral-7B-Instruct-v0.3](https://modelscope.cn/models/LLM-Research/Mistral-7B-Instruct-v0.3) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-08-18 | master · 2024-09-11 | ✅ up to date | timestamp check |
| [mistralai/Mistral-7B-Instruct-v0.3](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3) | HF | hk001, gy001, wlcb001 | `c170c708` | `c170c708` · 2025-12-03 | ✅ up to date | - |
| [mistralai/Mistral-7B-Instruct-v0.3](https://modelscope.cn/models/mistralai/Mistral-7B-Instruct-v0.3) | MS | cn12-001, gy001 | master · 2026-01-20 | master · 2025-12-04 | ✅ up to date | timestamp check |
| [mistralai/Mistral-Nemo-Instruct-2407](https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407) | HF | hk001 | `04d8a905` | `04d8a905` · 2025-07-28 | ✅ up to date | - |
| [unsloth/Mistral-Small-3.1-24B-Instruct-2503](https://modelscope.cn/models/unsloth/Mistral-Small-3.1-24B-Instruct-2503) | MS | cn12-001 | master · 2025-12-13 | master · 2025-05-13 | ✅ up to date | timestamp check |
| [mistralai/Mistral-Small-3.2-24B-Instruct-2506](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506) | HF | hk001, gy001, wlcb001 | `95a6d26c` | `95a6d26c` · 2025-12-22 | ✅ up to date | - |
| [vllm/mixtral-lora](https://huggingface.co/vllm/mixtral-lora) | HF | hk001, wlcb001 | `84ac6625` | `84ac6625` · 2026-10-30 | ✅ up to date | - |
| [allenai/Molmo-7B-D-0924](https://huggingface.co/allenai/Molmo-7B-D-0924) | HF | mind3 | `cab33fb7` | `cab33fb7` · 2025-12-15 | ✅ up to date | - |
| [LLM-Research/Molmo-7B-D-0924](https://modelscope.cn/models/LLM-Research/Molmo-7B-D-0924) | MS | hk001, gy001, wlcb001 | master · 2026-08-22 | master · 2025-12-16 | ✅ up to date | timestamp check |
| [allenai/Molmo2-8B](https://modelscope.cn/models/allenai/Molmo2-8B) | MS | gy001 | master · 2026-06-04 | master · 2026-01-23 | ✅ up to date | timestamp check |
| [moonshotai/Moonlight-16B-A3B-Instruct](https://modelscope.cn/models/moonshotai/Moonlight-16B-A3B-Instruct) | MS | mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-29 | master · 2026-01-30 | ✅ up to date | timestamp check |
| [OpenMOSS-Team/MOSS-Audio-4B-Instruct](https://huggingface.co/OpenMOSS-Team/MOSS-Audio-4B-Instruct) | HF | hk001 | `3d06de33` | `3d06de33` · 2026-09-25 | ✅ up to date | - |
| [OpenMOSS-Team/MOSS-Audio-Tokenizer-v2](https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-v2) | HF | hk001, cn12-001, mind3, aiframe, gy001, wlcb001, sh001 | `f6e20e54` | `f6e20e54` · 2026-06-11 | ✅ up to date | - |
| [OpenMOSS-Team/MOSS-Image-Base](https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base) | HF | aiframe, gy005, gy003, gy001, wlcb001 | `85975793` | `85975793` · 2026-10-21 | ✅ up to date | - |
| [OpenMOSS-Team/MOSS-Image-SFT](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT) | HF | aiframe, gy001, wlcb001 | `f972bd4b` | `f972bd4b` · 2026-10-21 | ✅ up to date | - |
| [openmoss/MOVA-360p](https://modelscope.cn/models/openmoss/MOVA-360p) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-31 | master · 2026-02-15 | ✅ up to date | timestamp check |
| [dengcao/ms-marco-MiniLM-L6-v2](https://modelscope.cn/models/dengcao/ms-marco-MiniLM-L6-v2) | MS | hk001, cn12-001, mind3, gy001, wlcb001 | master · 2026-09-01 | master · 2025-06-14 | ✅ up to date | timestamp check |
| [cross-encoder/ms-marco-TinyBERT-L-2-v2](https://huggingface.co/cross-encoder/ms-marco-TinyBERT-L-2-v2) | HF | hk001, gy001, wlcb001 | `81d1926f` | `81d1926f` · 2025-08-29 | ✅ up to date | - |
| [Rami/multi-label-class-classification-on-github-issues](https://huggingface.co/Rami/multi-label-class-classification-on-github-issues) | HF | hk001, gy001, wlcb001 | `2d82089b` | `2d82089b` · 2023-01-11 | ✅ up to date | - |
| [intfloat/multilingual-e5-base](https://huggingface.co/intfloat/multilingual-e5-base) | HF | hk001, gy001, wlcb001 | `d1287505` | `d1287505` · 2026-04-02 | ✅ up to date | - |
| [vllm/multilingual-e5-large](https://huggingface.co/vllm/multilingual-e5-large) | HF | hk001, wlcb001 | `9dfa3e49` | `9dfa3e49` · 2026-10-30 | ✅ up to date | - |
| [vllm/multilingual-e5-large-instruct](https://huggingface.co/vllm/multilingual-e5-large-instruct) | HF | hk001, wlcb001 | `608524e2` | `608524e2` · 2026-10-30 | ✅ up to date | - |
| [intfloat/multilingual-e5-small](https://huggingface.co/intfloat/multilingual-e5-small) | HF | hk001, gy001, wlcb001 | `614241f6` | `614241f6` · 2026-04-02 | ✅ up to date | - |
| [intfloat/multilingual-e5-small](https://modelscope.cn/models/intfloat/multilingual-e5-small) | MS | hk001, cn12-001, gy005, gy003, gy001, wlcb001 | master · 2026-12-10 | master · 2026-04-03 | ✅ up to date | timestamp check |
| [ylacombe/musicgen-melody](https://huggingface.co/ylacombe/musicgen-melody) | HF | hk001 | `35bf61e4` | `35bf61e4` · 2024-02-06 | ✅ up to date | - |
| [facebook/musicgen-small](https://huggingface.co/facebook/musicgen-small) | HF | hk001 | `4c8334b0` | `4c8334b0` · 2023-11-17 | ✅ up to date | - |
| [ylacombe/musicgen-stereo-melody](https://huggingface.co/ylacombe/musicgen-stereo-melody) | HF | hk001 | `c874bbff` | `c874bbff` · 2024-02-06 | ✅ up to date | - |
| [facebook/musicgen-stereo-small](https://huggingface.co/facebook/musicgen-stereo-small) | HF | hk001 | `3a110c00` | `3a110c00` · 2024-03-06 | ✅ up to date | - |
| [RUCAIBox/mvp](https://huggingface.co/RUCAIBox/mvp) | HF | hk001 | `c1d9aeb8` | `c1d9aeb8` · 2022-06-27 | ✅ up to date | - |
| [mixedbread-ai/mxbai-rerank-base-v2](https://huggingface.co/mixedbread-ai/mxbai-rerank-base-v2) | HF | hk001, gy001, wlcb001 | `3ea9d4df` | `3ea9d4df` · 2026-04-08 | ✅ up to date | - |
| [hf-internal-testing/namespace_meta-llama_repo_name_Llama-2-7b-hf](https://huggingface.co/hf-internal-testing/namespace_meta-llama_repo_name_Llama-2-7b-hf) | HF | hk001 | `f654fc07` | `f654fc07` · 2025-08-21 | ✅ up to date | - |
| [nvidia/Nemotron-3.5-Parse](https://huggingface.co/nvidia/Nemotron-3.5-Parse) | HF | hk001 | `b2df0e5f` | `b2df0e5f` · 2026-12-05 | ✅ up to date | - |
| [nvidia/nemotron-colembed-vl-4b-v2](https://huggingface.co/nvidia/nemotron-colembed-vl-4b-v2) | HF | hk001, gy001, wlcb001 | `0ed152d9` | `0ed152d9` · 2026-02-21 | ✅ up to date | - |
| [AI-ModelScope/Nemotron-Mini-4B-Instruct](https://modelscope.cn/models/AI-ModelScope/Nemotron-Mini-4B-Instruct) | MS | hk001, gy001, wlcb001 | master · 2026-11-18 | master · 2025-02-15 | ✅ up to date | timestamp check |
| [facebook/nougat-base](https://huggingface.co/facebook/nougat-base) | HF | hk001 | `abfecedb` | `abfecedb` · 2023-11-20 | ✅ up to date | - |
| [nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4) | HF | hk001 | `bee75962` | `bee75962` · 2026-09-10 | ✅ up to date | - |
| [nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16) | HF | hk001 | `fb0ee0bc` | `fb0ee0bc` · 2026-10-22 | ✅ up to date | - |
| [nvidia/NVIDIA-Nemotron-Parse-2.0](https://huggingface.co/nvidia/NVIDIA-Nemotron-Parse-2.0) | HF | hk001 | `4e021c03` | `4e021c03` · 2026-10-20 | ✅ up to date | - |
| [Efficient-Large-Model/NVILA-Lite-2B-hf-0626](https://modelscope.cn/models/Efficient-Large-Model/NVILA-Lite-2B-hf-0626) | MS | cn12-001 | master · 2025-12-13 | master · 2025-06-26 | ✅ up to date | timestamp check |
| [AI-ModelScope/NVLM-D-72B](https://modelscope.cn/models/AI-ModelScope/NVLM-D-72B) | MS | hk001, gy001, wlcb001 | master · 2026-07-15 | master · 2025-01-15 | ✅ up to date | timestamp check |
| [allenai/OLMo-2-0425-1B](https://modelscope.cn/models/allenai/OLMo-2-0425-1B) | MS | gy001 | master · 2026-04-15 | master · 2025-05-30 | ✅ up to date | timestamp check |
| [allenai/OLMo-2-1124-7B-Instruct](https://modelscope.cn/models/allenai/OLMo-2-1124-7B-Instruct) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-03-10 | master · 2025-01-14 | ✅ up to date | timestamp check |
| [allenai/Olmo-3-7B-Think](https://huggingface.co/allenai/Olmo-3-7B-Think) | HF | hk001, gy001, wlcb001 | `d97e442d` | `d97e442d` · 2026-06-25 | ✅ up to date | - |
| [allenai/OLMoE-1B-7B-0125-Instruct](https://modelscope.cn/models/allenai/OLMoE-1B-7B-0125-Instruct) | MS | hk001, cn12-001, mind3, gy005, gy003, gy001, wlcb001 | master · 2026-09-01 | master · 2025-02-12 | ✅ up to date | timestamp check |
| [allenai/OLMoE-1B-7B-0924](https://huggingface.co/allenai/OLMoE-1B-7B-0924) | HF | hk001, gy001, wlcb001 | `6d84c485` | `6d84c485` · 2024-10-19 | ✅ up to date | - |
| [allenai/OLMoE-1B-7B-0924](https://modelscope.cn/models/allenai/OLMoE-1B-7B-0924) | MS | cn12-001, gy004, gy005, gy003 | master · 2025-12-13 | master · 2025-01-10 | ✅ up to date | timestamp check |
| [vllm/olmoe-instruct-text2sql-spider](https://huggingface.co/vllm/olmoe-instruct-text2sql-spider) | HF | hk001, wlcb001 | `69418486` | `69418486` · 2026-10-30 | ✅ up to date | - |
| [vllm-ascend/olmoe-instruct-text2sql-spider](https://modelscope.cn/models/vllm-ascend/olmoe-instruct-text2sql-spider) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | master · 2026-12-10 | master · 2026-06-25 | ✅ up to date | timestamp check |
| [shi-labs/oneformer_ade20k_swin_tiny](https://huggingface.co/shi-labs/oneformer_ade20k_swin_tiny) | HF | hk001 | `05f2812b` | `05f2812b` · 2023-01-19 | ✅ up to date | - |
| [OpenOneRec/OneRec-1.7B](https://huggingface.co/OpenOneRec/OneRec-1.7B) | HF | hk001 | `cc4d0b5b` | `cc4d0b5b` · 2026-01-05 | ✅ up to date | - |
| [OpenSearch-AI/Ops-Colqwen3-4B](https://huggingface.co/OpenSearch-AI/Ops-Colqwen3-4B) | HF | hk001, gy001, wlcb001 | `e9046ac9` | `e9046ac9` · 2026-01-26 | ✅ up to date | - |
| [facebook/opt-125m](https://huggingface.co/facebook/opt-125m) | HF | hk001, gy001, wlcb001 | `27dcfa74` | `27dcfa74` · 2023-09-15 | ✅ up to date | - |
| [facebook/opt-125m](https://modelscope.cn/models/facebook/opt-125m) | MS | gy005, gy003, gy001 | master · 2026-10-01 | master · 2025-05-20 | ✅ up to date | timestamp check |
| [peft-internal-testing/opt-125m-dummy-lora](https://huggingface.co/peft-internal-testing/opt-125m-dummy-lora) | HF | hk001, gy001, wlcb001 | `61656359` | `61656359` · 2024-08-14 | ✅ up to date | - |
| [OrionStarAI/Orion-14B-Base](https://modelscope.cn/models/OrionStarAI/Orion-14B-Base) | MS | gy004, gy005, gy003 | master · 2026-07-07 | master · 2024-03-26 | ✅ up to date | timestamp check |
| [AIDC-AI/Ovis2.5-2B](https://huggingface.co/AIDC-AI/Ovis2.5-2B) | HF | hk001 | `393c932b` | `393c932b` · 2026-02-13 | ✅ up to date | - |
| [nvidia/parakeet-tdt-0.6b-v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3) | HF | hk001 | `541d1f99` | `541d1f99` · 2026-08-05 | ✅ up to date | - |
| [google/pegasus-x-base](https://huggingface.co/google/pegasus-x-base) | HF | hk001 | `cd8a69a4` | `cd8a69a4` · 2023-01-24 | ✅ up to date | - |
| [Howeee/persimmon-8b-chat](https://modelscope.cn/models/Howeee/persimmon-8b-chat) | MS | gy004, gy005, gy003 | master · 2025-12-13 | master · 2025-09-06 | ✅ up to date | timestamp check |
| [microsoft/Phi-3.5-vision-instruct](https://huggingface.co/microsoft/Phi-3.5-vision-instruct) | HF | hk001, gy001, wlcb001 | `12b77fb4` | `12b77fb4` · 2025-12-10 | ✅ up to date | - |
| [microsoft/Phi-4-multimodal-instruct](https://huggingface.co/microsoft/Phi-4-multimodal-instruct) | HF | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | `93f923e1` | `93f923e1` · 2025-12-10 | ✅ up to date | - |
| [AI-ModelScope/pixtral-12b](https://modelscope.cn/models/AI-ModelScope/pixtral-12b) | MS | cn12-001 | master · 2025-12-13 | master · 2025-02-01 | ✅ up to date | timestamp check |
| [mistralai/Pixtral-12B-2409](https://modelscope.cn/models/mistralai/Pixtral-12B-2409) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2026-07-22 | master · 2026-06-02 | ✅ up to date | timestamp check |
| [ibm/PowerLM-3b](https://huggingface.co/ibm/PowerLM-3b) | HF | hk001, gy001, wlcb001 | `38a624db` | `38a624db` · 2024-09-16 | ✅ up to date | - |
| [ibm/PowerMoE-3b](https://huggingface.co/ibm/PowerMoE-3b) | HF | hk001, gy001, wlcb001 | `13fcb5a9` | `13fcb5a9` · 2024-09-24 | ✅ up to date | - |
| [ibm-research/PowerMoE-3b](https://huggingface.co/ibm-research/PowerMoE-3b) | HF | hk001, gy001, wlcb001 | `13fcb5a9` | `13fcb5a9` · 2024-09-24 | ✅ up to date | - |
| [ibm-research/PowerMoE-3b](https://modelscope.cn/models/ibm-research/PowerMoE-3b) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2025-10-15 | master · 2025-09-29 | ✅ up to date | timestamp check |
| [ibm-nasa-geospatial/Prithvi-EO-2.0-300M](https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-2.0-300M) | HF | hk001, gy001, wlcb001 | `9eb1b110` | `9eb1b110` · 2025-10-09 | ✅ up to date | - |
| [ibm-nasa-geospatial/Prithvi-EO-2.0-300M-BurnScars](https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-2.0-300M-BurnScars) | HF | hk001, gy001, wlcb001 | `a3f2c410` | `a3f2c410` · 2025-09-29 | ✅ up to date | - |
| [ibm-nasa-geospatial/Prithvi-EO-2.0-300M-TL](https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-2.0-300M-TL) | HF | hk001, gy001, wlcb001 | `63adbd39` | `63adbd39` · 2025-10-09 | ✅ up to date | - |
| [EleutherAI/pythia-160m-deduped](https://huggingface.co/EleutherAI/pythia-160m-deduped) | HF | hk001 | `582159a2` | `582159a2` · 2023-07-09 | ✅ up to date | - |
| [Qwen/Qwen-Image](https://huggingface.co/Qwen/Qwen-Image) | HF | hk001, cn12-001, mind3, aiframe | `75e0b4be` | `75e0b4be` · 2025-08-18 | ✅ up to date | - |
| [Qwen/Qwen-Image](https://modelscope.cn/models/Qwen/Qwen-Image) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, wlcb001 | master · 2026-08-31 | master · 2025-08-18 | ✅ up to date | timestamp check |
| [Qwen/Qwen-Image-2.1](https://modelscope.cn/models/Qwen/Qwen-Image-2.1) | MS | gy004, gy005, gy003 | master · 2026-11-30 | master · 2026-10-09 | ✅ up to date | timestamp check |
| [Qwen/Qwen-Image-2.1-Turbo](https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo) | HF | aiframe, gy001, wlcb001 | `fc13ba19` | `fc13ba19` · 2026-10-12 | ✅ up to date | - |
| [Qwen/Qwen-Image-2512](https://huggingface.co/Qwen/Qwen-Image-2512) | HF | hk001, cn12-001, mind3, aiframe, sh001 | `25468b98` | `25468b98` · 2025-12-31 | ✅ up to date | - |
| [Qwen/Qwen-Image-Edit](https://huggingface.co/Qwen/Qwen-Image-Edit) | HF | hk001, cn12-001, mind3, aiframe, gy001, wlcb001, sh001 | `ac7f9318` | `ac7f9318` · 2025-08-25 | ✅ up to date | - |
| [Qwen/Qwen-Image-Edit-2509](https://modelscope.cn/models/Qwen/Qwen-Image-Edit-2509) | MS | cn12-001, gy005, gy003 | master · 2026-10-15 | master · 2025-09-22 | ✅ up to date | timestamp check |
| [Qwen/Qwen-Image-Edit-2511](https://huggingface.co/Qwen/Qwen-Image-Edit-2511) | HF | hk001, cn12-001, mind3, aiframe, gy001, wlcb001, sh001 | `6f3ccc0b` | `6f3ccc0b` · 2025-12-23 | ✅ up to date | - |
| [Qwen/Qwen-Image-Edit-2511](https://modelscope.cn/models/Qwen/Qwen-Image-Edit-2511) | MS | gy004, gy001, wlcb001 | master · 2026-11-30 | master · 2025-12-23 | ✅ up to date | timestamp check |
| [Qwen/Qwen-Image-Layered](https://modelscope.cn/models/Qwen/Qwen-Image-Layered) | MS | gy001, wlcb001 | master · 2025-12-30 | master · 2025-12-20 | ✅ up to date | timestamp check |
| [vllm-ascend/qwen-linear-algebra-coder](https://modelscope.cn/models/vllm-ascend/qwen-linear-algebra-coder) | MS | hk001, gy001, wlcb001 | master · 2026-12-10 | master · 2026-03-18 | ✅ up to date | timestamp check |
| [Qwen/Qwen-VL](https://huggingface.co/Qwen/Qwen-VL) | HF | hk001, gy001, wlcb001 | `0547ed36` | `0547ed36` · 2024-01-25 | ✅ up to date | - |
| [Qwen/Qwen-VL-Chat](https://huggingface.co/Qwen/Qwen-VL-Chat) | HF | hk001, gy001, wlcb001 | `f57cfbd3` | `f57cfbd3` · 2024-01-25 | ✅ up to date | - |
| [qwen/Qwen1.5-0.5B-Chat](https://modelscope.cn/models/qwen/Qwen1.5-0.5B-Chat) | MS | hk001, gy001, wlcb001 | master · 2026-05-12 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [Qwen/Qwen1.5-MoE-A2.7B](https://modelscope.cn/models/Qwen/Qwen1.5-MoE-A2.7B) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2025-08-15 | master · 2024-04-18 | ✅ up to date | timestamp check |
| [Qwen/Qwen2-0.5B](https://modelscope.cn/models/Qwen/Qwen2-0.5B) | MS | hk001, gy001, wlcb001 | master · 2026-11-18 | master · 2025-04-23 | ✅ up to date | timestamp check |
| [Qwen/Qwen2-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2-0.5B-Instruct) | HF | hk001, cn12-001, gy004, gy005, gy003, gy001, wlcb001 | `c540970f` | `c540970f` · 2024-08-21 | ✅ up to date | - |
| [Qwen/Qwen2-0.5B-Instruct](https://modelscope.cn/models/Qwen/Qwen2-0.5B-Instruct) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-11-13 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [Qwen/Qwen2-57B-A14B-Instruct](https://modelscope.cn/models/Qwen/Qwen2-57B-A14B-Instruct) | MS | cn12-001 | master · 2025-09-04 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [Qwen/Qwen2-7B](https://modelscope.cn/models/Qwen/Qwen2-7B) | MS | gy001 | master · 2025-10-12 | master · 2025-04-23 | ✅ up to date | timestamp check |
| [Qwen/Qwen2-7B-Instruct](https://modelscope.cn/models/Qwen/Qwen2-7B-Instruct) | MS | cn12-001, gy001 | master · 2025-12-13 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [ssmits/Qwen2-7B-Instruct-embed-base](https://huggingface.co/ssmits/Qwen2-7B-Instruct-embed-base) | HF | hk001, gy001, wlcb001 | `e86f50b9` | `e86f50b9` · 2024-06-10 | ✅ up to date | - |
| [AI-ModelScope/Qwen2-Audio-7B-Instruct](https://modelscope.cn/models/AI-ModelScope/Qwen2-Audio-7B-Instruct) | MS | cn12-001 | master · 2025-12-13 | master · 2025-01-12 | ✅ up to date | timestamp check |
| [Qwen/Qwen2-Audio-7B-Instruct](https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct) | HF | hk001, gy001, wlcb001 | `0a095220` | `0a095220` · 2025-01-12 | ✅ up to date | - |
| [Qwen/Qwen2-Audio-7B-Instruct](https://modelscope.cn/models/Qwen/Qwen2-Audio-7B-Instruct) | MS | hk001, cn12-001, gy001, wlcb001, sh001 | master · 2026-12-10 | master · 2025-01-12 | ✅ up to date | timestamp check |
| [Qwen/Qwen2-VL-7B](https://modelscope.cn/models/Qwen/Qwen2-VL-7B) | MS | gy001 | master · 2025-08-05 | master · 2025-01-03 | ✅ up to date | timestamp check |
| [Qwen/Qwen2-VL-7B-Instruct](https://modelscope.cn/models/Qwen/Qwen2-VL-7B-Instruct) | MS | gy001 | master · 2025-11-29 | master · 2025-03-07 | ✅ up to date | timestamp check |
| [jeeejeee/qwen2-vl-lora-pokemon](https://huggingface.co/jeeejeee/qwen2-vl-lora-pokemon) | HF | hk001, gy001, wlcb001 | `c7df8140` | `c7df8140` · 2025-01-01 | ✅ up to date | - |
| [vllm-ascend/qwen2-vl-lora-pokemon](https://modelscope.cn/models/vllm-ascend/qwen2-vl-lora-pokemon) | MS | hk001, cn12-001, gy005, gy003, gy001, wlcb001 | master · 2026-12-10 | master · 2026-02-25 | ✅ up to date | timestamp check |
| [Qwen/Qwen2.5-0.5B](https://huggingface.co/Qwen/Qwen2.5-0.5B) | HF | cn12-001, mind3, aiframe | `060db649` | `060db649` · 2024-09-25 | ✅ up to date | - |
| [Qwen/Qwen2.5-0.5B](https://modelscope.cn/models/Qwen/Qwen2.5-0.5B) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-12-04 | master · 2024-09-25 | ✅ up to date | timestamp check |
| [Qwen/Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) | HF | hk001, cn12-001, mind3, aiframe, gy001, wlcb001 | `7ae55760` | `7ae55760` · 2024-09-25 | ✅ up to date | - |
| [Qwen/Qwen2.5-0.5B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-0.5B-Instruct) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-12-10 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen2.5-0.5B-Instruct-fa3](https://modelscope.cn/models/vllm-ascend/Qwen2.5-0.5B-Instruct-fa3) | MS | hk001, gy001, wlcb001 | master · 2025-07-18 | master · 2025-07-15 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen2.5-0.5B-Instruct-W8A8](https://modelscope.cn/models/vllm-ascend/Qwen2.5-0.5B-Instruct-W8A8) | MS | hk001, gy001, wlcb001 | master · 2025-12-30 | master · 2025-06-10 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen2.5-0.5B-Instruct-w8a8](https://modelscope.cn/models/vllm-ascend/Qwen2.5-0.5B-Instruct-w8a8) | MS | hk001, gy001, wlcb001 | master · 2025-06-12 | master · 2025-06-10 | ✅ up to date | timestamp check |
| [Howeee/Qwen2.5-1.5B-apeach](https://modelscope.cn/models/Howeee/Qwen2.5-1.5B-apeach) | MS | hk001, cn12-001, gy005, gy003, gy001, wlcb001 | master · 2026-08-17 | master · 2025-09-01 | ✅ up to date | timestamp check |
| [jason9693/Qwen2.5-1.5B-apeach](https://huggingface.co/jason9693/Qwen2.5-1.5B-apeach) | HF | hk001, gy001, wlcb001 | `615164d4` | `615164d4` · 2024-10-24 | ✅ up to date | - |
| [vllm-project/Qwen2.5-1.5B-apeach](https://huggingface.co/vllm-project/Qwen2.5-1.5B-apeach) | HF | hk001 | `a18b3387` | `a18b3387` · 2026-10-30 | ✅ up to date | - |
| [Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) | HF | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | `989aa798` | `989aa798` · 2024-09-25 | ✅ up to date | - |
| [Qwen/Qwen2.5-1.5B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-1.5B-Instruct) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001 | master · 2026-09-11 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [Qwen/Qwen2.5-14B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-14B-Instruct) | MS | cn12-001, mind3, gy004, gy005, gy003, gy001 | master · 2026-11-12 | master · 2025-03-07 | ✅ up to date | timestamp check |
| [Qwen/Qwen2.5-32B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-32B-Instruct) | MS | gy001 | master · 2025-08-12 | master · 2025-03-07 | ✅ up to date | timestamp check |
| [Qwen/Qwen2.5-3B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-3B-Instruct) | MS | hk001, cn12-001, gy001, wlcb001 | master · 2026-11-09 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [Qwen/Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct) | HF | cn12-001, mind3, aiframe | `aa8e7253` | `aa8e7253` · 2024-09-25 | ✅ up to date | - |
| [EpochEcho/qwen2.5-3b-vl-lora-vision-connector](https://huggingface.co/EpochEcho/qwen2.5-3b-vl-lora-vision-connector) | HF | hk001, gy001, wlcb001 | `861cbedc` | `861cbedc` · 2025-12-26 | ✅ up to date | - |
| [vllm-ascend/qwen2.5-3b-vl-lora-vision-connector](https://modelscope.cn/models/vllm-ascend/qwen2.5-3b-vl-lora-vision-connector) | MS | hk001, gy001, wlcb001 | master · 2026-12-09 | master · 2026-02-25 | ✅ up to date | timestamp check |
| [Qwen/Qwen2.5-72B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-72B-Instruct) | MS | cn12-001 | master · 2026-10-15 | master · 2025-03-07 | ✅ up to date | timestamp check |
| [Qwen/Qwen2.5-7B](https://modelscope.cn/models/Qwen/Qwen2.5-7B) | MS | gy001 | master · 2025-10-31 | master · 2024-09-25 | ✅ up to date | timestamp check |
| [Qwen/Qwen2.5-7B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-7B-Instruct) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-11-18 | master · 2025-03-07 | ✅ up to date | timestamp check |
| [Qwen/Qwen2.5-7b-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-7b-Instruct) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2025-08-25 | master · 2025-03-07 | ✅ up to date | timestamp check |
| [Qwen/Qwen2.5-7B-Instruct-1M](https://modelscope.cn/models/Qwen/Qwen2.5-7B-Instruct-1M) | MS | gy001 | master · 2025-12-30 | master · 2025-01-29 | ✅ up to date | timestamp check |
| [Qwen/Qwen2.5-Math-PRM-7B](https://huggingface.co/Qwen/Qwen2.5-Math-PRM-7B) | HF | hk001, gy001, wlcb001 | `06107400` | `06107400` · 2025-01-17 | ✅ up to date | - |
| [Qwen/Qwen2.5-Math-PRM-7B](https://modelscope.cn/models/Qwen/Qwen2.5-Math-PRM-7B) | MS | gy001 | master · 2025-10-25 | master · 2025-01-17 | ✅ up to date | timestamp check |
| [Qwen/Qwen2.5-Math-RM-72B](https://modelscope.cn/models/Qwen/Qwen2.5-Math-RM-72B) | MS | hk001, cn12-001, gy004, gy005, gy003, gy001, wlcb001 | master · 2026-04-29 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [Qwen/Qwen2.5-Omni-3B](https://huggingface.co/Qwen/Qwen2.5-Omni-3B) | HF | hk001, gy005, gy003, gy001, wlcb001 | `f75b40e3` | `f75b40e3` · 2025-04-30 | ✅ up to date | - |
| [Qwen/Qwen2.5-Omni-3B](https://modelscope.cn/models/Qwen/Qwen2.5-Omni-3B) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2025-12-16 | master · 2025-04-30 | ✅ up to date | timestamp check |
| [Qwen/qwen2.5-Omni-7B](https://modelscope.cn/models/Qwen/qwen2.5-Omni-7B) | MS | gy005, gy003 | master · 2026-01-28 | master · 2025-04-30 | ✅ up to date | timestamp check |
| [Qwen/Qwen2.5-Omni-7B](https://modelscope.cn/models/Qwen/Qwen2.5-Omni-7B) | MS | gy001 | master · 2026-04-20 | master · 2025-04-30 | ✅ up to date | timestamp check |
| [Qwen/Qwen2.5-VL-32B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-VL-32B-Instruct) | MS | gy001 | master · 2026-01-08 | master · 2025-04-14 | ✅ up to date | timestamp check |
| [Qwen/Qwen2.5-VL-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct) | HF | hk001, gy001, wlcb001 | `66285546` | `66285546` · 2025-04-06 | ✅ up to date | - |
| [Qwen/Qwen2.5-VL-3B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-VL-3B-Instruct) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-09-11 | master · 2025-04-23 | ✅ up to date | timestamp check |
| [Qwen/Qwen2.5-VL-72B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-VL-72B-Instruct) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-11-16 | master · 2025-06-06 | ✅ up to date | timestamp check |
| [muziyongshixin/Qwen2.5-VL-7B-for-VideoCls](https://huggingface.co/muziyongshixin/Qwen2.5-VL-7B-for-VideoCls) | HF | hk001, gy001, wlcb001 | `976a251e` | `976a251e` · 2025-11-11 | ✅ up to date | - |
| [vllm-project/Qwen2.5-VL-7B-for-VideoCls](https://huggingface.co/vllm-project/Qwen2.5-VL-7B-for-VideoCls) | HF | hk001 | `711b07de` | `711b07de` · 2026-10-30 | ✅ up to date | - |
| [Qwen/Qwen2.5-VL-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct) | HF | hk001, mind3, aiframe | `cc594898` | `cc594898` · 2025-04-06 | ✅ up to date | - |
| [Qwen/Qwen2.5-VL-7B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-VL-7B-Instruct) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | master · 2026-12-02 | master · 2025-04-06 | ✅ up to date | timestamp check |
| [jeeejeee/qwen25-vl-lora-pokemon](https://huggingface.co/jeeejeee/qwen25-vl-lora-pokemon) | HF | hk001, gy001, wlcb001 | `2d1df9eb` | `2d1df9eb` · 2025-02-19 | ✅ up to date | - |
| [vllm-ascend/qwen25-vl-lora-pokemon](https://modelscope.cn/models/vllm-ascend/qwen25-vl-lora-pokemon) | MS | hk001, gy001, wlcb001 | master · 2026-12-09 | master · 2026-02-25 | ✅ up to date | timestamp check |
| [prashanth058/qwen2vl-flickr-lora-language](https://huggingface.co/prashanth058/qwen2vl-flickr-lora-language) | HF | hk001, gy001, wlcb001 | `9a9b9bdc` | `9a9b9bdc` · 2025-11-13 | ✅ up to date | - |
| [vllm-ascend/qwen2vl-flickr-lora-language](https://modelscope.cn/models/vllm-ascend/qwen2vl-flickr-lora-language) | MS | hk001, gy001, wlcb001 | master · 2026-12-10 | master · 2026-02-25 | ✅ up to date | timestamp check |
| [vllm-project/qwen2vl-flickr-lora-language](https://huggingface.co/vllm-project/qwen2vl-flickr-lora-language) | HF | hk001 | `e1a40359` | `e1a40359` · 2026-10-30 | ✅ up to date | - |
| [prashanth058/qwen2vl-flickr-lora-tower](https://huggingface.co/prashanth058/qwen2vl-flickr-lora-tower) | HF | hk001, gy001, wlcb001 | `bdf3869e` | `bdf3869e` · 2025-11-13 | ✅ up to date | - |
| [vllm-ascend/qwen2vl-flickr-lora-tower](https://modelscope.cn/models/vllm-ascend/qwen2vl-flickr-lora-tower) | MS | hk001, gy001, wlcb001 | master · 2026-12-10 | master · 2026-02-25 | ✅ up to date | timestamp check |
| [vllm-project/qwen2vl-flickr-lora-tower](https://huggingface.co/vllm-project/qwen2vl-flickr-lora-tower) | HF | hk001 | `314aa76f` | `314aa76f` · 2026-10-30 | ✅ up to date | - |
| [prashanth058/qwen2vl-flickr-lora-tower-connector](https://huggingface.co/prashanth058/qwen2vl-flickr-lora-tower-connector) | HF | hk001, gy001, wlcb001 | `852d920d` | `852d920d` · 2025-11-13 | ✅ up to date | - |
| [vllm-ascend/qwen2vl-flickr-lora-tower-connector](https://modelscope.cn/models/vllm-ascend/qwen2vl-flickr-lora-tower-connector) | MS | hk001, gy001, wlcb001 | master · 2026-12-10 | master · 2026-02-25 | ✅ up to date | timestamp check |
| [vllm-project/qwen2vl-flickr-lora-tower-connector](https://huggingface.co/vllm-project/qwen2vl-flickr-lora-tower-connector) | HF | hk001 | `e5d70776` | `e5d70776` · 2026-10-30 | ✅ up to date | - |
| [Qwen/Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B) | HF | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +3 | `c1899de2` | `c1899de2` · 2025-07-26 | ✅ up to date | - |
| [Qwen/Qwen3-0.6B](https://modelscope.cn/models/Qwen/Qwen3-0.6B) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +2 | master · 2026-12-10 | master · 2025-07-26 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-0.6B](https://modelscope.cn/models/vllm-ascend/Qwen3-0.6B) | MS | hk001, gy001, wlcb001 | master · 2026-01-20 | master · 2025-11-10 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-0.6B-Base](https://huggingface.co/Qwen/Qwen3-0.6B-Base) | HF | hk001 | `da87bfb6` | `da87bfb6` · 2025-07-26 | ✅ up to date | - |
| [Qwen/Qwen3-0.6B-Base](https://modelscope.cn/models/Qwen/Qwen3-0.6B-Base) | MS | gy001 | master · 2025-11-21 | master · 2025-07-26 | ✅ up to date | timestamp check |
| [Jackmin108/Qwen3-0.6B-Meow-LoRA](https://huggingface.co/Jackmin108/Qwen3-0.6B-Meow-LoRA) | HF | hk001, gy001, wlcb001 | `59211b24` | `59211b24` · 2025-12-25 | ✅ up to date | - |
| [inference-optimization/Qwen3-0.6B-W4A16-G128](https://huggingface.co/inference-optimization/Qwen3-0.6B-W4A16-G128) | HF | hk001, gy001, wlcb001 | `57557704` | `57557704` · 2026-01-23 | ✅ up to date | - |
| [vllm-ascend/Qwen3-0.6B-W8A16](https://modelscope.cn/models/vllm-ascend/Qwen3-0.6B-W8A16) | MS | hk001, gy001, wlcb001 | master · 2026-04-23 | master · 2025-11-28 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-0.6B-W8A8](https://modelscope.cn/models/vllm-ascend/Qwen3-0.6B-W8A8) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-11-20 | master · 2025-12-15 | ✅ up to date | timestamp check |
| [Jackmin108/Qwen3-0.6B-Woof-LoRA](https://huggingface.co/Jackmin108/Qwen3-0.6B-Woof-LoRA) | HF | hk001, gy001, wlcb001 | `de7747c2` | `de7747c2` · 2025-12-25 | ✅ up to date | - |
| [Qwen/Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B) | HF | hk001, gy001, wlcb001 | `70d244cc` | `70d244cc` · 2025-07-26 | ✅ up to date | - |
| [Qwen/Qwen3-1.7B](https://modelscope.cn/models/Qwen/Qwen3-1.7B) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2026-12-09 | master · 2025-07-26 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-1.7B-GPTQ-Int8](https://modelscope.cn/models/Qwen/Qwen3-1.7B-GPTQ-Int8) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-12 | master · 2025-05-21 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-1.7B-W4A8-V1](https://modelscope.cn/models/vllm-ascend/Qwen3-1.7B-W4A8-V1) | MS | hk001, gy001, wlcb001 | master · 2026-01-20 | master · 2025-10-09 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-1.7B_eagle3](https://modelscope.cn/models/vllm-ascend/Qwen3-1.7B_eagle3) | MS | hk001, gy001, wlcb001 | master · 2026-05-11 | master · 2026-03-18 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-14B](https://modelscope.cn/models/Qwen/Qwen3-14B) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-03-23 | master · 2025-07-26 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-14B-w8a8sc-310-vllm-tp1](https://modelscope.cn/models/vllm-ascend/Qwen3-14B-w8a8sc-310-vllm-tp1) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2026-07-14 | master · 2026-07-10 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-235B-A22B](https://modelscope.cn/models/Qwen/Qwen3-235B-A22B) | MS | hk001, cn12-001, gy004, gy005, gy003, gy001, wlcb001, sh001 | master · 2026-11-27 | master · 2025-07-26 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-235B-A22B-Instruct-2507](https://modelscope.cn/models/Qwen/Qwen3-235B-A22B-Instruct-2507) | MS | hk001, cn12-001, gy004, gy001, wlcb001 | master · 2026-03-23 | master · 2025-09-17 | ✅ up to date | timestamp check |
| [swift/Qwen3-235B-A22B-Instruct-2507-AWQ](https://modelscope.cn/models/swift/Qwen3-235B-A22B-Instruct-2507-AWQ) | MS | hk001, gy001, wlcb001 | master · 2025-11-27 | master · 2025-07-26 | ✅ up to date | timestamp check |
| [zcgy26/Qwen3-235B-A22B-Instruct-2507-w8a8](https://modelscope.cn/models/zcgy26/Qwen3-235B-A22B-Instruct-2507-w8a8) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-03-26 | master · 2026-01-27 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-235B-A22B-W4A8](https://modelscope.cn/models/vllm-ascend/Qwen3-235B-A22B-W4A8) | MS | hk001, gy001, wlcb001 | master · 2025-12-26 | master · 2025-12-26 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-235B-A22B-W8A8](https://modelscope.cn/models/vllm-ascend/Qwen3-235B-A22B-W8A8) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-09-02 | master · 2025-08-28 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-235B-A22B-w8a8](https://modelscope.cn/models/vllm-ascend/Qwen3-235B-A22B-w8a8) | MS | hk001, gy005, gy003, gy001, wlcb001, sh001 | master · 2026-09-29 | master · 2025-08-28 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-235B-A22B-w8a8-mxfp8](https://modelscope.cn/models/vllm-ascend/Qwen3-235B-A22B-w8a8-mxfp8) | MS | sh001 | master · 2026-10-26 | master · 2026-10-26 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-30B-A3B](https://huggingface.co/Qwen/Qwen3-30B-A3B) | HF | hk001, gy001, wlcb001 | `ad44e777` | `ad44e777` · 2025-07-26 | ✅ up to date | - |
| [Qwen/Qwen3-30B-A3B](https://modelscope.cn/models/Qwen/Qwen3-30B-A3B) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +2 | master · 2026-12-10 | master · 2025-07-26 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-30B-A3B-Base](https://huggingface.co/Qwen/Qwen3-30B-A3B-Base) | HF | hk001 | `1b75feb7` | `1b75feb7` · 2025-07-26 | ✅ up to date | - |
| [Qwen/Qwen3-30B-A3B-GGUF](https://modelscope.cn/models/Qwen/Qwen3-30B-A3B-GGUF) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-12 | master · 2025-05-21 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-30B-A3B-GPTQ-Int4](https://modelscope.cn/models/Qwen/Qwen3-30B-A3B-GPTQ-Int4) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-29 | master · 2025-05-21 | ✅ up to date | timestamp check |
| [billy800/Qwen3-30B-A3B-Instruct-2507-AWQ](https://modelscope.cn/models/billy800/Qwen3-30B-A3B-Instruct-2507-AWQ) | MS | hk001, gy001, wlcb001 | master · 2025-12-02 | master · 2025-08-06 | ✅ up to date | timestamp check |
| [Intel/Qwen3-30B-A3B-Instruct-2507-int4-AutoRound](https://modelscope.cn/models/Intel/Qwen3-30B-A3B-Instruct-2507-int4-AutoRound) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-29 | master · 2025-09-17 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-30B-A3B-Instruct-2507-quantized.w4a8](https://modelscope.cn/models/vllm-ascend/Qwen3-30B-A3B-Instruct-2507-quantized.w4a8) | MS | cn12-001, gy005, gy003 | master · 2026-07-30 | master · 2026-01-27 | ✅ up to date | timestamp check |
| [EngineeringTalus/Qwen3-30B-A3B-Instruct-2507-theo-style-lora](https://huggingface.co/EngineeringTalus/Qwen3-30B-A3B-Instruct-2507-theo-style-lora) | HF | cn12-001, mind3, aiframe, gy004, gy005, gy003 | `1ea711ce` | `1ea711ce` · 2025-09-17 | ✅ up to date | - |
| [vllm-ascend/Qwen3-30B-A3B-Puring](https://modelscope.cn/models/vllm-ascend/Qwen3-30B-A3B-Puring) | MS | hk001, gy001, wlcb001 | master · 2025-08-12 | master · 2025-06-27 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-30B-A3B-quantized.w4a8](https://modelscope.cn/models/vllm-ascend/Qwen3-30B-A3B-quantized.w4a8) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-09-01 | master · 2026-08-06 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-30B-A3B-Thinking-2507](https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507) | HF | hk001 | `144afc2f` | `144afc2f` · 2025-08-17 | ✅ up to date | - |
| [vllm-ascend/Qwen3-30B-A3B-vwn-eagle-model](https://modelscope.cn/models/vllm-ascend/Qwen3-30B-A3B-vwn-eagle-model) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-08-25 | master · 2026-06-11 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-30B-A3B-W8A8](https://modelscope.cn/models/vllm-ascend/Qwen3-30B-A3B-W8A8) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-12-03 | master · 2025-08-01 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-30B-A3B-W8A8-QuaRot](https://modelscope.cn/models/vllm-ascend/Qwen3-30B-A3B-W8A8-QuaRot) | MS | cn12-001, mind3, aiframe, gy005, gy003 | master · 2026-09-01 | master · 2026-03-11 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-32B](https://huggingface.co/Qwen/Qwen3-32B) | HF | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | `9216db57` | `9216db57` · 2025-07-26 | ✅ up to date | - |
| [Qwen/Qwen3-32B](https://modelscope.cn/models/Qwen/Qwen3-32B) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +2 | master · 2026-10-09 | master · 2025-07-26 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-32B-AWQ](https://modelscope.cn/models/Qwen/Qwen3-32B-AWQ) | MS | gy001 | master · 2025-12-02 | master · 2025-05-21 | ✅ up to date | timestamp check |
| [RedHatAI/Qwen3-32B-speculator.eagle3](https://huggingface.co/RedHatAI/Qwen3-32B-speculator.eagle3) | HF | hk001 | `dc84fe7f` | `dc84fe7f` · 2026-04-08 | ✅ up to date | - |
| [vllm-ascend/Qwen3-32B-W4A4](https://modelscope.cn/models/vllm-ascend/Qwen3-32B-W4A4) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-10-31 | master · 2025-11-06 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-32B-W8A8](https://modelscope.cn/models/vllm-ascend/Qwen3-32B-W8A8) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-09-01 | master · 2025-10-13 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-32B-w8a8](https://modelscope.cn/models/vllm-ascend/Qwen3-32B-w8a8) | MS | sh001 | master · 2026-09-29 | master · 2025-10-13 | ✅ up to date | timestamp check |
| [aleoyang/Qwen3-32B-w8a8-MindIE](https://modelscope.cn/models/aleoyang/Qwen3-32B-w8a8-MindIE) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-31 | master · 2025-05-15 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-32B-w8a8-mxfp8](https://modelscope.cn/models/vllm-ascend/Qwen3-32B-w8a8-mxfp8) | MS | sh001 | master · 2026-10-27 | master · 2026-10-27 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-32B-W8A8-QuaRot](https://modelscope.cn/models/vllm-ascend/Qwen3-32B-W8A8-QuaRot) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-09-29 | master · 2026-03-11 | ✅ up to date | timestamp check |
| [Eco-Tech/Qwen3-32B-w8a8c8](https://modelscope.cn/models/Eco-Tech/Qwen3-32B-w8a8c8) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-09-01 | master · 2026-03-24 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-32B-w8a8sc-310-vllm-tp4](https://modelscope.cn/models/vllm-ascend/Qwen3-32B-w8a8sc-310-vllm-tp4) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2026-07-14 | master · 2026-07-10 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B) | HF | hk001, gy004, gy001, wlcb001 | `1cfa9a72` | `1cfa9a72` · 2025-07-26 | ✅ up to date | - |
| [Qwen/Qwen3-4B](https://modelscope.cn/models/Qwen/Qwen3-4B) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-11-19 | master · 2025-07-26 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-4B-FP8](https://huggingface.co/Qwen/Qwen3-4B-FP8) | HF | hk001 | `96b30dc1` | `96b30dc1` · 2025-07-26 | ✅ up to date | - |
| [Qwen/Qwen3-4B-GGUF](https://modelscope.cn/models/Qwen/Qwen3-4B-GGUF) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-12 | master · 2025-05-21 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) | HF | hk001, gy001, wlcb001 | `cdbee75f` | `cdbee75f` · 2025-09-17 | ✅ up to date | - |
| [Qwen/Qwen3-4B-Instruct-2507](https://modelscope.cn/models/Qwen/Qwen3-4B-Instruct-2507) | MS | cn12-001, mind3, aiframe | master · 2026-09-16 | master · 2025-09-17 | ✅ up to date | timestamp check |
| [nissenj/Qwen3-4B-lora-v2](https://huggingface.co/nissenj/Qwen3-4B-lora-v2) | HF | cn12-001, mind3, aiframe | `38ad7c4e` | `38ad7c4e` · 2025-05-05 | ✅ up to date | - |
| [TanXS/Qwen3-4B-LoRA-ZH-WebNovelty-v0.0](https://huggingface.co/TanXS/Qwen3-4B-LoRA-ZH-WebNovelty-v0.0) | HF | mind3, aiframe | `b55efbbb` | `b55efbbb` · 2025-05-16 | ✅ up to date | - |
| [Qwen/Qwen3-4B-Thinking-2507](https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507) | HF | hk001, gy001, wlcb001 | `768f209d` | `768f209d` · 2025-08-06 | ✅ up to date | - |
| [EpochEcho/qwen3-4b-vl-lora-vision-connector](https://huggingface.co/EpochEcho/qwen3-4b-vl-lora-vision-connector) | HF | hk001, gy001, wlcb001 | `32e223fc` | `32e223fc` · 2025-12-26 | ✅ up to date | - |
| [vllm-ascend/qwen3-4b-vl-lora-vision-connector](https://modelscope.cn/models/vllm-ascend/qwen3-4b-vl-lora-vision-connector) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2026-12-10 | master · 2026-02-25 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B) | HF | hk001, aiframe, gy001, wlcb001 | `b968826d` | `b968826d` · 2025-07-26 | ✅ up to date | - |
| [Qwen/Qwen3-8B](https://modelscope.cn/models/Qwen/Qwen3-8B) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +2 | master · 2026-12-10 | master · 2025-07-26 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-8b](https://modelscope.cn/models/Qwen/Qwen3-8b) | MS | hk001, gy001, wlcb001 | master · 2026-03-20 | master · 2025-07-26 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-8B-Base](https://modelscope.cn/models/Qwen/Qwen3-8B-Base) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001 | master · 2026-12-04 | master · 2025-05-21 | ✅ up to date | timestamp check |
| [z-lab/Qwen3-8B-DFlash-b16](https://modelscope.cn/models/z-lab/Qwen3-8B-DFlash-b16) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy001, wlcb001, sh001 | master · 2026-11-24 | master · 2026-04-08 | ✅ up to date | timestamp check |
| [z-lab/Qwen3-8B-DFlash-b16](https://huggingface.co/z-lab/Qwen3-8B-DFlash-b16) | HF | aiframe, gy001, wlcb001 | `9b41424b` | `9b41424b` · 2026-04-07 | ✅ up to date | - |
| [vllm/Qwen3-8B-fp-w8g128x128-for-ut](https://huggingface.co/vllm/Qwen3-8B-fp-w8g128x128-for-ut) | HF | hk001, wlcb001 | `23a72a05` | `23a72a05` · 2026-10-30 | ✅ up to date | - |
| [Intel/Qwen3-8B-int4-AutoRound](https://modelscope.cn/models/Intel/Qwen3-8B-int4-AutoRound) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-29 | master · 2025-09-16 | ✅ up to date | timestamp check |
| [vllm/Qwen3-8B-MXFP8-AR](https://huggingface.co/vllm/Qwen3-8B-MXFP8-AR) | HF | hk001, wlcb001 | `e79c2a6f` | `e79c2a6f` · 2026-10-30 | ✅ up to date | - |
| [vllm-ascend/Qwen3-8B-W4A8](https://modelscope.cn/models/vllm-ascend/Qwen3-8B-W4A8) | MS | hk001, gy001, wlcb001 | master · 2025-12-30 | master · 2025-06-19 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-8B-W8A8](https://modelscope.cn/models/vllm-ascend/Qwen3-8B-W8A8) | MS | hk001, cn12-001, gy005, gy003, gy001, wlcb001, sh001 | master · 2026-12-10 | master · 2025-06-05 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-8B-w8a8sc-310-vllm-tp1](https://modelscope.cn/models/vllm-ascend/Qwen3-8B-w8a8sc-310-vllm-tp1) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2026-07-14 | master · 2026-07-10 | ✅ up to date | timestamp check |
| [AngelSlim/Qwen3-8B_eagle3](https://huggingface.co/AngelSlim/Qwen3-8B_eagle3) | HF | hk001, aiframe, gy001, wlcb001 | `9629dfce` | `9629dfce` · 2026-01-13 | ✅ up to date | - |
| [AngelSlim/Qwen3-8B_eagle3](https://modelscope.cn/models/AngelSlim/Qwen3-8B_eagle3) | MS | mind3, aiframe | master · 2026-08-31 | master · 2026-07-18 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-a3B_eagle3](https://modelscope.cn/models/vllm-ascend/Qwen3-a3B_eagle3) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-09-03 | master · 2026-01-23 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-ASR-0.6B](https://huggingface.co/Qwen/Qwen3-ASR-0.6B) | HF | hk001 | `5eb14417` | `5eb14417` · 2026-01-30 | ✅ up to date | - |
| [Qwen/Qwen3-ASR-0.6B](https://modelscope.cn/models/Qwen/Qwen3-ASR-0.6B) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-12 | master · 2026-01-30 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-ASR-1.7B](https://modelscope.cn/models/Qwen/Qwen3-ASR-1.7B) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001 | master · 2026-09-12 | master · 2026-01-30 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-ASR-1.7B](https://huggingface.co/Qwen/Qwen3-ASR-1.7B) | HF | gy005, gy003 | `7278e1e7` | `7278e1e7` · 2026-01-30 | ✅ up to date | - |
| [Qwen/Qwen3-Coder-30B-A3B-Instruct-FP8](https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct-FP8) | HF | hk001, gy001, wlcb001 | `dcaee4d4` | `dcaee4d4` · 2025-12-03 | ✅ up to date | - |
| [amazon/Qwen3-Coder-30B-A3B-Instruct-P-EAGLE](https://modelscope.cn/models/amazon/Qwen3-Coder-30B-A3B-Instruct-P-EAGLE) | MS | cn12-001, mind3, aiframe, gy005, gy003 | master · 2026-09-01 | master · 2026-02-20 | ✅ up to date | timestamp check |
| [Eco-Tech/Qwen3-Coder-30B-A3B-Instruct-w8a8](https://modelscope.cn/models/Eco-Tech/Qwen3-Coder-30B-A3B-Instruct-w8a8) | MS | cn12-001, mind3, aiframe | master · 2026-11-19 | master · 2026-02-05 | ✅ up to date | timestamp check |
| [Eco-Tech/Qwen3-Coder-480B-A35B-Instruct-w8a8-QuaRot](https://modelscope.cn/models/Eco-Tech/Qwen3-Coder-480B-A35B-Instruct-w8a8-QuaRot) | MS | mind3, aiframe | master · 2026-11-16 | master · 2026-04-29 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) | HF | hk001, gy001, wlcb001 | `97b0c614` | `97b0c614` · 2026-04-20 | ✅ up to date | - |
| [Qwen/Qwen3-Embedding-0.6B](https://modelscope.cn/models/Qwen/Qwen3-Embedding-0.6B) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-12-10 | master · 2026-08-07 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-Embedding-8B](https://modelscope.cn/models/Qwen/Qwen3-Embedding-8B) | MS | cn12-001, gy004, gy005, gy003, gy001 | master · 2025-12-18 | master · 2025-07-07 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-ForcedAligner-0.6B](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B) | HF | hk001, gy001, wlcb001 | `c7cbfc20` | `c7cbfc20` · 2026-01-30 | ✅ up to date | - |
| [jeeejeee/qwen3-moe-text2sql-spider](https://huggingface.co/jeeejeee/qwen3-moe-text2sql-spider) | HF | hk001, gy001, wlcb001 | `9050939c` | `9050939c` · 2025-10-14 | ✅ up to date | - |
| [vllm-ascend/qwen3-moe-text2sql-spider](https://modelscope.cn/models/vllm-ascend/qwen3-moe-text2sql-spider) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-12-10 | master · 2026-01-22 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-Next-80B-A3B-Instruct](https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct) | HF | hk001, gy005, gy003 | `9c7f2fbe` | `9c7f2fbe` · 2025-09-17 | ✅ up to date | - |
| [Qwen/Qwen3-Next-80B-A3B-Instruct](https://modelscope.cn/models/Qwen/Qwen3-Next-80B-A3B-Instruct) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-12-10 | master · 2025-09-17 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-Next-80B-A3B-Instruct-W8A8-Pruning](https://modelscope.cn/models/vllm-ascend/Qwen3-Next-80B-A3B-Instruct-W8A8-Pruning) | MS | hk001, gy001, wlcb001 | master · 2025-12-16 | master · 2025-11-19 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-Next-80B-A3B-Thinking](https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Thinking) | HF | hk001 | `e502dd41` | `e502dd41` · 2025-09-15 | ✅ up to date | - |
| [tiny-random/qwen3-next-moe](https://huggingface.co/tiny-random/qwen3-next-moe) | HF | hk001 | `fab38e08` | `fab38e08` · 2025-09-12 | ✅ up to date | - |
| [Qwen/Qwen3-Omni-30B-A3B-Instruct](https://modelscope.cn/models/Qwen/Qwen3-Omni-30B-A3B-Instruct) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-12-10 | master · 2025-09-23 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-Omni-30B-A3B-Instruct](https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct) | HF | cn12-001, mind3, aiframe, sh001 | `26291f79` | `26291f79` · 2025-09-22 | ✅ up to date | - |
| [Intel/Qwen3-Omni-30B-A3B-Instruct-int4-AutoRound](https://huggingface.co/Intel/Qwen3-Omni-30B-A3B-Instruct-int4-AutoRound) | HF | gy005, gy003 | `c3ef7bbf` | `c3ef7bbf` · 2026-04-16 | ✅ up to date | - |
| [Qwen/Qwen3-Omni-30B-A3B-Thinking](https://modelscope.cn/models/Qwen/Qwen3-Omni-30B-A3B-Thinking) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-11 | master · 2025-09-22 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-Reranker-0.6B](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B) | HF | hk001, gy001, wlcb001 | `e61197ed` | `e61197ed` · 2026-04-16 | ✅ up to date | - |
| [tomaarsen/Qwen3-Reranker-0.6B-seq-cls](https://huggingface.co/tomaarsen/Qwen3-Reranker-0.6B-seq-cls) | HF | hk001, gy001, wlcb001 | `6a5829f5` | `6a5829f5` · 2025-07-10 | ✅ up to date | - |
| [vllm-project/Qwen3-Reranker-0.6B-seq-cls](https://huggingface.co/vllm-project/Qwen3-Reranker-0.6B-seq-cls) | HF | hk001 | `ff9a3b54` | `ff9a3b54` · 2026-10-30 | ✅ up to date | - |
| [Qwen/Qwen3-Reranker-8B](https://modelscope.cn/models/Qwen/Qwen3-Reranker-8B) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-10-31 | master · 2026-08-07 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice) | HF | gy005, gy003 | `85e237c1` | `85e237c1` · 2026-01-29 | ✅ up to date | - |
| [Qwen/Qwen3-TTS-12Hz-1.7B-Base](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base) | HF | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | `fd4b2543` | `fd4b2543` · 2026-01-23 | ✅ up to date | - |
| [Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice) | HF | hk001, cn12-001, mind3, aiframe, gy001, wlcb001, sh001 | `0c0e3051` | `0c0e3051` · 2026-01-29 | ✅ up to date | - |
| [Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign) | HF | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | `5ecdb673` | `5ecdb673` · 2026-01-29 | ✅ up to date | - |
| [Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign](https://modelscope.cn/models/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign) | MS | gy001 | master · 2026-06-05 | master · 2026-01-29 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-VL-235B-A22B-Instruct](https://modelscope.cn/models/Qwen/Qwen3-VL-235B-A22B-Instruct) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001 | master · 2026-11-16 | master · 2025-11-26 | ✅ up to date | timestamp check |
| [QuantTrio/Qwen3-VL-235B-A22B-Instruct-AWQ](https://modelscope.cn/models/QuantTrio/Qwen3-VL-235B-A22B-Instruct-AWQ) | MS | gy001 | master · 2025-11-20 | master · 2025-10-08 | ✅ up to date | timestamp check |
| [tclf90/Qwen3-VL-235B-A22B-Instruct-AWQ](https://modelscope.cn/models/tclf90/Qwen3-VL-235B-A22B-Instruct-AWQ) | MS | hk001, gy001, wlcb001 | master · 2025-11-25 | master · 2025-10-08 | ✅ up to date | timestamp check |
| [Eco-Tech/Qwen3-VL-235B-A22B-Instruct-w8a8-QuaRot](https://modelscope.cn/models/Eco-Tech/Qwen3-VL-235B-A22B-Instruct-w8a8-QuaRot) | MS | cn12-001, mind3, aiframe, gy005, gy003 | master · 2026-09-03 | master · 2025-12-11 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-VL-2B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct) | HF | hk001, gy001, wlcb001 | `89644892` | `89644892` · 2025-10-23 | ✅ up to date | - |
| [Qwen/Qwen3-VL-2B-Instruct](https://modelscope.cn/models/Qwen/Qwen3-VL-2B-Instruct) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001 | master · 2026-12-04 | master · 2025-10-23 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-VL-2B-Thinking](https://huggingface.co/Qwen/Qwen3-VL-2B-Thinking) | HF | cn12-001, gy004, gy005, gy003 | `33e0ad94` | `33e0ad94` · 2025-10-20 | ✅ up to date | - |
| [Qwen/Qwen3-VL-30B-A3B-Instruct](https://modelscope.cn/models/Qwen/Qwen3-VL-30B-A3B-Instruct) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-12-10 | master · 2025-11-26 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-VL-30B-A3B-Thinking](https://modelscope.cn/models/Qwen/Qwen3-VL-30B-A3B-Thinking) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-29 | master · 2025-11-26 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-VL-32B-Instruct](https://modelscope.cn/models/Qwen/Qwen3-VL-32B-Instruct) | MS | cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-11-17 | master · 2025-10-22 | ✅ up to date | timestamp check |
| [Eco-Tech/Qwen3-VL-32B-Instruct-w8a8-QuaRot](https://modelscope.cn/models/Eco-Tech/Qwen3-VL-32B-Instruct-w8a8-QuaRot) | MS | hk001, gy001, wlcb001 | master · 2026-04-03 | master · 2026-03-09 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-VL-4B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct) | HF | hk001, gy001, wlcb001 | `ebb281ec` | `ebb281ec` · 2025-10-15 | ✅ up to date | - |
| [MNN/Qwen3-VL-8B-Instruct-Eagle3](https://modelscope.cn/models/MNN/Qwen3-VL-8B-Instruct-Eagle3) | MS | sh001 | master · 2026-09-29 | master · 2025-11-14 | ✅ up to date | timestamp check |
| [taobao-mnn/Qwen3-VL-8B-Instruct-Eagle3](https://huggingface.co/taobao-mnn/Qwen3-VL-8B-Instruct-Eagle3) | HF | mind3, aiframe | `6aa70d2e` | `6aa70d2e` · 2025-11-14 | ✅ up to date | - |
| [vllm-ascend/Qwen3-VL-8B-Instruct-W8A8](https://modelscope.cn/models/vllm-ascend/Qwen3-VL-8B-Instruct-W8A8) | MS | hk001, gy001, wlcb001 | master · 2026-12-10 | master · 2026-03-17 | ✅ up to date | timestamp check |
| [vllm-ascend/Qwen3-VL-8B-Instruct-w8a8sc-310-vllm-tp1](https://modelscope.cn/models/vllm-ascend/Qwen3-VL-8B-Instruct-w8a8sc-310-vllm-tp1) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2026-09-09 | master · 2026-09-07 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-VL-8B-Thinking](https://modelscope.cn/models/Qwen/Qwen3-VL-8B-Thinking) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-29 | master · 2026-03-02 | ✅ up to date | timestamp check |
| [Qwen/Qwen3-VL-Reranker-2B](https://huggingface.co/Qwen/Qwen3-VL-Reranker-2B) | HF | hk001, gy001, wlcb001 | `4bd860ac` | `4bd860ac` · 2026-04-16 | ✅ up to date | - |
| [Qwen/Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B) | HF | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | `2fc06364` | `2fc06364` · 2026-03-02 | ✅ up to date | - |
| [Qwen/Qwen3.5-0.8B-Base](https://huggingface.co/Qwen/Qwen3.5-0.8B-Base) | HF | hk001 | `dc7cdfe2` | `dc7cdfe2` · 2026-04-23 | ✅ up to date | - |
| [Qwen/Qwen3.5-122B-A10B](https://modelscope.cn/models/Qwen/Qwen3.5-122B-A10B) | MS | gy004, gy005, gy003 | master · 2026-11-12 | master · 2026-04-24 | ✅ up to date | timestamp check |
| [Qwen/Qwen3.5-2B](https://modelscope.cn/models/Qwen/Qwen3.5-2B) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-12-09 | master · 2026-07-18 | ✅ up to date | timestamp check |
| [Qwen/Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B) | HF | cn12-001, mind3, aiframe | `15852e8c` | `15852e8c` · 2026-03-02 | ✅ up to date | - |
| [Eco-Tech/Qwen3.5-35B-A3B-FP8-dynamic](https://modelscope.cn/models/Eco-Tech/Qwen3.5-35B-A3B-FP8-dynamic) | MS | sh001 | master · 2026-12-10 | master · 2026-12-10 | ✅ up to date | timestamp check |
| [Qwen/Qwen3.5-397B-A17B](https://huggingface.co/Qwen/Qwen3.5-397B-A17B) | HF | hk001, gy001, wlcb001 | `84726181` | `84726181` · 2026-04-24 | ✅ up to date | - |
| [Qwen/Qwen3.5-397B-A17B](https://modelscope.cn/models/Qwen/Qwen3.5-397B-A17B) | MS | sh001 | master · 2026-09-28 | master · 2026-04-24 | ✅ up to date | timestamp check |
| [Eco-Tech/Qwen3.5-397B-A17B-w4a4-mxfp4](https://modelscope.cn/models/Eco-Tech/Qwen3.5-397B-A17B-w4a4-mxfp4) | MS | sh001 | master · 2026-09-29 | master · 2026-08-14 | ✅ up to date | timestamp check |
| [Eco-Tech/Qwen3.5-397B-A17B-w4a8-mtp](https://modelscope.cn/models/Eco-Tech/Qwen3.5-397B-A17B-w4a8-mtp) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +1 | master · 2026-07-30 | master · 2026-03-26 | ✅ up to date | timestamp check |
| [Eco-Tech/Qwen3.5-397B-A17B-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3.5-397B-A17B-w8a8-mxfp8) | MS | sh001 | master · 2026-09-26 | master · 2026-08-15 | ✅ up to date | timestamp check |
| [Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B) | HF | hk001, cn12-001, mind3, gy001, wlcb001 | `851bf6e8` | `851bf6e8` · 2026-03-02 | ✅ up to date | - |
| [Qwen/Qwen3.5-4B](https://modelscope.cn/models/Qwen/Qwen3.5-4B) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, +2 | master · 2026-12-10 | master · 2026-07-18 | ✅ up to date | timestamp check |
| [jamezoon/qwen3.5-4b-mcat-lora](https://huggingface.co/jamezoon/qwen3.5-4b-mcat-lora) | HF | mind3, aiframe | `4c0fb0ae` | `4c0fb0ae` · 2026-04-06 | ✅ up to date | - |
| [Aswinkv07/qwen3.5-4b-neo4j-text2cypher-lora](https://huggingface.co/Aswinkv07/qwen3.5-4b-neo4j-text2cypher-lora) | HF | mind3, gy004, gy005, gy003 | `83f90020` | `83f90020` · 2026-07-14 | ✅ up to date | - |
| [Qwen/Qwen3.5-9B](https://modelscope.cn/models/Qwen/Qwen3.5-9B) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003, wlcb001 | master · 2026-11-23 | master · 2026-07-18 | ✅ up to date | timestamp check |
| [leslie1776/Qwen3.5-9B-Eagle3-ShareGPTocal-di](https://modelscope.cn/models/leslie1776/Qwen3.5-9B-Eagle3-ShareGPTocal-di) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-11-20 | master · 2026-09-15 | ✅ up to date | timestamp check |
| [hotdogs/qwen3.6-27b-cybersecurity-lora](https://huggingface.co/hotdogs/qwen3.6-27b-cybersecurity-lora) | HF | cn12-001, mind3, aiframe | `55584f62` | `55584f62` · 2026-07-05 | ✅ up to date | - |
| [z-lab/Qwen3.6-27B-DFlash](https://modelscope.cn/models/z-lab/Qwen3.6-27B-DFlash) | MS | sh001 | master · 2026-11-03 | master · 2026-04-27 | ✅ up to date | timestamp check |
| [rainney/Qwen3.6-27B-DSpark](https://modelscope.cn/models/rainney/Qwen3.6-27B-DSpark) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003, sh001 | master · 2026-11-20 | master · 2026-09-20 | ✅ up to date | timestamp check |
| [Ex0bit/Qwen3.6-27B-PRISM-EAGLE3](https://modelscope.cn/models/Ex0bit/Qwen3.6-27B-PRISM-EAGLE3) | MS | cn12-001, mind3, aiframe, gy005, gy003, sh001 | master · 2026-12-07 | master · 2026-05-20 | ✅ up to date | timestamp check |
| [Eco-Tech/Qwen3.6-27B-W8A8-310P](https://modelscope.cn/models/Eco-Tech/Qwen3.6-27B-W8A8-310P) | MS | cn12-001, gy005, gy003 | master · 2026-11-20 | master · 2026-08-26 | ✅ up to date | timestamp check |
| [Eco-Tech/Qwen3.6-27B-w8a8c8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3.6-27B-w8a8c8-mxfp8) | MS | sh001 | master · 2026-12-10 | master · 2026-10-26 | ✅ up to date | timestamp check |
| [z-lab/Qwen3.6-35B-A3B-DFlash](https://modelscope.cn/models/z-lab/Qwen3.6-35B-A3B-DFlash) | MS | mind3, aiframe, gy005, gy003 | master · 2026-09-08 | master · 2026-06-21 | ✅ up to date | timestamp check |
| [RedHatAI/Qwen3.6-35B-A3B-speculator.dspark](https://huggingface.co/RedHatAI/Qwen3.6-35B-A3B-speculator.dspark) | HF | hk001, cn12-001, gy005, gy003, gy001, wlcb001 | `53814b23` | `53814b23` · 2026-08-05 | ✅ up to date | - |
| [RedHatAI/Qwen3.6-35B-A3B-speculator.dspark](https://modelscope.cn/models/RedHatAI/Qwen3.6-35B-A3B-speculator.dspark) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | master · 2026-12-10 | master · 2026-08-06 | ✅ up to date | timestamp check |
| [Eco-Tech/Qwen3.6-35B-A3B-w4a8-mxfp](https://modelscope.cn/models/Eco-Tech/Qwen3.6-35B-A3B-w4a8-mxfp) | MS | sh001 | master · 2026-10-29 | master · 2026-10-26 | ✅ up to date | timestamp check |
| [Eco-Tech/Qwen3.6-35B-A3B-w8a8](https://modelscope.cn/models/Eco-Tech/Qwen3.6-35B-A3B-w8a8) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-12-02 | master · 2026-04-17 | ✅ up to date | timestamp check |
| [Eco-Tech/Qwen3.6-35B-A3B-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3.6-35B-A3B-w8a8-mxfp8) | MS | cn12-001, mind3, aiframe, gy005, gy003, sh001 | master · 2026-11-20 | master · 2026-08-29 | ✅ up to date | timestamp check |
| [Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) | HF | gy005, gy003 | `37561816` | `37561816` · 2026-11-07 | ✅ up to date | - |
| [z-lab/Qwen3.8-27B-DFlash2](https://modelscope.cn/models/z-lab/Qwen3.8-27B-DFlash2) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-10-15 | master · 2026-08-19 | ✅ up to date | timestamp check |
| [tencent-community/Qwen3.8-27B-DSpine-b16](https://modelscope.cn/models/tencent-community/Qwen3.8-27B-DSpine-b16) | MS | cn12-001, mind3, aiframe | master · 2026-12-03 | master · 2026-11-15 | ✅ up to date | timestamp check |
| [niannianxu/Qwen3.8-27B-LiLiCorr-block8-epoch0](https://modelscope.cn/models/niannianxu/Qwen3.8-27B-LiLiCorr-block8-epoch0) | MS | hk001, cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-12-10 | master · 2026-10-29 | ✅ up to date | timestamp check |
| [nvidia/Qwen3.8-27B-NVFP4](https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4) | HF | hk001 | `482ca0f3` | `482ca0f3` · 2026-09-17 | ✅ up to date | - |
| [Eco-Tech/Qwen3.8-27B-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3.8-27B-w8a8-mxfp8) | MS | sh001 | master · 2026-12-02 | master · 2026-08-21 | ✅ up to date | timestamp check |
| [Qwen/Qwen3.8-Flash-Next](https://modelscope.cn/models/Qwen/Qwen3.8-Flash-Next) | MS | cn12-001, mind3, aiframe | master · 2026-12-10 | master · 2026-11-07 | ✅ up to date | timestamp check |
| [Eco-Tech/Qwen3.8-Flash-Next-w4a8](https://modelscope.cn/models/Eco-Tech/Qwen3.8-Flash-Next-w4a8) | MS | cn12-001, mind3, aiframe | master · 2026-12-01 | master · 2026-12-01 | ✅ up to date | timestamp check |
| [Eco-Tech/Qwen3.8-Flash-Next-w4a8-mxfp](https://modelscope.cn/models/Eco-Tech/Qwen3.8-Flash-Next-w4a8-mxfp) | MS | sh001 | master · 2026-12-01 | master · 2026-12-01 | ✅ up to date | timestamp check |
| [Eco-Tech/Qwen3.8-Flash-Next-w8a8-mxfp8-mtp](https://modelscope.cn/models/Eco-Tech/Qwen3.8-Flash-Next-w8a8-mxfp8-mtp) | MS | sh001 | master · 2026-11-02 | master · 2026-09-11 | ✅ up to date | timestamp check |
| [vllm/qwen35-4b-all-linear-pokemon-lora](https://huggingface.co/vllm/qwen35-4b-all-linear-pokemon-lora) | HF | hk001, wlcb001 | `b4fe291d` | `b4fe291d` · 2026-10-30 | ✅ up to date | - |
| [vllm/qwen35-4b-text-only-sql-lora](https://huggingface.co/vllm/qwen35-4b-text-only-sql-lora) | HF | hk001, wlcb001 | `321f1cd5` | `321f1cd5` · 2026-10-30 | ✅ up to date | - |
| [vllm-ascend/qwen35-4b-text-only-sql-lora](https://modelscope.cn/models/vllm-ascend/qwen35-4b-text-only-sql-lora) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | master · 2026-12-10 | master · 2026-05-09 | ✅ up to date | timestamp check |
| [vllm/qwen36-35ba3b-2d-weights-poken-lora](https://huggingface.co/vllm/qwen36-35ba3b-2d-weights-poken-lora) | HF | hk001, wlcb001 | `4c5c111b` | `4c5c111b` · 2026-10-30 | ✅ up to date | - |
| [vllm-ascend/qwen36-35ba3b-2d-weights-poken-lora](https://modelscope.cn/models/vllm-ascend/qwen36-35ba3b-2d-weights-poken-lora) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-09-23 | master · 2026-08-10 | ✅ up to date | timestamp check |
| [vllm/qwen36-35ba3b-moe-all-linear-poken-lora](https://huggingface.co/vllm/qwen36-35ba3b-moe-all-linear-poken-lora) | HF | hk001, wlcb001 | `79364717` | `79364717` · 2026-10-30 | ✅ up to date | - |
| [vllm-ascend/qwen36-35ba3b-moe-all-linear-poken-lora](https://modelscope.cn/models/vllm-ascend/qwen36-35ba3b-moe-all-linear-poken-lora) | MS | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001 | master · 2026-09-23 | master · 2026-08-10 | ✅ up to date | timestamp check |
| [Tengyunw/qwen3_30b_moe_eagle3](https://huggingface.co/Tengyunw/qwen3_30b_moe_eagle3) | HF | gy004, gy005, gy003 | `8e921090` | `8e921090` · 2025-11-05 | ✅ up to date | - |
| [slanyer/Qwen3_32B_INT8](https://modelscope.cn/models/slanyer/Qwen3_32B_INT8) | MS | cn12-001 | master · 2025-12-13 | master · 2025-08-22 | ✅ up to date | timestamp check |
| [vllm/Qwen3Guard-NewZealand-Classification-0.6B](https://huggingface.co/vllm/Qwen3Guard-NewZealand-Classification-0.6B) | HF | wlcb001 | `79019634` | `79019634` · 2026-10-30 | ✅ up to date | - |
| [vllm/Qwen3Guard-StarTrek-Classification-0.6B](https://huggingface.co/vllm/Qwen3Guard-StarTrek-Classification-0.6B) | HF | wlcb001 | `5aacd4e5` | `5aacd4e5` · 2026-10-30 | ✅ up to date | - |
| [riverclouds/qwen_image_random](https://modelscope.cn/models/riverclouds/qwen_image_random) | MS | hk001, gy001, wlcb001 | master · 2026-05-08 | master · 2026-01-09 | ✅ up to date | timestamp check |
| [Qwen/QwQ-32B](https://huggingface.co/Qwen/QwQ-32B) | HF | hk001 | `976055f8` | `976055f8` · 2025-03-11 | ✅ up to date | - |
| [Qwen/QwQ-32B](https://modelscope.cn/models/Qwen/QwQ-32B) | MS | cn12-001, mind3, aiframe, gy005, gy003, gy001 | master · 2026-09-02 | master · 2025-03-11 | ✅ up to date | timestamp check |
| [Qwen/QwQ-32B-AWQ](https://modelscope.cn/models/Qwen/QwQ-32B-AWQ) | MS | gy001 | master · 2025-11-24 | master · 2025-03-11 | ✅ up to date | timestamp check |
| [vllm-ascend/QwQ-32B-W8A8](https://modelscope.cn/models/vllm-ascend/QwQ-32B-W8A8) | MS | hk001, gy001, wlcb001 | master · 2025-12-02 | master · 2025-05-15 | ✅ up to date | timestamp check |
| [vllm-ascend/QwQ-32B-w8a8](https://modelscope.cn/models/vllm-ascend/QwQ-32B-w8a8) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2025-12-02 | master · 2025-05-15 | ✅ up to date | timestamp check |
| [vllm-ascend/QWQ-32B-W8A8](https://modelscope.cn/models/vllm-ascend/QWQ-32B-W8A8) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-09-11 | master · 2025-05-15 | ✅ up to date | timestamp check |
| [RunningHubAI/rh-h3-character-swap-pro4500-lora](https://huggingface.co/RunningHubAI/rh-h3-character-swap-pro4500-lora) | HF | gy005, gy003 | `4dc3b411` | `4dc3b411` · 2026-10-01 | ✅ up to date | - |
| [inclusionAI/Ring-mini-2.0](https://huggingface.co/inclusionAI/Ring-mini-2.0) | HF | hk001 | `e807a1d1` | `e807a1d1` · 2026-09-24 | ✅ up to date | - |
| [FacebookAI/roberta-base](https://huggingface.co/FacebookAI/roberta-base) | HF | hk001, gy001, wlcb001 | `e2da8e2f` | `e2da8e2f` · 2024-02-19 | ✅ up to date | - |
| [prithivMLmods/SD3.5-Large-Turbo-HyperRealistic-LoRA](https://modelscope.cn/models/prithivMLmods/SD3.5-Large-Turbo-HyperRealistic-LoRA) | MS | cn12-001, mind3, aiframe | master · 2026-12-03 | master · 2024-11-26 | ✅ up to date | timestamp check |
| [ByteDance-Seed/Seed-OSS-36B-Instruct](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct) | HF | hk001, gy001, wlcb001 | `497f1dca` | `497f1dca` · 2025-08-26 | ✅ up to date | - |
| [charent/self_cognition_Alice](https://huggingface.co/charent/self_cognition_Alice) | HF | hk001, cn12-001, gy004, gy005, gy003, gy001, wlcb001, sh001 | `e260d821` | `e260d821` · 2025-07-13 | ✅ up to date | - |
| [vllm-ascend/self_cognition_Alice](https://modelscope.cn/models/vllm-ascend/self_cognition_Alice) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2026-01-26 | master · 2025-11-10 | ✅ up to date | timestamp check |
| [vllm-project/self_cognition_Alice](https://huggingface.co/vllm-project/self_cognition_Alice) | HF | hk001, gy001, wlcb001 | `0ac729a5` | `0ac729a5` · 2026-10-30 | ✅ up to date | - |
| [charent/self_cognition_Bob](https://huggingface.co/charent/self_cognition_Bob) | HF | hk001, cn12-001, gy005, gy003, gy001, wlcb001, sh001 | `b752160d` | `b752160d` · 2025-07-13 | ✅ up to date | - |
| [vllm-ascend/self_cognition_Bob](https://modelscope.cn/models/vllm-ascend/self_cognition_Bob) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2026-01-26 | master · 2025-11-10 | ✅ up to date | timestamp check |
| [vllm-project/self_cognition_Bob](https://huggingface.co/vllm-project/self_cognition_Bob) | HF | hk001 | `99c7f116` | `99c7f116` · 2026-10-30 | ✅ up to date | - |
| [nie3e/sentiment-polish-gpt2-small](https://huggingface.co/nie3e/sentiment-polish-gpt2-small) | HF | hk001, gy001, wlcb001 | `0f42779a` | `0f42779a` · 2025-07-22 | ✅ up to date | - |
| [vllm-project/sentiment-polish-gpt2-small](https://huggingface.co/vllm-project/sentiment-polish-gpt2-small) | HF | hk001 | `5f94cfc6` | `5f94cfc6` · 2026-10-30 | ✅ up to date | - |
| [lmsys/sglang-EAGLE-LLaMA3-Instruct-8B](https://modelscope.cn/models/lmsys/sglang-EAGLE-LLaMA3-Instruct-8B) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-31 | master · 2025-11-19 | ✅ up to date | timestamp check |
| [lmsys/sglang-EAGLE3-LLaMA3.1-Instruct-8B](https://modelscope.cn/models/lmsys/sglang-EAGLE3-LLaMA3.1-Instruct-8B) | MS | mind3, aiframe, gy005, gy003 | master · 2026-11-19 | master · 2026-07-16 | ✅ up to date | timestamp check |
| [google/siglip-base-patch16-224](https://huggingface.co/google/siglip-base-patch16-224) | HF | hk001, gy001, wlcb001 | `7fd15f06` | `7fd15f06` · 2024-09-26 | ✅ up to date | - |
| [google/siglip-so400m-patch14-384](https://huggingface.co/google/siglip-so400m-patch14-384) | HF | hk001, cn12-001, gy004, gy005, gy003, gy001, wlcb001 | `9fdffc58` | `9fdffc58` · 2024-09-26 | ✅ up to date | - |
| [google/siglip2-base-patch16-224](https://huggingface.co/google/siglip2-base-patch16-224) | HF | hk001, gy001, wlcb001 | `75de2d55` | `75de2d55` · 2025-02-21 | ✅ up to date | - |
| [google/siglip2-base-patch16-224](https://modelscope.cn/models/google/siglip2-base-patch16-224) | MS | gy001 | master · 2025-12-13 | master · 2025-04-22 | ✅ up to date | timestamp check |
| [google/siglip2-giant-opt-patch16-384](https://huggingface.co/google/siglip2-giant-opt-patch16-384) | HF | hk001, gy001, wlcb001 | `a713301b` | `a713301b` · 2025-02-21 | ✅ up to date | - |
| [vllm/skywork-qwen3-0.6b-reward-lora](https://huggingface.co/vllm/skywork-qwen3-0.6b-reward-lora) | HF | wlcb001 | `6103eebd` | `6103eebd` · 2026-10-30 | ✅ up to date | - |
| [AI-ModelScope/Skywork-Reward-Gemma-2-27B-v0.2](https://modelscope.cn/models/AI-ModelScope/Skywork-Reward-Gemma-2-27B-v0.2) | MS | mind3, aiframe, gy004 | master · 2026-09-11 | master · 2024-12-31 | ✅ up to date | timestamp check |
| [Skywork/Skywork-Reward-Llama-3.1-8B-v0.2](https://huggingface.co/Skywork/Skywork-Reward-Llama-3.1-8B-v0.2) | HF | cn12-001, mind3, aiframe, gy004, gy005, gy003 | `d4117fbf` | `d4117fbf` · 2024-10-25 | ✅ up to date | - |
| [Skywork/Skywork-Reward-V2-Llama-3.2-1B](https://modelscope.cn/models/Skywork/Skywork-Reward-V2-Llama-3.2-1B) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-12-04 | master · 2025-07-07 | ✅ up to date | timestamp check |
| [Skywork/Skywork-Reward-V2-Qwen3-0.6B](https://huggingface.co/Skywork/Skywork-Reward-V2-Qwen3-0.6B) | HF | hk001 | `8c14a4e9` | `8c14a4e9` · 2025-07-06 | ✅ up to date | - |
| [HuggingFaceTB/SmolLM-1.7B](https://modelscope.cn/models/HuggingFaceTB/SmolLM-1.7B) | MS | cn12-001 | master · 2025-12-13 | master · 2024-11-01 | ✅ up to date | timestamp check |
| [jekunz/smollm-135m-lora-fineweb-faroese](https://huggingface.co/jekunz/smollm-135m-lora-fineweb-faroese) | HF | hk001, gy001, wlcb001 | `e55c7de0` | `e55c7de0` · 2025-01-31 | ✅ up to date | - |
| [vllm-project/smollm-135m-lora-fineweb-faroese](https://huggingface.co/vllm-project/smollm-135m-lora-fineweb-faroese) | HF | hk001 | `55cfedf6` | `55cfedf6` · 2026-10-30 | ✅ up to date | - |
| [HuggingFaceTB/SmolLM2-135M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct) | HF | hk001, cn12-001, mind3, aiframe, gy001, wlcb001 | `12fd25f7` | `12fd25f7` · 2025-09-22 | ✅ up to date | - |
| [Snowflake/snowflake-arctic-embed-l-v2.0](https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0) | HF | hk001, gy001, wlcb001 | `ac6544c8` | `ac6544c8` · 2025-07-28 | ✅ up to date | - |
| [Snowflake/snowflake-arctic-embed-m-long](https://huggingface.co/Snowflake/snowflake-arctic-embed-m-long) | HF | hk001, gy001, wlcb001 | `92d97331` | `92d97331` · 2024-12-13 | ✅ up to date | - |
| [Snowflake/snowflake-arctic-embed-m-v1.5](https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v1.5) | HF | hk001, gy001, wlcb001 | `e58a8f75` | `e58a8f75` · 2025-04-24 | ✅ up to date | - |
| [Snowflake/snowflake-arctic-embed-m-v2.0](https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v2.0) | HF | hk001, gy001, wlcb001 | `95c27414` | `95c27414` · 2025-04-24 | ✅ up to date | - |
| [Snowflake/snowflake-arctic-embed-xs](https://huggingface.co/Snowflake/snowflake-arctic-embed-xs) | HF | hk001, gy001, wlcb001 | `d8c86521` | `d8c86521` · 2024-12-13 | ✅ up to date | - |
| [upstage/SOLAR-10.7B-Instruct-v1.0](https://modelscope.cn/models/upstage/SOLAR-10.7B-Instruct-v1.0) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-03-10 | master · 2025-11-18 | ✅ up to date | timestamp check |
| [stabilityai/stable-audio-open-1.0](https://modelscope.cn/models/stabilityai/stable-audio-open-1.0) | MS | gy005, gy003 | master · 2026-05-06 | master · 2025-06-20 | ✅ up to date | timestamp check |
| [stabilityai/stable-diffusion-3-medium-diffusers](https://modelscope.cn/models/stabilityai/stable-diffusion-3-medium-diffusers) | MS | cn12-001, mind3, aiframe | master · 2026-11-23 | master · 2024-12-04 | ✅ up to date | timestamp check |
| [stabilityai/stable-diffusion-3.5-large-turbo](https://modelscope.cn/models/stabilityai/stable-diffusion-3.5-large-turbo) | MS | cn12-001, mind3, aiframe | master · 2026-12-03 | master · 2024-12-06 | ✅ up to date | timestamp check |
| [AI-ModelScope/stable-diffusion-v1-5](https://modelscope.cn/models/AI-ModelScope/stable-diffusion-v1-5) | MS | cn12-001, mind3, aiframe | master · 2026-12-03 | master · 2023-07-03 | ✅ up to date | timestamp check |
| [stable-diffusion-v1-5/stable-diffusion-v1-5](https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5) | HF | cn12-001, mind3, aiframe | `451f4fe1` | `451f4fe1` · 2024-09-07 | ✅ up to date | - |
| [stabilityai/stablelm-2-1_6b](https://modelscope.cn/models/stabilityai/stablelm-2-1_6b) | MS | cn12-001, gy004, gy005, gy003 | master · 2025-12-27 | master · 2024-12-03 | ✅ up to date | timestamp check |
| [Xenova/stablelm-2-1_6b](https://modelscope.cn/models/Xenova/stablelm-2-1_6b) | MS | cn12-001 | master · 2025-12-13 | master · 2024-11-07 | ✅ up to date | timestamp check |
| [bigcode/starcoder2-7b](https://modelscope.cn/models/bigcode/starcoder2-7b) | MS | cn12-001, gy004, gy005, gy003 | master · 2026-03-10 | master · 2025-10-11 | ✅ up to date | timestamp check |
| [moondream/starmie-v1](https://huggingface.co/moondream/starmie-v1) | HF | hk001, gy001, wlcb001 | `35192e10` | `35192e10` · 2025-05-25 | ✅ up to date | - |
| [stepfun-ai/Step-3.5-Flash](https://huggingface.co/stepfun-ai/Step-3.5-Flash) | HF | hk001, gy001, wlcb001 | `ab446a3d` | `ab446a3d` · 2026-03-17 | ✅ up to date | - |
| [stepfun-ai/Step-3.5-Flash](https://modelscope.cn/models/stepfun-ai/Step-3.5-Flash) | MS | mind3, aiframe, sh001 | master · 2026-09-28 | master · 2026-07-10 | ✅ up to date | timestamp check |
| [stepfun-ai/Step-3.7-Flash](https://modelscope.cn/models/stepfun-ai/Step-3.7-Flash) | MS | mind3, aiframe, sh001 | master · 2026-09-28 | master · 2026-06-03 | ✅ up to date | timestamp check |
| [stepfun-ai/Step-5-Preview](https://huggingface.co/stepfun-ai/Step-5-Preview) | HF | hk001 | `364b3b03` | `364b3b03` · 2026-10-15 | ✅ up to date | - |
| [stepfun-ai/Step-5-Preview-BF16](https://modelscope.cn/models/stepfun-ai/Step-5-Preview-BF16) | MS | sh001 | master · 2026-12-10 | master · 2026-12-07 | ✅ up to date | timestamp check |
| [Eco-Tech/Step-5-Preview-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Step-5-Preview-w8a8-mxfp8) | MS | sh001 | master · 2026-12-07 | master · 2026-10-15 | ✅ up to date | timestamp check |
| [stepfun-ai/step3](https://huggingface.co/stepfun-ai/step3) | HF | hk001, gy001, wlcb001 | `e2d67fc9` | `e2d67fc9` · 2026-01-29 | ✅ up to date | - |
| [stepfun-ai/Step3-VL-10B](https://modelscope.cn/models/stepfun-ai/Step3-VL-10B) | MS | cn12-001, mind3, gy004, gy005, gy003 | master · 2026-11-19 | master · 2026-02-04 | ✅ up to date | timestamp check |
| [stepfun-ai/Step3-VL-10B-Base](https://huggingface.co/stepfun-ai/Step3-VL-10B-Base) | HF | hk001 | `b84b55f5` | `b84b55f5` · 2026-01-29 | ✅ up to date | - |
| [sentence-transformers/stsb-roberta-base-v2](https://huggingface.co/sentence-transformers/stsb-roberta-base-v2) | HF | hk001, gy001, wlcb001 | `e912d853` | `e912d853` · 2025-03-06 | ✅ up to date | - |
| [google-t5/t5-base](https://huggingface.co/google-t5/t5-base) | HF | hk001 | `a9723ea7` | `a9723ea7` · 2024-02-14 | ✅ up to date | - |
| [google-t5/t5-small](https://huggingface.co/google-t5/t5-small) | HF | hk001 | `df1b051c` | `df1b051c` · 2023-06-30 | ✅ up to date | - |
| [FLM/Tele-FLM](https://modelscope.cn/models/FLM/Tele-FLM) | MS | gy004, gy005, gy003 | master · 2026-07-07 | master · 2024-05-07 | ✅ up to date | timestamp check |
| [shibing624/text2vec-base-chinese-sentence](https://huggingface.co/shibing624/text2vec-base-chinese-sentence) | HF | hk001, gy001, wlcb001 | `01d763c5` | `01d763c5` · 2024-10-28 | ✅ up to date | - |
| [hf-internal-testing/tiny-clap-htsat-unfused](https://huggingface.co/hf-internal-testing/tiny-clap-htsat-unfused) | HF | hk001 | `3d78bc14` | `3d78bc14` · 2024-12-13 | ✅ up to date | - |
| [hf-internal-testing/tiny-gpt2-with-chatml-template](https://huggingface.co/hf-internal-testing/tiny-gpt2-with-chatml-template) | HF | hk001 | `8769e987` | `8769e987` · 2024-02-09 | ✅ up to date | - |
| [sshleifer/tiny-mbart](https://huggingface.co/sshleifer/tiny-mbart) | HF | hk001 | `9d6b9b3b` | `9d6b9b3b` · 2021-08-26 | ✅ up to date | - |
| [TitanML/tiny-mixtral](https://huggingface.co/TitanML/tiny-mixtral) | HF | hk001, gy001, wlcb001 | `40b934a7` | `40b934a7` · 2024-07-04 | ✅ up to date | - |
| [trl-internal-testing/tiny-Qwen2ForCausalLM-2.5](https://huggingface.co/trl-internal-testing/tiny-Qwen2ForCausalLM-2.5) | HF | hk001 | `edca8277` | `edca8277` · 2026-11-07 | ✅ up to date | - |
| [hmellor/tiny-random-Gemma2ForCausalLM](https://huggingface.co/hmellor/tiny-random-Gemma2ForCausalLM) | HF | hk001, gy001, wlcb001 | `7551e53a` | `7551e53a` · 2025-05-22 | ✅ up to date | - |
| [hf-internal-testing/tiny-random-Gemma3ForCausalLM](https://huggingface.co/hf-internal-testing/tiny-random-Gemma3ForCausalLM) | HF | hk001 | `04b93a1a` | `04b93a1a` · 2025-04-14 | ✅ up to date | - |
| [llamafactory/tiny-random-Llama-3](https://huggingface.co/llamafactory/tiny-random-Llama-3) | HF | hk001, gy001, wlcb001 | `bf2a2e3b` | `bf2a2e3b` · 2025-02-11 | ✅ up to date | - |
| [llamafactory/tiny-random-Llama-3-pissa](https://huggingface.co/llamafactory/tiny-random-Llama-3-pissa) | HF | hk001, gy001, wlcb001 | `f31bc15d` | `f31bc15d` · 2024-11-02 | ✅ up to date | - |
| [hf-internal-testing/tiny-random-LlamaForCausalLM](https://huggingface.co/hf-internal-testing/tiny-random-LlamaForCausalLM) | HF | hk001, sh001 | `9fb19125` | `9fb19125` · 2025-10-31 | ✅ up to date | - |
| [hmellor/tiny-random-LlamaForCausalLM](https://huggingface.co/hmellor/tiny-random-LlamaForCausalLM) | HF | hk001, gy001, wlcb001 | `9408c553` | `9408c553` · 2025-04-29 | ✅ up to date | - |
| [vllm-project/tiny-random-LlamaForCausalLM](https://huggingface.co/vllm-project/tiny-random-LlamaForCausalLM) | HF | hk001 | `9408c553` | `9408c553` · 2025-04-29 | ✅ up to date | - |
| [hf-internal-testing/tiny-random-owlvit-object-detection](https://huggingface.co/hf-internal-testing/tiny-random-owlvit-object-detection) | HF | hk001 | `056a3bcc` | `056a3bcc` · 2022-09-21 | ✅ up to date | - |
| [hf-internal-testing/tiny-random-Qwen2_5OmniForConditionalGeneration](https://huggingface.co/hf-internal-testing/tiny-random-Qwen2_5OmniForConditionalGeneration) | HF | hk001 | `9bc7a812` | `9bc7a812` · 2025-09-15 | ✅ up to date | - |
| [hf-internal-testing/tiny-random-Qwen2VLForConditionalGeneration](https://huggingface.co/hf-internal-testing/tiny-random-Qwen2VLForConditionalGeneration) | HF | hk001 | `2e2ed20b` | `2e2ed20b` · 2025-04-18 | ✅ up to date | - |
| [llamafactory/tiny-random-qwen3](https://huggingface.co/llamafactory/tiny-random-qwen3) | HF | hk001, gy001, wlcb001 | `81d6f5f5` | `81d6f5f5` · 2026-01-11 | ✅ up to date | - |
| [optimum-intel-internal-testing/tiny-random-qwen3-tts](https://huggingface.co/optimum-intel-internal-testing/tiny-random-qwen3-tts) | HF | gy001 | `6374d605` | `6374d605` · 2026-08-19 | ✅ up to date | - |
| [vllm-ascend/TinyLlama-1.1B-Chat-v0.3](https://modelscope.cn/models/vllm-ascend/TinyLlama-1.1B-Chat-v0.3) | MS | hk001, gy001, wlcb001 | master · 2025-05-15 | master · 2025-05-15 | ✅ up to date | timestamp check |
| [TinyLlama/TinyLlama-1.1B-Chat-v1.0](https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0) | HF | hk001, gy001, wlcb001 | `fe8a4ea1` | `fe8a4ea1` · 2024-03-17 | ✅ up to date | - |
| [vllm-ascend/tinyllama-colorist-lora](https://modelscope.cn/models/vllm-ascend/tinyllama-colorist-lora) | MS | hk001, gy005, gy003, gy001, wlcb001 | master · 2025-05-15 | master · 2025-05-14 | ✅ up to date | timestamp check |
| [nm-testing/tinysmokeqwen3](https://huggingface.co/nm-testing/tinysmokeqwen3) | HF | cn12-001, mind3 | `368313bf` | `368313bf` · 2026-06-15 | ✅ up to date | - |
| [Team-ACE/ToolACE-8B](https://huggingface.co/Team-ACE/ToolACE-8B) | HF | hk001, gy001, wlcb001 | `e9ee4e01` | `e9ee4e01` · 2025-08-20 | ✅ up to date | - |
| [baidu/Unlimited-OCR](https://huggingface.co/baidu/Unlimited-OCR) | HF | hk001 | `17613a82` | `17613a82` · 2026-12-01 | ✅ up to date | - |
| [baidu/Unlimited-OCR-2](https://huggingface.co/baidu/Unlimited-OCR-2) | HF | hk001 | `cb16b920` | `cb16b920` · 2026-11-16 | ✅ up to date | - |
| [LxzGordon/URM-LLaMa-3.1-8B](https://huggingface.co/LxzGordon/URM-LLaMa-3.1-8B) | HF | cn12-001, gy004, gy005, gy003 | `5344f0f4` | `5344f0f4` · 2025-02-21 | ✅ up to date | - |
| [lkhl/VideoLLaMA3-2B-Image-HF](https://huggingface.co/lkhl/VideoLLaMA3-2B-Image-HF) | HF | hk001 | `8694f8cc` | `8694f8cc` · 2025-09-16 | ✅ up to date | - |
| [vllm/VideoLLaMA3-2B-Image-HF](https://huggingface.co/vllm/VideoLLaMA3-2B-Image-HF) | HF | wlcb001 | `4b76df78` | `4b76df78` · 2026-10-30 | ✅ up to date | - |
| [vllm-project/VideoLLaMA3-2B-Image-HF](https://huggingface.co/vllm-project/VideoLLaMA3-2B-Image-HF) | HF | hk001 | `4b76df78` | `4b76df78` · 2026-10-30 | ✅ up to date | - |
| [vllm-ascend/vllm-eagle-llama-68m-random](https://modelscope.cn/models/vllm-ascend/vllm-eagle-llama-68m-random) | MS | hk001, gy001, wlcb001 | master · 2025-07-09 | master · 2025-07-09 | ✅ up to date | timestamp check |
| [TIGER-Lab/VLM2Vec-Full](https://huggingface.co/TIGER-Lab/VLM2Vec-Full) | HF | hk001, gy001, wlcb001 | `a0dcd815` | `a0dcd815` · 2025-04-07 | ✅ up to date | - |
| [mistralai/Voxtral-4B-TTS-2603](https://huggingface.co/mistralai/Voxtral-4B-TTS-2603) | HF | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | `b81be46c` | `b81be46c` · 2026-03-31 | ✅ up to date | - |
| [mistralai/Voxtral-Mini-3B-2507](https://huggingface.co/mistralai/Voxtral-Mini-3B-2507) | HF | hk001, gy001, wlcb001 | `3060fe34` | `3060fe34` · 2025-07-28 | ✅ up to date | - |
| [Wan-AI/Wan2.1-T2V-1.3B](https://modelscope.cn/models/Wan-AI/Wan2.1-T2V-1.3B) | MS | cn12-001, mind3, aiframe | master · 2026-11-23 | master · 2025-02-26 | ✅ up to date | timestamp check |
| [Wan-AI/Wan2.1-T2V-1.3B-Diffusers](https://modelscope.cn/models/Wan-AI/Wan2.1-T2V-1.3B-Diffusers) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-31 | master · 2025-04-04 | ✅ up to date | timestamp check |
| [Wan-AI/Wan2.1-T2V-1.3B-Diffusers](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers) | HF | gy005, gy003 | `0fad780a` | `0fad780a` · 2025-04-04 | ✅ up to date | - |
| [Wan-AI/Wan2.2-I2V-A14B](https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B) | HF | hk001, gy001, wlcb001 | `206a9ee1` | `206a9ee1` · 2025-08-07 | ✅ up to date | - |
| [Wan-AI/Wan2.2-I2V-A14B-Diffusers](https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers) | HF | hk001, cn12-001, mind3, aiframe, gy001, wlcb001, sh001 | `596658fd` | `596658fd` · 2025-08-09 | ✅ up to date | - |
| [Wan-AI/Wan2.2-I2V-A14B-Diffusers](https://modelscope.cn/models/Wan-AI/Wan2.2-I2V-A14B-Diffusers) | MS | gy001, wlcb001 | master · 2026-05-11 | master · 2025-08-10 | ✅ up to date | timestamp check |
| [Wan-AI/Wan2.2-T2V-A14B](https://modelscope.cn/models/Wan-AI/Wan2.2-T2V-A14B) | MS | cn12-001 | master · 2026-10-15 | master · 2025-11-06 | ✅ up to date | timestamp check |
| [Wan-AI/Wan2.2-T2V-A14B-Diffusers](https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B-Diffusers) | HF | hk001, cn12-001, mind3, aiframe, gy001, wlcb001, sh001 | `5be7df96` | `5be7df96` · 2025-08-09 | ✅ up to date | - |
| [Wan-AI/Wan2.2-TI2V-5B](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B) | HF | gy005, gy003 | `921dbaf3` | `921dbaf3` · 2025-08-07 | ✅ up to date | - |
| [Wan-AI/Wan2.2-TI2V-5B-Diffusers](https://modelscope.cn/models/Wan-AI/Wan2.2-TI2V-5B-Diffusers) | MS | gy004, gy001, wlcb001 | master · 2026-11-30 | master · 2025-08-10 | ✅ up to date | timestamp check |
| [facebook/wav2vec2-base-960h](https://huggingface.co/facebook/wav2vec2-base-960h) | HF | cn12-001, mind3, aiframe | `22aad52d` | `22aad52d` · 2022-11-14 | ✅ up to date | - |
| [microsoft/wavlm-base-plus](https://huggingface.co/microsoft/wavlm-base-plus) | HF | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | `4c66d480` | `4c66d480` · 2021-12-22 | ✅ up to date | - |
| [openai/whisper-large-v3](https://huggingface.co/openai/whisper-large-v3) | HF | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | `06f233fe` | `06f233fe` · 2024-08-12 | ✅ up to date | - |
| [openai-mirror/whisper-large-v3](https://modelscope.cn/models/openai-mirror/whisper-large-v3) | MS | cn12-001 | master · 2026-06-18 | master · 2025-01-08 | ✅ up to date | timestamp check |
| [openai/whisper-large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo) | HF | hk001, gy001, wlcb001 | `41f01f3f` | `41f01f3f` · 2024-10-04 | ✅ up to date | - |
| [openai-mirror/whisper-large-v3-turbo](https://modelscope.cn/models/openai-mirror/whisper-large-v3-turbo) | MS | hk001, gy001, wlcb001, sh001 | master · 2026-10-13 | master · 2025-01-08 | ✅ up to date | timestamp check |
| [openai/whisper-small](https://huggingface.co/openai/whisper-small) | HF | hk001, cn12-001, mind3, aiframe, gy005, gy003, gy001, wlcb001, +1 | `973afd24` | `973afd24` · 2024-02-29 | ✅ up to date | - |
| [vllm/whisper-small-mandarin-lora](https://huggingface.co/vllm/whisper-small-mandarin-lora) | HF | hk001, wlcb001 | `b2f40b35` | `b2f40b35` · 2026-10-30 | ✅ up to date | - |
| [openai/whisper-tiny](https://huggingface.co/openai/whisper-tiny) | HF | hk001 | `169d4a43` | `169d4a43` · 2024-02-29 | ✅ up to date | - |
| [papluca/xlm-roberta-base-language-detection](https://huggingface.co/papluca/xlm-roberta-base-language-detection) | HF | hk001, gy001, wlcb001 | `98655983` | `98655983` · 2023-12-28 | ✅ up to date | - |
| [vllm-project/xlm-roberta-base-language-detection](https://huggingface.co/vllm-project/xlm-roberta-base-language-detection) | HF | hk001 | `a8925cf2` | `a8925cf2` · 2026-10-30 | ✅ up to date | - |
| [xverse/XVERSE-MoE-A36B](https://modelscope.cn/models/xverse/XVERSE-MoE-A36B) | MS | cn12-001, gy004, gy005, gy003 | master · 2025-12-13 | master · 2024-09-12 | ✅ up to date | timestamp check |
| [m-a-p/YuE2-3B](https://huggingface.co/m-a-p/YuE2-3B) | HF | gy005, gy003 | `8f24312f` | `8f24312f` · 2026-10-06 | ✅ up to date | - |
| [Tongyi-MAI/Z-Image](https://modelscope.cn/models/Tongyi-MAI/Z-Image) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003 | master · 2026-08-31 | master · 2026-01-28 | ✅ up to date | timestamp check |
| [Tongyi-MAI/Z-Image-Turbo](https://modelscope.cn/models/Tongyi-MAI/Z-Image-Turbo) | MS | gy004, gy001, wlcb001 | master · 2026-11-30 | master · 2026-01-31 | ✅ up to date | timestamp check |
| [Zyphra/Zamba2-1.2B-instruct](https://huggingface.co/Zyphra/Zamba2-1.2B-instruct) | HF | hk001 | `c06b7897` | `c06b7897` · 2025-02-07 | ✅ up to date | - |
| [Zyphra/ZAYA1-8B](https://huggingface.co/Zyphra/ZAYA1-8B) | HF | hk001 | `67d34da5` | `67d34da5` · 2026-06-26 | ✅ up to date | - |
| [HuggingFaceH4/zephyr-7b-beta](https://huggingface.co/HuggingFaceH4/zephyr-7b-beta) | HF | hk001, gy001, wlcb001 | `892b3d7a` | `892b3d7a` · 2024-10-16 | ✅ up to date | - |
| [typeof/zephyr-7b-beta-lora](https://huggingface.co/typeof/zephyr-7b-beta-lora) | HF | hk001, gy001, wlcb001 | `0af61c57` | `0af61c57` · 2024-05-25 | ✅ up to date | - |
| [polaria-tech/zerank-2-reranker-vllm](https://huggingface.co/polaria-tech/zerank-2-reranker-vllm) | HF | hk001 | `e870ad31` | `e870ad31` · 2026-10-18 | ✅ up to date | - |

Generated by [`.github/workflows/update-model-library.yml`](https://github.com/ascend-gha-runners/docs/blob/main/.github/workflows/update-model-library.yml).
