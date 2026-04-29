# RAG Pipelines

## Core Idea
Retrieval-Augmented Generation: instead of relying only on model's training, retrieve relevant documents first, then generate answers based on them.

## Basic Architecture
```
Query → Embed → Search Vector DB → Retrieve Top-K → Generate Answer
```

## Key Components
- **Embeddings**: sentence-transformers, multilingual-e5
- **Vector store**: FAISS (local), Pinecone (cloud), ChromaDB
- **Chunking**: 400-500 chars with overlap
- **Retrieval**: cosine similarity, hybrid BM25+vector

## What I Learned
- Chunk size matters more than model size
- Reranking step improves quality significantly
- Retrieval quality > generation quality (garbage in, garbage out)

## The Limitation
RAG is **stateless**. Each query starts fresh. Knowledge doesn't compound.

This is where LLM Wiki pattern helps — compile once, query forever.

## Links
- [[hebrew-nlp-challenges]] — Enabley project
- [[transformer-fine-tuning]]
