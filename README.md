# PDF RAG System - Local Retrieval-Augmented Generation

> A production-ready RAG pipeline for document Q&A using fully local LLMs. Zero API keys, zero cloud dependencies, complete data privacy.

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

![RAG Pipeline](https://img.shields.io/badge/RAG-Production--Ready-green)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue)
![Local LLM](https://img.shields.io/badge/LLM-Local-orange)

---

## Overview

This project implements a complete Retrieval-Augmented Generation (RAG) system that enables natural language querying of PDF documents using a fully local LLM stack. The system processes documents, stores them in a vector database, and generates contextually accurate answers using semantic search and large language models—all running on your own hardware with complete data privacy.

**Key Features:**
- Local-first architecture with no external API dependencies
- Modular pipeline design for easy customization
- Docker-based LLM deployment for consistent environments
- Configurable chunking and retrieval strategies
- Retry logic and error handling for production reliability
- Structured output using Pydantic for type safety

---

## Architecture

```
┌─────────────┐
│   PDF File  │
└──────┬──────┘
       │
       ▼
┌─────────────────────┐
│  Text Extraction    │  PyMuPDF
│  (file_loader.py)   │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│   Text Chunking     │  LangChain RecursiveCharacterTextSplitter
│   (chunker.py)      │  • Configurable chunk size & overlap
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│    Embedding        │  sentence-transformers/all-MiniLM-L6-v2
│  (text_embedder.py) │  • 384-dimensional vectors
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│   Vector Storage    │  ChromaDB (persistent)
│   (vector_db.py)    │
└─────────────────────┘

┌─────────────┐
│ User Query  │
└──────┬──────┘
       │
       ▼
┌─────────────────────┐
│  Query Embedding    │  Same encoder as documents
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│ Similarity Search   │  Cosine similarity, top-K retrieval
│   (vector_db.py)    │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│  Context + Prompt   │  Prompt engineering
│ (prompt_generator)  │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│    LLM Generate     │  Ollama + Llama 3.1 (8B params)
│   (llm_agent.py)    │  • Local inference
│                     │  • Retry logic
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│  Structured Answer  │  Pydantic validation
│ (llm_response.py)   │
└─────────────────────┘
```

---

## Tech Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| **LLM Runtime** | [Ollama](https://ollama.com) | Local model serving with OpenAI-compatible API |
| **LLM Model** | Llama 3.1 (8B) | Text generation with 8B parameters |
| **Vector Database** | [ChromaDB](https://www.trychroma.com/) | Persistent vector storage with similarity search |
| **Embeddings** | `sentence-transformers/all-MiniLM-L6-v2` | 384-dim embeddings, fast & efficient |
| **PDF Parsing** | [PyMuPDF (fitz)](https://pymupdf.readthedocs.io/) | Fast PDF text extraction |
| **Text Chunking** | LangChain `RecursiveCharacterTextSplitter` | Intelligent text splitting with overlap |
| **Orchestration** | Docker Compose | Containerized LLM deployment |
| **Type Safety** | Pydantic v2 | Structured output validation |
| **Configuration** | Environment variables | 12-factor app configuration |

---

## Project Structure

```
rag-python-project/
├── src/
│   ├── main.py                      # CLI entry point with argparse
│   ├── config.py                    # Centralized configuration management
│   ├── exceptions.py                # Custom exception hierarchy
│   │
│   ├── ingest_pipeline.py           # PDF ingestion orchestration
│   ├── query_pipeline.py            # Query processing orchestration
│   ├── clean_sources_pipeline.py    # Vector store cleanup
│   │
│   ├── file_loader.py               # PDF → text extraction
│   ├── chunker.py                   # Text → overlapping chunks
│   ├── text_embedder.py             # Text → vector embeddings
│   ├── vector_db.py                 # ChromaDB client wrapper
│   │
│   ├── prompt_generator.py          # RAG prompt templating
│   ├── llm_agent.py                 # Ollama API client with retry
│   └── llm_response.py              # Pydantic response models
│
├── docker-compose.yml               # Ollama service definition
├── Dockerfile                       # RAG app containerization
├── requirements.txt                 # Python dependencies
└── README.md
```

---

## Installation & Setup

### Prerequisites

- **Python 3.11+** - [Download](https://www.python.org/downloads/)
- **Docker** - [Install Docker](https://docs.docker.com/get-docker/)
- **4GB+ RAM** recommended for LLM inference

### Quick Start

**1. Clone the repository**

```bash
git clone https://github.com/halitanildonmez/rag-python-project.git
cd rag-python-project
```

**2. Start the Ollama LLM service**

```bash
docker compose up -d
```

This command:
- Starts an Ollama container
- Automatically pulls the `llama3.1:8b` model (~4.7 GB, first run only)
- Exposes the API on `localhost:11434`

Monitor the download progress:

```bash
docker logs ollama --follow
# Wait for: "llama3.1:8b" successfully pulled
```

**3. Install Python dependencies**

```bash
pip install -r requirements.txt
```

**4. Ingest your first document**

```bash
python src/main.py ingest --pdf-file-path /path/to/document.pdf
```

**Example output:**
```
12:34:56 [INFO] Loading PDF: /path/to/document.pdf
12:34:57 [INFO] Extracted 1,234 characters from 5 pages
12:34:57 [INFO] Split into 12 chunks (avg 103 chars/chunk)
12:34:58 [INFO] Generated embeddings for 12 chunks
12:34:58 [INFO] Stored 12 chunks in ChromaDB collection 'rag-collection'
```

**5. Query your documents**

```bash
python src/main.py query "What are the main conclusions?"
```

**6. Clear the vector store (optional)**

```bash
python src/main.py clear
```

---

## Configuration

All settings are controlled via environment variables for 12-factor app compliance:

| Variable | Default | Description |
|----------|---------|-------------|
| `CHROMA_PATH` | `./resources/chroma` | ChromaDB persistence directory |
| `COLLECTION_NAME` | `rag-collection` | ChromaDB collection name |
| `OLLAMA_MODEL` | `llama3.1:8b` | Ollama model identifier |
| `OLLAMA_MODEL_URL` | `http://localhost:11434` | Ollama API endpoint |
| `CHUNK_SIZE` | `500` | Characters per chunk |
| `CHUNK_OVERLAP` | `50` | Overlap between consecutive chunks |
| `TOP_K` | `3` | Number of chunks to retrieve per query |
| `NUM_RETRIES` | `3` | LLM API retry attempts on failure |

### Example: Using a Different Model

```bash
# Use the smaller Llama 3.2 model for faster inference
OLLAMA_MODEL=llama3.2 python src/main.py query "Summarize this document."

# Retrieve more context per query
TOP_K=5 python src/main.py query "What are the key findings?"
```

---

## Performance Considerations

### Hardware Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| CPU | 4 cores | 8+ cores |
| RAM | 8 GB | 16+ GB |
| GPU | None (CPU inference) | NVIDIA GPU with CUDA for 5-10x speedup |
| Storage | 10 GB | 20+ GB (for model cache) |

### Optimization Tips

1. **GPU Acceleration**: If you have an NVIDIA GPU, configure Ollama to use CUDA:
   ```bash
   # Ollama automatically detects CUDA if available
   docker compose up -d  # Will use GPU by default
   ```

2. **Smaller Models**: For faster responses, use smaller models:
   ```bash
   docker exec ollama ollama pull llama3.2:3b  # 3B parameter model
   OLLAMA_MODEL=llama3.2:3b python src/main.py query "..."
   ```

3. **Chunk Size Tuning**: Adjust chunk size based on your use case:
   - **Longer chunks** (1000+): Better for broad summaries
   - **Shorter chunks** (300-500): More precise retrieval

4. **Embedding Cache**: The embedding model is loaded once and cached in memory. Restarting frequently will re-download the model (~100 MB).

### Benchmarks (Apple M1 Pro, 16GB RAM)

| Operation | Time | Notes |
|-----------|------|-------|
| PDF ingestion (10 pages) | ~3s | Including embedding generation |
| Query latency (no GPU) | ~8-12s | Depends on context length |
| Embedding generation (100 chunks) | ~2s | sentence-transformers on CPU |

---

## Advanced Usage

### Using as a Python Library

```python
from ingest_pipeline import IngestionPipeline
from query_pipeline import QueryPipeline

# Ingest multiple documents
ingestion = IngestionPipeline()
for pdf_path in ["doc1.pdf", "doc2.pdf", "doc3.pdf"]:
    ingestion.ingest(pdf_path)

# Query the collection
query_engine = QueryPipeline()
answer = query_engine.query("What are the common themes?")
print(answer)
```

### Custom Embedding Models

To use a different embedding model, modify `text_embedder.py`:

```python
# Replace all-MiniLM-L6-v2 with a domain-specific model
self.model = SentenceTransformer('sentence-transformers/all-mpnet-base-v2')
```

Recommended alternatives:
- `all-mpnet-base-v2` - Higher quality, slower (768 dims)
- `multi-qa-MiniLM-L6-cos-v1` - Optimized for Q&A
- `paraphrase-multilingual-MiniLM-L12-v2` - Multi-language support

---

## Limitations & Roadmap

### Current Limitations

- PDF-only input (no Word, HTML, or images)
- No multi-document cross-referencing
- No conversation history (stateless queries)
- CPU inference can be slow on large contexts

### Planned Enhancements

- [ ] Multi-format document support (DOCX, HTML, Markdown)
- [ ] Conversation memory with chat history
- [ ] Hybrid search (dense + sparse retrieval)
- [ ] Query result caching
- [ ] Web UI with Gradio/Streamlit
- [ ] FastAPI REST API wrapper
- [ ] Evaluation metrics (RAGAS, answer relevancy)
- [ ] Multi-tenancy with collection per user

---

## Troubleshooting

### Ollama Connection Errors

```
ConnectionError: http://localhost:11434
```

**Solution:** Ensure Ollama is running:
```bash
docker ps | grep ollama  # Check if container is running
docker compose up -d     # Restart if needed
```

### Out of Memory Errors

```
RuntimeError: CUDA out of memory
```

**Solution:** Use a smaller model or reduce batch size:
```bash
OLLAMA_MODEL=llama3.2:3b python src/main.py query "..."
```

### Empty Query Results

**Solution:** Check if documents were ingested:
```python
from vector_db import VectorDB
db = VectorDB()
print(f"Total chunks: {db.collection.count()}")
```

---

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for:
- Bug fixes
- Performance improvements
- New features from the roadmap
- Documentation enhancements

---

## Contact

**Halit Anil Donmez**
- GitHub: [@halitanildonmez](https://github.com/halitanildonmez)
- LinkedIn: [Connect with me](https://www.linkedin.com/in/halitanildonmez)

---

**Built with LLMs, for LLMs**
