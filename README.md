# RAG Chatbot

**Work in Progress** — this project is still being developed.

Currently a retrieval-augmented generation (RAG) chatbot that answers questions based on the content of uploaded PDF documents. As of now only using semantic search to find the most relevant chunks.

## Tech Stack

- **LLM:** Claude Haiku (Anthropic)
- **Embeddings:** Google Generative AI (`gemini-embedding-2-preview`)
- **Vector Store:** FAISS
- **Framework:** LangChain
- **Container:** Docker

## Features

- PDF ingestion and chunking
- Semantic search over document content
- Context-aware responses with source references

## Planned

- Upload of multiple PDFs
- Upload of different file types
- LangSmith tracing
- RAGAS evaluation
- Support for multiple LLM and embedding providers
- Web interface

## Setup
```bash
git clone https://github.com/clemens71/rag_chatbot
cd rag_chatbot
```

Create a `.env` file:
```
ANTHROPIC_API_KEY=your_key
GOOGLE_API_KEY=your_key
```

Run with Docker:
```bash
docker build -t rag-chatbot .
docker run --env-file .env rag-chatbot
```

## Project Structure
```
├── main.py
├── RAGChatbot.py
├── Chatbot.py
├── DocumentProcessor.py
├── Dockerfile
└── requirements.txt
```