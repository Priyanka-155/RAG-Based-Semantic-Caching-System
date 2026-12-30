
# RAG-Based Semantic Caching System

A Retrieval-Augmented Generation (RAG) application that answers questions from PDF documents using semantic search and Gemini, with Redis-based semantic caching to avoid repeated LLM calls for similar queries.

## Project Overview

This project combines document retrieval, LLM-based answer generation, and semantic caching.

Users can ask questions about a PDF document. The system retrieves relevant document chunks using FAISS and generates context-grounded answers using the Gemini API.

Before generating a new answer, the system checks Redis for a semantically similar previously answered question. If a sufficiently similar question is found, the cached answer is returned without calling the LLM again.

## Tech Stack

- **Python** – Core application logic
- **Gemini API** – LLM-based answer generation
- **Sentence Transformers** – Text embeddings
- **FAISS** – Vector similarity search
- **Redis** – Semantic response caching
- **PyPDF** – PDF text extraction
- **NumPy** – Numerical operations

## System Architecture

1. **PDF Processing:** Extract text from the uploaded PDF.
2. **Text Chunking:** Divide document text into smaller chunks.
3. **Embedding Generation:** Convert chunks into 384-dimensional vectors using `all-MiniLM-L6-v2`.
4. **Vector Retrieval:** Store and search document embeddings using FAISS.
5. **Semantic Cache Lookup:** Convert the user query into an embedding and search Redis-backed cached question embeddings using FAISS.
6. **Answer Generation:** If the cache misses, retrieve relevant document chunks and generate an answer using Gemini.
7. **Cache Storage:** Store the generated answer and its embedding in Redis with a 300-second TTL.

## Key Features

- PDF text extraction and chunking
- Semantic document retrieval using FAISS
- Context-grounded answer generation using Gemini
- Redis-based semantic caching
- Similarity threshold-based cache matching
- Automatic cache expiration using TTL
- Avoids repeated Gemini API calls for qualifying similar queries

## Project Structure

```text
RAG_Caching_Project/
│
├── data/
│   ├── sorting.pdf
│   ├── chunks.json
│   ├── chunk_embeddings.npy
│   └── sorting.index
│
├── pdf_loader.py
├── chunking.py
├── embeddings.py
├── faiss_store.py
├── semantic_cache.py
├── rag_pipeline.py
├── redis_test.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd RAG-Based-Semantic-Caching-System
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
REDIS_HOST=your_redis_host
REDIS_PORT=your_redis_port
REDIS_USERNAME=your_redis_username
REDIS_PASSWORD=your_redis_password
REDIS_SSL=False
GEMINI_API_KEY=your_gemini_api_key
```

Never commit your `.env` file or expose your API credentials.

### 5. Prepare document embeddings and FAISS index

Run:

```bash
python embeddings.py
python faiss_store.py
```

### 6. Start the application

```bash
python rag_pipeline.py
```

Ask questions about the configured PDF document.

## Semantic Caching Example

**First Query:**

"What is the time complexity of Merge Sort?"

- Cache lookup: MISS
- Relevant document chunks retrieved using FAISS
- Gemini generates the answer
- Answer and query embedding stored in Redis

**Second Query:**

"Explain the time complexity of Merge Sort."

- Cache lookup: HIT
- Similarity score: 0.956
- Previously generated answer returned
- No additional Gemini API call

## Configuration

| Parameter | Value |
|---|---|
| Embedding Model | all-MiniLM-L6-v2 |
| Embedding Dimension | 384 |
| Document Retrieval | FAISS |
| Cache Storage | Redis |
| Cache Similarity Threshold | 0.75 |
| Cache TTL | 300 seconds |
| LLM | Gemini API |

## Future Improvements

- RAG evaluation using RAGAS
- Retrieval evaluation metrics
- Cache performance benchmarking
- Multi-document support
- Improved chunking and retrieval strategies
- User interface for document upload and question answering

## Learning Outcomes

Through this project, I explored:

- Retrieval-Augmented Generation (RAG)
- Text embeddings and vector similarity
- Semantic search using FAISS
- Redis-based semantic caching
- LLM integration using Gemini API
- Reducing redundant LLM inference calls

---

**Status:** Version 1 – Working prototype.
