# LLM-Personal-Information-Exposure

A reproducibility package for assessing personal information exposure from web sources and social media content using Large Language Models (LLMs).

## Overview

This repository accompanies the research paper "Assessing Personal Information Exposure from Social Media Content with LLMs" by Fabrizio Marozzo and Loris Belcastro, University of Calabria, Italy.

The study investigates how LLMs can extract, organize, and combine personal information disclosed across different online sources, highlighting emerging privacy and cybersecurity risks.

The proposed workflow considers three source configurations:

- **Web-only:** information extracted from web sources.
- **Social-only:** information extracted from social media video transcripts.
- **Web+Social:** integration of information extracted from both sources.

Personal information is represented through structured JSON profiles containing 18 attributes, together with references to supporting evidence.

## Repository Contents

- `data/`: synthetic examples of web content, video transcripts, and structured profiles.
- `prompts/`: prompt templates for information extraction, consolidation, and profile fusion.
- `schema/`: JSON schemas and profile templates.
- `scripts/`: Python scripts for audio transcription and evaluation.
- `docs/`: documentation of technologies and experimental configurations.
- `tests/`: automated tests for evaluation metrics.

## Technologies

The experimental workflow involves the following technologies:

- Python
- FFmpeg
- OpenAI Whisper Medium
- GPT-5.5
- Gemini 3 Flash
- DeepSeek-V4-Pro
- Qwen3-32B (GGUF Q4_K_M)
- NVIDIA DGX Spark

## Data Availability and Privacy

The original experimental dataset, including social media content, video transcripts, personal profiles, and identifying information, is not publicly available due to privacy and ethical considerations.

All examples provided in this repository are entirely fictional and independently created. They are not derived from the original participants' data.

The repository supports methodological reproducibility without disclosing confidential information. The original aggregate experimental results are reported in the accompanying research paper.

## Authors

- Fabrizio Marozzo
- Loris Belcastro

If you use this repository in your research, please cite the accompanying paper.
