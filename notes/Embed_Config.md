# Embed Config

> TL;DR: ms-marco-MiniLM-L6-v2 cross-encoder. 62ms CPU. 16-point separation gap between relevant and irrelevant chunks. Wired into retrieve.py.

> **TL;DR:** We chunk at 600 characters, paragraph-aware. Embeddings are nomic-embed-text (768-dim, 274 MB). Stored in ChromaDB, file-based, no server. 345 chunks across 58 notes as of Dec 20.

## Chunking

- Size: 800 characters
- Strategy: paragraph-aware (splits on paragraph boundaries)
- Source: `data/` (symlink to `notes/`)
- Script: `bandits/embed.py`

## Embeddings

- Model: nomic-embed-text
- Dimensions: 768
- Model size: 274 MB
- Latency: 0.8-2.1s per chunk (one-time cost)

## Vector Store

- Backend: ChromaDB (file-based, no server)
- Location: `checkpoints/vector_db/`
- Collection: `wiki`
- Similarity: cosine
- Retrieval: top-5, 77-155ms
NOTE   
