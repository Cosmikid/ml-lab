#!/usr/bin/env python3
"""RAG ingestion: chunk notes → embed → upsert into ChromaDB with metadata."""

import json
import re
from pathlib import Path

import chromadb

DATA_DIR = Path(__file__).parent.parent / "data"
CHROMA_DIR = Path(__file__).parent.parent / "checkpoints" / "vector_db"
ONTOLOGY_PATH = Path(__file__).parent.parent / "ontology.json"
TOPICS_PATH = Path(__file__).parent.parent / "notes" / "topics.json"
CHUNK_SIZE = 600
COLLECTION_NAME = "wiki"
OLLAMA_URL = "http://localhost:11434"


def load_ontology() -> dict:
    with open(ONTOLOGY_PATH) as f:
        return json.load(f)


def load_topics() -> dict:
    with open(TOPICS_PATH) as f:
        return json.load(f)


def chunk_text(text: str, chunk_size: int = CHUNK_SIZE) -> list[str]:
    paragraphs = re.split(r'\n\n+', text)
    chunks = []
    current = ""
    for para in paragraphs:
        if len(current) + len(para) + 2 > chunk_size and current:
            chunks.append(current.strip())
            current = para
        else:
            current = f"{current}\n\n{para}" if current else para
    if current.strip():
        chunks.append(current.strip())
    return chunks


def get_metadata(source_file: str, ontology: dict, topics: dict) -> dict:
    file_to_module = ontology["file_to_module"]
    module = file_to_module.get(source_file, 0)
    modules = ontology["modules"]
    prereqs = modules.get(str(module), {}).get("prerequisites", [])
    note_name = source_file.removesuffix(".md")
    topic = topics.get(note_name, "misc")
    return {
        "module": module,
        "source_file": source_file,
        "prerequisites": json.dumps(prereqs),
        "topic": topic,
    }


def embed(texts: list[str]) -> list[list[float]]:
    import urllib.request
    payload = json.dumps({"model": "nomic-embed-text", "input": texts})
    req = urllib.request.Request(
        f"{OLLAMA_URL}/api/embed",
        data=payload.encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as resp:
        result = json.loads(resp.read())
    return result["embeddings"]


def main():
    ontology = load_ontology()
    topics = load_topics()
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )

    all_chunks = []
    all_metadatas = []
    all_ids = []

    for md_file in sorted(DATA_DIR.glob("*.md")):
        source_name = md_file.name
        text = md_file.read_text()
        chunks = chunk_text(text)
        for i, chunk in enumerate(chunks):
            all_chunks.append(chunk)
            all_metadatas.append(get_metadata(source_name, ontology, topics))
            all_ids.append(f"{source_name}::{i}")

    print(f"Chunked {len(all_chunks)} chunks from {len(list(DATA_DIR.glob('*.md')))} files")

    batch_size = 32
    all_embeddings = []
    for i in range(0, len(all_chunks), batch_size):
        batch = all_chunks[i:i+batch_size]
        print(f"  Embedding batch {i//batch_size + 1}/{(len(all_chunks)-1)//batch_size + 1}")
        all_embeddings.extend(embed(batch))

    collection.upsert(
        ids=all_ids,
        embeddings=all_embeddings,
        documents=all_chunks,
        metadatas=all_metadatas,
    )

    print(f"✓ Upserted {len(all_chunks)} chunks into '{COLLECTION_NAME}'")
    print(f"  Topics represented: {sorted({m['topic'] for m in all_metadatas})}")


if __name__ == "__main__":
    main()
