# Model Selection & Hardware Analysis

## Verified Open-Weight Model Comparison

| Model | Hugging Face Repository | Domain Focus | License | Params | Approx. `Q4_K_M` Memory | Fits 8 GB CPU-Only PC? | Fine-Tuning |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Qwen2.5-1.5B-Instruct** | `Qwen/Qwen2.5-1.5B-Instruct` | General SLM *(cybersecurity via RAG)* | Apache 2.0 | 1.5B | ~1.1 GB disk / ~2.5 GB RAM | **Yes (Primary Pick)** — leaves RAM for FastAPI + ChromaDB | Yes |
| **Qwen3-1.7B** | `Qwen/Qwen3-1.7B` | General SLM *(cybersecurity via RAG)* | Apache 2.0 | 1.7B | ~1.4 GB disk / ~3.0 GB RAM | **Yes** — good secondary test model | Yes |
| **Llama-3.2-3B-Instruct** | `meta-llama/Llama-3.2-3B-Instruct` | General SLM | Llama 3.2 Community | 3.2B | ~2.0 GB disk / ~4.0 GB RAM | **Tight** — close browser/other apps | Yes |
| **Phi-4-mini-instruct** | `microsoft/Phi-4-mini-instruct` | General SLM *(strong compact reasoning)* | MIT | 3.8B | ~2.5 GB disk / ~4.5 GB RAM | **Tight** — usable standalone | Yes |
| **Qwen3-4B** | `Qwen/Qwen3-4B` | General SLM *(strong JSON & Python)* | Apache 2.0 | 4.0B | ~2.6 GB disk / ~4.5 GB RAM | **Tight** — usable standalone | Yes |
| **ZySec-7B** | `ZySec-AI/ZySec-7B` | **Cybersecurity-trained** (DPO across 30+ domains) | Apache 2.0 | 7B | ~4.4 GB disk / ~6.5–8 GB RAM | **No** (causes heavy Windows swapping on 8 GB RAM) | Yes (12–16 GB VRAM) |
| **Lily-Cybersecurity-7B-v0.2** | `segolilylabs/Lily-Cybersecurity-7B-v0.2` | **Cybersecurity-trained** (~22k security pairs) | Apache 2.0 | 7B | ~4.4 GB disk / ~6.5–8 GB RAM | **No** (too heavy for 8 GB RAM + RAG) | Yes (12–16 GB VRAM) |
| **Foundation-Sec-8B-Instruct** | `fdtn-ai/Foundation-Sec-8B-Instruct` | **Cybersecurity-trained** (Cisco Foundation AI, Llama 3.1 8B) | Apache 2.0 | 8B | ~4.9 GB disk / ~7–8 GB RAM | **No** (needs 16 GB RAM or 8 GB+ VRAM GPU) | Yes (16 GB VRAM) |

## General-Purpose vs. Cybersecurity-Trained Distinction
- **Merely useful for cybersecurity (General SLMs):** `Qwen2.5-1.5B-Instruct`, `Qwen3-1.7B`, `Qwen3-4B`, and `Phi-4-mini-instruct` were trained broadly on code, reasoning, and web text. They excel at instruction following, structured JSON formatting, and Python scripting when paired with a **local cybersecurity RAG database**.
- **Trained & evaluated specifically for cybersecurity:** `Foundation-Sec-8B-Instruct`, `ZySec-7B`, and `Lily-Cybersecurity-7B-v0.2` were domain-adapted on threat intelligence, incident response, and security benchmarks. However, all three are 7B–8B parameter models requiring ~6.5–8+ GB RAM alone in `Q4_K_M`, making them impractical alongside Windows + FastAPI + ChromaDB on an 8 GB RAM PC.

## Final Recommendation for This Project
- **Local Daily Driver:** `qwen2.5:1.5b` (`Qwen/Qwen2.5-1.5B-Instruct`) via Ollama `Q4_K_M`.
- **Optional Upgrade Test (standalone):** `qwen3:1.7b` or `phi4-mini` when other apps are closed.
- **Fine-Tuning Strategy (Day 6):** Fine-tune a `Qwen2.5-1.5B-Instruct` LoRA adapter on curated defensive SOC instructions (`Primus-Instruct` subset) using free cloud T4 GPU (or a tiny CPU sanity test), then convert/load it locally in Ollama.
