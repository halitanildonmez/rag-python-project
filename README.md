# 📄 PDF RAG — Local Retrieval-Augmented Generation

Ask questions about your PDF documents using a fully local LLM stack. No API keys, no cloud, no data leaving your machine.

Built with **ChromaDB** · **Ollama (Llama 3.1)** · **sentence-transformers** · **LangChain** · **PyMuPDF**

---

## How It Works

```
PDF file  →  Text extraction  →  Chunking  →  Embedding  →  ChromaDB
                                                                 ↓
                                          User query  →  Similarity search
                                                                 ↓
                                                      Ollama (Llama 3.1)  →  Answer
```

1. **Ingest** — A PDF is loaded, converted to text, split into overlapping chunks, embedded via `sentence-transformers/all-MiniLM-L6-v2`, and stored in a local ChromaDB vector store.
2. **Query** — Your question is embedded the same way, the most relevant chunks are retrieved, and Llama 3.1 generates an answer grounded in that context.
3. **Everything runs locally** — Ollama serves the LLM, ChromaDB persists the vector store on disk.

---

## Project Structure

```
.
├── main.py                  # CLI entry point
├── ingest_pipeline.py       # PDF → chunks → embeddings → DB
├── query_pipeline.py        # Query → embed → retrieve → LLM
├── clean_sources_pipeline.py# Wipe the vector store
├── llm_agent.py             # Ollama chat wrapper with retry logic
├── vector_db.py             # ChromaDB client
├── text_embedder.py         # sentence-transformers encoder
├── chunker.py               # LangChain recursive text splitter
├── file_loader.py           # PyMuPDF PDF-to-text
├── prompt_generator.py      # Prompt template
├── llm_response.py          # Pydantic response model
├── exceptions.py            # Custom exception hierarchy
├── config.py                # Env-var driven configuration
└── docker-compose.yml       # Ollama service
```

---

## Prerequisites

- Python 3.11+
- [Docker](https://docs.docker.com/get-docker/) (for Ollama)

---

## Quickstart

### 1. Clone the repo

```bash
git clone https://github.com/your-username/pdf-rag.git
cd pdf-rag
```

### 2. Start Ollama

```bash
docker compose up -d
```

This starts the Ollama container and pulls `llama3.1:8b` automatically. The first pull takes a few minutes (~4.7 GB).

Check it's ready:

```bash
docker logs ollama --follow
# Wait until you see: "llama3.1:8b" listed
```

### 3. Install Python dependencies

```bash
pip3 install -r requirements.txt
```

### 4. Ingest a PDF

```bash
python3 main.py ingest --pdf-file-path /path/to/your/document.pdf
```

### 5. Ask a question

```bash
python3 main.py query "What are the main conclusions of this document?"
```

### 6. Clear the vector store (start fresh)

```bash
python3 main.py clear
```

---

## Configuration

All settings are controlled via environment variables. Defaults work out of the box.

| Variable          | Default                        | Description                          |
|-------------------|--------------------------------|--------------------------------------|
| `CHROMA_PATH`     | `./resources/chroma`           | ChromaDB persistence directory       |
| `COLLECTION_NAME` | `rag-collection`               | ChromaDB collection name             |
| `OLLAMA_MODEL`    | `llama3.1:8b`                  | Ollama model to use                  |
| `CHUNK_SIZE`      | `500`                          | Characters per chunk                 |
| `CHUNK_OVERLAP`   | `50`                           | Overlap between chunks               |
| `TOP_K`           | `3`                            | Number of chunks retrieved per query |
| `NUM_RETRIES`     | `3`                            | LLM call retry attempts              |

Example with a different model:

```bash
OLLAMA_MODEL=llama3.2 python main.py query "Summarise this document."
```

---

## Limitations & Known Issues

- Only PDF files are supported as input.
- The LLM runs locally — response speed depends on your hardware. A GPU significantly improves throughput.
- Very large PDFs may produce many chunks; consider tuning `CHUNK_SIZE` and `TOP_K`.

---

## Tech Stack

| Component       | Library / Tool                              |
|-----------------|---------------------------------------------|
| LLM             | [Ollama](https://ollama.com) + Llama 3.1    |
| Vector store    | [ChromaDB](https://www.trychroma.com/)      |
| Embeddings      | sentence-transformers `all-MiniLM-L6-v2`   |
| PDF parsing     | [PyMuPDF](https://pymupdf.readthedocs.io/)  |
| Text splitting  | LangChain `RecursiveCharacterTextSplitter`  |
| LLM output      | Pydantic structured output                  |

---