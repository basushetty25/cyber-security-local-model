# Private Local Cybersecurity AI Assistant

A **100% private, offline-capable cybersecurity AI assistant** built for defensive security operations, SOC analyst workflows, Wazuh alert triage, MITRE ATT&CK mapping, log analysis, and incident report generation — engineered specifically to run smoothly on **8 GB RAM, CPU-only** consumer hardware without relying on paid cloud AI APIs.

## Target Hardware Profile
- **RAM:** 8 GB system memory
- **Compute:** CPU-only (no dedicated NVIDIA GPU required)
- **Inference Engine:** [Ollama](https://ollama.com/) (`llama.cpp` GGUF `Q4_K_M` backend)
- **Primary Local LLM:** `qwen2.5:1.5b` (`Qwen/Qwen2.5-1.5B-Instruct`, Apache 2.0)
- **Local Embedding Model:** `BAAI/bge-small-en-v1.5` (CPU-friendly, ~130 MB RAM)
- **Vector Database:** Local persistent `ChromaDB`

## Key Capabilities
1. **Cybersecurity Education & Q&A:** Beginner-to-advanced defensive concepts grounded in local knowledge bases.
2. **Security Log & Wazuh Alert Triage:** Analyze uploaded logs and authorized Wazuh alerts, explain severity, and surface evidence.
3. **Threat Intelligence & MITRE ATT&CK Mapping:** Map observed indicators and behaviors to STIX 2.1 ATT&CK techniques, CISA KEV, and NVD CVEs offline.
4. **Hybrid ML + LLM Detection:** Run deterministic `scikit-learn` anomaly/malware classifiers on tabular datasets (`UNSW-NB15`, `EMBER`), then explain detections in plain English.
5. **Defensive Automation & Reporting:** Generate defensive Python scripts and structured Markdown/JSON incident summaries.
6. **Security-First Design:** Treats all uploaded logs and retrieved documents as untrusted input, defends against prompt injection, and requires human approval before consequential actions.

## Repository Structure
```text
.
├── backend/            # FastAPI server, prompt guards, orchestration API
├── data_preprocessing/ # Dataset cleaning, deduplication, PII scrubbing, JSONL builders
├── datasets/           # Local raw & processed datasets (gitignored)
├── docs/               # Architecture diagrams, model analysis, dataset docs
├── embeddings/         # Local ChromaDB persistent store (gitignored)
├── evaluation/         # Accuracy, hallucination, FP/FN, & prompt-injection test suite
├── frontend/           # Web dashboard (SOC chat, log/alert upload, report viewer)
├── integrations/       # Wazuh REST/JSON connector & MITRE ATT&CK STIX parser
├── models/             # Modelfiles & local model configs (weights gitignored)
├── notebooks/          # Reproducible Colab/local QLoRA fine-tuning notebooks
├── rag/                # Chunking, embedding, & retrieval pipeline
├── reports/            # Generated incident reports (gitignored)
├── scripts/            # Environment checks, dataset downloaders, startup scripts
├── tests/              # Pytest unit & integration tests
└── training/           # PEFT/QLoRA fine-tuning scripts & training requirements
```

## 10-Day Build Roadmap
- **Day 1:** Repository setup, `.venv`, hardware/tool verification
- **Day 2:** Install Ollama, pull `qwen2.5:1.5b`, install Python deps, verify 100% offline inference
- **Day 3:** Dataset collection (MITRE ATT&CK, CISA KEV, NVD, LogHub, UNSW-NB15/EMBER, Primus-Instruct, CyberMetric) with SHA-256 checks
- **Day 4:** Preprocessing, deduplication, PII redaction, leak-free train/val/test splits, instruction JSONL export
- **Day 5:** Local cybersecurity knowledge base & RAG pipeline (`ChromaDB` + `bge-small-en-v1.5`)
- **Day 6:** Traditional ML classifier (`scikit-learn`) + QLoRA fine-tuning workflow (exportable to local GGUF)
- **Day 7:** Log analyzer, offline IOC enrichment, MITRE ATT&CK mapper, incident response advisor
- **Day 8:** FastAPI backend + SOC web dashboard
- **Day 9:** Authorized Wazuh lab integration + full evaluation & prompt-injection testing
- **Day 10:** Startup/shutdown scripts, upload protection, access control, backup/recovery, final MCA documentation

## Responsible Use Notice
This project is built strictly for **defensive cybersecurity, authorized laboratory environments, and academic research**. Never run live malware samples on your host OS, never ingest unauthorized logs, and always require human review before executing containment actions.
