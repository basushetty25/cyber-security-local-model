# System Architecture (8 GB RAM CPU-Only Profile)

## Design Philosophy
Trying to memorize CVEs, threat feeds, and log formats inside LLM weights on an 8 GB CPU-only machine leads to stale knowledge, hallucinations, and severe memory bottlenecks. Instead, this system uses a **Modular Hybrid Architecture**:

1. **Retrieval-Augmented Generation (RAG)** holds dynamic factual threat intelligence (MITRE ATT&CK, CISA KEV, NVD CVEs, CWE) in a local vector database so answers cite real local records.
2. **Traditional Machine Learning (`scikit-learn`)** scores high-volume numerical network/malware features (`UNSW-NB15`, `EMBER`) in milliseconds, passing concise predictions to the LLM for explanation.
3. **Quantized Small Language Model (`qwen2.5:1.5b` via Ollama)** performs local reasoning, log summarization, MITRE mapping explanation, and incident report drafting within ~2.5–3 GB RAM.
4. **Prompt Injection & Safety Layer** isolates untrusted log text and retrieved documents inside explicit data delimiters and refuses unauthorized offensive requests.

## Architecture Diagram

```mermaid
flowchart TD
    Analyst["SOC Analyst / Student (Browser)"] --> UI["Web Dashboard (frontend/)"]
    UI --> API["FastAPI Backend (backend/)"]

    subgraph KnowledgePipeline["Offline Knowledge & ML Pipelines"]
        Sources["MITRE ATT&CK STIX, CISA KEV, NVD, CWE"] --> Chunker["Chunker & Metadata Tagger (rag/)"]
        Chunker --> Embedder["bge-small-en-v1.5 (Local CPU)"]
        Embedder --> VectorDB["ChromaDB Persistent Store (embeddings/)"]
        RawData["LogHub, UNSW-NB15, EMBER, Primus-Instruct"] --> Prep["Cleaning & PII Redaction (data_preprocessing/)"]
        Prep --> MLTrain["Traditional ML Classifier (training/)"]
        Prep --> QLoRA["Optional QLoRA Adapter (Colab -> GGUF)"]
    end

    subgraph LocalRuntime["100% Offline Runtime (No Cloud APIs)"]
        Wazuh["Wazuh Lab Alerts / Uploaded Logs (integrations/)"] --> Sanitizer["Untrusted Input Sanitizer & Size Guard"]
        API --> Sanitizer
        Sanitizer --> MLModel["Trained ML Scorer (joblib)"]
        Sanitizer --> Retriever["RAG Retriever (rag/)"]
        VectorDB --> Retriever
        MLModel --> PromptBuilder["Grounded Prompt Builder + Safety Rules"]
        Retriever --> PromptBuilder
        PromptBuilder --> Ollama["Ollama Local Server (127.0.0.1:11434)"]
        QLoRA -.-> Ollama
        Ollama --> LLM["qwen2.5:1.5b (GGUF Q4_K_M)"]
        LLM --> API
    end

    API --> Reports["Incident Reports & Audit Logs (reports/)"]
```

## Component Communication
- **Frontend ↔ Backend:** Local HTTP/JSON over `127.0.0.1:8000` (FastAPI).
- **Backend ↔ RAG (`rag/`):** Queries `ChromaDB` locally using `sentence-transformers` (`BAAI/bge-small-en-v1.5`) to fetch top-$k$ MITRE techniques, KEV entries, or CVE descriptions.
- **Backend ↔ Traditional ML:** Loads serialized `scikit-learn` pipelines via `joblib` for instant flow/PE scoring.
- **Backend ↔ Ollama:** Sends grounded system + context + delimited untrusted data payloads to `http://127.0.0.1:11434/api/chat` with `stream=false` or streaming SSE.
- **Backend ↔ Wazuh (`integrations/`):** Connects only to an authorized lab Wazuh Manager/Indexer using local `.env` credentials (or reads exported Wazuh alert JSON files offline).
