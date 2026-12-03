# Model Library

Model repositories physically present on the CI shared disks, reconciled daily from the [sync-tools](https://github.com/ascend-gha-runners/sync-tools) disk scan and compared with the upstream HuggingFace / ModelScope repositories.

- **Model repositories:** 825 across 11 clusters
- **Up to date:** 0 · **Upstream updated:** 0 · **Unknown:** 825
- **Source:** `ledger/scan-20261203-47008200784 (overlay on main)`
- **Version check:** HuggingFace exact commit (`refs/main` vs API `sha`); ModelScope download time vs upstream `LastUpdatedTime`

> `✅ up to date` = local copy matches the upstream revision · `⬆️ upstream updated` = upstream has a newer revision than at least one copy on disk · `❓ unknown` = gated/private repo, API error, or the scan ledger has no local revision yet.

> **Version status is warming up.** The current scan ledger has no local revision metadata yet, so every model is reported as unknown. The scanner records HuggingFace `refs/main` commits and ModelScope download timestamps on subsequent scans.

## By cluster

| Cluster | Models | Up to date | Upstream updated | Unknown | Datasets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `hk001` | 10 | 0 | 0 | 10 | 1 |
| `cn12-001` | 7 | 0 | 0 | 7 | 0 |
| `mind3` | 7 | 0 | 0 | 7 | 0 |
| `aiframe` | 7 | 0 | 0 | 7 | 0 |
| `gy004` | 7 | 0 | 0 | 7 | 0 |
| `gy005` | 7 | 0 | 0 | 7 | 0 |
| `gy003` | 416 | 0 | 0 | 416 | 159 |
| `gy001` | 487 | 0 | 0 | 487 | 96 |
| `wlcb001` | 435 | 0 | 0 | 435 | 97 |
| `sh001` | 131 | 0 | 0 | 131 | 34 |
| `sh002` | 9 | 0 | 0 | 9 | 3 |

## Models

| Model | Platform | Clusters | Local revision | Upstream latest | Status | Detail |
| :--- | :---: | :--- | :--- | :--- | :---: | :--- |
| [Qwen/20260806](https://modelscope.cn/models/Qwen/20260806) | MS | gy001, wlcb001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [rainney/AEON-DFlash-Qwen3.6-35B-A3B](https://modelscope.cn/models/rainney/AEON-DFlash-Qwen3.6-35B-A3B) | MS | gy004, gy005, gy003, sh001 | - | master · 2026-09-14 | ❓ unknown | no local download timestamp |
| [arcee-ai/AFM-4.5B-Base](https://modelscope.cn/models/arcee-ai/AFM-4.5B-Base) | MS | gy003 | - | master · 2025-09-17 | ❓ unknown | no local download timestamp |
| [AI-ModelScope/AI21-Jamba-1.5-Mini](https://modelscope.cn/models/AI-ModelScope/AI21-Jamba-1.5-Mini) | MS | gy003, gy001, wlcb001 | - | master · 2025-07-04 | ❓ unknown | no local download timestamp |
| [sentence-transformers/all-MiniLM-L12-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2) | HF | gy001, wlcb001 | - | `a50ef001` · 2026-03-31 | ❓ unknown | no local revision recorded |
| [answerdotai/answerai-colbert-small-v1](https://huggingface.co/answerdotai/answerai-colbert-small-v1) | HF | gy001, wlcb001 | - | `934fa8bb` · 2026-08-17 | ❓ unknown | no local revision recorded |
| [rhymes-ai/Aria](https://modelscope.cn/models/rhymes-ai/Aria) | MS | gy001, wlcb001 | - | master · 2025-04-24 | ❓ unknown | no local download timestamp |
| [nv-community/audio-flamingo-3](https://modelscope.cn/models/nv-community/audio-flamingo-3) | MS | gy001, wlcb001 | - | master · 2025-11-29 | ❓ unknown | no local download timestamp |
| [nv-community/audio-flamingo-3-hf](https://modelscope.cn/models/nv-community/audio-flamingo-3-hf) | MS | gy001, wlcb001 | - | master · 2026-04-16 | ❓ unknown | no local download timestamp |
| [Edge0/Audio8-TTS-Preview-0.6b](https://huggingface.co/Edge0/Audio8-TTS-Preview-0.6b) | HF | gy003 | - | `20e519d6` · 2026-10-27 | ❓ unknown | no local revision recorded |
| [aurateam/AURA](https://huggingface.co/aurateam/AURA) | HF | gy003 | - | `88ee5506` · 2026-04-07 | ❓ unknown | no local revision recorded |
| [jeeejeee/baichuan-7b-lora-zero-regex](https://huggingface.co/jeeejeee/baichuan-7b-lora-zero-regex) | HF | gy001, wlcb001 | - | `68f6fe7e` · 2024-10-11 | ❓ unknown | no local revision recorded |
| [baichuan-inc/Baichuan2-13B-Chat](https://modelscope.cn/models/baichuan-inc/Baichuan2-13B-Chat) | MS | gy003 | - | master · 2025-02-26 | ❓ unknown | no local download timestamp |
| [baichuan-inc/Baichuan2-7B-Chat](https://modelscope.cn/models/baichuan-inc/Baichuan2-7B-Chat) | MS | gy003, gy001 | - | master · 2025-02-26 | ❓ unknown | no local download timestamp |
| [jeeejeee/baichuan7b-text2sql-spider](https://huggingface.co/jeeejeee/baichuan7b-text2sql-spider) | HF | gy001, wlcb001 | - | `f47fc8dd` · 2024-03-19 | ❓ unknown | no local revision recorded |
| [jeeejeee/baichuan7b-zero-init](https://huggingface.co/jeeejeee/baichuan7b-zero-init) | HF | gy001, wlcb001 | - | `9fd014b6` · 2024-04-18 | ❓ unknown | no local revision recorded |
| [vllm-ascend/benchmark](https://modelscope.cn/models/vllm-ascend/benchmark) | MS | gy003, gy001, wlcb001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [BAAI/bge-base-en](https://huggingface.co/BAAI/bge-base-en) | HF | gy001, wlcb001 | - | `b737bf5d` · 2024-04-17 | ❓ unknown | no local revision recorded |
| [BAAI/bge-base-en-v1.5](https://huggingface.co/BAAI/bge-base-en-v1.5) | HF | gy001, wlcb001 | - | `a5beb1e3` · 2024-02-21 | ❓ unknown | no local revision recorded |
| [BAAI/bge-code-v1](https://huggingface.co/BAAI/bge-code-v1) | HF | gy001, wlcb001 | - | `bd678520` · 2025-05-20 | ❓ unknown | no local revision recorded |
| [BAAI/bge-m3](https://modelscope.cn/models/BAAI/bge-m3) | MS | cn12-001, gy004, gy005, gy003 | - | master · 2024-09-14 | ❓ unknown | no local download timestamp |
| [BAAI/bge-m3](https://huggingface.co/BAAI/bge-m3) | HF | gy001, wlcb001 | - | `5617a9f6` · 2024-07-03 | ❓ unknown | no local revision recorded |
| [BAAI/bge-multilingual-gemma2](https://huggingface.co/BAAI/bge-multilingual-gemma2) | HF | gy001, wlcb001 | - | `8365500e` · 2025-10-13 | ❓ unknown | no local revision recorded |
| [BAAI/bge-reranker-base](https://huggingface.co/BAAI/bge-reranker-base) | HF | gy001, wlcb001 | - | `2cfc18c9` · 2024-06-24 | ❓ unknown | no local revision recorded |
| [BAAI/bge-reranker-v2-gemma](https://huggingface.co/BAAI/bge-reranker-v2-gemma) | HF | gy001, wlcb001 | - | `1787044f` · 2024-03-19 | ❓ unknown | no local revision recorded |
| [BAAI/bge-reranker-v2-m3](https://huggingface.co/BAAI/bge-reranker-v2-m3) | HF | gy003, gy001, wlcb001 | - | `953dc6f6` · 2024-06-24 | ❓ unknown | no local revision recorded |
| [CohereForAI/c4ai-command-r-v01](https://modelscope.cn/models/CohereForAI/c4ai-command-r-v01) | MS | gy003 | - | master · 2025-04-16 | ❓ unknown | no local download timestamp |
| [ZhipuAI/chatglm2-6b](https://modelscope.cn/models/ZhipuAI/chatglm2-6b) | MS | gy003 | - | master · 2026-01-20 | ❓ unknown | no local download timestamp |
| [zai-org/chatglm3-6b](https://huggingface.co/zai-org/chatglm3-6b) | HF | gy001, wlcb001 | - | `e9e0406d` · 2024-12-05 | ❓ unknown | no local revision recorded |
| [jeeejeee/chatglm3-text2sql-spider](https://huggingface.co/jeeejeee/chatglm3-text2sql-spider) | HF | gy001, wlcb001 | - | `40b67199` · 2024-03-19 | ❓ unknown | no local revision recorded |
| [openai/clip-vit-large-patch14](https://huggingface.co/openai/clip-vit-large-patch14) | HF | gy003 | - | `32bd6428` · 2023-09-15 | ❓ unknown | no local revision recorded |
| [AI-ModelScope/clip-vit-large-patch14-336](https://modelscope.cn/models/AI-ModelScope/clip-vit-large-patch14-336) | MS | gy003 | - | master · 2024-01-29 | ❓ unknown | no local download timestamp |
| [philschmid/code-llama-3-1-8b-text-to-sql-lora](https://huggingface.co/philschmid/code-llama-3-1-8b-text-to-sql-lora) | HF | gy003 | - | `141fc3a0` · 2024-08-29 | ❓ unknown | no local revision recorded |
| [ModernVBERT/colmodernvbert-merged](https://huggingface.co/ModernVBERT/colmodernvbert-merged) | HF | gy001, wlcb001 | - | `a8b921f1` · 2026-08-20 | ❓ unknown | no local revision recorded |
| [vidore/colpali-v1.3-hf](https://huggingface.co/vidore/colpali-v1.3-hf) | HF | gy001, wlcb001 | - | `133a9eb0` · 2026-08-17 | ❓ unknown | no local revision recorded |
| [athrael-soju/colqwen3.5-4.5B-v3](https://huggingface.co/athrael-soju/colqwen3.5-4.5B-v3) | HF | gy001, wlcb001 | - | `c4ea4b92` · 2026-08-21 | ❓ unknown | no local revision recorded |
| [nv-community/Cosmos3-Nano](https://modelscope.cn/models/nv-community/Cosmos3-Nano) | MS | gy003 | - | master · 2026-11-13 | ❓ unknown | no local download timestamp |
| [vllm-sr/d3-edge](https://modelscope.cn/models/vllm-sr/d3-edge) | MS | cn12-001, mind3, aiframe, gy004, gy005, gy003, gy001, wlcb001 | - | master · 2026-11-02 | ❓ unknown | no local download timestamp |
| [vllm-sr/d3-nano](https://modelscope.cn/models/vllm-sr/d3-nano) | MS | gy001 | - | master · 2026-11-02 | ❓ unknown | no local download timestamp |
| [AI-ModelScope/dbrx-instruct](https://modelscope.cn/models/AI-ModelScope/dbrx-instruct) | MS | gy003 | - | master · 2024-04-21 | ❓ unknown | no local download timestamp |
| [deepseek-ai/deepseek-coder-1.3b-base](https://modelscope.cn/models/deepseek-ai/deepseek-coder-1.3b-base) | MS | gy003 | - | master · 2025-02-26 | ❓ unknown | no local download timestamp |
| [deepseek-ai/deepseek-coder-1.3b-instruct](https://modelscope.cn/models/deepseek-ai/deepseek-coder-1.3b-instruct) | MS | gy003 | - | master · 2025-02-26 | ❓ unknown | no local download timestamp |
| [deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct](https://modelscope.cn/models/deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct) | MS | gy003 | - | master · 2024-12-25 | ❓ unknown | no local download timestamp |
| [deepseek-ai/deepseek-math-7b-instruct](https://modelscope.cn/models/deepseek-ai/deepseek-math-7b-instruct) | MS | gy003 | - | master · 2025-02-26 | ❓ unknown | no local download timestamp |
| [DeepSeek-ai/DeepSeek-OCR](https://modelscope.cn/models/DeepSeek-ai/DeepSeek-OCR) | MS | hk001, gy001, wlcb001 | - | master · 2025-11-16 | ❓ unknown | no local download timestamp |
| [deepseek-ai/DeepSeek-OCR](https://huggingface.co/deepseek-ai/DeepSeek-OCR) | HF | gy003, gy001, wlcb001 | - | `9f30c71f` · 2025-11-04 | ❓ unknown | no local revision recorded |
| [deepseek-ai/DeepSeek-OCR-2](https://modelscope.cn/models/deepseek-ai/DeepSeek-OCR-2) | MS | gy003, gy001 | - | master · 2026-02-03 | ❓ unknown | no local download timestamp |
| [Howeee/DeepSeek-R1-0528-w8a8](https://modelscope.cn/models/Howeee/DeepSeek-R1-0528-w8a8) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/DeepSeek-R1-0528-W8A8](https://modelscope.cn/models/vllm-ascend/DeepSeek-R1-0528-W8A8) | MS | gy003, gy001, wlcb001 | - | master · 2025-06-26 | ❓ unknown | no local download timestamp |
| [Eco-Tech/DeepSeek-R1-0528-w8a8-mtp-QuaRot](https://modelscope.cn/models/Eco-Tech/DeepSeek-R1-0528-w8a8-mtp-QuaRot) | MS | gy003, gy001, wlcb001 | - | master · 2026-04-16 | ❓ unknown | no local download timestamp |
| [deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B) | HF | gy001, wlcb001 | - | `ad9f0ae0` · 2025-02-24 | ❓ unknown | no local revision recorded |
| [deepseek-ai/DeepSeek-R1-Distill-Qwen-7B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B) | HF | gy003 | - | `916b56a4` · 2025-02-24 | ❓ unknown | no local revision recorded |
| [deepseek-ai/DeepSeek-R1-Distill-Qwen-7B](https://modelscope.cn/models/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B) | MS | gy001 | - | master · 2025-02-24 | ❓ unknown | no local download timestamp |
| [vllm-ascend/DeepSeek-R1-fa3-pruning](https://modelscope.cn/models/vllm-ascend/DeepSeek-R1-fa3-pruning) | MS | gy001, wlcb001 | - | master · 2025-06-18 | ❓ unknown | no local download timestamp |
| [vllm-ascend/DeepSeek-R1-w4a8-pruning](https://modelscope.cn/models/vllm-ascend/DeepSeek-R1-w4a8-pruning) | MS | gy001, wlcb001 | - | master · 2025-06-18 | ❓ unknown | no local download timestamp |
| [vllm-ascend/DeepSeek-R1-W8A8](https://modelscope.cn/models/vllm-ascend/DeepSeek-R1-W8A8) | MS | gy003 | - | master · 2025-06-26 | ❓ unknown | no local download timestamp |
| [deepseek-ai/DeepSeek-V2](https://modelscope.cn/models/deepseek-ai/DeepSeek-V2) | MS | gy003, gy001, wlcb001 | - | master · 2024-07-26 | ❓ unknown | no local download timestamp |
| [deepseek-ai/DeepSeek-V2-Lite](https://modelscope.cn/models/deepseek-ai/DeepSeek-V2-Lite) | MS | gy003, gy001 | - | master · 2024-07-26 | ❓ unknown | no local download timestamp |
| [deepseek-ai/Deepseek-V2-Lite](https://modelscope.cn/models/deepseek-ai/Deepseek-V2-Lite) | MS | gy001, wlcb001 | - | master · 2024-07-26 | ❓ unknown | no local download timestamp |
| [deepseek-ai/DeepSeek-V2-Lite-Chat](https://modelscope.cn/models/deepseek-ai/DeepSeek-V2-Lite-Chat) | MS | gy003, sh001 | - | master · 2024-07-26 | ❓ unknown | no local download timestamp |
| [deepseek-ai/DeepSeek-V2-Lite-Chat](https://huggingface.co/deepseek-ai/DeepSeek-V2-Lite-Chat) | HF | gy001, wlcb001 | - | `85864749` · 2024-06-25 | ❓ unknown | no local revision recorded |
| [wuchen01/DeepSeek-V2-Lite-Chat-All-LoRA](https://huggingface.co/wuchen01/DeepSeek-V2-Lite-Chat-All-LoRA) | HF | gy001, wlcb001 | - | `2d66f699` · 2025-07-17 | ❓ unknown | no local revision recorded |
| [vllm-ascend/DeepSeek-V2-Lite-W8A8](https://modelscope.cn/models/vllm-ascend/DeepSeek-V2-Lite-W8A8) | MS | gy003, gy001, wlcb001, sh001 | - | master · 2025-05-22 | ❓ unknown | no local download timestamp |
| [deepseek-ai/DeepSeek-V3](https://huggingface.co/deepseek-ai/DeepSeek-V3) | HF | gy001, wlcb001 | - | `e815299b` · 2025-03-27 | ❓ unknown | no local revision recorded |
| [mlx-community/DeepSeek-V3-3bit-bf16](https://modelscope.cn/models/mlx-community/DeepSeek-V3-3bit-bf16) | MS | gy003, gy001, wlcb001 | - | master · 2025-02-06 | ❓ unknown | no local download timestamp |
| [inference-optimization/DeepSeek-V3-debug-empty](https://huggingface.co/inference-optimization/DeepSeek-V3-debug-empty) | HF | gy001, wlcb001 | - | `2964991b` · 2026-01-23 | ❓ unknown | no local revision recorded |
| [inference-optimization/DeepSeek-V3-debug-empty-NVFP4A16](https://huggingface.co/inference-optimization/DeepSeek-V3-debug-empty-NVFP4A16) | HF | gy001, wlcb001 | - | `61a2bfea` · 2026-01-23 | ❓ unknown | no local revision recorded |
| [vllm-ascend/DeepSeek-V3-Pruning](https://modelscope.cn/models/vllm-ascend/DeepSeek-V3-Pruning) | MS | gy003, gy001, wlcb001, sh001 | - | master · 2025-06-30 | ❓ unknown | no local download timestamp |
| [vllm-ascend/DeepSeek-V3-W4A8-Pruing](https://modelscope.cn/models/vllm-ascend/DeepSeek-V3-W4A8-Pruing) | MS | gy001, wlcb001 | - | master · 2025-08-15 | ❓ unknown | no local download timestamp |
| [vllm-ascend/DeepSeek-V3-W8A8](https://modelscope.cn/models/vllm-ascend/DeepSeek-V3-W8A8) | MS | gy003, gy001, wlcb001 | - | master · 2025-06-26 | ❓ unknown | no local download timestamp |
| [deepseek-ai/DeepSeek-V3.1](https://huggingface.co/deepseek-ai/DeepSeek-V3.1) | HF | gy001, wlcb001 | - | `c0781d03` · 2025-09-05 | ❓ unknown | no local revision recorded |
| [unsloth/DeepSeek-V3.1-BF16](https://modelscope.cn/models/unsloth/DeepSeek-V3.1-BF16) | MS | gy003 | - | master · 2026-07-16 | ❓ unknown | no local download timestamp |
| [Eco-Tech/DeepSeek-V3.1-Terminus-w8a8-mtp-QuaRot](https://modelscope.cn/models/Eco-Tech/DeepSeek-V3.1-Terminus-w8a8-mtp-QuaRot) | MS | gy003, gy001, wlcb001 | - | master · 2026-04-16 | ❓ unknown | no local download timestamp |
| [Eco-Tech/DeepSeek-V3.1-w4a4c8-mxfp4](https://modelscope.cn/models/Eco-Tech/DeepSeek-V3.1-w4a4c8-mxfp4) | MS | sh001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/DeepSeek-V3.1-W4A8-puring](https://modelscope.cn/models/vllm-ascend/DeepSeek-V3.1-W4A8-puring) | MS | gy001, wlcb001 | - | master · 2025-09-26 | ❓ unknown | no local download timestamp |
| [Eco-Tech/DeepSeek-V3.1-w8a8c8-mxfp8](https://modelscope.cn/models/Eco-Tech/DeepSeek-V3.1-w8a8c8-mxfp8) | MS | sh001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [deepseek-ai/DeepSeek-V3.2](https://modelscope.cn/models/deepseek-ai/DeepSeek-V3.2) | MS | gy003, sh001 | - | master · 2025-12-01 | ❓ unknown | no local download timestamp |
| [deepseek-ai/DeepSeek-V3.2](https://huggingface.co/deepseek-ai/DeepSeek-V3.2) | HF | gy001, wlcb001 | - | `a7e62ac0` · 2025-12-01 | ❓ unknown | no local revision recorded |
| [vllm-ascend/DeepSeek-V3.2-4layers](https://modelscope.cn/models/vllm-ascend/DeepSeek-V3.2-4layers) | MS | gy001, wlcb001 | - | master · 2026-01-08 | ❓ unknown | no local download timestamp |
| [deepseek-ai/DeepSeek-V3.2-Exp](https://modelscope.cn/models/deepseek-ai/DeepSeek-V3.2-Exp) | MS | gy001, wlcb001 | - | master · 2025-11-18 | ❓ unknown | no local download timestamp |
| [vllm-ascend/DeepSeek-V3.2-Exp-W8A8](https://modelscope.cn/models/vllm-ascend/DeepSeek-V3.2-Exp-W8A8) | MS | gy003, gy001, wlcb001 | - | master · 2025-09-30 | ❓ unknown | no local download timestamp |
| [vllm-ascend/DeepSeek-V3.2-W8A8](https://modelscope.cn/models/vllm-ascend/DeepSeek-V3.2-W8A8) | MS | gy003 | - | master · 2025-12-18 | ❓ unknown | no local download timestamp |
| [vllm-ascend/DeepSeek-V3.2-W8A8-Pruning](https://modelscope.cn/models/vllm-ascend/DeepSeek-V3.2-W8A8-Pruning) | MS | gy003, gy001, wlcb001, sh001 | - | master · 2026-01-15 | ❓ unknown | no local download timestamp |
| [deepseek-ai/DeepSeek-V4-Flash](https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Flash) | MS | sh001, sh002 | - | master · 2026-06-22 | ❓ unknown | no local download timestamp |
| [deepseek-ai/DeepSeek-V4-Flash-0731](https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Flash-0731) | MS | sh001, sh002 | - | master · 2026-07-31 | ❓ unknown | no local download timestamp |
| [metax-tech/DeepSeek-V4-Flash-0731-W4A8](https://modelscope.cn/models/metax-tech/DeepSeek-V4-Flash-0731-W4A8) | MS | sh001 | - | master · 2026-10-22 | ❓ unknown | no local download timestamp |
| [Eco-Tech/DeepSeek-V4-Flash-0731-w8a8](https://modelscope.cn/models/Eco-Tech/DeepSeek-V4-Flash-0731-w8a8) | MS | gy003 | - | master · 2026-10-15 | ❓ unknown | no local download timestamp |
| [deepseek-ai/DeepSeek-V4-Flash-BF16](https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Flash-BF16) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [UploadWeight/DeepSeek-V4-Flash-DSpark-w4a8-test](https://modelscope.cn/models/UploadWeight/DeepSeek-V4-Flash-DSpark-w4a8-test) | MS | gy003, gy001, wlcb001, sh001 | - | master · 2026-07-20 | ❓ unknown | no local download timestamp |
| [gdydems/DeepSeek-V4-Flash-w4a8-mtp](https://modelscope.cn/models/gdydems/DeepSeek-V4-Flash-w4a8-mtp) | MS | gy003, gy001, wlcb001 | - | master · 2026-05-21 | ❓ unknown | no local download timestamp |
| [Eco-Tech/DeepSeek-V4-Flash-w8a8-mtp](https://modelscope.cn/models/Eco-Tech/DeepSeek-V4-Flash-w8a8-mtp) | MS | gy003 | - | master · 2026-05-07 | ❓ unknown | no local download timestamp |
| [Eco-Tech/DeepSeek-V4-Pro-0813-w4a8](https://modelscope.cn/models/Eco-Tech/DeepSeek-V4-Pro-0813-w4a8) | MS | gy005, gy003, sh001 | - | master · 2026-09-07 | ❓ unknown | no local download timestamp |
| [Eco-Tech/DeepSeek-V4-Pro-w4a8-mtp](https://modelscope.cn/models/Eco-Tech/DeepSeek-V4-Pro-w4a8-mtp) | MS | gy003, gy001, wlcb001 | - | master · 2026-06-03 | ❓ unknown | no local download timestamp |
| [deepseek-ai/DeepSeek-V4.1-Flash](https://modelscope.cn/models/deepseek-ai/DeepSeek-V4.1-Flash) | MS | sh001 | - | master · 2026-10-16 | ❓ unknown | no local download timestamp |
| [deepseek-ai/DeepSeek-V4.1-Flash-1017](https://modelscope.cn/models/deepseek-ai/DeepSeek-V4.1-Flash-1017) | MS | gy003, sh001, sh002 | - | master · 2026-11-10 | ❓ unknown | no local download timestamp |
| [Eco-Tech/DeepSeek-V4.1-Flash-1017-w4a8](https://modelscope.cn/models/Eco-Tech/DeepSeek-V4.1-Flash-1017-w4a8) | MS | gy003 | - | master · 2026-11-09 | ❓ unknown | no local download timestamp |
| [Eco-Tech/DeepSeek-V4.1-Flash-w4a8](https://modelscope.cn/models/Eco-Tech/DeepSeek-V4.1-Flash-w4a8) | MS | hk001, gy001, wlcb001 | - | master · 2026-10-28 | ❓ unknown | no local download timestamp |
| [Eco-Tech/DeepSeek-V4.1-Flash-W4A8](https://modelscope.cn/models/Eco-Tech/DeepSeek-V4.1-Flash-W4A8) | MS | gy003 | - | master · 2026-10-28 | ❓ unknown | no local download timestamp |
| [Eco-Tech/DeepSeek-V4.1-Flash-w8a8](https://modelscope.cn/models/Eco-Tech/DeepSeek-V4.1-Flash-w8a8) | MS | gy003, gy001, wlcb001, sh001 | - | master · 2026-09-16 | ❓ unknown | no local download timestamp |
| [deepseek-ai/deepseek-vl2](https://modelscope.cn/models/deepseek-ai/deepseek-vl2) | MS | gy003 | - | master · 2025-02-26 | ❓ unknown | no local download timestamp |
| [deepseek-ai/deepseek-vl2-small](https://modelscope.cn/models/deepseek-ai/deepseek-vl2-small) | MS | gy003 | - | master · 2024-12-18 | ❓ unknown | no local download timestamp |
| [wemaster/deepseek_mtp_main_random_bf16](https://modelscope.cn/models/wemaster/deepseek_mtp_main_random_bf16) | MS | gy003, gy001, wlcb001, sh001 | - | master · 2025-04-24 | ❓ unknown | no local download timestamp |
| [wemaster/deepseek_mtp_main_random_w8a8_part](https://modelscope.cn/models/wemaster/deepseek_mtp_main_random_w8a8_part) | MS | gy001, wlcb001 | - | master · 2025-05-15 | ❓ unknown | no local download timestamp |
| [distilbert/distilgpt2](https://huggingface.co/distilbert/distilgpt2) | HF | gy001, wlcb001 | - | `2290a626` · 2024-02-19 | ❓ unknown | no local revision recorded |
| [allenai/dolma2-tokenizer](https://huggingface.co/allenai/dolma2-tokenizer) | HF | gy001, wlcb001 | - | `5292e5d6` · 2024-07-13 | ❓ unknown | no local revision recorded |
| [rednote-hilab/dots.ocr](https://modelscope.cn/models/rednote-hilab/dots.ocr) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [fishaudio/drama-3](https://huggingface.co/fishaudio/drama-3) | HF | gy001, wlcb001, sh001 | - | `78e5ab79` · 2026-10-29 | ❓ unknown | no local revision recorded |
| [fishaudio/drama-3-int4](https://huggingface.co/fishaudio/drama-3-int4) | HF | gy003 | - | `a6f58869` · 2026-10-14 | ❓ unknown | no local revision recorded |
| [XuGuo699/DreamID-Omni](https://huggingface.co/XuGuo699/DreamID-Omni) | HF | gy003 | - | `291f8bc1` · 2026-03-13 | ❓ unknown | no local revision recorded |
| [MrLight/dse-qwen2-2b-mrl-v1](https://huggingface.co/MrLight/dse-qwen2-2b-mrl-v1) | HF | gy001, wlcb001 | - | `3fde4464` · 2025-02-26 | ❓ unknown | no local revision recorded |
| [deepseek-ai/dspark_qwen3_8b_block7](https://modelscope.cn/models/deepseek-ai/dspark_qwen3_8b_block7) | MS | gy003, sh001 | - | master · 2026-06-29 | ❓ unknown | no local download timestamp |
| [deepseek-ai/dspark_qwen3_8b_block7](https://huggingface.co/deepseek-ai/dspark_qwen3_8b_block7) | HF | gy001, wlcb001 | - | `03326e50` · 2026-06-28 | ❓ unknown | no local revision recorded |
| [intfloat/e5-mistral-7b-instruct](https://modelscope.cn/models/intfloat/e5-mistral-7b-instruct) | MS | gy003 | - | master · 2026-04-03 | ❓ unknown | no local download timestamp |
| [intfloat/e5-mistral-7b-instruct](https://huggingface.co/intfloat/e5-mistral-7b-instruct) | HF | gy001, wlcb001 | - | `d62cc441` · 2026-04-02 | ❓ unknown | no local revision recorded |
| [intfloat/e5-small](https://huggingface.co/intfloat/e5-small) | HF | gy001, wlcb001 | - | `e272f304` · 2023-08-07 | ❓ unknown | no local revision recorded |
| [vllm-ascend/EAGLE-LLaMA3.1-Instruct-8B](https://modelscope.cn/models/vllm-ascend/EAGLE-LLaMA3.1-Instruct-8B) | MS | gy001, wlcb001, sh001 | - | master · 2025-05-22 | ❓ unknown | no local download timestamp |
| [vllm-ascend/EAGLE3-LLaMA3.1-Instruct-8B](https://modelscope.cn/models/vllm-ascend/EAGLE3-LLaMA3.1-Instruct-8B) | MS | gy001, wlcb001, sh001 | - | master · 2025-05-22 | ❓ unknown | no local download timestamp |
| [Zjcxy-SmartAI/Eagle3-Qwen3-32B-zh](https://modelscope.cn/models/Zjcxy-SmartAI/Eagle3-Qwen3-32B-zh) | MS | gy003 | - | master · 2025-12-16 | ❓ unknown | no local download timestamp |
| [Qwen/Eagle3-Qwen3-8B-zh](https://modelscope.cn/models/Qwen/Eagle3-Qwen3-8B-zh) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [PaddlePaddle/ERNIE-4.5-21B-A3B-PT](https://modelscope.cn/models/PaddlePaddle/ERNIE-4.5-21B-A3B-PT) | MS | gy003, gy001, wlcb001 | - | master · 2025-09-27 | ❓ unknown | no local download timestamp |
| [baidu/ERNIE-4.5-21B-A3B-Thinking](https://huggingface.co/baidu/ERNIE-4.5-21B-A3B-Thinking) | HF | gy001, wlcb001 | - | `4341bb42` · 2025-11-26 | ❓ unknown | no local revision recorded |
| [PaddlePaddle/ERNIE-Image](https://modelscope.cn/models/PaddlePaddle/ERNIE-Image) | MS | gy003 | - | master · 2026-04-19 | ❓ unknown | no local download timestamp |
| [algoprog/fact-generation-llama-3.1-8b-instruct-lora](https://modelscope.cn/models/algoprog/fact-generation-llama-3.1-8b-instruct-lora) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [suayptalha/FastLlama-3.2-LoRA](https://modelscope.cn/models/suayptalha/FastLlama-3.2-LoRA) | MS | gy003 | - | master · 2025-05-16 | ❓ unknown | no local download timestamp |
| [FastVideo/FastVideo-FastH3-Omni-8-Step-V1](https://huggingface.co/FastVideo/FastVideo-FastH3-Omni-8-Step-V1) | HF | gy003 | - | `53e0d26a` · 2026-10-20 | ❓ unknown | no local revision recorded |
| [black-forest-labs/FLUX.1-dev](https://modelscope.cn/models/black-forest-labs/FLUX.1-dev) | MS | gy003 | - | master · 2026-11-23 | ❓ unknown | no local download timestamp |
| [black-forest-labs/FLUX.2-dev](https://modelscope.cn/models/black-forest-labs/FLUX.2-dev) | MS | gy003 | - | master · 2026-11-25 | ❓ unknown | no local download timestamp |
| [black-forest-labs/FLUX.2-klein-4B](https://modelscope.cn/models/black-forest-labs/FLUX.2-klein-4B) | MS | gy003 | - | master · 2026-02-24 | ❓ unknown | no local download timestamp |
| [google/gemma-2-9b](https://modelscope.cn/models/google/gemma-2-9b) | MS | gy003, gy001, wlcb001 | - | master · 2025-04-22 | ❓ unknown | no local download timestamp |
| [google/gemma-3-4b-it](https://modelscope.cn/models/google/gemma-3-4b-it) | MS | gy003 | - | master · 2025-04-21 | ❓ unknown | no local download timestamp |
| [google/gemma-3n-E2B-it](https://modelscope.cn/models/google/gemma-3n-E2B-it) | MS | gy001 | - | master · 2025-07-15 | ❓ unknown | no local download timestamp |
| [google/gemma-4-26B-A4B-it](https://modelscope.cn/models/google/gemma-4-26B-A4B-it) | MS | gy003, gy001, wlcb001 | - | master · 2026-07-21 | ❓ unknown | no local download timestamp |
| [Google/gemma-4-26B-A4B-it-assistant](https://modelscope.cn/models/Google/gemma-4-26B-A4B-it-assistant) | MS | sh001 | - | master · 2026-07-15 | ❓ unknown | no local download timestamp |
| [Eco-Tech/gemma-4-26B-A4B-it-w4a4-mxfp4](https://modelscope.cn/models/Eco-Tech/gemma-4-26B-A4B-it-w4a4-mxfp4) | MS | sh001 | - | master · 2026-10-13 | ❓ unknown | no local download timestamp |
| [google/gemma-4-31B-it](https://modelscope.cn/models/google/gemma-4-31B-it) | MS | gy003, gy001, wlcb001 | - | master · 2026-07-21 | ❓ unknown | no local download timestamp |
| [Google/gemma-4-31B-it](https://modelscope.cn/models/Google/gemma-4-31B-it) | MS | sh001 | - | master · 2026-07-21 | ❓ unknown | no local download timestamp |
| [Google/gemma-4-31B-it-assistant](https://modelscope.cn/models/Google/gemma-4-31B-it-assistant) | MS | sh001 | - | master · 2026-07-16 | ❓ unknown | no local download timestamp |
| [Eco-Tech/gemma-4-31B-it-w4a4-mxfp4](https://modelscope.cn/models/Eco-Tech/gemma-4-31B-it-w4a4-mxfp4) | MS | sh001 | - | master · 2026-10-13 | ❓ unknown | no local download timestamp |
| [google/gemma-4-E2B-it](https://modelscope.cn/models/google/gemma-4-E2B-it) | MS | gy003 | - | master · 2026-11-04 | ❓ unknown | no local download timestamp |
| [google/gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it) | HF | gy001, wlcb001 | - | `4adf1574` · 2026-11-03 | ❓ unknown | no local revision recorded |
| [google/gemma-4-E4B-it](https://modelscope.cn/models/google/gemma-4-E4B-it) | MS | gy003, gy001, wlcb001 | - | master · 2026-11-04 | ❓ unknown | no local download timestamp |
| [ZhipuAI/glm-4-9b-chat](https://modelscope.cn/models/ZhipuAI/glm-4-9b-chat) | MS | gy003 | - | master · 2026-01-20 | ❓ unknown | no local download timestamp |
| [zai-org/GLM-4.1V-9B-Thinking](https://huggingface.co/zai-org/GLM-4.1V-9B-Thinking) | HF | gy001, wlcb001 | - | `3c1471e5` · 2026-07-22 | ❓ unknown | no local revision recorded |
| [zai-org/GLM-4.5](https://huggingface.co/zai-org/GLM-4.5) | HF | gy001, wlcb001 | - | `cbb2c7cf` · 2025-08-11 | ❓ unknown | no local revision recorded |
| [ZhipuAI/GLM-4.5V](https://modelscope.cn/models/ZhipuAI/GLM-4.5V) | MS | gy003 | - | master · 2026-01-20 | ❓ unknown | no local download timestamp |
| [ZhipuAI/GLM-4.6V](https://modelscope.cn/models/ZhipuAI/GLM-4.6V) | MS | gy003 | - | master · 2026-01-20 | ❓ unknown | no local download timestamp |
| [ZhipuAI/GLM-4.6V-Flash](https://modelscope.cn/models/ZhipuAI/GLM-4.6V-Flash) | MS | gy003 | - | master · 2026-01-20 | ❓ unknown | no local download timestamp |
| [ZhipuAI/GLM-4.7-Flash](https://modelscope.cn/models/ZhipuAI/GLM-4.7-Flash) | MS | gy003 | - | master · 2026-01-29 | ❓ unknown | no local download timestamp |
| [Eco-Tech/GLM-4.7-W8A8-floatmtp](https://modelscope.cn/models/Eco-Tech/GLM-4.7-W8A8-floatmtp) | MS | gy003 | - | master · 2026-02-10 | ❓ unknown | no local download timestamp |
| [vllm-ascend/GLM-4.7-W8A8C8](https://modelscope.cn/models/vllm-ascend/GLM-4.7-W8A8C8) | MS | gy003, gy001, wlcb001 | - | master · 2026-04-30 | ❓ unknown | no local download timestamp |
| [yzgjhdxf/GLM-5-top64-pruned-gsm8k](https://modelscope.cn/models/yzgjhdxf/GLM-5-top64-pruned-gsm8k) | MS | gy003 | - | master · 2026-07-27 | ❓ unknown | no local download timestamp |
| [Eco-Tech/GLM-5-w4a8](https://modelscope.cn/models/Eco-Tech/GLM-5-w4a8) | MS | gy003 | - | master · 2026-08-10 | ❓ unknown | no local download timestamp |
| [zai-org/GLM-5.1](https://modelscope.cn/models/zai-org/GLM-5.1) | MS | gy003, gy001, wlcb001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/GLM-5.1-w4a4c8-mxfp4](https://modelscope.cn/models/Eco-Tech/GLM-5.1-w4a4c8-mxfp4) | MS | sh001 | - | master · 2026-08-14 | ❓ unknown | no local download timestamp |
| [Eco-Tech/GLM-5.1-w4a8](https://modelscope.cn/models/Eco-Tech/GLM-5.1-w4a8) | MS | gy003 | - | master · 2026-08-10 | ❓ unknown | no local download timestamp |
| [Eco-Tech/GLM-5.1-w8a8](https://modelscope.cn/models/Eco-Tech/GLM-5.1-w8a8) | MS | gy003, gy001, wlcb001 | - | master · 2026-04-29 | ❓ unknown | no local download timestamp |
| [Eco-Tech/GLM-5.1-w8a8c8](https://modelscope.cn/models/Eco-Tech/GLM-5.1-w8a8c8) | MS | gy003 | - | master · 2026-08-14 | ❓ unknown | no local download timestamp |
| [gdydems/GLM-5.1-w8a8c8](https://modelscope.cn/models/gdydems/GLM-5.1-w8a8c8) | MS | gy003, gy001, wlcb001 | - | master · 2026-06-08 | ❓ unknown | no local download timestamp |
| [Eco-Tech/GLM-5.1-w8a8c8-MTP](https://modelscope.cn/models/Eco-Tech/GLM-5.1-w8a8c8-MTP) | MS | gy003 | - | master · 2026-08-19 | ❓ unknown | no local download timestamp |
| [Eco-Tech/GLM-5.1-w8a8c8-mxfp8](https://modelscope.cn/models/Eco-Tech/GLM-5.1-w8a8c8-mxfp8) | MS | sh001 | - | master · 2026-09-04 | ❓ unknown | no local download timestamp |
| [Eco-Tech/GLM-5.2-DSpark-NPU-0805](https://modelscope.cn/models/Eco-Tech/GLM-5.2-DSpark-NPU-0805) | MS | sh001 | - | master · 2026-08-18 | ❓ unknown | no local download timestamp |
| [RedHatAI/GLM-5.2-speculator.dspark](https://modelscope.cn/models/RedHatAI/GLM-5.2-speculator.dspark) | MS | gy003, gy001, wlcb001 | - | master · 2026-08-28 | ❓ unknown | no local download timestamp |
| [Eco-Tech/GLM-5.2-w4a4c8-mxfp4](https://modelscope.cn/models/Eco-Tech/GLM-5.2-w4a4c8-mxfp4) | MS | sh001 | - | master · 2026-10-10 | ❓ unknown | no local download timestamp |
| [Eco-Tech/GLM-5.2-w4a8](https://modelscope.cn/models/Eco-Tech/GLM-5.2-w4a8) | MS | gy003, gy001, wlcb001 | - | master · 2026-07-27 | ❓ unknown | no local download timestamp |
| [Eco-Tech/GLM-5.2-w4a8c8](https://modelscope.cn/models/Eco-Tech/GLM-5.2-w4a8c8) | MS | gy003 | - | master · 2026-08-10 | ❓ unknown | no local download timestamp |
| [Eco-Tech/GLM-5.2-w8a8](https://modelscope.cn/models/Eco-Tech/GLM-5.2-w8a8) | MS | gy003 | - | master · 2026-08-10 | ❓ unknown | no local download timestamp |
| [Eco-Tech/GLM-5.2-w8a8c8](https://modelscope.cn/models/Eco-Tech/GLM-5.2-w8a8c8) | MS | gy003 | - | master · 2026-11-14 | ❓ unknown | no local download timestamp |
| [Eco-Tech/GLM-5.2-W8A8C8-mxfp8](https://modelscope.cn/models/Eco-Tech/GLM-5.2-W8A8C8-mxfp8) | MS | gy003, sh001 | - | master · 2026-11-14 | ❓ unknown | no local download timestamp |
| [Eco-Tech/GLM-5.3-Flash-BF16](https://modelscope.cn/models/Eco-Tech/GLM-5.3-Flash-BF16) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/GLM-5.3-Flash-w8a8](https://modelscope.cn/models/Eco-Tech/GLM-5.3-Flash-w8a8) | MS | gy003, gy001, wlcb001, sh001 | - | master · 2026-10-26 | ❓ unknown | no local download timestamp |
| [Eco-Tech/GLM-5.3-Flash-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/GLM-5.3-Flash-w8a8-mxfp8) | MS | gy003, sh001 | - | master · 2026-11-14 | ❓ unknown | no local download timestamp |
| [vllm-ascend/GLM-5.3-Flash-W8A8-MXFP8-9L-MTP1](https://modelscope.cn/models/vllm-ascend/GLM-5.3-Flash-W8A8-MXFP8-9L-MTP1) | MS | sh001, sh002 | - | master · 2026-11-25 | ❓ unknown | no local download timestamp |
| [Eco-Tech/GLM-5.3-w4a4c8-mxfp4](https://modelscope.cn/models/Eco-Tech/GLM-5.3-w4a4c8-mxfp4) | MS | sh001 | - | master · 2026-11-24 | ❓ unknown | no local download timestamp |
| [Eco-Tech/GLM-5.3-w8a8](https://modelscope.cn/models/Eco-Tech/GLM-5.3-w8a8) | MS | gy003 | - | master · 2026-08-30 | ❓ unknown | no local download timestamp |
| [Eco-Tech/GLM-5.3-w8a8c8](https://modelscope.cn/models/Eco-Tech/GLM-5.3-w8a8c8) | MS | gy003, gy001, wlcb001, sh001 | - | master · 2026-11-14 | ❓ unknown | no local download timestamp |
| [Eco-Tech/GLM-5.3-W8A8C8-mxfp8](https://modelscope.cn/models/Eco-Tech/GLM-5.3-W8A8C8-mxfp8) | MS | sh001 | - | master · 2026-11-14 | ❓ unknown | no local download timestamp |
| [vllm-ascend/GLM-5.3-W8A8C8-MXFP8-1D7M1MTP](https://modelscope.cn/models/vllm-ascend/GLM-5.3-W8A8C8-MXFP8-1D7M1MTP) | MS | gy003 | - | master · 2026-11-21 | ❓ unknown | no local download timestamp |
| [ZhipuAI/GLM-Image](https://modelscope.cn/models/ZhipuAI/GLM-Image) | MS | gy003 | - | master · 2026-01-20 | ❓ unknown | no local download timestamp |
| [Alibaba-NLP/gme-Qwen2-VL-2B-Instruct](https://modelscope.cn/models/Alibaba-NLP/gme-Qwen2-VL-2B-Instruct) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [EleutherAI/gpt-j-6b](https://modelscope.cn/models/EleutherAI/gpt-j-6b) | MS | gy003 | - | master · 2025-08-15 | ❓ unknown | no local download timestamp |
| [openai/gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b) | HF | gy001, wlcb001 | - | `b5c939de` · 2025-08-26 | ❓ unknown | no local revision recorded |
| [eigen-ai-labs/gpt-oss-120b-bf16](https://modelscope.cn/models/eigen-ai-labs/gpt-oss-120b-bf16) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b) | HF | gy001, wlcb001 | - | `6cee5e81` · 2025-08-26 | ❓ unknown | no local revision recorded |
| [unsloth/gpt-oss-20b-BF16](https://modelscope.cn/models/unsloth/gpt-oss-20b-BF16) | MS | gy003, gy001, wlcb001 | - | master · 2026-10-05 | ❓ unknown | no local download timestamp |
| [openai-community/gpt2](https://huggingface.co/openai-community/gpt2) | HF | gy001, wlcb001 | - | `607a30d7` · 2024-02-19 | ❓ unknown | no local revision recorded |
| [openai-community/gpt2-large](https://huggingface.co/openai-community/gpt2-large) | HF | gy001, wlcb001 | - | `32b71b12` · 2024-02-19 | ❓ unknown | no local revision recorded |
| [ibm-granite/granite-3.0-8b-instruct](https://huggingface.co/ibm-granite/granite-3.0-8b-instruct) | HF | gy001, wlcb001 | - | `5af56291` · 2024-12-19 | ❓ unknown | no local revision recorded |
| [ibm-granite/granite-3.1-8b-instruct](https://huggingface.co/ibm-granite/granite-3.1-8b-instruct) | HF | gy001, wlcb001 | - | `4009206d` · 2025-04-16 | ❓ unknown | no local revision recorded |
| [ibm-granite/granite-3.3-8b-rag-agent-lib](https://huggingface.co/ibm-granite/granite-3.3-8b-rag-agent-lib) | HF | gy001, wlcb001 | - | `0a3d5bd8` · 2025-06-28 | ❓ unknown | no local revision recorded |
| [ibm-granite/granite-4.0-h-micro](https://modelscope.cn/models/ibm-granite/granite-4.0-h-micro) | MS | gy003 | - | master · 2025-11-04 | ❓ unknown | no local download timestamp |
| [ibm-granite/granite-4.0-h-tiny](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) | HF | gy001, wlcb001 | - | `791e0d3d` · 2025-11-03 | ❓ unknown | no local revision recorded |
| [ibm-granite/granite-4.0-micro](https://modelscope.cn/models/ibm-granite/granite-4.0-micro) | MS | gy003 | - | master · 2025-11-03 | ❓ unknown | no local download timestamp |
| [parasail-ai/GritLM-7B-vllm](https://huggingface.co/parasail-ai/GritLM-7B-vllm) | HF | gy001, wlcb001 | - | `d6ec7afe` · 2024-12-06 | ❓ unknown | no local revision recorded |
| [huihui-ai/grok-2](https://modelscope.cn/models/huihui-ai/grok-2) | MS | gy003 | - | master · 2025-08-30 | ❓ unknown | no local download timestamp |
| [xai-org/grok-2](https://huggingface.co/xai-org/grok-2) | HF | gy001, wlcb001 | - | `daf4395a` · 2025-11-05 | ❓ unknown | no local revision recorded |
| [g30086705/gsm8k](https://modelscope.cn/models/g30086705/gsm8k) | MS | sh001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [thenlper/gte-large](https://huggingface.co/thenlper/gte-large) | HF | gy001, wlcb001 | - | `4bef63f3` · 2024-11-15 | ❓ unknown | no local revision recorded |
| [Alibaba-NLP/gte-modernbert-base](https://huggingface.co/Alibaba-NLP/gte-modernbert-base) | HF | gy001, wlcb001 | - | `e7f32e3c` · 2025-07-04 | ❓ unknown | no local revision recorded |
| [lightonai/GTE-ModernColBERT-v1](https://huggingface.co/lightonai/GTE-ModernColBERT-v1) | HF | gy001, wlcb001 | - | `25f6f7bb` · 2026-08-17 | ❓ unknown | no local revision recorded |
| [Alibaba-NLP/gte-multilingual-base](https://huggingface.co/Alibaba-NLP/gte-multilingual-base) | HF | gy001, wlcb001 | - | `6dde5e2e` · 2026-11-21 | ❓ unknown | no local revision recorded |
| [Alibaba-NLP/gte-multilingual-reranker-base](https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base) | HF | gy001, wlcb001 | - | `9ba3cad4` · 2026-11-21 | ❓ unknown | no local revision recorded |
| [Alibaba-NLP/gte-Qwen2-1.5B-instruct](https://huggingface.co/Alibaba-NLP/gte-Qwen2-1.5B-instruct) | HF | gy001, wlcb001 | - | `a9af15a6` · 2025-05-28 | ❓ unknown | no local revision recorded |
| [Qwen/gte-Qwen2-1.5B-instruct](https://modelscope.cn/models/Qwen/gte-Qwen2-1.5B-instruct) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Alibaba-NLP/gte-reranker-modernbert-base](https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base) | HF | gy001, wlcb001 | - | `f7481e60` · 2025-07-04 | ❓ unknown | no local revision recorded |
| [iic/gte_Qwen2-1.5B-instruct](https://modelscope.cn/models/iic/gte_Qwen2-1.5B-instruct) | MS | gy003 | - | master · 2025-06-12 | ❓ unknown | no local download timestamp |
| [NousResearch/Hermes-3-Llama-3.1-8B](https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B) | HF | gy001, wlcb001 | - | `896ea440` · 2024-09-08 | ❓ unknown | no local revision recorded |
| [HiDream-ai/HiDream-O1-Image](https://modelscope.cn/models/HiDream-ai/HiDream-O1-Image) | MS | gy003 | - | master · 2026-06-22 | ❓ unknown | no local download timestamp |
| [HiDream-ai/HiDream-O1-Image-Dev](https://modelscope.cn/models/HiDream-ai/HiDream-O1-Image-Dev) | MS | gy003 | - | master · 2026-06-22 | ❓ unknown | no local download timestamp |
| [HCompany/Holo2-4B](https://huggingface.co/HCompany/Holo2-4B) | HF | gy001, wlcb001 | - | `44b12596` · 2026-03-18 | ❓ unknown | no local revision recorded |
| [tencent/Hunyuan-A13B-Instruct](https://huggingface.co/tencent/Hunyuan-A13B-Instruct) | HF | gy001, wlcb001 | - | `290ddb9a` · 2025-08-21 | ❓ unknown | no local revision recorded |
| [Tencent-Hunyuan/Hunyuan-A13B-Instruct](https://modelscope.cn/models/Tencent-Hunyuan/Hunyuan-A13B-Instruct) | MS | gy001, wlcb001 | - | master · 2025-07-08 | ❓ unknown | no local download timestamp |
| [tencent/HunyuanImage-3.0](https://huggingface.co/tencent/HunyuanImage-3.0) | HF | gy003 | - | `36f21fe7` · 2026-01-28 | ❓ unknown | no local revision recorded |
| [tencent/HunyuanImage-3.0-Instruct](https://huggingface.co/tencent/HunyuanImage-3.0-Instruct) | HF | sh001 | - | `2ec2c78b` · 2026-02-03 | ❓ unknown | no local revision recorded |
| [Tencent-Hunyuan/HunyuanOCR](https://modelscope.cn/models/Tencent-Hunyuan/HunyuanOCR) | MS | gy001, wlcb001 | - | master · 2025-11-25 | ❓ unknown | no local download timestamp |
| [vllm-ascend/HunyuanOCR](https://modelscope.cn/models/vllm-ascend/HunyuanOCR) | MS | gy003, gy001, wlcb001 | - | master · 2026-08-10 | ❓ unknown | no local download timestamp |
| [tencent/HunyuanVideo-1.5](https://huggingface.co/tencent/HunyuanVideo-1.5) | HF | gy001, wlcb001, sh001 | - | `9b49404b` · 2025-12-25 | ❓ unknown | no local revision recorded |
| [hunyuanvideo-community/HunyuanVideo-1.5-Diffusers-480p_i2v](https://huggingface.co/hunyuanvideo-community/HunyuanVideo-1.5-Diffusers-480p_i2v) | HF | gy001, wlcb001 | - | `5a700ee8` · 2025-12-07 | ❓ unknown | no local revision recorded |
| [hunyuanvideo-community/HunyuanVideo-1.5-Diffusers-480p_t2v](https://huggingface.co/hunyuanvideo-community/HunyuanVideo-1.5-Diffusers-480p_t2v) | HF | gy003, sh001 | - | `286be7ce` · 2025-12-07 | ❓ unknown | no local revision recorded |
| [Tencent-Hunyuan/Hy3](https://modelscope.cn/models/Tencent-Hunyuan/Hy3) | MS | gy003 | - | master · 2026-07-20 | ❓ unknown | no local download timestamp |
| [tencent/Hy3-preview](https://huggingface.co/tencent/Hy3-preview) | HF | gy001, wlcb001 | - | `549c2b3a` · 2026-04-23 | ❓ unknown | no local revision recorded |
| [Tencent-Hunyuan/Hy3-preview](https://modelscope.cn/models/Tencent-Hunyuan/Hy3-preview) | MS | cn12-001, mind3, aiframe, gy001 | - | master · 2026-04-23 | ❓ unknown | no local download timestamp |
| [HuggingFaceM4/Idefics3-8B-Llama3](https://huggingface.co/HuggingFaceM4/Idefics3-8B-Llama3) | HF | gy001, wlcb001 | - | `fddb4ff7` · 2024-12-02 | ❓ unknown | no local revision recorded |
| [hmellor/Ilama-3.2-1B](https://huggingface.co/hmellor/Ilama-3.2-1B) | HF | gy001, wlcb001 | - | `923c85f0` · 2025-07-22 | ❓ unknown | no local revision recorded |
| [vllm-ascend/ilama-3.2-1B](https://modelscope.cn/models/vllm-ascend/ilama-3.2-1B) | MS | gy003, gy001, wlcb001 | - | master · 2025-12-23 | ❓ unknown | no local download timestamp |
| [vllm-ascend/ilama-text2sql-spider](https://modelscope.cn/models/vllm-ascend/ilama-text2sql-spider) | MS | gy003, gy001, wlcb001 | - | master · 2025-06-14 | ❓ unknown | no local download timestamp |
| [Shanghai_AI_Laboratory/internlm-7b](https://modelscope.cn/models/Shanghai_AI_Laboratory/internlm-7b) | MS | gy001 | - | master · 2025-02-26 | ❓ unknown | no local download timestamp |
| [Shanghai_AI_Laboratory/internlm-chat-7b](https://modelscope.cn/models/Shanghai_AI_Laboratory/internlm-chat-7b) | MS | gy001 | - | master · 2025-02-26 | ❓ unknown | no local download timestamp |
| [internlm/internlm2-1_8b-reward](https://huggingface.co/internlm/internlm2-1_8b-reward) | HF | gy001, wlcb001 | - | `25f35934` · 2025-03-13 | ❓ unknown | no local revision recorded |
| [Shanghai_AI_Laboratory/internlm2-7b](https://modelscope.cn/models/Shanghai_AI_Laboratory/internlm2-7b) | MS | gy003 | - | master · 2025-03-13 | ❓ unknown | no local download timestamp |
| [Shanghai_AI_Laboratory/internlm2-7b-reward](https://modelscope.cn/models/Shanghai_AI_Laboratory/internlm2-7b-reward) | MS | gy003 | - | master · 2025-03-13 | ❓ unknown | no local download timestamp |
| [internlm/internlm2_5-7b-chat](https://huggingface.co/internlm/internlm2_5-7b-chat) | HF | gy001, wlcb001 | - | `eb72b541` · 2025-03-13 | ❓ unknown | no local revision recorded |
| [Shanghai_AI_Laboratory/internlm3-8b-instruct](https://modelscope.cn/models/Shanghai_AI_Laboratory/internlm3-8b-instruct) | MS | gy003, gy001 | - | master · 2025-02-26 | ❓ unknown | no local download timestamp |
| [OpenGVLab/InternVL2-2B](https://huggingface.co/OpenGVLab/InternVL2-2B) | HF | gy001, wlcb001 | - | `e4f6747b` · 2025-03-25 | ❓ unknown | no local revision recorded |
| [OpenGVLab/InternVL3-8B](https://modelscope.cn/models/OpenGVLab/InternVL3-8B) | MS | gy001 | - | master · 2025-09-11 | ❓ unknown | no local download timestamp |
| [Eco-Tech/InternVL3_5-241B-A28B-w8a8](https://modelscope.cn/models/Eco-Tech/InternVL3_5-241B-A28B-w8a8) | MS | cn12-001, mind3, aiframe | - | master · 2026-06-19 | ❓ unknown | no local download timestamp |
| [Eco-Tech/InternVL3_5-38B-w8a8](https://modelscope.cn/models/Eco-Tech/InternVL3_5-38B-w8a8) | MS | cn12-001, mind3, aiframe | - | master · 2026-06-18 | ❓ unknown | no local download timestamp |
| [OpenGVLab/InternVL3_5-8B](https://modelscope.cn/models/OpenGVLab/InternVL3_5-8B) | MS | gy001 | - | master · 2025-08-30 | ❓ unknown | no local download timestamp |
| [OpenGVLab/InternVL3_5-8B-hf](https://modelscope.cn/models/OpenGVLab/InternVL3_5-8B-hf) | MS | gy001 | - | master · 2025-09-08 | ❓ unknown | no local download timestamp |
| [ai21labs/Jamba-tiny-dev](https://huggingface.co/ai21labs/Jamba-tiny-dev) | HF | gy001, wlcb001 | - | `ed303361` · 2024-10-01 | ❓ unknown | no local revision recorded |
| [deepseek-ai/Janus-Pro-1B](https://modelscope.cn/models/deepseek-ai/Janus-Pro-1B) | MS | gy003 | - | master · 2025-02-01 | ❓ unknown | no local download timestamp |
| [deepseek-ai/Janus-Pro-7B](https://modelscope.cn/models/deepseek-ai/Janus-Pro-7B) | MS | gy003 | - | master · 2025-02-01 | ❓ unknown | no local download timestamp |
| [jinaai/jina-colbert-v2](https://huggingface.co/jinaai/jina-colbert-v2) | HF | gy001, wlcb001 | - | `a9dc5cd7` · 2026-08-20 | ❓ unknown | no local revision recorded |
| [jinaai/jina-embeddings-v3](https://huggingface.co/jinaai/jina-embeddings-v3) | HF | gy001, wlcb001 | - | `ab036b02` · 2026-04-08 | ❓ unknown | no local revision recorded |
| [jinaai/jina-embeddings-v4](https://modelscope.cn/models/jinaai/jina-embeddings-v4) | MS | gy001 | - | master · 2026-04-09 | ❓ unknown | no local download timestamp |
| [jinaai/jina-embeddings-v4-vllm-code](https://modelscope.cn/models/jinaai/jina-embeddings-v4-vllm-code) | MS | gy001 | - | master · 2025-08-20 | ❓ unknown | no local download timestamp |
| [jinaai/jina-embeddings-v4-vllm-retrieval](https://modelscope.cn/models/jinaai/jina-embeddings-v4-vllm-retrieval) | MS | gy001 | - | master · 2025-09-18 | ❓ unknown | no local download timestamp |
| [jinaai/jina-embeddings-v5-text-nano](https://huggingface.co/jinaai/jina-embeddings-v5-text-nano) | HF | gy001, wlcb001 | - | `8a7f00aa` · 2026-04-15 | ❓ unknown | no local revision recorded |
| [jinaai/jina-embeddings-v5-text-small](https://huggingface.co/jinaai/jina-embeddings-v5-text-small) | HF | gy001, wlcb001 | - | `dd76d535` · 2026-04-15 | ❓ unknown | no local revision recorded |
| [jinaai/jina-reranker-v2-base-multilingual](https://huggingface.co/jinaai/jina-reranker-v2-base-multilingual) | HF | gy001, wlcb001 | - | `9cfeff2d` · 2025-10-21 | ❓ unknown | no local revision recorded |
| [jinaai/jina-reranker-v3](https://huggingface.co/jinaai/jina-reranker-v3) | HF | gy001, wlcb001 | - | `d7d7e73b` · 2026-08-10 | ❓ unknown | no local revision recorded |
| [jd-opensource/JoyAI-Image-Edit-Diffusers](https://modelscope.cn/models/jd-opensource/JoyAI-Image-Edit-Diffusers) | MS | gy003 | - | master · 2026-05-09 | ❓ unknown | no local download timestamp |
| [jd-opensource/JoyAI-Video-Edit-Diffusers](https://modelscope.cn/models/jd-opensource/JoyAI-Video-Edit-Diffusers) | MS | gy003 | - | master · 2026-10-19 | ❓ unknown | no local download timestamp |
| [Kwai-Keye/Keye-VL-8B-Preview](https://huggingface.co/Kwai-Keye/Keye-VL-8B-Preview) | HF | gy001, wlcb001 | - | `3d3f8acc` · 2026-02-10 | ❓ unknown | no local revision recorded |
| [moonshotai/Kimi-K2-Instruct](https://huggingface.co/moonshotai/Kimi-K2-Instruct) | HF | gy001, wlcb001 | - | `fd1984e2` · 2026-04-23 | ❓ unknown | no local revision recorded |
| [moonshotai/Kimi-K2-Thinking](https://modelscope.cn/models/moonshotai/Kimi-K2-Thinking) | MS | gy003, gy001, wlcb001 | - | master · 2026-01-30 | ❓ unknown | no local download timestamp |
| [unsloth/Kimi-K2-Thinking-BF16](https://modelscope.cn/models/unsloth/Kimi-K2-Thinking-BF16) | MS | gy001, wlcb001 | - | master · 2025-11-07 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Kimi-K2-Thinking-Pruning](https://modelscope.cn/models/vllm-ascend/Kimi-K2-Thinking-Pruning) | MS | gy001, wlcb001 | - | master · 2025-12-03 | ❓ unknown | no local download timestamp |
| [moonshotai/Kimi-K2.5](https://huggingface.co/moonshotai/Kimi-K2.5) | HF | gy001, wlcb001 | - | `94b44e57` · 2026-11-20 | ❓ unknown | no local revision recorded |
| [z-lab/Kimi-K2.5-DFlash](https://modelscope.cn/models/z-lab/Kimi-K2.5-DFlash) | MS | gy003 | - | master · 2026-04-19 | ❓ unknown | no local download timestamp |
| [z-lab/kimi-k2.5-Dflash](https://modelscope.cn/models/z-lab/kimi-k2.5-Dflash) | MS | sh001 | - | master · 2026-04-19 | ❓ unknown | no local download timestamp |
| [lightseekorg/kimi-k2.5-eagle3](https://modelscope.cn/models/lightseekorg/kimi-k2.5-eagle3) | MS | gy003, gy001, wlcb001 | - | master · 2026-04-21 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Kimi-K2.5-W4A8](https://modelscope.cn/models/Eco-Tech/Kimi-K2.5-W4A8) | MS | gy003, gy001, wlcb001 | - | master · 2026-03-09 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Kimi-K2.5-w4a8](https://modelscope.cn/models/Eco-Tech/Kimi-K2.5-w4a8) | MS | gy003 | - | master · 2026-03-09 | ❓ unknown | no local download timestamp |
| [lightseekorg/kimi-k2.6-eagle3](https://modelscope.cn/models/lightseekorg/kimi-k2.6-eagle3) | MS | gy003, gy001, wlcb001, sh001 | - | master · 2026-04-21 | ❓ unknown | no local download timestamp |
| [lightseekorg/kimi-k2.6-eagle3-mla](https://modelscope.cn/models/lightseekorg/kimi-k2.6-eagle3-mla) | MS | sh001 | - | master · 2026-06-10 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Kimi-K2.6-w4a8](https://modelscope.cn/models/Eco-Tech/Kimi-K2.6-w4a8) | MS | gy003, gy001, wlcb001 | - | master · 2026-04-27 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Kimi-K2.7-Code-w4a8](https://modelscope.cn/models/Eco-Tech/Kimi-K2.7-Code-w4a8) | MS | gy003 | - | master · 2026-06-17 | ❓ unknown | no local download timestamp |
| [RadixArk/Kimi-K3-DSpark](https://modelscope.cn/models/RadixArk/Kimi-K3-DSpark) | MS | gy003 | - | master · 2026-08-17 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Kimi-K3-DSpark-MLA-NPU](https://modelscope.cn/models/Eco-Tech/Kimi-K3-DSpark-MLA-NPU) | MS | gy003 | - | master · 2026-12-02 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Kimi-K3-DSpark-MLA-NPU-12L](https://modelscope.cn/models/Eco-Tech/Kimi-K3-DSpark-MLA-NPU-12L) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Kimi-K3-w4a8](https://modelscope.cn/models/Eco-Tech/Kimi-K3-w4a8) | MS | gy003 | - | master · 2026-08-28 | ❓ unknown | no local download timestamp |
| [sgl-npu/Kimi-K3-W4A8](https://modelscope.cn/models/sgl-npu/Kimi-K3-W4A8) | MS | gy003 | - | master · 2026-07-28 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Kimi-K3-w4a8-12L](https://modelscope.cn/models/Eco-Tech/Kimi-K3-w4a8-12L) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [CuiZ2007/Kimi-K3-w4a8-experts256](https://modelscope.cn/models/CuiZ2007/Kimi-K3-w4a8-experts256) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Kimi-K3-w4a8-mxfp-quarot](https://modelscope.cn/models/Eco-Tech/Kimi-K3-w4a8-mxfp-quarot) | MS | sh001 | - | master · 2026-11-25 | ❓ unknown | no local download timestamp |
| [CuiZ2007/Kimi-K3-w4a8-mxfp-QuaRot-experts256](https://modelscope.cn/models/CuiZ2007/Kimi-K3-w4a8-mxfp-QuaRot-experts256) | MS | sh001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Kimi-K3.1-Pro-w4a8](https://modelscope.cn/models/Eco-Tech/Kimi-K3.1-Pro-w4a8) | MS | gy003 | - | master · 2026-11-04 | ❓ unknown | no local download timestamp |
| [Ares8364/Kimi-K3.1-Pro-w4a8-e256](https://modelscope.cn/models/Ares8364/Kimi-K3.1-Pro-w4a8-e256) | MS | gy003 | - | master · 2026-11-18 | ❓ unknown | no local download timestamp |
| [g30086705/Kimi-K3.1-Pro-w4a8-mxfp-EP256](https://modelscope.cn/models/g30086705/Kimi-K3.1-Pro-w4a8-mxfp-EP256) | MS | sh001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [moonshotai/Kimi-Linear-48B-A3B-Instruct](https://modelscope.cn/models/moonshotai/Kimi-Linear-48B-A3B-Instruct) | MS | gy001, wlcb001 | - | master · 2026-01-08 | ❓ unknown | no local download timestamp |
| [moonshotai/Kimi-VL-A3B-Instruct](https://modelscope.cn/models/moonshotai/Kimi-VL-A3B-Instruct) | MS | gy003 | - | master · 2026-01-30 | ❓ unknown | no local download timestamp |
| [poolside/Laguna-XS.2](https://modelscope.cn/models/poolside/Laguna-XS.2) | MS | gy003 | - | master · 2026-09-22 | ❓ unknown | no local download timestamp |
| [LiquidAI/LFM2-8B-A1B](https://modelscope.cn/models/LiquidAI/LFM2-8B-A1B) | MS | gy003 | - | master · 2026-11-09 | ❓ unknown | no local download timestamp |
| [LiquidAI/LFM2.5-1.2B-Instruct](https://modelscope.cn/models/LiquidAI/LFM2.5-1.2B-Instruct) | MS | gy003 | - | master · 2026-11-04 | ❓ unknown | no local download timestamp |
| [LiquidAI/LFM2.5-1.2B-Instruct](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct) | HF | gy001, wlcb001 | - | `b9d816ab` · 2026-11-03 | ❓ unknown | no local revision recorded |
| [LiquidAI/LFM2.5-VL-1.6B](https://modelscope.cn/models/LiquidAI/LFM2.5-VL-1.6B) | MS | gy003 | - | master · 2026-07-15 | ❓ unknown | no local download timestamp |
| [inclusionAI/Ling-lite](https://modelscope.cn/models/inclusionAI/Ling-lite) | MS | gy003 | - | master · 2025-12-30 | ❓ unknown | no local download timestamp |
| [robbyant/lingbot-world-v2-14b-causal-fast-diffusers](https://huggingface.co/robbyant/lingbot-world-v2-14b-causal-fast-diffusers) | HF | hk001, gy003, gy001, wlcb001 | - | `59cccf49` · 2026-07-08 | ❓ unknown | no local revision recorded |
| [inclusionAI/LLaDA-Image](https://modelscope.cn/models/inclusionAI/LLaDA-Image) | MS | gy003 | - | master · 2026-09-28 | ❓ unknown | no local download timestamp |
| [inclusionAI/LLaDA2.0-flash](https://modelscope.cn/models/inclusionAI/LLaDA2.0-flash) | MS | gy003 | - | master · 2025-12-30 | ❓ unknown | no local download timestamp |
| [inclusionAI/LLaDA2.0-mini](https://modelscope.cn/models/inclusionAI/LLaDA2.0-mini) | MS | gy003 | - | master · 2026-04-13 | ❓ unknown | no local download timestamp |
| [JackFram/llama-160m](https://huggingface.co/JackFram/llama-160m) | HF | gy001, wlcb001 | - | `aca9b687` · 2024-01-04 | ❓ unknown | no local revision recorded |
| [vllm-ascend/llama-160m](https://modelscope.cn/models/vllm-ascend/llama-160m) | MS | gy001, wlcb001 | - | master · 2025-07-09 | ❓ unknown | no local download timestamp |
| [vllm-ascend/llama-160m-accelerator](https://modelscope.cn/models/vllm-ascend/llama-160m-accelerator) | MS | gy001, wlcb001 | - | master · 2025-07-09 | ❓ unknown | no local download timestamp |
| [LLM-Research/Llama-2-7B](https://modelscope.cn/models/LLM-Research/Llama-2-7B) | MS | gy003 | - | master · 2024-09-03 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Llama-2-7b-hf](https://modelscope.cn/models/vllm-ascend/Llama-2-7b-hf) | MS | gy001, wlcb001 | - | master · 2025-11-10 | ❓ unknown | no local download timestamp |
| [vllm-ascend/llama-2-7b-sql-lora-test](https://modelscope.cn/models/vllm-ascend/llama-2-7b-sql-lora-test) | MS | gy003, gy001, wlcb001 | - | master · 2025-11-10 | ❓ unknown | no local download timestamp |
| [yard1/llama-2-7b-sql-lora-test](https://huggingface.co/yard1/llama-2-7b-sql-lora-test) | HF | gy001, wlcb001 | - | `0dfa347e` · 2023-11-27 | ❓ unknown | no local revision recorded |
| [AI-ModelScope/Llama-3.1-8B-Instruct](https://modelscope.cn/models/AI-ModelScope/Llama-3.1-8B-Instruct) | MS | gy003 | - | master · 2024-09-26 | ❓ unknown | no local download timestamp |
| [meta-llama/Llama-3.1-8B-Instruct](https://modelscope.cn/models/meta-llama/Llama-3.1-8B-Instruct) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [pbevan11/llama-3.1-8b-ocr-correction](https://modelscope.cn/models/pbevan11/llama-3.1-8b-ocr-correction) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [nvidia/llama-3.1-nemoguard-8b-topic-control](https://modelscope.cn/models/nvidia/llama-3.1-nemoguard-8b-topic-control) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [nvidia/Llama-3.1-Nemotron-Nano-VL-8B-V1](https://huggingface.co/nvidia/Llama-3.1-Nemotron-Nano-VL-8B-V1) | HF | gy001, wlcb001 | - | `437f4e28` · 2025-12-04 | ❓ unknown | no local revision recorded |
| [LLM-Research/Llama-3.2-11B-Vision-Instruct](https://modelscope.cn/models/LLM-Research/Llama-3.2-11B-Vision-Instruct) | MS | gy003 | - | master · 2025-02-26 | ❓ unknown | no local download timestamp |
| [LLM-Research/Llama-3.2-1B](https://modelscope.cn/models/LLM-Research/Llama-3.2-1B) | MS | gy003 | - | master · 2024-10-24 | ❓ unknown | no local download timestamp |
| [LLM-Research/Llama-3.2-1B-Instruct](https://modelscope.cn/models/LLM-Research/Llama-3.2-1B-Instruct) | MS | gy003 | - | master · 2025-02-26 | ❓ unknown | no local download timestamp |
| [meta-llama/Llama-3.2-1B-Instruct](https://modelscope.cn/models/meta-llama/Llama-3.2-1B-Instruct) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [codelion/Llama-3.2-1B-Instruct-tool-calling-lora](https://huggingface.co/codelion/Llama-3.2-1B-Instruct-tool-calling-lora) | HF | gy003 | - | `0a3a3a1d` · 2025-07-18 | ❓ unknown | no local revision recorded |
| [LLM-Research/Llama-3.2-3B-Instruct](https://modelscope.cn/models/LLM-Research/Llama-3.2-3B-Instruct) | MS | gy001, wlcb001 | - | master · 2025-02-26 | ❓ unknown | no local download timestamp |
| [meta-llama/Llama-3.2-3B-Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | HF | gy001, wlcb001 | - | `0cb88a4f` · 2024-10-24 | ❓ unknown | no local revision recorded |
| [vllm-ascend/Llama-3.2-3B-Instruct](https://modelscope.cn/models/vllm-ascend/Llama-3.2-3B-Instruct) | MS | gy003, gy001, wlcb001 | - | master · 2025-12-22 | ❓ unknown | no local download timestamp |
| [meta-llama/Llama-4-Scout-17B-16E-Instruct](https://modelscope.cn/models/meta-llama/Llama-4-Scout-17B-16E-Instruct) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [kingabzpro/Llama-4-Scout-17B-16E-Instruct-Medical-ChatBot](https://huggingface.co/kingabzpro/Llama-4-Scout-17B-16E-Instruct-Medical-ChatBot) | HF | gy003 | - | `b553745e` · 2025-04-09 | ❓ unknown | no local revision recorded |
| [vllm-ascend/llama-68m](https://modelscope.cn/models/vllm-ascend/llama-68m) | MS | gy001, wlcb001 | - | master · 2025-07-09 | ❓ unknown | no local download timestamp |
| [nvidia/llama-nemotron-embed-1b-v2](https://huggingface.co/nvidia/llama-nemotron-embed-1b-v2) | HF | gy001, wlcb001 | - | `113abe4a` · 2026-05-20 | ❓ unknown | no local revision recorded |
| [nvidia/llama-nemotron-embed-vl-1b-v2](https://huggingface.co/nvidia/llama-nemotron-embed-vl-1b-v2) | HF | gy001, wlcb001 | - | `582e3bf7` · 2026-07-07 | ❓ unknown | no local revision recorded |
| [nvidia/llama-nemotron-rerank-1b-v2](https://huggingface.co/nvidia/llama-nemotron-rerank-1b-v2) | HF | gy001, wlcb001 | - | `82876565` · 2026-08-26 | ❓ unknown | no local revision recorded |
| [nvidia/llama-nemotron-rerank-vl-1b-v2](https://huggingface.co/nvidia/llama-nemotron-rerank-vl-1b-v2) | HF | gy001, wlcb001 | - | `b8a9987b` · 2026-10-01 | ❓ unknown | no local revision recorded |
| [Salesforce/Llama-xLAM-2-8B-fc-r](https://huggingface.co/Salesforce/Llama-xLAM-2-8B-fc-r) | HF | gy001, wlcb001 | - | `a0efe39a` · 2025-05-06 | ❓ unknown | no local revision recorded |
| [jeeejeee/llama32-3b-text2sql-spider](https://huggingface.co/jeeejeee/llama32-3b-text2sql-spider) | HF | gy003, gy001, wlcb001 | - | `1e3fef0f` · 2025-11-17 | ❓ unknown | no local revision recorded |
| [vllm-ascend/llama32-3b-text2sql-spider](https://modelscope.cn/models/vllm-ascend/llama32-3b-text2sql-spider) | MS | gy001, wlcb001 | - | master · 2025-12-22 | ❓ unknown | no local download timestamp |
| [llava-hf/llava-1.5-7b-hf](https://huggingface.co/llava-hf/llava-1.5-7b-hf) | HF | gy001, wlcb001 | - | `b234b804` · 2025-06-06 | ❓ unknown | no local revision recorded |
| [lmms-lab/llava-next-72b](https://modelscope.cn/models/lmms-lab/llava-next-72b) | MS | gy003 | - | master · 2024-10-06 | ❓ unknown | no local download timestamp |
| [llava-hf/LLaVA-NeXT-Video-7B-hf](https://huggingface.co/llava-hf/LLaVA-NeXT-Video-7B-hf) | HF | gy001, wlcb001 | - | `f417d9ed` · 2025-11-11 | ❓ unknown | no local revision recorded |
| [llava-hf/llava-onevision-qwen2-0.5b-ov-hf](https://huggingface.co/llava-hf/llava-onevision-qwen2-0.5b-ov-hf) | HF | gy001, wlcb001 | - | `74dd0bf8` · 2025-06-18 | ❓ unknown | no local revision recorded |
| [lmms-lab/llava-onevision-qwen2-7b-ov](https://modelscope.cn/models/lmms-lab/llava-onevision-qwen2-7b-ov) | MS | gy003 | - | master · 2024-10-06 | ❓ unknown | no local download timestamp |
| [AI-ModelScope/llava-v1.6-34b](https://modelscope.cn/models/AI-ModelScope/llava-v1.6-34b) | MS | gy003 | - | master · 2024-02-01 | ❓ unknown | no local download timestamp |
| [llava-hf/llava-v1.6-mistral-7b-hf](https://huggingface.co/llava-hf/llava-v1.6-mistral-7b-hf) | HF | gy001, wlcb001 | - | `2424fdd4` · 2025-12-22 | ❓ unknown | no local revision recorded |
| [meituan-longcat/LongCat-Image](https://modelscope.cn/models/meituan-longcat/LongCat-Image) | MS | gy001, wlcb001 | - | master · 2025-12-16 | ❓ unknown | no local download timestamp |
| [Lightricks/LTX-2](https://modelscope.cn/models/Lightricks/LTX-2) | MS | gy003 | - | master · 2026-10-28 | ❓ unknown | no local download timestamp |
| [mistralai/Magistral-Small-2509](https://huggingface.co/mistralai/Magistral-Small-2509) | HF | gy001, wlcb001 | - | `a31cc96a` · 2026-02-23 | ❓ unknown | no local revision recorded |
| [mistralai/Mamba-Codestral-7B-v0.1](https://modelscope.cn/models/mistralai/Mamba-Codestral-7B-v0.1) | MS | gy001 | - | master · 2025-07-25 | ❓ unknown | no local download timestamp |
| [LLM-Research/Meta-Llama-3-8B-Instruct](https://modelscope.cn/models/LLM-Research/Meta-Llama-3-8B-Instruct) | MS | gy003 | - | master · 2025-06-23 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Meta-Llama-3-8B-Instruct](https://modelscope.cn/models/vllm-ascend/Meta-Llama-3-8B-Instruct) | MS | gy001, wlcb001 | - | master · 2025-04-18 | ❓ unknown | no local download timestamp |
| [LLM-Research/Meta-Llama-3.1-70B-Instruct](https://modelscope.cn/models/LLM-Research/Meta-Llama-3.1-70B-Instruct) | MS | gy003 | - | master · 2025-02-26 | ❓ unknown | no local download timestamp |
| [LLM-Research/Meta-Llama-3.1-8B-Instruct](https://modelscope.cn/models/LLM-Research/Meta-Llama-3.1-8B-Instruct) | MS | gy003, gy001, wlcb001, sh001 | - | master · 2025-02-26 | ❓ unknown | no local download timestamp |
| [Nutanix/Meta-Llama-3.1-8B-Instruct_lora_4_alpha_16](https://huggingface.co/Nutanix/Meta-Llama-3.1-8B-Instruct_lora_4_alpha_16) | HF | gy003 | - | - | ❓ unknown | HTTP 401 (private/gated) |
| [XiaomiMiMo/MiMo-7B-RL](https://modelscope.cn/models/XiaomiMiMo/MiMo-7B-RL) | MS | gy003 | - | master · 2026-11-30 | ❓ unknown | no local download timestamp |
| [iridiumine/MiMo-V2-Flash-W8A8](https://modelscope.cn/models/iridiumine/MiMo-V2-Flash-W8A8) | MS | gy003 | - | master · 2026-06-22 | ❓ unknown | no local download timestamp |
| [solinliu/MiMo-V2.5-W8A8](https://modelscope.cn/models/solinliu/MiMo-V2.5-W8A8) | MS | gy003 | - | master · 2026-06-16 | ❓ unknown | no local download timestamp |
| [XiaomiMiMo/MiMo-VL-7B-RL](https://modelscope.cn/models/XiaomiMiMo/MiMo-VL-7B-RL) | MS | gy003 | - | master · 2026-11-30 | ❓ unknown | no local download timestamp |
| [opendatalab/MinerU2.5-2509-1.2B](https://modelscope.cn/models/opendatalab/MinerU2.5-2509-1.2B) | MS | gy001, wlcb001 | - | master · 2026-04-09 | ❓ unknown | no local download timestamp |
| [inclusionAI/Ming-Image-0.2-Design](https://huggingface.co/inclusionAI/Ming-Image-0.2-Design) | HF | gy003 | - | `0d203f80` · 2026-12-01 | ❓ unknown | no local revision recorded |
| [openbmb/MiniCPM-2B-sft-bf16](https://huggingface.co/openbmb/MiniCPM-2B-sft-bf16) | HF | gy003 | - | `4ec16344` · 2024-09-07 | ❓ unknown | no local revision recorded |
| [openbmb/MiniCPM-2B-sft-bf16](https://modelscope.cn/models/openbmb/MiniCPM-2B-sft-bf16) | MS | gy001, wlcb001 | - | master · 2024-09-07 | ❓ unknown | no local download timestamp |
| [openbmb/MiniCPM-Llama3-V-2_5](https://huggingface.co/openbmb/MiniCPM-Llama3-V-2_5) | HF | gy001, wlcb001 | - | `fd7f352f` · 2025-01-15 | ❓ unknown | no local revision recorded |
| [openbmb/MiniCPM-o-2_6](https://modelscope.cn/models/openbmb/MiniCPM-o-2_6) | MS | gy003 | - | master · 2026-11-09 | ❓ unknown | no local download timestamp |
| [openbmb/MiniCPM-o-4_5](https://huggingface.co/openbmb/MiniCPM-o-4_5) | HF | gy003, gy001, wlcb001, sh001 | - | `fb09628e` · 2026-11-09 | ❓ unknown | no local revision recorded |
| [openbmb/MiniCPM-V-2_6](https://modelscope.cn/models/openbmb/MiniCPM-V-2_6) | MS | gy003, gy001, wlcb001 | - | master · 2025-06-15 | ❓ unknown | no local download timestamp |
| [openbmb/MiniCPM-V-4_5](https://modelscope.cn/models/openbmb/MiniCPM-V-4_5) | MS | gy001, wlcb001 | - | master · 2026-11-09 | ❓ unknown | no local download timestamp |
| [OpenBMB/MiniCPM3-4B](https://modelscope.cn/models/OpenBMB/MiniCPM3-4B) | MS | gy003 | - | master · 2025-05-14 | ❓ unknown | no local download timestamp |
| [OpenBMB/MiniCPM4-0.5B](https://huggingface.co/OpenBMB/MiniCPM4-0.5B) | HF | gy003 | - | `5253c7fc` · 2025-10-20 | ❓ unknown | no local revision recorded |
| [OpenBMB/MiniCPM4-0.5B](https://modelscope.cn/models/OpenBMB/MiniCPM4-0.5B) | MS | gy001, wlcb001 | - | master · 2025-10-20 | ❓ unknown | no local download timestamp |
| [jeeejeee/minicpmv25-lora-pokemon](https://huggingface.co/jeeejeee/minicpmv25-lora-pokemon) | HF | gy001, wlcb001 | - | `296306db` · 2024-09-27 | ❓ unknown | no local revision recorded |
| [MiniMax/MiniMax-H3](https://modelscope.cn/models/MiniMax/MiniMax-H3) | MS | gy003 | - | master · 2026-11-20 | ❓ unknown | no local download timestamp |
| [MiniMaxAI/MiniMax-H3](https://huggingface.co/MiniMaxAI/MiniMax-H3) | HF | gy003, gy001, wlcb001, sh001 | - | `12253298` · 2026-11-24 | ❓ unknown | no local revision recorded |
| [MiniMaxAI/MiniMax-H3-Image](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image) | HF | gy003, gy001, wlcb001, sh001, sh002 | - | `8ced6006` · 2026-11-16 | ❓ unknown | no local revision recorded |
| [lightx2v/Minimax-h3-Turbo](https://huggingface.co/lightx2v/Minimax-h3-Turbo) | HF | gy003, sh001 | - | `ff0edf44` · 2026-11-24 | ❓ unknown | no local revision recorded |
| [MiniMaxAi/MiniMax-M1-40k](https://huggingface.co/MiniMaxAi/MiniMax-M1-40k) | HF | gy001, wlcb001 | - | `2d1d1c2f` · 2025-07-07 | ❓ unknown | no local revision recorded |
| [MiniMaxAI/MiniMax-M2](https://huggingface.co/MiniMaxAI/MiniMax-M2) | HF | gy001, wlcb001 | - | `2a610462` · 2026-11-19 | ❓ unknown | no local revision recorded |
| [cyankiwi/MiniMax-M2-BF16](https://modelscope.cn/models/cyankiwi/MiniMax-M2-BF16) | MS | gy003 | - | master · 2025-11-09 | ❓ unknown | no local download timestamp |
| [sgl-npu/MiniMax-M2.5-eagel-model-0318](https://modelscope.cn/models/sgl-npu/MiniMax-M2.5-eagel-model-0318) | MS | gy003 | - | master · 2026-09-28 | ❓ unknown | no local download timestamp |
| [vllm-ascend/MiniMax-M2.5-eagel-model-0318](https://modelscope.cn/models/vllm-ascend/MiniMax-M2.5-eagel-model-0318) | MS | gy001, wlcb001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [sgl-npu/MiniMax-M2.5-eagel-model-0318_bak](https://modelscope.cn/models/sgl-npu/MiniMax-M2.5-eagel-model-0318_bak) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/MiniMax-M2.5-eagle-model-0318](https://modelscope.cn/models/vllm-ascend/MiniMax-M2.5-eagle-model-0318) | MS | gy003, gy001, wlcb001 | - | master · 2026-04-27 | ❓ unknown | no local download timestamp |
| [IamBerbec/MiniMax-M2.5-Eagle3](https://huggingface.co/IamBerbec/MiniMax-M2.5-Eagle3) | HF | gy003 | - | `61751989` · 2026-07-22 | ❓ unknown | no local revision recorded |
| [popowww/MiniMax-M2.5-Eagle3](https://modelscope.cn/models/popowww/MiniMax-M2.5-Eagle3) | MS | gy001, wlcb001 | - | master · 2026-04-22 | ❓ unknown | no local download timestamp |
| [Eco-Tech/MiniMax-M2.5-w8a8-QuaRot](https://modelscope.cn/models/Eco-Tech/MiniMax-M2.5-w8a8-QuaRot) | MS | gy003, gy001, wlcb001 | - | master · 2026-03-19 | ❓ unknown | no local download timestamp |
| [Eco-Tech/MiniMax-M2.7-eagle-model-short](https://modelscope.cn/models/Eco-Tech/MiniMax-M2.7-eagle-model-short) | MS | gy003 | - | master · 2026-06-04 | ❓ unknown | no local download timestamp |
| [vllm-ascend/MiniMax-M2.7-W8A8-MXFP8-QuaRot](https://modelscope.cn/models/vllm-ascend/MiniMax-M2.7-W8A8-MXFP8-QuaRot) | MS | sh001 | - | master · 2026-06-22 | ❓ unknown | no local download timestamp |
| [vllm-ascend/MiniMax-M2.7-w8a8-QuaRot](https://modelscope.cn/models/vllm-ascend/MiniMax-M2.7-w8a8-QuaRot) | MS | cn12-001, mind3, aiframe, gy003, gy001, wlcb001 | - | master · 2026-06-02 | ❓ unknown | no local download timestamp |
| [vllm-ascend/MiniMax-M2.7-w8a8c8-QuaRot](https://modelscope.cn/models/vllm-ascend/MiniMax-M2.7-w8a8c8-QuaRot) | MS | gy001, wlcb001 | - | master · 2026-06-03 | ❓ unknown | no local download timestamp |
| [MiniMax/MiniMax-M3](https://modelscope.cn/models/MiniMax/MiniMax-M3) | MS | gy003, gy001, wlcb001 | - | master · 2026-11-19 | ❓ unknown | no local download timestamp |
| [nv-community/MiniMax-M3-DSpark](https://modelscope.cn/models/nv-community/MiniMax-M3-DSpark) | MS | gy003 | - | master · 2026-07-23 | ❓ unknown | no local download timestamp |
| [Inferact/MiniMax-M3-EAGLE3](https://modelscope.cn/models/Inferact/MiniMax-M3-EAGLE3) | MS | gy003, gy001, wlcb001 | - | master · 2026-06-13 | ❓ unknown | no local download timestamp |
| [Inferact/MiniMax-M3-EAGLE3-GQA](https://modelscope.cn/models/Inferact/MiniMax-M3-EAGLE3-GQA) | MS | gy003, gy001, wlcb001, sh001, sh002 | - | master · 2026-07-15 | ❓ unknown | no local download timestamp |
| [MiniMax/MiniMax-M3-MXFP8](https://modelscope.cn/models/MiniMax/MiniMax-M3-MXFP8) | MS | sh001, sh002 | - | master · 2026-07-11 | ❓ unknown | no local download timestamp |
| [Eco-Tech/MiniMax-M3-w8a8](https://modelscope.cn/models/Eco-Tech/MiniMax-M3-w8a8) | MS | gy003 | - | master · 2026-07-07 | ❓ unknown | no local download timestamp |
| [Eco-Tech/MiniMax-M3-w8a8-0626](https://modelscope.cn/models/Eco-Tech/MiniMax-M3-w8a8-0626) | MS | gy003, gy001, wlcb001 | - | master · 2026-07-12 | ❓ unknown | no local download timestamp |
| [vllm-ascend/MiniMax-M3.1-Flash-W4A8](https://modelscope.cn/models/vllm-ascend/MiniMax-M3.1-Flash-W4A8) | MS | gy003 | - | master · 2026-11-25 | ❓ unknown | no local download timestamp |
| [MiniMaxAI/MiniMax-Music3](https://huggingface.co/MiniMaxAI/MiniMax-Music3) | HF | gy003 | - | `1b525ccb` · 2026-10-26 | ❓ unknown | no local revision recorded |
| [MiniMaxAI/MiniMax-VL-01](https://huggingface.co/MiniMaxAI/MiniMax-VL-01) | HF | gy001, wlcb001 | - | `308b7993` · 2025-07-03 | ❓ unknown | no local revision recorded |
| [LBH-123-AI/Minimax_h3_latent_Upscaler](https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler) | HF | gy003, sh001 | - | `85a01870` · 2026-11-10 | ❓ unknown | no local revision recorded |
| [mistralai/Ministral-3-3B-Instruct-2512](https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512) | HF | gy001, wlcb001 | - | `d07744a1` · 2026-11-24 | ❓ unknown | no local revision recorded |
| [mistralai/Ministral-3-3B-Instruct-2512-BF16](https://modelscope.cn/models/mistralai/Ministral-3-3B-Instruct-2512-BF16) | MS | gy001 | - | master · 2026-11-25 | ❓ unknown | no local download timestamp |
| [mistralai/Ministral-3-8B-Instruct-2512-BF16](https://modelscope.cn/models/mistralai/Ministral-3-8B-Instruct-2512-BF16) | MS | gy001 | - | master · 2026-11-25 | ❓ unknown | no local download timestamp |
| [mistralai/Ministral-8B-Instruct-2410](https://huggingface.co/mistralai/Ministral-8B-Instruct-2410) | HF | gy001, wlcb001 | - | `2f494a19` · 2025-07-31 | ❓ unknown | no local revision recorded |
| [nv-community/Minitron-8B-Base](https://modelscope.cn/models/nv-community/Minitron-8B-Base) | MS | gy001, wlcb001 | - | master · 2025-02-15 | ❓ unknown | no local download timestamp |
| [mistralai/Mistral-7B-Instruct-v0.1](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1) | HF | gy001, wlcb001 | - | `b1e7b9fc` · 2026-11-24 | ❓ unknown | no local revision recorded |
| [mistralai/Mistral-7B-Instruct-v0.2](https://modelscope.cn/models/mistralai/Mistral-7B-Instruct-v0.2) | MS | gy003 | - | master · 2026-11-30 | ❓ unknown | no local download timestamp |
| [LLM-Research/Mistral-7B-Instruct-v0.3](https://modelscope.cn/models/LLM-Research/Mistral-7B-Instruct-v0.3) | MS | gy003 | - | master · 2024-09-11 | ❓ unknown | no local download timestamp |
| [mistralai/Mistral-7B-Instruct-v0.3](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3) | HF | gy001, wlcb001 | - | `c170c708` · 2025-12-03 | ❓ unknown | no local revision recorded |
| [mistralai/Mistral-Small-3.1-24B-Instruct-2503](https://modelscope.cn/models/mistralai/Mistral-Small-3.1-24B-Instruct-2503) | MS | gy003, gy001, wlcb001 | - | master · 2026-11-30 | ❓ unknown | no local download timestamp |
| [mistralai/Mistral-Small-3.2-24B-Instruct-2506](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506) | HF | gy001, wlcb001 | - | `95a6d26c` · 2025-12-22 | ❓ unknown | no local revision recorded |
| [mistralai/Mistral-Small-4-119B-2603](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | HF | gy001, wlcb001 | - | `7ecb947b` · 2026-11-24 | ❓ unknown | no local revision recorded |
| [mistralai/Mixtral-8x7B-Instruct-v0.1](https://modelscope.cn/models/mistralai/Mixtral-8x7B-Instruct-v0.1) | MS | gy001, wlcb001 | - | master · 2026-11-30 | ❓ unknown | no local download timestamp |
| [LLM-Research/Molmo-7B-D-0924](https://modelscope.cn/models/LLM-Research/Molmo-7B-D-0924) | MS | gy001, wlcb001 | - | master · 2025-12-16 | ❓ unknown | no local download timestamp |
| [allenai/Molmo2-8B](https://modelscope.cn/models/allenai/Molmo2-8B) | MS | gy001 | - | master · 2026-01-23 | ❓ unknown | no local download timestamp |
| [moonshotai/Moonlight-16B-A3B-Instruct](https://modelscope.cn/models/moonshotai/Moonlight-16B-A3B-Instruct) | MS | gy003 | - | master · 2026-01-30 | ❓ unknown | no local download timestamp |
| [OpenMOSS-Team/MOSS-Audio-Tokenizer-v2](https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-v2) | HF | gy001, wlcb001, sh001 | - | `f6e20e54` · 2026-06-11 | ❓ unknown | no local revision recorded |
| [OpenMOSS-Team/MOSS-Image-Base](https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base) | HF | hk001, gy003, gy001, wlcb001 | - | `85975793` · 2026-10-21 | ❓ unknown | no local revision recorded |
| [OpenMOSS-Team/MOSS-Image-SFT](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT) | HF | hk001, gy001, wlcb001 | - | `f972bd4b` · 2026-10-21 | ❓ unknown | no local revision recorded |
| [OpenMOSS-Team/MOSS-TTS-Local-Transformer-v1.5](https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Local-Transformer-v1.5) | HF | gy001, wlcb001, sh001 | - | `d6c6076c` · 2026-11-28 | ❓ unknown | no local revision recorded |
| [openmoss/MOSS-VL-Instruct-0708](https://modelscope.cn/models/openmoss/MOSS-VL-Instruct-0708) | MS | gy001, wlcb001 | - | master · 2026-11-27 | ❓ unknown | no local download timestamp |
| [openmoss/MOVA-360p](https://modelscope.cn/models/openmoss/MOVA-360p) | MS | gy003 | - | master · 2026-02-15 | ❓ unknown | no local download timestamp |
| [cross-encoder/ms-marco-MiniLM-L-6-v2](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2) | HF | gy001, wlcb001 | - | `233902d2` · 2026-08-09 | ❓ unknown | no local revision recorded |
| [cross-encoder/ms-marco-MiniLM-L6-v2](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2) | HF | gy003 | - | `233902d2` · 2026-08-09 | ❓ unknown | no local revision recorded |
| [dengcao/ms-marco-MiniLM-L6-v2](https://modelscope.cn/models/dengcao/ms-marco-MiniLM-L6-v2) | MS | gy001, wlcb001 | - | master · 2025-06-14 | ❓ unknown | no local download timestamp |
| [cross-encoder/ms-marco-TinyBERT-L-2-v2](https://huggingface.co/cross-encoder/ms-marco-TinyBERT-L-2-v2) | HF | gy001, wlcb001 | - | `81d1926f` · 2025-08-29 | ❓ unknown | no local revision recorded |
| [Rami/multi-label-class-classification-on-github-issues](https://huggingface.co/Rami/multi-label-class-classification-on-github-issues) | HF | gy001, wlcb001 | - | `2d82089b` · 2023-01-11 | ❓ unknown | no local revision recorded |
| [intfloat/multilingual-e5-base](https://huggingface.co/intfloat/multilingual-e5-base) | HF | gy001, wlcb001 | - | `d1287505` · 2026-04-02 | ❓ unknown | no local revision recorded |
| [intfloat/multilingual-e5-small](https://modelscope.cn/models/intfloat/multilingual-e5-small) | MS | gy003 | - | master · 2026-04-03 | ❓ unknown | no local download timestamp |
| [intfloat/multilingual-e5-small](https://huggingface.co/intfloat/multilingual-e5-small) | HF | gy001, wlcb001 | - | `614241f6` · 2026-04-02 | ❓ unknown | no local revision recorded |
| [mixedbread-ai/mxbai-rerank-base-v2](https://huggingface.co/mixedbread-ai/mxbai-rerank-base-v2) | HF | gy001, wlcb001 | - | `3ea9d4df` · 2026-04-08 | ❓ unknown | no local revision recorded |
| [nvidia/nemotron-colembed-vl-4b-v2](https://huggingface.co/nvidia/nemotron-colembed-vl-4b-v2) | HF | gy001, wlcb001 | - | `0ed152d9` · 2026-02-21 | ❓ unknown | no local revision recorded |
| [AI-ModelScope/Nemotron-Mini-4B-Instruct](https://modelscope.cn/models/AI-ModelScope/Nemotron-Mini-4B-Instruct) | MS | gy001, wlcb001 | - | master · 2025-02-15 | ❓ unknown | no local download timestamp |
| [nvidia/NVIDIA-Nemotron-Parse-v1.1](https://huggingface.co/nvidia/NVIDIA-Nemotron-Parse-v1.1) | HF | gy001, wlcb001 | - | `6c8e17ba` · 2026-10-20 | ❓ unknown | no local revision recorded |
| [AI-ModelScope/NVLM-D-72B](https://modelscope.cn/models/AI-ModelScope/NVLM-D-72B) | MS | gy001, wlcb001 | - | master · 2025-01-15 | ❓ unknown | no local download timestamp |
| [allenai/OLMo-2-0425-1B](https://modelscope.cn/models/allenai/OLMo-2-0425-1B) | MS | gy001 | - | master · 2025-05-30 | ❓ unknown | no local download timestamp |
| [allenai/OLMo-2-1124-7B-Instruct](https://modelscope.cn/models/allenai/OLMo-2-1124-7B-Instruct) | MS | gy003 | - | master · 2025-01-14 | ❓ unknown | no local download timestamp |
| [allenai/Olmo-3-7B-Think](https://huggingface.co/allenai/Olmo-3-7B-Think) | HF | gy001, wlcb001 | - | `d97e442d` · 2026-06-25 | ❓ unknown | no local revision recorded |
| [allenai/OLMoE-1B-7B-0125-Instruct](https://modelscope.cn/models/allenai/OLMoE-1B-7B-0125-Instruct) | MS | gy003, gy001, wlcb001 | - | master · 2025-02-12 | ❓ unknown | no local download timestamp |
| [allenai/OLMoE-1B-7B-0924](https://modelscope.cn/models/allenai/OLMoE-1B-7B-0924) | MS | gy003 | - | master · 2025-01-10 | ❓ unknown | no local download timestamp |
| [allenai/OLMoE-1B-7B-0924](https://huggingface.co/allenai/OLMoE-1B-7B-0924) | HF | gy001, wlcb001 | - | `6d84c485` · 2024-10-19 | ❓ unknown | no local revision recorded |
| [vllm-ascend/olmoe-instruct-text2sql-spider](https://modelscope.cn/models/vllm-ascend/olmoe-instruct-text2sql-spider) | MS | gy003, gy001, wlcb001, sh001 | - | master · 2026-06-25 | ❓ unknown | no local download timestamp |
| [xlangai/OpenCUA-7B](https://modelscope.cn/models/xlangai/OpenCUA-7B) | MS | gy001, wlcb001 | - | master · 2026-02-02 | ❓ unknown | no local download timestamp |
| [OpenSearch-AI/Ops-Colqwen3-4B](https://huggingface.co/OpenSearch-AI/Ops-Colqwen3-4B) | HF | gy001, wlcb001 | - | `e9046ac9` · 2026-01-26 | ❓ unknown | no local revision recorded |
| [facebook/opt-125m](https://modelscope.cn/models/facebook/opt-125m) | MS | gy003 | - | master · 2025-05-20 | ❓ unknown | no local download timestamp |
| [facebook/opt-125m](https://huggingface.co/facebook/opt-125m) | HF | gy001, wlcb001 | - | `27dcfa74` · 2023-09-15 | ❓ unknown | no local revision recorded |
| [peft-internal-testing/opt-125m-dummy-lora](https://huggingface.co/peft-internal-testing/opt-125m-dummy-lora) | HF | gy001, wlcb001 | - | `61656359` · 2024-08-14 | ❓ unknown | no local revision recorded |
| [OrionStarAI/Orion-14B-Base](https://modelscope.cn/models/OrionStarAI/Orion-14B-Base) | MS | gy003 | - | master · 2024-03-26 | ❓ unknown | no local download timestamp |
| [PaddlePaddle/PaddleOCR-VL](https://huggingface.co/PaddlePaddle/PaddleOCR-VL) | HF | gy003 | - | `dae29965` · 2026-11-06 | ❓ unknown | no local revision recorded |
| [PaddlePaddle/PaddleOCR-VL](https://modelscope.cn/models/PaddlePaddle/PaddleOCR-VL) | MS | gy001 | - | master · 2026-11-07 | ❓ unknown | no local download timestamp |
| [vllm-ascend/pangu-pro-moe-pruing](https://modelscope.cn/models/vllm-ascend/pangu-pro-moe-pruing) | MS | gy001, wlcb001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [amd/PARD-Llama-3.2-1B](https://huggingface.co/amd/PARD-Llama-3.2-1B) | HF | gy001, wlcb001 | - | `f7fbf130` · 2026-06-18 | ❓ unknown | no local revision recorded |
| [AMD/PARD-Llama-3.2-1B](https://modelscope.cn/models/AMD/PARD-Llama-3.2-1B) | MS | gy001, wlcb001 | - | master · 2026-07-13 | ❓ unknown | no local download timestamp |
| [amd/PARD-Llama-3.2-1B](https://modelscope.cn/models/amd/PARD-Llama-3.2-1B) | MS | sh001 | - | master · 2026-07-13 | ❓ unknown | no local download timestamp |
| [Howeee/persimmon-8b-chat](https://modelscope.cn/models/Howeee/persimmon-8b-chat) | MS | gy003 | - | master · 2025-09-06 | ❓ unknown | no local download timestamp |
| [microsoft/Phi-1.5](https://huggingface.co/microsoft/Phi-1.5) | HF | gy003 | - | `77aa61ee` · 2025-11-24 | ❓ unknown | no local revision recorded |
| [microsoft/phi-1_5](https://huggingface.co/microsoft/phi-1_5) | HF | gy003 | - | `77aa61ee` · 2025-11-24 | ❓ unknown | no local revision recorded |
| [microsoft/Phi-3.5-vision-instruct](https://huggingface.co/microsoft/Phi-3.5-vision-instruct) | HF | gy001, wlcb001 | - | `12b77fb4` · 2025-12-10 | ❓ unknown | no local revision recorded |
| [microsoft/Phi-4-multimodal-instruct](https://huggingface.co/microsoft/Phi-4-multimodal-instruct) | HF | gy003, gy001, wlcb001 | - | `93f923e1` · 2025-12-10 | ❓ unknown | no local revision recorded |
| [mistralai/Pixtral-12B-2409](https://modelscope.cn/models/mistralai/Pixtral-12B-2409) | MS | gy003, gy001, wlcb001 | - | master · 2026-06-02 | ❓ unknown | no local download timestamp |
| [ibm/PowerLM-3b](https://huggingface.co/ibm/PowerLM-3b) | HF | gy001, wlcb001 | - | `38a624db` · 2024-09-16 | ❓ unknown | no local revision recorded |
| [ibm/PowerMoE-3b](https://huggingface.co/ibm/PowerMoE-3b) | HF | gy001, wlcb001 | - | `13fcb5a9` · 2024-09-24 | ❓ unknown | no local revision recorded |
| [ibm-research/PowerMoE-3b](https://modelscope.cn/models/ibm-research/PowerMoE-3b) | MS | gy003 | - | master · 2025-09-29 | ❓ unknown | no local download timestamp |
| [ibm-research/PowerMoE-3b](https://huggingface.co/ibm-research/PowerMoE-3b) | HF | gy001, wlcb001 | - | `13fcb5a9` · 2024-09-24 | ❓ unknown | no local revision recorded |
| [ibm-nasa-geospatial/Prithvi-EO-2.0-300M](https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-2.0-300M) | HF | gy001, wlcb001 | - | `9eb1b110` · 2025-10-09 | ❓ unknown | no local revision recorded |
| [ibm-nasa-geospatial/Prithvi-EO-2.0-300M-BurnScars](https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-2.0-300M-BurnScars) | HF | gy001, wlcb001 | - | `a3f2c410` · 2025-09-29 | ❓ unknown | no local revision recorded |
| [ibm-nasa-geospatial/Prithvi-EO-2.0-300M-TL](https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-2.0-300M-TL) | HF | gy001, wlcb001 | - | `63adbd39` · 2025-10-09 | ❓ unknown | no local revision recorded |
| [ibm-nasa-geospatial/Prithvi-EO-2.0-300M-TL-Sen1Floods11](https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-2.0-300M-TL-Sen1Floods11) | HF | gy001, wlcb001 | - | `91ce9d38` · 2026-08-25 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen-Image](https://modelscope.cn/models/Qwen/Qwen-Image) | MS | gy003, gy001, wlcb001 | - | master · 2025-08-18 | ❓ unknown | no local download timestamp |
| [tiny-random/Qwen-Image](https://modelscope.cn/models/tiny-random/Qwen-Image) | MS | gy001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen-Image-2.1](https://huggingface.co/Qwen/Qwen-Image-2.1) | HF | gy003, gy001, wlcb001 | - | `d26bb612` · 2026-09-30 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen-Image-2.1-Turbo](https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo) | HF | hk001, gy001, wlcb001 | - | `fc13ba19` · 2026-10-12 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen-Image-2512](https://huggingface.co/Qwen/Qwen-Image-2512) | HF | sh001 | - | `25468b98` · 2025-12-31 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen-Image-Edit](https://huggingface.co/Qwen/Qwen-Image-Edit) | HF | gy001, wlcb001, sh001 | - | `ac7f9318` · 2025-08-25 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen-Image-Edit-2509](https://modelscope.cn/models/Qwen/Qwen-Image-Edit-2509) | MS | gy003 | - | master · 2025-09-22 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen-Image-Edit-2511](https://huggingface.co/Qwen/Qwen-Image-Edit-2511) | HF | gy001, wlcb001, sh001 | - | `6f3ccc0b` · 2025-12-23 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen-Image-Layered](https://modelscope.cn/models/Qwen/Qwen-Image-Layered) | MS | gy001, wlcb001 | - | master · 2025-12-20 | ❓ unknown | no local download timestamp |
| [vllm-ascend/qwen-linear-algebra-coder](https://modelscope.cn/models/vllm-ascend/qwen-linear-algebra-coder) | MS | gy001, wlcb001 | - | master · 2026-03-18 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen-VL](https://huggingface.co/Qwen/Qwen-VL) | HF | gy001, wlcb001 | - | `0547ed36` · 2024-01-25 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen-VL-Chat](https://huggingface.co/Qwen/Qwen-VL-Chat) | HF | gy001, wlcb001 | - | `f57cfbd3` · 2024-01-25 | ❓ unknown | no local revision recorded |
| [qwen/Qwen1.5-0.5B-Chat](https://modelscope.cn/models/qwen/Qwen1.5-0.5B-Chat) | MS | gy001, wlcb001 | - | master · 2025-02-26 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen1.5-MoE-A2.7B](https://modelscope.cn/models/Qwen/Qwen1.5-MoE-A2.7B) | MS | gy003, gy001, wlcb001 | - | master · 2024-04-18 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2-0.5B](https://modelscope.cn/models/Qwen/Qwen2-0.5B) | MS | gy001, wlcb001 | - | master · 2025-04-23 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2-0.5B-Instruct) | HF | gy003, gy001, wlcb001 | - | `c540970f` · 2024-08-21 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen2-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2-1.5B-Instruct) | HF | gy001, wlcb001 | - | `2ebb13f1` · 2026-11-20 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen2-7B](https://modelscope.cn/models/Qwen/Qwen2-7B) | MS | gy001 | - | master · 2025-04-23 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2-7B-Instruct](https://modelscope.cn/models/Qwen/Qwen2-7B-Instruct) | MS | gy001 | - | master · 2025-02-26 | ❓ unknown | no local download timestamp |
| [ssmits/Qwen2-7B-Instruct-embed-base](https://huggingface.co/ssmits/Qwen2-7B-Instruct-embed-base) | HF | gy001, wlcb001 | - | `e86f50b9` · 2024-06-10 | ❓ unknown | no local revision recorded |
| [vllm-ascend/Qwen2-7B-W8A8](https://modelscope.cn/models/vllm-ascend/Qwen2-7B-W8A8) | MS | gy001, wlcb001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen2-Audio-7B-Instruct](https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct) | HF | gy001, wlcb001 | - | `0a095220` · 2025-01-12 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen2-Audio-7B-Instruct](https://modelscope.cn/models/Qwen/Qwen2-Audio-7B-Instruct) | MS | sh001 | - | master · 2025-01-12 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2-VL-2B-Instruct](https://modelscope.cn/models/Qwen/Qwen2-VL-2B-Instruct) | MS | gy003 | - | master · 2026-11-20 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2-VL-2B-Instruct](https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct) | HF | gy001, wlcb001 | - | `1860c46f` · 2026-11-20 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen2-VL-7B](https://modelscope.cn/models/Qwen/Qwen2-VL-7B) | MS | gy001 | - | master · 2025-01-03 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2-VL-7B-Instruct](https://modelscope.cn/models/Qwen/Qwen2-VL-7B-Instruct) | MS | gy001 | - | master · 2025-03-07 | ❓ unknown | no local download timestamp |
| [jeeejeee/qwen2-vl-lora-pokemon](https://huggingface.co/jeeejeee/qwen2-vl-lora-pokemon) | HF | gy001, wlcb001 | - | `c7df8140` · 2025-01-01 | ❓ unknown | no local revision recorded |
| [vllm-ascend/qwen2-vl-lora-pokemon](https://modelscope.cn/models/vllm-ascend/qwen2-vl-lora-pokemon) | MS | gy003, gy001, wlcb001 | - | master · 2026-02-25 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2.5-0.5B](https://modelscope.cn/models/Qwen/Qwen2.5-0.5B) | MS | gy003 | - | master · 2024-09-25 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) | HF | cn12-001, mind3, aiframe, gy001, wlcb001 | - | `7ae55760` · 2024-09-25 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen2.5-0.5B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-0.5B-Instruct) | MS | gy003 | - | master · 2025-02-26 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2.5-0.5B-Instruct-AWQ](https://modelscope.cn/models/Qwen/Qwen2.5-0.5B-Instruct-AWQ) | MS | gy001 | - | master · 2026-08-07 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen2.5-0.5B-Instruct-fa3](https://modelscope.cn/models/vllm-ascend/Qwen2.5-0.5B-Instruct-fa3) | MS | gy001, wlcb001 | - | master · 2025-07-15 | ❓ unknown | no local download timestamp |
| [RedHatAI/Qwen2.5-0.5B-Instruct-quantized.w8a8](https://modelscope.cn/models/RedHatAI/Qwen2.5-0.5B-Instruct-quantized.w8a8) | MS | gy003 | - | master · 2025-07-17 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen2.5-0.5B-Instruct-W8A8](https://modelscope.cn/models/vllm-ascend/Qwen2.5-0.5B-Instruct-W8A8) | MS | gy001, wlcb001 | - | master · 2025-06-10 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen2.5-0.5B-Instruct-w8a8](https://modelscope.cn/models/vllm-ascend/Qwen2.5-0.5B-Instruct-w8a8) | MS | gy001, wlcb001 | - | master · 2025-06-10 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen2.5-0.5B-Instruct-W8A8-new](https://modelscope.cn/models/vllm-ascend/Qwen2.5-0.5B-Instruct-W8A8-new) | MS | gy001, wlcb001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Howeee/Qwen2.5-1.5B-apeach](https://modelscope.cn/models/Howeee/Qwen2.5-1.5B-apeach) | MS | gy003, gy001, wlcb001 | - | master · 2025-09-01 | ❓ unknown | no local download timestamp |
| [jason9693/Qwen2.5-1.5B-apeach](https://huggingface.co/jason9693/Qwen2.5-1.5B-apeach) | HF | gy001, wlcb001 | - | `615164d4` · 2024-10-24 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) | HF | gy003, gy001, wlcb001 | - | `989aa798` · 2024-09-25 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen2.5-14B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-14B-Instruct) | MS | gy003, gy001 | - | master · 2025-03-07 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2.5-32B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-32B-Instruct) | MS | gy001 | - | master · 2025-03-07 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2.5-3B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-3B-Instruct) | MS | gy001, wlcb001 | - | master · 2025-02-26 | ❓ unknown | no local download timestamp |
| [neuralmagic/Qwen2.5-3B-quantized.w8a8](https://modelscope.cn/models/neuralmagic/Qwen2.5-3B-quantized.w8a8) | MS | gy001, wlcb001 | - | master · 2025-01-29 | ❓ unknown | no local download timestamp |
| [EpochEcho/qwen2.5-3b-vl-lora-vision-connector](https://huggingface.co/EpochEcho/qwen2.5-3b-vl-lora-vision-connector) | HF | gy001, wlcb001 | - | `861cbedc` · 2025-12-26 | ❓ unknown | no local revision recorded |
| [vllm-ascend/qwen2.5-3b-vl-lora-vision-connector](https://modelscope.cn/models/vllm-ascend/qwen2.5-3b-vl-lora-vision-connector) | MS | gy001, wlcb001 | - | master · 2026-02-25 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2.5-7B](https://modelscope.cn/models/Qwen/Qwen2.5-7B) | MS | gy001 | - | master · 2024-09-25 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2.5-7B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-7B-Instruct) | MS | gy003, gy001, wlcb001 | - | master · 2025-03-07 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2.5-7b-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-7b-Instruct) | MS | gy003, gy001, wlcb001 | - | master · 2025-03-07 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2.5-7B-Instruct-1M](https://modelscope.cn/models/Qwen/Qwen2.5-7B-Instruct-1M) | MS | gy001 | - | master · 2025-01-29 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2.5-Math-PRM-7B](https://huggingface.co/Qwen/Qwen2.5-Math-PRM-7B) | HF | gy001, wlcb001 | - | `06107400` · 2025-01-17 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen2.5-Math-RM-72B](https://modelscope.cn/models/Qwen/Qwen2.5-Math-RM-72B) | MS | gy003, gy001, wlcb001 | - | master · 2025-02-26 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2.5-Omni-3B](https://huggingface.co/Qwen/Qwen2.5-Omni-3B) | HF | gy003, gy001, wlcb001 | - | `f75b40e3` · 2025-04-30 | ❓ unknown | no local revision recorded |
| [Qwen/qwen2.5-Omni-7B](https://modelscope.cn/models/Qwen/qwen2.5-Omni-7B) | MS | gy003 | - | master · 2025-04-30 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2.5-Omni-7B](https://modelscope.cn/models/Qwen/Qwen2.5-Omni-7B) | MS | gy001 | - | master · 2025-04-30 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2.5-VL-32B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-VL-32B-Instruct) | MS | gy001 | - | master · 2025-04-14 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2.5-VL-3B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-VL-3B-Instruct) | MS | gy003 | - | master · 2025-04-23 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen2.5-VL-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct) | HF | gy001, wlcb001 | - | `66285546` · 2025-04-06 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen2.5-VL-72B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-VL-72B-Instruct) | MS | gy003 | - | master · 2025-06-06 | ❓ unknown | no local download timestamp |
| [muziyongshixin/Qwen2.5-VL-7B-for-VideoCls](https://huggingface.co/muziyongshixin/Qwen2.5-VL-7B-for-VideoCls) | HF | gy001, wlcb001 | - | `976a251e` · 2025-11-11 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen2.5-VL-7B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-VL-7B-Instruct) | MS | gy003, gy001, wlcb001, sh001 | - | master · 2025-04-06 | ❓ unknown | no local download timestamp |
| [jeeejeee/qwen25-vl-lora-pokemon](https://huggingface.co/jeeejeee/qwen25-vl-lora-pokemon) | HF | gy001, wlcb001 | - | `2d1df9eb` · 2025-02-19 | ❓ unknown | no local revision recorded |
| [vllm-ascend/qwen25-vl-lora-pokemon](https://modelscope.cn/models/vllm-ascend/qwen25-vl-lora-pokemon) | MS | gy001, wlcb001 | - | master · 2026-02-25 | ❓ unknown | no local download timestamp |
| [prashanth058/qwen2vl-flickr-lora-language](https://huggingface.co/prashanth058/qwen2vl-flickr-lora-language) | HF | gy001, wlcb001 | - | `9a9b9bdc` · 2025-11-13 | ❓ unknown | no local revision recorded |
| [vllm-ascend/qwen2vl-flickr-lora-language](https://modelscope.cn/models/vllm-ascend/qwen2vl-flickr-lora-language) | MS | gy001, wlcb001 | - | master · 2026-02-25 | ❓ unknown | no local download timestamp |
| [prashanth058/qwen2vl-flickr-lora-tower](https://huggingface.co/prashanth058/qwen2vl-flickr-lora-tower) | HF | gy001, wlcb001 | - | `bdf3869e` · 2025-11-13 | ❓ unknown | no local revision recorded |
| [vllm-ascend/qwen2vl-flickr-lora-tower](https://modelscope.cn/models/vllm-ascend/qwen2vl-flickr-lora-tower) | MS | gy001, wlcb001 | - | master · 2026-02-25 | ❓ unknown | no local download timestamp |
| [prashanth058/qwen2vl-flickr-lora-tower-connector](https://huggingface.co/prashanth058/qwen2vl-flickr-lora-tower-connector) | HF | gy001, wlcb001 | - | `852d920d` · 2025-11-13 | ❓ unknown | no local revision recorded |
| [vllm-ascend/qwen2vl-flickr-lora-tower-connector](https://modelscope.cn/models/vllm-ascend/qwen2vl-flickr-lora-tower-connector) | MS | gy001, wlcb001 | - | master · 2026-02-25 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B) | HF | hk001, gy003, gy001, wlcb001, sh001, sh002 | - | `c1899de2` · 2025-07-26 | ❓ unknown | no local revision recorded |
| [vllm-ascend/Qwen3-0.6B](https://modelscope.cn/models/vllm-ascend/Qwen3-0.6B) | MS | gy001, wlcb001 | - | master · 2025-11-10 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-0.6B-back-up](https://modelscope.cn/models/Qwen/Qwen3-0.6B-back-up) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3-0.6B-Base](https://modelscope.cn/models/Qwen/Qwen3-0.6B-Base) | MS | gy001 | - | master · 2025-07-26 | ❓ unknown | no local download timestamp |
| [Jackmin108/Qwen3-0.6B-Meow-LoRA](https://huggingface.co/Jackmin108/Qwen3-0.6B-Meow-LoRA) | HF | gy001, wlcb001 | - | `59211b24` · 2025-12-25 | ❓ unknown | no local revision recorded |
| [inference-optimization/Qwen3-0.6B-W4A16-G128](https://huggingface.co/inference-optimization/Qwen3-0.6B-W4A16-G128) | HF | gy001, wlcb001 | - | `57557704` · 2026-01-23 | ❓ unknown | no local revision recorded |
| [vllm-ascend/Qwen3-0.6B-W8A16](https://modelscope.cn/models/vllm-ascend/Qwen3-0.6B-W8A16) | MS | gy001, wlcb001 | - | master · 2025-11-28 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-0.6B-W8A8](https://modelscope.cn/models/vllm-ascend/Qwen3-0.6B-W8A8) | MS | hk001, gy003, gy001, wlcb001 | - | master · 2025-12-15 | ❓ unknown | no local download timestamp |
| [Jackmin108/Qwen3-0.6B-Woof-LoRA](https://huggingface.co/Jackmin108/Qwen3-0.6B-Woof-LoRA) | HF | gy001, wlcb001 | - | `de7747c2` · 2025-12-25 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-1.7B](https://modelscope.cn/models/Qwen/Qwen3-1.7B) | MS | gy003 | - | master · 2025-07-26 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B) | HF | gy001, wlcb001 | - | `70d244cc` · 2025-07-26 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-1.7B-GPTQ-Int8](https://modelscope.cn/models/Qwen/Qwen3-1.7B-GPTQ-Int8) | MS | gy003 | - | master · 2025-05-21 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-1.7B-W4A8-V1](https://modelscope.cn/models/vllm-ascend/Qwen3-1.7B-W4A8-V1) | MS | gy001, wlcb001 | - | master · 2025-10-09 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-1.7B_eagle3](https://modelscope.cn/models/vllm-ascend/Qwen3-1.7B_eagle3) | MS | gy001, wlcb001 | - | master · 2026-03-18 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-14B](https://modelscope.cn/models/Qwen/Qwen3-14B) | MS | gy003 | - | master · 2025-07-26 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-14B-w8a8sc-310-vllm-tp1](https://modelscope.cn/models/vllm-ascend/Qwen3-14B-w8a8sc-310-vllm-tp1) | MS | gy003, gy001, wlcb001 | - | master · 2026-07-10 | ❓ unknown | no local download timestamp |
| [AngelSlim/Qwen3-14B_eagle3](https://modelscope.cn/models/AngelSlim/Qwen3-14B_eagle3) | MS | gy003 | - | master · 2026-07-18 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-235B-A22B](https://modelscope.cn/models/Qwen/Qwen3-235B-A22B) | MS | gy003, gy001, wlcb001, sh001 | - | master · 2025-07-26 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-235B-A22B-Eagle3](https://modelscope.cn/models/Qwen/Qwen3-235B-A22B-Eagle3) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3-235B-A22B-Instruct-2507](https://modelscope.cn/models/Qwen/Qwen3-235B-A22B-Instruct-2507) | MS | gy001, wlcb001 | - | master · 2025-09-17 | ❓ unknown | no local download timestamp |
| [swift/Qwen3-235B-A22B-Instruct-2507-AWQ](https://modelscope.cn/models/swift/Qwen3-235B-A22B-Instruct-2507-AWQ) | MS | gy001, wlcb001 | - | master · 2025-07-26 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-235B-A22B-Instruct-2507-W8A8](https://modelscope.cn/models/Qwen/Qwen3-235B-A22B-Instruct-2507-W8A8) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [zcgy26/Qwen3-235B-A22B-Instruct-2507-w8a8](https://modelscope.cn/models/zcgy26/Qwen3-235B-A22B-Instruct-2507-w8a8) | MS | gy003 | - | master · 2026-01-27 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-235B-A22B-W4A8](https://modelscope.cn/models/vllm-ascend/Qwen3-235B-A22B-W4A8) | MS | gy001, wlcb001 | - | master · 2025-12-26 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-235B-A22B-W8A8](https://modelscope.cn/models/vllm-ascend/Qwen3-235B-A22B-W8A8) | MS | gy003, gy001, wlcb001 | - | master · 2025-08-28 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-235B-A22B-w8a8](https://modelscope.cn/models/vllm-ascend/Qwen3-235B-A22B-w8a8) | MS | gy003, gy001, wlcb001, sh001 | - | master · 2025-08-28 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-235B-A22B-w8a8-mxfp8](https://modelscope.cn/models/vllm-ascend/Qwen3-235B-A22B-w8a8-mxfp8) | MS | sh001 | - | master · 2026-10-26 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-235B-A22B-w8a8-mxfp8-bbf](https://modelscope.cn/models/vllm-ascend/Qwen3-235B-A22B-w8a8-mxfp8-bbf) | MS | sh001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/Qwen3-235B-A22B-w8a8-mxfp8-bf](https://modelscope.cn/models/vllm-ascend/Qwen3-235B-A22B-w8a8-mxfp8-bf) | MS | sh001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Qwen3-235B-A22B-w8a8-QuaRot](https://modelscope.cn/models/Eco-Tech/Qwen3-235B-A22B-w8a8-QuaRot) | MS | gy003 | - | master · 2026-09-22 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-30B-A3B](https://modelscope.cn/models/Qwen/Qwen3-30B-A3B) | MS | gy003, sh001 | - | master · 2025-07-26 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-30B-A3B](https://huggingface.co/Qwen/Qwen3-30B-A3B) | HF | gy001, wlcb001 | - | `ad44e777` · 2025-07-26 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-30B-A3B-GGUF](https://modelscope.cn/models/Qwen/Qwen3-30B-A3B-GGUF) | MS | gy003 | - | master · 2025-05-21 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-30B-A3B-GPTQ-Int4](https://modelscope.cn/models/Qwen/Qwen3-30B-A3B-GPTQ-Int4) | MS | gy003 | - | master · 2025-05-21 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-30B-A3B-Instruct-2507](https://modelscope.cn/models/Qwen/Qwen3-30B-A3B-Instruct-2507) | MS | gy003, gy001 | - | master · 2025-09-17 | ❓ unknown | no local download timestamp |
| [billy800/Qwen3-30B-A3B-Instruct-2507-AWQ](https://modelscope.cn/models/billy800/Qwen3-30B-A3B-Instruct-2507-AWQ) | MS | gy001, wlcb001 | - | master · 2025-08-06 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-30B-A3B-Instruct-2507-for-delete](https://modelscope.cn/models/Qwen/Qwen3-30B-A3B-Instruct-2507-for-delete) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Intel/Qwen3-30B-A3B-Instruct-2507-int4-AutoRound](https://modelscope.cn/models/Intel/Qwen3-30B-A3B-Instruct-2507-int4-AutoRound) | MS | gy003 | - | master · 2025-09-17 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-30B-A3B-Instruct-2507-quantized.w4a8](https://modelscope.cn/models/vllm-ascend/Qwen3-30B-A3B-Instruct-2507-quantized.w4a8) | MS | gy003 | - | master · 2026-01-27 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-30B-A3B-Instruct-2507-quantized.w8a8](https://modelscope.cn/models/vllm-ascend/Qwen3-30B-A3B-Instruct-2507-quantized.w8a8) | MS | gy001, wlcb001 | - | master · 2026-01-27 | ❓ unknown | no local download timestamp |
| [Aswinkv07/Qwen3-30B-A3B-Instruct-2507-theo-style-lora](https://modelscope.cn/models/Aswinkv07/Qwen3-30B-A3B-Instruct-2507-theo-style-lora) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [EngineeringTalus/Qwen3-30B-A3B-Instruct-2507-theo-style-lora](https://huggingface.co/EngineeringTalus/Qwen3-30B-A3B-Instruct-2507-theo-style-lora) | HF | gy003 | - | `1ea711ce` · 2025-09-17 | ❓ unknown | no local revision recorded |
| [vllm-ascend/Qwen3-30B-A3B-Puring](https://modelscope.cn/models/vllm-ascend/Qwen3-30B-A3B-Puring) | MS | gy001, wlcb001 | - | master · 2025-06-27 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-30B-A3B-quantized.w4a8](https://modelscope.cn/models/vllm-ascend/Qwen3-30B-A3B-quantized.w4a8) | MS | gy003, gy001, wlcb001 | - | master · 2026-08-06 | ❓ unknown | no local download timestamp |
| [cpatonn-mirror/Qwen3-30B-A3B-Thinking-2507-AWQ-4bit](https://modelscope.cn/models/cpatonn-mirror/Qwen3-30B-A3B-Thinking-2507-AWQ-4bit) | MS | gy001 | - | master · 2026-10-26 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-30B-A3B-vwn-eagle-model](https://modelscope.cn/models/vllm-ascend/Qwen3-30B-A3B-vwn-eagle-model) | MS | gy003, gy001, wlcb001 | - | master · 2026-06-11 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3-30B-A3B-w4a4-LAOS](https://modelscope.cn/models/Eco-Tech/Qwen3-30B-A3B-w4a4-LAOS) | MS | gy003 | - | master · 2026-04-29 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3-30B-A3B-w8a8](https://modelscope.cn/models/Eco-Tech/Qwen3-30B-A3B-w8a8) | MS | gy001, wlcb001 | - | master · 2026-03-09 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-30B-A3B-w8a8](https://modelscope.cn/models/Qwen/Qwen3-30B-A3B-w8a8) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/Qwen3-30B-A3B-W8A8](https://modelscope.cn/models/vllm-ascend/Qwen3-30B-A3B-W8A8) | MS | gy003, gy001, wlcb001 | - | master · 2025-08-01 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-30B-A3B-W8A8-Pruning](https://modelscope.cn/models/vllm-ascend/Qwen3-30B-A3B-W8A8-Pruning) | MS | gy001, wlcb001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/Qwen3-30B-A3B-W8A8-QuaRot](https://modelscope.cn/models/vllm-ascend/Qwen3-30B-A3B-W8A8-QuaRot) | MS | gy003 | - | master · 2026-03-11 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-32B](https://huggingface.co/Qwen/Qwen3-32B) | HF | gy003, gy001, wlcb001 | - | `9216db57` · 2025-07-26 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-32B](https://modelscope.cn/models/Qwen/Qwen3-32B) | MS | sh001 | - | master · 2025-07-26 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-32B-AWQ](https://modelscope.cn/models/Qwen/Qwen3-32B-AWQ) | MS | gy001 | - | master · 2025-05-21 | ❓ unknown | no local download timestamp |
| [RedHatAI/Qwen3-32B-speculator.eagle3](https://modelscope.cn/models/RedHatAI/Qwen3-32B-speculator.eagle3) | MS | gy003, gy001 | - | master · 2026-04-16 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-32B-W4A4](https://modelscope.cn/models/vllm-ascend/Qwen3-32B-W4A4) | MS | gy003, gy001, wlcb001 | - | master · 2025-11-06 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3-32B-w4a4-LAOS](https://modelscope.cn/models/Eco-Tech/Qwen3-32B-w4a4-LAOS) | MS | gy003 | - | master · 2026-04-29 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-32B-W8A8](https://modelscope.cn/models/vllm-ascend/Qwen3-32B-W8A8) | MS | gy003, gy001, wlcb001 | - | master · 2025-10-13 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-32B-w8a8](https://modelscope.cn/models/vllm-ascend/Qwen3-32B-w8a8) | MS | sh001 | - | master · 2025-10-13 | ❓ unknown | no local download timestamp |
| [aleoyang/Qwen3-32B-w8a8-MindIE](https://modelscope.cn/models/aleoyang/Qwen3-32B-w8a8-MindIE) | MS | gy003 | - | master · 2025-05-15 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-32B-w8a8-mxfp8](https://modelscope.cn/models/vllm-ascend/Qwen3-32B-w8a8-mxfp8) | MS | sh001 | - | master · 2026-10-27 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-32B-w8a8-mxfp8-bf](https://modelscope.cn/models/vllm-ascend/Qwen3-32B-w8a8-mxfp8-bf) | MS | sh001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/Qwen3-32B-W8A8-QuaRot](https://modelscope.cn/models/vllm-ascend/Qwen3-32B-W8A8-QuaRot) | MS | gy003, gy001, wlcb001 | - | master · 2026-03-11 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3-32B-w8a8c8](https://modelscope.cn/models/Eco-Tech/Qwen3-32B-w8a8c8) | MS | gy003, gy001, wlcb001 | - | master · 2026-03-24 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-32B-w8a8sc-310-vllm-tp4](https://modelscope.cn/models/vllm-ascend/Qwen3-32B-w8a8sc-310-vllm-tp4) | MS | gy003, gy001, wlcb001 | - | master · 2026-07-10 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-4B](https://modelscope.cn/models/Qwen/Qwen3-4B) | MS | mind3, aiframe, gy003 | - | master · 2025-07-26 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B) | HF | gy004, gy001, wlcb001 | - | `1cfa9a72` · 2025-07-26 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-4B-GGUF](https://modelscope.cn/models/Qwen/Qwen3-4B-GGUF) | MS | gy003 | - | master · 2025-05-21 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) | HF | gy001, wlcb001 | - | `cdbee75f` · 2025-09-17 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-4B-lora-v2](https://modelscope.cn/models/Qwen/Qwen3-4B-lora-v2) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3-4B-LoRA-ZH-WebNovelty-v0.0](https://modelscope.cn/models/Qwen/Qwen3-4B-LoRA-ZH-WebNovelty-v0.0) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3-4B-Thinking-2507](https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507) | HF | gy001, wlcb001 | - | `768f209d` · 2025-08-06 | ❓ unknown | no local revision recorded |
| [EpochEcho/qwen3-4b-vl-lora-vision-connector](https://huggingface.co/EpochEcho/qwen3-4b-vl-lora-vision-connector) | HF | gy001, wlcb001 | - | `32e223fc` · 2025-12-26 | ❓ unknown | no local revision recorded |
| [vllm-ascend/qwen3-4b-vl-lora-vision-connector](https://modelscope.cn/models/vllm-ascend/qwen3-4b-vl-lora-vision-connector) | MS | gy003, gy001, wlcb001 | - | master · 2026-02-25 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-8B](https://modelscope.cn/models/Qwen/Qwen3-8B) | MS | gy003, sh001 | - | master · 2025-07-26 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B) | HF | gy001, wlcb001 | - | `b968826d` · 2025-07-26 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-8b](https://modelscope.cn/models/Qwen/Qwen3-8b) | MS | gy001, wlcb001 | - | master · 2025-07-26 | ❓ unknown | no local download timestamp |
| [YZY/Qwen3-8B](https://modelscope.cn/models/YZY/Qwen3-8B) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3-8B-Base](https://modelscope.cn/models/Qwen/Qwen3-8B-Base) | MS | gy001 | - | master · 2025-05-21 | ❓ unknown | no local download timestamp |
| [z-lab/Qwen3-8B-DFlash-b16](https://huggingface.co/z-lab/Qwen3-8B-DFlash-b16) | HF | gy001, wlcb001 | - | `9b41424b` · 2026-04-07 | ❓ unknown | no local revision recorded |
| [z-lab/Qwen3-8B-DFlash-b16](https://modelscope.cn/models/z-lab/Qwen3-8B-DFlash-b16) | MS | sh001 | - | master · 2026-04-08 | ❓ unknown | no local download timestamp |
| [Intel/Qwen3-8B-int4-AutoRound](https://modelscope.cn/models/Intel/Qwen3-8B-int4-AutoRound) | MS | gy003 | - | master · 2025-09-16 | ❓ unknown | no local download timestamp |
| [RedHatAI/Qwen3-8B-speculator.eagle3](https://modelscope.cn/models/RedHatAI/Qwen3-8B-speculator.eagle3) | MS | gy003, sh001 | - | master · 2026-04-14 | ❓ unknown | no local download timestamp |
| [RedHatAI/Qwen3-8B-speculator.eagle3](https://huggingface.co/RedHatAI/Qwen3-8B-speculator.eagle3) | HF | gy001, wlcb001 | - | `08610ffa` · 2026-04-08 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-8B-w4a8](https://modelscope.cn/models/Qwen/Qwen3-8B-w4a8) | MS | gy003, gy001, wlcb001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/Qwen3-8B-W4A8](https://modelscope.cn/models/vllm-ascend/Qwen3-8B-W4A8) | MS | gy001, wlcb001 | - | master · 2025-06-19 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-8B-W8A8](https://modelscope.cn/models/Qwen/Qwen3-8B-W8A8) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/Qwen3-8B-W8A8](https://modelscope.cn/models/vllm-ascend/Qwen3-8B-W8A8) | MS | gy003, gy001, wlcb001, sh001 | - | master · 2025-06-05 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-8B-w8a8sc-310-vllm-tp1](https://modelscope.cn/models/vllm-ascend/Qwen3-8B-w8a8sc-310-vllm-tp1) | MS | gy003, gy001, wlcb001 | - | master · 2026-07-10 | ❓ unknown | no local download timestamp |
| [AngelSlim/Qwen3-8B_eagle3](https://huggingface.co/AngelSlim/Qwen3-8B_eagle3) | HF | gy001, wlcb001 | - | `9629dfce` · 2026-01-13 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-8B_eagle3](https://modelscope.cn/models/Qwen/Qwen3-8B_eagle3) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [YZY/Qwen3-8B_eagle3](https://modelscope.cn/models/YZY/Qwen3-8B_eagle3) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [AngelSlim/Qwen3-a3B_eagle3](https://modelscope.cn/models/AngelSlim/Qwen3-a3B_eagle3) | MS | gy003 | - | master · 2026-07-19 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-a3B_eagle3](https://modelscope.cn/models/Qwen/Qwen3-a3B_eagle3) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/Qwen3-a3B_eagle3](https://modelscope.cn/models/vllm-ascend/Qwen3-a3B_eagle3) | MS | gy003, gy001, wlcb001 | - | master · 2026-01-23 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-ASR-0.6B](https://modelscope.cn/models/Qwen/Qwen3-ASR-0.6B) | MS | gy003 | - | master · 2026-01-30 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-ASR-1.7B](https://huggingface.co/Qwen/Qwen3-ASR-1.7B) | HF | gy003 | - | `7278e1e7` · 2026-01-30 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-ASR-1.7B](https://modelscope.cn/models/Qwen/Qwen3-ASR-1.7B) | MS | gy001 | - | master · 2026-01-30 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-Coder-30B-A3B-Instruct](https://modelscope.cn/models/Qwen/Qwen3-Coder-30B-A3B-Instruct) | MS | gy003, gy001, wlcb001 | - | master · 2025-12-03 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-Coder-30B-A3B-Instruct-FP8](https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct-FP8) | HF | gy001, wlcb001 | - | `dcaee4d4` · 2025-12-03 | ❓ unknown | no local revision recorded |
| [amazon/Qwen3-Coder-30B-A3B-Instruct-P-EAGLE](https://modelscope.cn/models/amazon/Qwen3-Coder-30B-A3B-Instruct-P-EAGLE) | MS | gy003 | - | master · 2026-02-20 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-Embedding-0.6B](https://modelscope.cn/models/Qwen/Qwen3-Embedding-0.6B) | MS | gy003 | - | master · 2026-08-07 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) | HF | gy001, wlcb001 | - | `97b0c614` · 2026-04-20 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-Embedding-8B](https://modelscope.cn/models/Qwen/Qwen3-Embedding-8B) | MS | gy003, gy001 | - | master · 2025-07-07 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-ForcedAligner-0.6B](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B) | HF | gy001, wlcb001 | - | `c7cbfc20` · 2026-01-30 | ❓ unknown | no local revision recorded |
| [jeeejeee/qwen3-moe-text2sql-spider](https://huggingface.co/jeeejeee/qwen3-moe-text2sql-spider) | HF | gy001, wlcb001 | - | `9050939c` · 2025-10-14 | ❓ unknown | no local revision recorded |
| [vllm-ascend/qwen3-moe-text2sql-spider](https://modelscope.cn/models/vllm-ascend/qwen3-moe-text2sql-spider) | MS | gy003, gy001, wlcb001 | - | master · 2026-01-22 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-Next-80B-A3B-Instruct](https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct) | HF | gy003 | - | `9c7f2fbe` · 2025-09-17 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-Next-80B-A3B-Instruct](https://modelscope.cn/models/Qwen/Qwen3-Next-80B-A3B-Instruct) | MS | gy001, wlcb001 | - | master · 2025-09-17 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-Next-80B-A3B-Instruct-W8A8](https://modelscope.cn/models/vllm-ascend/Qwen3-Next-80B-A3B-Instruct-W8A8) | MS | gy003, gy001, wlcb001 | - | master · 2026-04-07 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-Next-80B-A3B-Instruct-W8A8-Pruning](https://modelscope.cn/models/vllm-ascend/Qwen3-Next-80B-A3B-Instruct-W8A8-Pruning) | MS | gy001, wlcb001 | - | master · 2025-11-19 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-Omni-30B-A3B-Instruct](https://modelscope.cn/models/Qwen/Qwen3-Omni-30B-A3B-Instruct) | MS | gy003, gy001, wlcb001 | - | master · 2025-09-23 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-Omni-30B-A3B-Instruct](https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct) | HF | sh001 | - | `26291f79` · 2025-09-22 | ❓ unknown | no local revision recorded |
| [Intel/Qwen3-Omni-30B-A3B-Instruct-int4-AutoRound](https://huggingface.co/Intel/Qwen3-Omni-30B-A3B-Instruct-int4-AutoRound) | HF | gy003 | - | `c3ef7bbf` · 2026-04-16 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-Omni-30B-A3B-Thinking](https://modelscope.cn/models/Qwen/Qwen3-Omni-30B-A3B-Thinking) | MS | gy003 | - | master · 2025-09-22 | ❓ unknown | no local download timestamp |
| [vllm-ascend/Qwen3-Omni-30B-A3B-Thinking](https://modelscope.cn/models/vllm-ascend/Qwen3-Omni-30B-A3B-Thinking) | MS | gy001, wlcb001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3-Reranker-0.6B](https://modelscope.cn/models/Qwen/Qwen3-Reranker-0.6B) | MS | gy003 | - | master · 2026-08-07 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-Reranker-0.6B](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B) | HF | gy001, wlcb001 | - | `e61197ed` · 2026-04-16 | ❓ unknown | no local revision recorded |
| [tomaarsen/Qwen3-Reranker-0.6B-seq-cls](https://huggingface.co/tomaarsen/Qwen3-Reranker-0.6B-seq-cls) | HF | gy001, wlcb001 | - | `6a5829f5` · 2025-07-10 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-Reranker-8B](https://modelscope.cn/models/Qwen/Qwen3-Reranker-8B) | MS | gy003 | - | master · 2026-08-07 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice) | HF | gy003 | - | `85e237c1` · 2026-01-29 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-TTS-12Hz-1.7B-Base](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base) | HF | gy003, gy001, wlcb001, sh001 | - | `fd4b2543` · 2026-01-23 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice) | HF | gy001, wlcb001, sh001 | - | `0c0e3051` · 2026-01-29 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign) | HF | gy003, gy001, wlcb001, sh001 | - | `5ecdb673` · 2026-01-29 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-VL-235B-A22B-Instruct](https://modelscope.cn/models/Qwen/Qwen3-VL-235B-A22B-Instruct) | MS | gy003, gy001 | - | master · 2025-11-26 | ❓ unknown | no local download timestamp |
| [QuantTrio/Qwen3-VL-235B-A22B-Instruct-AWQ](https://modelscope.cn/models/QuantTrio/Qwen3-VL-235B-A22B-Instruct-AWQ) | MS | gy001 | - | master · 2025-10-08 | ❓ unknown | no local download timestamp |
| [tclf90/Qwen3-VL-235B-A22B-Instruct-AWQ](https://modelscope.cn/models/tclf90/Qwen3-VL-235B-A22B-Instruct-AWQ) | MS | gy001, wlcb001 | - | master · 2025-10-08 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3-VL-235B-A22B-Instruct-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3-VL-235B-A22B-Instruct-w8a8-mxfp8) | MS | sh001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Qwen3-VL-235B-A22B-Instruct-w8a8-QuaRot](https://modelscope.cn/models/Eco-Tech/Qwen3-VL-235B-A22B-Instruct-w8a8-QuaRot) | MS | gy003 | - | master · 2025-12-11 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-VL-2B-Instruct](https://modelscope.cn/models/Qwen/Qwen3-VL-2B-Instruct) | MS | gy003 | - | master · 2025-10-23 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-VL-2B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct) | HF | gy001, wlcb001 | - | `89644892` · 2025-10-23 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-VL-2B-Thinking](https://huggingface.co/Qwen/Qwen3-VL-2B-Thinking) | HF | gy003 | - | `33e0ad94` · 2025-10-20 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-VL-30B-A3B-Instruct](https://modelscope.cn/models/Qwen/Qwen3-VL-30B-A3B-Instruct) | MS | gy003, gy001, wlcb001 | - | master · 2025-11-26 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3-VL-30B-A3B-Instruct-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3-VL-30B-A3B-Instruct-w8a8-mxfp8) | MS | sh001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3-VL-30B-A3B-Thinking](https://modelscope.cn/models/Qwen/Qwen3-VL-30B-A3B-Thinking) | MS | gy003 | - | master · 2025-11-26 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-VL-32B-Instruct](https://modelscope.cn/models/Qwen/Qwen3-VL-32B-Instruct) | MS | gy003, gy001, wlcb001 | - | master · 2025-10-22 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3-VL-32B-Instruct-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3-VL-32B-Instruct-w8a8-mxfp8) | MS | sh001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Qwen3-VL-32B-Instruct-w8a8-QuaRot](https://modelscope.cn/models/Eco-Tech/Qwen3-VL-32B-Instruct-w8a8-QuaRot) | MS | gy001, wlcb001 | - | master · 2026-03-09 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-VL-4B-Instruct](https://modelscope.cn/models/Qwen/Qwen3-VL-4B-Instruct) | MS | gy003 | - | master · 2026-03-02 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-VL-4B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct) | HF | gy001, wlcb001 | - | `ebb281ec` · 2025-10-15 | ❓ unknown | no local revision recorded |
| [cpatonn-mirror/Qwen3-VL-4B-Thinking-AWQ-4bit](https://modelscope.cn/models/cpatonn-mirror/Qwen3-VL-4B-Thinking-AWQ-4bit) | MS | gy003 | - | master · 2026-10-26 | ❓ unknown | no local download timestamp |
| [modal-labs/qwen3-vl-8b-eagle3-v0](https://huggingface.co/modal-labs/qwen3-vl-8b-eagle3-v0) | HF | gy003 | - | - | ❓ unknown | HTTP 401 (private/gated) |
| [Qwen/Qwen3-VL-8B-Instruct](https://modelscope.cn/models/Qwen/Qwen3-VL-8B-Instruct) | MS | gy003, gy001, wlcb001, sh001 | - | master · 2026-03-02 | ❓ unknown | no local download timestamp |
| [MNN/Qwen3-VL-8B-Instruct-Eagle3](https://modelscope.cn/models/MNN/Qwen3-VL-8B-Instruct-Eagle3) | MS | sh001 | - | master · 2025-11-14 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-VL-8B-Instruct-Eagle3](https://modelscope.cn/models/Qwen/Qwen3-VL-8B-Instruct-Eagle3) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/Qwen3-VL-8B-Instruct-W8A8](https://modelscope.cn/models/vllm-ascend/Qwen3-VL-8B-Instruct-W8A8) | MS | gy001, wlcb001 | - | master · 2026-03-17 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3-VL-8B-Instruct-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3-VL-8B-Instruct-w8a8-mxfp8) | MS | sh001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [vllm-ascend/Qwen3-VL-8B-Instruct-w8a8sc-310-vllm-tp1](https://modelscope.cn/models/vllm-ascend/Qwen3-VL-8B-Instruct-w8a8sc-310-vllm-tp1) | MS | gy003, gy001, wlcb001 | - | master · 2026-09-07 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-VL-8B-Thinking](https://modelscope.cn/models/Qwen/Qwen3-VL-8B-Thinking) | MS | gy003 | - | master · 2026-03-02 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-VL-Embedding-2B](https://modelscope.cn/models/Qwen/Qwen3-VL-Embedding-2B) | MS | gy003, gy001 | - | master · 2026-08-07 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-VL-Embedding-8B](https://modelscope.cn/models/Qwen/Qwen3-VL-Embedding-8B) | MS | gy001 | - | master · 2026-08-07 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-VL-Reranker-2B](https://modelscope.cn/models/Qwen/Qwen3-VL-Reranker-2B) | MS | gy003 | - | master · 2026-08-07 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3-VL-Reranker-2B](https://huggingface.co/Qwen/Qwen3-VL-Reranker-2B) | HF | gy001, wlcb001 | - | `4bd860ac` · 2026-04-16 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3-VL-Reranker-8B](https://modelscope.cn/models/Qwen/Qwen3-VL-Reranker-8B) | MS | gy001 | - | master · 2026-08-07 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B) | HF | gy003, gy001, wlcb001 | - | `2fc06364` · 2026-03-02 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3.5-0.8B](https://modelscope.cn/models/Qwen/Qwen3.5-0.8B) | MS | sh001 | - | master · 2026-07-18 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3.5-122B-A10B](https://modelscope.cn/models/Qwen/Qwen3.5-122B-A10B) | MS | gy003 | - | master · 2026-04-24 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.5-122B-A10B-w4a4-mxfp4](https://modelscope.cn/models/Eco-Tech/Qwen3.5-122B-A10B-w4a4-mxfp4) | MS | sh001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Qwen3.5-122B-A10B-w4a8](https://modelscope.cn/models/Eco-Tech/Qwen3.5-122B-A10B-w4a8) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [metax-tech/Qwen3.5-122B-A10B-W8A8](https://modelscope.cn/models/metax-tech/Qwen3.5-122B-A10B-W8A8) | MS | gy001 | - | master · 2026-07-29 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.5-122B-A10B-w8a8-mtp](https://modelscope.cn/models/Eco-Tech/Qwen3.5-122B-A10B-w8a8-mtp) | MS | gy003 | - | master · 2026-05-21 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.5-122B-A10B-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3.5-122B-A10B-w8a8-mxfp8) | MS | sh001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3.5-27B](https://modelscope.cn/models/Qwen/Qwen3.5-27B) | MS | gy003, gy001, wlcb001 | - | master · 2026-11-20 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.5-27B-w8a8-mtp](https://modelscope.cn/models/Eco-Tech/Qwen3.5-27B-w8a8-mtp) | MS | gy003, gy001, wlcb001 | - | master · 2026-05-29 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3.5-2B](https://modelscope.cn/models/Qwen/Qwen3.5-2B) | MS | gy003, gy001, wlcb001 | - | master · 2026-07-18 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3.5-35B-A3B](https://modelscope.cn/models/Qwen/Qwen3.5-35B-A3B) | MS | gy003, gy001, wlcb001 | - | master · 2026-11-20 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.5-35B-A3B-FP8-dynamic](https://modelscope.cn/models/Eco-Tech/Qwen3.5-35B-A3B-FP8-dynamic) | MS | sh001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [RedHatAI/Qwen3.5-35B-A3B-FP8-dynamic](https://modelscope.cn/models/RedHatAI/Qwen3.5-35B-A3B-FP8-dynamic) | MS | sh001 | - | master · 2026-04-29 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.5-35B-A3B-w8a8-mtp](https://modelscope.cn/models/Eco-Tech/Qwen3.5-35B-A3B-w8a8-mtp) | MS | gy003 | - | master · 2026-05-28 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3.5-397B-A17B](https://huggingface.co/Qwen/Qwen3.5-397B-A17B) | HF | gy001, wlcb001 | - | `84726181` · 2026-04-24 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3.5-397B-A17B](https://modelscope.cn/models/Qwen/Qwen3.5-397B-A17B) | MS | sh001 | - | master · 2026-04-24 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.5-397B-A17B-w4a4-mxfp4](https://modelscope.cn/models/Eco-Tech/Qwen3.5-397B-A17B-w4a4-mxfp4) | MS | sh001 | - | master · 2026-08-14 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.5-397B-A17B-w4a8-mtp](https://modelscope.cn/models/Eco-Tech/Qwen3.5-397B-A17B-w4a8-mtp) | MS | gy003, gy001, wlcb001 | - | master · 2026-03-26 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.5-397B-A17B-w8a8-mtp](https://modelscope.cn/models/Eco-Tech/Qwen3.5-397B-A17B-w8a8-mtp) | MS | gy003 | - | master · 2026-09-04 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.5-397B-A17B-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3.5-397B-A17B-w8a8-mxfp8) | MS | sh001 | - | master · 2026-08-15 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.5-397B-A17B-w8a8c8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3.5-397B-A17B-w8a8c8-mxfp8) | MS | sh001 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Qwen/Qwen3.5-4B](https://modelscope.cn/models/Qwen/Qwen3.5-4B) | MS | gy003, sh001 | - | master · 2026-07-18 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B) | HF | gy001, wlcb001 | - | `851bf6e8` · 2026-03-02 | ❓ unknown | no local revision recorded |
| [jamezoon/qwen3.5-4b-mcat-lora](https://modelscope.cn/models/jamezoon/qwen3.5-4b-mcat-lora) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Aswinkv07/qwen3.5-4b-neo4j-text2cypher-lora](https://huggingface.co/Aswinkv07/qwen3.5-4b-neo4j-text2cypher-lora) | HF | gy003 | - | `83f90020` · 2026-07-14 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3.5-9B](https://modelscope.cn/models/Qwen/Qwen3.5-9B) | MS | hk001, gy003, gy001, wlcb001 | - | master · 2026-07-18 | ❓ unknown | no local download timestamp |
| [leslie1776/Qwen3.5-9B-Eagle3-ShareGPTocal-di](https://modelscope.cn/models/leslie1776/Qwen3.5-9B-Eagle3-ShareGPTocal-di) | MS | gy004, gy005, gy003 | - | master · 2026-09-15 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3.6-27B](https://modelscope.cn/models/Qwen/Qwen3.6-27B) | MS | gy003, gy001, wlcb001, sh001 | - | master · 2026-11-20 | ❓ unknown | no local download timestamp |
| [hotdogs/qwen3.6-27b-cybersecurity-lora](https://modelscope.cn/models/hotdogs/qwen3.6-27b-cybersecurity-lora) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [z-lab/Qwen3.6-27B-DFlash](https://modelscope.cn/models/z-lab/Qwen3.6-27B-DFlash) | MS | sh001 | - | master · 2026-04-27 | ❓ unknown | no local download timestamp |
| [rainney/Qwen3.6-27B-DSpark](https://modelscope.cn/models/rainney/Qwen3.6-27B-DSpark) | MS | gy004, gy005, gy003, sh001 | - | master · 2026-09-20 | ❓ unknown | no local download timestamp |
| [Ex0bit/Qwen3.6-27B-PRISM-EAGLE3](https://modelscope.cn/models/Ex0bit/Qwen3.6-27B-PRISM-EAGLE3) | MS | gy003, sh001 | - | master · 2026-05-20 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.6-27B-w8a8](https://modelscope.cn/models/Eco-Tech/Qwen3.6-27B-w8a8) | MS | gy003, gy001, wlcb001 | - | master · 2026-09-14 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.6-27B-W8A8-310P](https://modelscope.cn/models/Eco-Tech/Qwen3.6-27B-W8A8-310P) | MS | gy003 | - | master · 2026-08-26 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.6-27B-w8a8-bak](https://modelscope.cn/models/Eco-Tech/Qwen3.6-27B-w8a8-bak) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Qwen3.6-27B-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3.6-27B-w8a8-mxfp8) | MS | sh001 | - | master · 2026-10-14 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.6-27B-w8a8c8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3.6-27B-w8a8c8-mxfp8) | MS | sh001 | - | master · 2026-10-26 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3.6-35B-A3B](https://modelscope.cn/models/Qwen/Qwen3.6-35B-A3B) | MS | gy003, gy001, sh001 | - | master · 2026-11-07 | ❓ unknown | no local download timestamp |
| [z-lab/Qwen3.6-35B-A3B-DFlash](https://modelscope.cn/models/z-lab/Qwen3.6-35B-A3B-DFlash) | MS | gy003 | - | master · 2026-06-21 | ❓ unknown | no local download timestamp |
| [RedHatAI/Qwen3.6-35B-A3B-speculator.dspark](https://huggingface.co/RedHatAI/Qwen3.6-35B-A3B-speculator.dspark) | HF | gy003, gy001, wlcb001 | - | `53814b23` · 2026-08-05 | ❓ unknown | no local revision recorded |
| [RedHatAI/Qwen3.6-35B-A3B-speculator.dspark](https://modelscope.cn/models/RedHatAI/Qwen3.6-35B-A3B-speculator.dspark) | MS | sh001 | - | master · 2026-08-06 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.6-35B-A3B-w4a8](https://modelscope.cn/models/Eco-Tech/Qwen3.6-35B-A3B-w4a8) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [Eco-Tech/Qwen3.6-35B-A3B-w4a8-mxfp](https://modelscope.cn/models/Eco-Tech/Qwen3.6-35B-A3B-w4a8-mxfp) | MS | sh001 | - | master · 2026-10-26 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.6-35B-A3B-w8a8](https://modelscope.cn/models/Eco-Tech/Qwen3.6-35B-A3B-w8a8) | MS | gy003, gy001, wlcb001 | - | master · 2026-04-17 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.6-35B-A3B-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3.6-35B-A3B-w8a8-mxfp8) | MS | gy003, sh001 | - | master · 2026-08-29 | ❓ unknown | no local download timestamp |
| [Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) | HF | gy003 | - | `37561816` · 2026-11-07 | ❓ unknown | no local revision recorded |
| [Qwen/Qwen3.8-27B](https://modelscope.cn/models/Qwen/Qwen3.8-27B) | MS | gy001, wlcb001 | - | master · 2026-11-07 | ❓ unknown | no local download timestamp |
| [z-lab/Qwen3.8-27B-DFlash2](https://modelscope.cn/models/z-lab/Qwen3.8-27B-DFlash2) | MS | gy003, gy001, wlcb001 | - | master · 2026-08-19 | ❓ unknown | no local download timestamp |
| [niannianxu/Qwen3.8-27B-LiLiCorr-block8-epoch0](https://modelscope.cn/models/niannianxu/Qwen3.8-27B-LiLiCorr-block8-epoch0) | MS | gy004, gy005, gy003 | - | master · 2026-10-29 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.8-27B-w8a8](https://modelscope.cn/models/Eco-Tech/Qwen3.8-27B-w8a8) | MS | gy003, gy001, wlcb001, sh001 | - | master · 2026-10-28 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.8-27B-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Qwen3.8-27B-w8a8-mxfp8) | MS | sh001 | - | master · 2026-08-21 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.8-Flash-Next-w4a8-mxfp](https://modelscope.cn/models/Eco-Tech/Qwen3.8-Flash-Next-w4a8-mxfp) | MS | sh001 | - | master · 2026-12-01 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.8-Flash-Next-w8a8-mtp](https://modelscope.cn/models/Eco-Tech/Qwen3.8-Flash-Next-w8a8-mtp) | MS | gy003 | - | master · 2026-11-05 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Qwen3.8-Flash-Next-w8a8-mxfp8-mtp](https://modelscope.cn/models/Eco-Tech/Qwen3.8-Flash-Next-w8a8-mxfp8-mtp) | MS | sh001 | - | master · 2026-09-11 | ❓ unknown | no local download timestamp |
| [vllm-ascend/qwen35-4b-text-only-sql-lora](https://modelscope.cn/models/vllm-ascend/qwen35-4b-text-only-sql-lora) | MS | gy003, gy001, wlcb001, sh001 | - | master · 2026-05-09 | ❓ unknown | no local download timestamp |
| [vllm-ascend/qwen36-35ba3b-2d-weights-poken-lora](https://modelscope.cn/models/vllm-ascend/qwen36-35ba3b-2d-weights-poken-lora) | MS | gy003, gy001, wlcb001 | - | master · 2026-08-10 | ❓ unknown | no local download timestamp |
| [vllm-ascend/qwen36-35ba3b-moe-all-linear-poken-lora](https://modelscope.cn/models/vllm-ascend/qwen36-35ba3b-moe-all-linear-poken-lora) | MS | gy003, gy001, wlcb001 | - | master · 2026-08-10 | ❓ unknown | no local download timestamp |
| [Tengyunw/qwen3_30b_moe_eagle3](https://huggingface.co/Tengyunw/qwen3_30b_moe_eagle3) | HF | gy003 | - | `8e921090` · 2025-11-05 | ❓ unknown | no local revision recorded |
| [riverclouds/qwen_image_random](https://modelscope.cn/models/riverclouds/qwen_image_random) | MS | gy001, wlcb001 | - | master · 2026-01-09 | ❓ unknown | no local download timestamp |
| [Qwen/QwQ-32B](https://modelscope.cn/models/Qwen/QwQ-32B) | MS | gy003, gy001 | - | master · 2025-03-11 | ❓ unknown | no local download timestamp |
| [Qwen/QwQ-32B-AWQ](https://modelscope.cn/models/Qwen/QwQ-32B-AWQ) | MS | gy001 | - | master · 2025-03-11 | ❓ unknown | no local download timestamp |
| [vllm-ascend/QWQ-32B-W8A8](https://modelscope.cn/models/vllm-ascend/QWQ-32B-W8A8) | MS | gy003 | - | master · 2025-05-15 | ❓ unknown | no local download timestamp |
| [vllm-ascend/QwQ-32B-w8a8](https://modelscope.cn/models/vllm-ascend/QwQ-32B-w8a8) | MS | gy003, gy001, wlcb001 | - | master · 2025-05-15 | ❓ unknown | no local download timestamp |
| [vllm-ascend/QwQ-32B-W8A8](https://modelscope.cn/models/vllm-ascend/QwQ-32B-W8A8) | MS | gy001, wlcb001 | - | master · 2025-05-15 | ❓ unknown | no local download timestamp |
| [RunningHubAI/rh-h3-character-swap-pro4500-lora](https://huggingface.co/RunningHubAI/rh-h3-character-swap-pro4500-lora) | HF | gy003 | - | `4dc3b411` · 2026-10-01 | ❓ unknown | no local revision recorded |
| [FacebookAI/roberta-base](https://huggingface.co/FacebookAI/roberta-base) | HF | gy001, wlcb001 | - | `e2da8e2f` · 2024-02-19 | ❓ unknown | no local revision recorded |
| [JetLM/SDAR-30B-A3B-Chat](https://modelscope.cn/models/JetLM/SDAR-30B-A3B-Chat) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [JetLM/SDAR-8B-Chat](https://modelscope.cn/models/JetLM/SDAR-8B-Chat) | MS | gy003 | - | - | ❓ unknown | HTTP 404 (not found) |
| [ByteDance-Seed/Seed-OSS-36B-Instruct](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct) | HF | gy001, wlcb001 | - | `497f1dca` · 2025-08-26 | ❓ unknown | no local revision recorded |
| [charent/self_cognition_Alice](https://huggingface.co/charent/self_cognition_Alice) | HF | gy003, gy001, wlcb001, sh001 | - | `e260d821` · 2025-07-13 | ❓ unknown | no local revision recorded |
| [vllm-ascend/self_cognition_Alice](https://modelscope.cn/models/vllm-ascend/self_cognition_Alice) | MS | gy003, gy001, wlcb001 | - | master · 2025-11-10 | ❓ unknown | no local download timestamp |
| [vllm-project/self_cognition_Alice](https://huggingface.co/vllm-project/self_cognition_Alice) | HF | hk001, gy001, wlcb001 | - | `0ac729a5` · 2026-10-30 | ❓ unknown | no local revision recorded |
| [charent/self_cognition_Bob](https://huggingface.co/charent/self_cognition_Bob) | HF | gy003, gy001, wlcb001, sh001 | - | `b752160d` · 2025-07-13 | ❓ unknown | no local revision recorded |
| [vllm-ascend/self_cognition_Bob](https://modelscope.cn/models/vllm-ascend/self_cognition_Bob) | MS | gy003, gy001, wlcb001 | - | master · 2025-11-10 | ❓ unknown | no local download timestamp |
| [nie3e/sentiment-polish-gpt2-small](https://huggingface.co/nie3e/sentiment-polish-gpt2-small) | HF | gy001, wlcb001 | - | `0f42779a` · 2025-07-22 | ❓ unknown | no local revision recorded |
| [lmsys/sglang-EAGLE-LLaMA3-Instruct-8B](https://modelscope.cn/models/lmsys/sglang-EAGLE-LLaMA3-Instruct-8B) | MS | gy003 | - | master · 2025-11-19 | ❓ unknown | no local download timestamp |
| [lmsys/sglang-EAGLE3-LLaMA3.1-Instruct-8B](https://modelscope.cn/models/lmsys/sglang-EAGLE3-LLaMA3.1-Instruct-8B) | MS | gy003 | - | master · 2026-07-16 | ❓ unknown | no local download timestamp |
| [google/siglip-base-patch16-224](https://huggingface.co/google/siglip-base-patch16-224) | HF | gy001, wlcb001 | - | `7fd15f06` · 2024-09-26 | ❓ unknown | no local revision recorded |
| [google/siglip-so400m-patch14-384](https://huggingface.co/google/siglip-so400m-patch14-384) | HF | gy003, gy001, wlcb001 | - | `9fdffc58` · 2024-09-26 | ❓ unknown | no local revision recorded |
| [google/siglip2-base-patch16-224](https://huggingface.co/google/siglip2-base-patch16-224) | HF | gy001, wlcb001 | - | `75de2d55` · 2025-02-21 | ❓ unknown | no local revision recorded |
| [google/siglip2-giant-opt-patch16-384](https://huggingface.co/google/siglip2-giant-opt-patch16-384) | HF | gy001, wlcb001 | - | `a713301b` · 2025-02-21 | ❓ unknown | no local revision recorded |
| [istupakov/silero-vad-onnx](https://huggingface.co/istupakov/silero-vad-onnx) | HF | gy003, gy001, wlcb001, sh001, sh002 | - | `b3e3ee3c` · 2026-03-22 | ❓ unknown | no local revision recorded |
| [Skywork/Skywork-Reward-Llama-3.1-8B-v0.2](https://huggingface.co/Skywork/Skywork-Reward-Llama-3.1-8B-v0.2) | HF | gy003 | - | `d4117fbf` · 2024-10-25 | ❓ unknown | no local revision recorded |
| [Skywork/Skywork-Reward-V2-Llama-3.2-1B](https://modelscope.cn/models/Skywork/Skywork-Reward-V2-Llama-3.2-1B) | MS | gy003 | - | master · 2025-07-07 | ❓ unknown | no local download timestamp |
| [jekunz/smollm-135m-lora-fineweb-faroese](https://huggingface.co/jekunz/smollm-135m-lora-fineweb-faroese) | HF | gy001, wlcb001 | - | `e55c7de0` · 2025-01-31 | ❓ unknown | no local revision recorded |
| [HuggingFaceTB/SmolLM2-135M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct) | HF | gy001, wlcb001 | - | `12fd25f7` · 2025-09-22 | ❓ unknown | no local revision recorded |
| [HuggingFaceTB/SmolVLM-256M-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct) | HF | gy001, wlcb001 | - | `d039ab0d` · 2026-11-13 | ❓ unknown | no local revision recorded |
| [HuggingFaceTB/SmolVLM2-2.2B-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct) | HF | gy001, wlcb001 | - | `be92141c` · 2026-11-12 | ❓ unknown | no local revision recorded |
| [Snowflake/snowflake-arctic-embed-l-v2.0](https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0) | HF | gy001, wlcb001 | - | `ac6544c8` · 2025-07-28 | ❓ unknown | no local revision recorded |
| [Snowflake/snowflake-arctic-embed-m-long](https://huggingface.co/Snowflake/snowflake-arctic-embed-m-long) | HF | gy001, wlcb001 | - | `92d97331` · 2024-12-13 | ❓ unknown | no local revision recorded |
| [Snowflake/snowflake-arctic-embed-m-v1.5](https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v1.5) | HF | gy001, wlcb001 | - | `e58a8f75` · 2025-04-24 | ❓ unknown | no local revision recorded |
| [Snowflake/snowflake-arctic-embed-m-v2.0](https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v2.0) | HF | gy001, wlcb001 | - | `95c27414` · 2025-04-24 | ❓ unknown | no local revision recorded |
| [Snowflake/snowflake-arctic-embed-xs](https://huggingface.co/Snowflake/snowflake-arctic-embed-xs) | HF | gy001, wlcb001 | - | `d8c86521` · 2024-12-13 | ❓ unknown | no local revision recorded |
| [upstage/SOLAR-10.7B-Instruct-v1.0](https://modelscope.cn/models/upstage/SOLAR-10.7B-Instruct-v1.0) | MS | gy003 | - | master · 2025-11-18 | ❓ unknown | no local download timestamp |
| [stabilityai/stable-audio-open-1.0](https://modelscope.cn/models/stabilityai/stable-audio-open-1.0) | MS | gy003 | - | master · 2025-06-20 | ❓ unknown | no local download timestamp |
| [stabilityai/stablelm-2-1_6b](https://modelscope.cn/models/stabilityai/stablelm-2-1_6b) | MS | gy003 | - | master · 2024-12-03 | ❓ unknown | no local download timestamp |
| [bigcode/starcoder2-7b](https://modelscope.cn/models/bigcode/starcoder2-7b) | MS | gy003 | - | master · 2025-10-11 | ❓ unknown | no local download timestamp |
| [moondream/starmie-v1](https://huggingface.co/moondream/starmie-v1) | HF | gy001, wlcb001 | - | `35192e10` · 2025-05-25 | ❓ unknown | no local revision recorded |
| [stepfun-ai/Step-3.5-Flash](https://huggingface.co/stepfun-ai/Step-3.5-Flash) | HF | gy001, wlcb001 | - | `ab446a3d` · 2026-03-17 | ❓ unknown | no local revision recorded |
| [stepfun-ai/Step-3.5-Flash](https://modelscope.cn/models/stepfun-ai/Step-3.5-Flash) | MS | sh001 | - | master · 2026-07-10 | ❓ unknown | no local download timestamp |
| [stepfun-ai/Step-3.7-Flash](https://modelscope.cn/models/stepfun-ai/Step-3.7-Flash) | MS | sh001 | - | master · 2026-06-03 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Step-3.7-Flash-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Step-3.7-Flash-w8a8-mxfp8) | MS | sh001 | - | master · 2026-11-06 | ❓ unknown | no local download timestamp |
| [Eco-Tech/Step-5-Preview-w8a8-mxfp8](https://modelscope.cn/models/Eco-Tech/Step-5-Preview-w8a8-mxfp8) | MS | sh001 | - | master · 2026-10-15 | ❓ unknown | no local download timestamp |
| [stepfun-ai/step3](https://huggingface.co/stepfun-ai/step3) | HF | gy001, wlcb001 | - | `e2d67fc9` · 2026-01-29 | ❓ unknown | no local revision recorded |
| [stepfun-ai/Step3-VL-10B](https://modelscope.cn/models/stepfun-ai/Step3-VL-10B) | MS | gy003 | - | master · 2026-02-04 | ❓ unknown | no local download timestamp |
| [sentence-transformers/stsb-roberta-base-v2](https://huggingface.co/sentence-transformers/stsb-roberta-base-v2) | HF | gy001, wlcb001 | - | `e912d853` · 2025-03-06 | ❓ unknown | no local revision recorded |
| [FLM/Tele-FLM](https://modelscope.cn/models/FLM/Tele-FLM) | MS | gy003 | - | master · 2024-05-07 | ❓ unknown | no local download timestamp |
| [shibing624/text2vec-base-chinese-sentence](https://huggingface.co/shibing624/text2vec-base-chinese-sentence) | HF | gy001, wlcb001 | - | `01d763c5` · 2024-10-28 | ❓ unknown | no local revision recorded |
| [TitanML/tiny-mixtral](https://huggingface.co/TitanML/tiny-mixtral) | HF | gy001, wlcb001 | - | `40b934a7` · 2024-07-04 | ❓ unknown | no local revision recorded |
| [hmellor/tiny-random-Gemma2ForCausalLM](https://huggingface.co/hmellor/tiny-random-Gemma2ForCausalLM) | HF | gy001, wlcb001 | - | `7551e53a` · 2025-05-22 | ❓ unknown | no local revision recorded |
| [llamafactory/tiny-random-Llama-3](https://huggingface.co/llamafactory/tiny-random-Llama-3) | HF | gy001, wlcb001 | - | `bf2a2e3b` · 2025-02-11 | ❓ unknown | no local revision recorded |
| [llamafactory/tiny-random-Llama-3-pissa](https://huggingface.co/llamafactory/tiny-random-Llama-3-pissa) | HF | gy001, wlcb001 | - | `f31bc15d` · 2024-11-02 | ❓ unknown | no local revision recorded |
| [hf-internal-testing/tiny-random-LlamaForCausalLM](https://huggingface.co/hf-internal-testing/tiny-random-LlamaForCausalLM) | HF | sh001 | - | `9fb19125` · 2025-10-31 | ❓ unknown | no local revision recorded |
| [hmellor/tiny-random-LlamaForCausalLM](https://huggingface.co/hmellor/tiny-random-LlamaForCausalLM) | HF | gy001, wlcb001 | - | `9408c553` · 2025-04-29 | ❓ unknown | no local revision recorded |
| [llamafactory/tiny-random-qwen3](https://huggingface.co/llamafactory/tiny-random-qwen3) | HF | gy001, wlcb001 | - | `81d6f5f5` · 2026-01-11 | ❓ unknown | no local revision recorded |
| [optimum-intel-internal-testing/tiny-random-qwen3-tts](https://huggingface.co/optimum-intel-internal-testing/tiny-random-qwen3-tts) | HF | gy001 | - | `6374d605` · 2026-08-19 | ❓ unknown | no local revision recorded |
| [vllm-ascend/TinyLlama-1.1B-Chat-v0.3](https://modelscope.cn/models/vllm-ascend/TinyLlama-1.1B-Chat-v0.3) | MS | gy001, wlcb001 | - | master · 2025-05-15 | ❓ unknown | no local download timestamp |
| [TinyLlama/TinyLlama-1.1B-Chat-v1.0](https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0) | HF | gy001, wlcb001 | - | `fe8a4ea1` · 2024-03-17 | ❓ unknown | no local revision recorded |
| [vllm-ascend/tinyllama-colorist-lora](https://modelscope.cn/models/vllm-ascend/tinyllama-colorist-lora) | MS | gy003, gy001, wlcb001 | - | master · 2025-05-14 | ❓ unknown | no local download timestamp |
| [TomoroAI/tomoro-colqwen3-embed-4b](https://huggingface.co/TomoroAI/tomoro-colqwen3-embed-4b) | HF | gy001, wlcb001 | - | `13517a29` · 2026-08-21 | ❓ unknown | no local revision recorded |
| [Team-ACE/ToolACE-8B](https://huggingface.co/Team-ACE/ToolACE-8B) | HF | gy001, wlcb001 | - | `e9ee4e01` · 2025-08-20 | ❓ unknown | no local revision recorded |
| [arcee-ai/Trinity-Mini](https://modelscope.cn/models/arcee-ai/Trinity-Mini) | MS | gy003 | - | master · 2026-11-18 | ❓ unknown | no local download timestamp |
| [LxzGordon/URM-LLaMa-3.1-8B](https://huggingface.co/LxzGordon/URM-LLaMa-3.1-8B) | HF | gy003 | - | `5344f0f4` · 2025-02-21 | ❓ unknown | no local revision recorded |
| [vllm-ascend/vllm-eagle-llama-68m-random](https://modelscope.cn/models/vllm-ascend/vllm-eagle-llama-68m-random) | MS | gy001, wlcb001 | - | master · 2025-07-09 | ❓ unknown | no local download timestamp |
| [TIGER-Lab/VLM2Vec-Full](https://huggingface.co/TIGER-Lab/VLM2Vec-Full) | HF | gy001, wlcb001 | - | `a0dcd815` · 2025-04-07 | ❓ unknown | no local revision recorded |
| [openbmb/VoxCPM2](https://huggingface.co/openbmb/VoxCPM2) | HF | gy001, wlcb001, sh001 | - | `7936080b` · 2026-11-09 | ❓ unknown | no local revision recorded |
| [mistralai/Voxtral-4B-TTS-2603](https://huggingface.co/mistralai/Voxtral-4B-TTS-2603) | HF | gy003, gy001, wlcb001, sh001 | - | `b81be46c` · 2026-03-31 | ❓ unknown | no local revision recorded |
| [mistralai/Voxtral-Mini-3B-2507](https://huggingface.co/mistralai/Voxtral-Mini-3B-2507) | HF | gy001, wlcb001 | - | `3060fe34` · 2025-07-28 | ❓ unknown | no local revision recorded |
| [voyageai/voyage-4-nano](https://huggingface.co/voyageai/voyage-4-nano) | HF | gy001, wlcb001 | - | `587d8d6d` · 2026-11-17 | ❓ unknown | no local revision recorded |
| [Wan-AI/Wan2.1-T2V-1.3B-Diffusers](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers) | HF | gy003 | - | `0fad780a` · 2025-04-04 | ❓ unknown | no local revision recorded |
| [Wan-AI/Wan2.2-I2V-A14B](https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B) | HF | gy001, wlcb001 | - | `206a9ee1` · 2025-08-07 | ❓ unknown | no local revision recorded |
| [Wan-AI/Wan2.2-I2V-A14B-Diffusers](https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers) | HF | gy001, wlcb001, sh001 | - | `596658fd` · 2025-08-09 | ❓ unknown | no local revision recorded |
| [Wan-AI/Wan2.2-T2V-A14B-Diffusers](https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B-Diffusers) | HF | gy001, wlcb001, sh001 | - | `5be7df96` · 2025-08-09 | ❓ unknown | no local revision recorded |
| [Eco-Tech/Wan2.2-T2V-A14B-Diffusers-w8a8](https://modelscope.cn/models/Eco-Tech/Wan2.2-T2V-A14B-Diffusers-w8a8) | MS | gy003 | - | master · 2026-04-29 | ❓ unknown | no local download timestamp |
| [Wan-AI/Wan2.2-TI2V-5B](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B) | HF | gy003 | - | `921dbaf3` · 2025-08-07 | ❓ unknown | no local revision recorded |
| [Wan-AI/Wan2.2-TI2V-5B-Diffusers](https://modelscope.cn/models/Wan-AI/Wan2.2-TI2V-5B-Diffusers) | MS | gy001, wlcb001 | - | master · 2025-08-10 | ❓ unknown | no local download timestamp |
| [microsoft/wavlm-base-plus](https://huggingface.co/microsoft/wavlm-base-plus) | HF | gy003, gy001, wlcb001, sh001 | - | `4c66d480` · 2021-12-22 | ❓ unknown | no local revision recorded |
| [openai/whisper-large-v3](https://huggingface.co/openai/whisper-large-v3) | HF | gy003, gy001, wlcb001, sh001 | - | `06f233fe` · 2024-08-12 | ❓ unknown | no local revision recorded |
| [openai/whisper-large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo) | HF | gy001, wlcb001 | - | `41f01f3f` · 2024-10-04 | ❓ unknown | no local revision recorded |
| [openai-mirror/whisper-large-v3-turbo](https://modelscope.cn/models/openai-mirror/whisper-large-v3-turbo) | MS | gy001, wlcb001, sh001 | - | master · 2025-01-08 | ❓ unknown | no local download timestamp |
| [openai/whisper-small](https://huggingface.co/openai/whisper-small) | HF | gy003, gy001, wlcb001, sh001 | - | `973afd24` · 2024-02-29 | ❓ unknown | no local revision recorded |
| [papluca/xlm-roberta-base-language-detection](https://huggingface.co/papluca/xlm-roberta-base-language-detection) | HF | gy001, wlcb001 | - | `98655983` · 2023-12-28 | ❓ unknown | no local revision recorded |
| [xverse/XVERSE-MoE-A36B](https://modelscope.cn/models/xverse/XVERSE-MoE-A36B) | MS | gy003 | - | master · 2024-09-12 | ❓ unknown | no local download timestamp |
| [m-a-p/YuE2-3B](https://huggingface.co/m-a-p/YuE2-3B) | HF | gy003 | - | `8f24312f` · 2026-10-06 | ❓ unknown | no local revision recorded |
| [Tongyi-MAI/Z-Image](https://modelscope.cn/models/Tongyi-MAI/Z-Image) | MS | gy003 | - | master · 2026-01-28 | ❓ unknown | no local download timestamp |
| [Tongyi-MAI/Z-Image-Turbo](https://modelscope.cn/models/Tongyi-MAI/Z-Image-Turbo) | MS | gy001, wlcb001 | - | master · 2026-01-31 | ❓ unknown | no local download timestamp |
| [HuggingFaceH4/zephyr-7b-beta](https://huggingface.co/HuggingFaceH4/zephyr-7b-beta) | HF | gy001, wlcb001 | - | `892b3d7a` · 2024-10-16 | ❓ unknown | no local revision recorded |
| [typeof/zephyr-7b-beta-lora](https://huggingface.co/typeof/zephyr-7b-beta-lora) | HF | gy001, wlcb001 | - | `0af61c57` · 2024-05-25 | ❓ unknown | no local revision recorded |

Generated by [`.github/workflows/update-model-library.yml`](https://github.com/ascend-gha-runners/docs/blob/main/.github/workflows/update-model-library.yml).
