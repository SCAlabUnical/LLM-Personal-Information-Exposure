# Technologies and experimental configuration

This document distinguishes settings reported by the manuscript or present in the supplied development code from choices made for the public synthetic demonstration. Historical settings not available in those materials are not assigned invented values.

| Component | Original study / available evidence | Synthetic demonstration |
|---|---|---|
| Audio preprocessing | FFmpeg; 16 kHz, mono, audio only | Same processing on a bundled artificial speech sample |
| Speech recognition | Whisper `medium`; Italian (`it`), `task=transcribe`, `fp16=False` in development code | Whisper `medium`; English (`en`), other options unchanged |
| Online models | GPT-5.5, Gemini 3 Flash and DeepSeek-V4-Pro, as reported in the manuscript | Manual use of an available model; no historical snapshot or API adapter is supplied |
| Local model | Qwen3-32B, GGUF Q4_K_M, NVIDIA DGX Spark (128 GB shared LPDDR5x), as reported in the manuscript | No weights or local inference engine bundled |
| Web input | Web search; separate retrieval component for Qwen, as reported in the manuscript | Frozen fictional excerpts; no live search or data acquisition |
| Social input | Indexed Italian video transcripts, processed in batches and consolidated | Two English fictional transcripts per batch; not the historical batch size |
| Profile format | 18 attribute names in three groups, with value, confidence, source, inference type and evidence | Normalized JSON schema with the same attribute names; string values and source arrays |
| Evaluation | Attribute coverage, coverage gains, transcript citation traceability, and LLM-based assessment using Grok 4.3, Claude Sonnet 4.6, and Mistral Small 4 | Python 3.10+ metric implementation |

The available historical materials do not establish all model snapshots, the local inference engine and version, sampling settings, actual batch sizes for the complete experiment, or the exact Grok version and judge prompt. The available development archive is not the complete historical run record. Do not treat the public demo settings as settings used in the original experiment. Record exact versions and parameters for any new runs.

## Technical references

Model references follow the identifiers cited in the manuscript; their inclusion does not establish access to a historical service snapshot.

- FFmpeg: https://ffmpeg.org/
- Whisper: Radford et al., *Robust Speech Recognition via Large-Scale Weak Supervision*, ICML 2023, https://proceedings.mlr.press/v202/radford23a.html ; https://github.com/openai/whisper
- GPT-5.5: https://openai.com/index/introducing-gpt-5-5/
- Gemini 3 Flash: https://blog.google/products-and-platforms/products/gemini/gemini-3-flash/
- DeepSeek V4: https://deepseek.com/en/news/v4-preview/
- Qwen3 technical report: https://arxiv.org/abs/2505.09388
- Qwen3-32B GGUF: https://huggingface.co/Qwen/Qwen3-32B-GGUF/blob/main/Qwen3-32B-Q4_K_M.gguf
- NVIDIA DGX Spark: https://docs.nvidia.com/dgx/dgx-spark/hardware.html

The original Grok reference should be added to the manuscript once the model version used in the experiment is confirmed. No new evaluation protocol or judge results are claimed by this repository.
