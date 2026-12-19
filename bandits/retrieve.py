#!/usr/bin/env python3
"""RAG retrieval: query ChromaDB with optional module filter."""

import json
import sys
import urllib.request
import chromadb
from pathlib import Path
from rerank import rerank

CHROMA_DIR = Path(__file__).parent.parent / "checkpoints" / "vector_db"
ONTOLOGY_PATH = Path(__file__).parent.parent / "ontology.json"
COLLECTION_NAME = "wiki"
OLLAMA_URL = "http://localhost:11434"


def load_ontology() -> dict:
    with open(ONTOLOGY_PATH) as f:
        return json.load(f)


def embed_query(text: str) -> list[float]:
    """Embed query text via Ollama (nomic-embed-text, 768-dim)."""
    payload = json.dumps({"model": "nomic-embed-text", "input": [text]})
    req = urllib.request.Request(
        f"{OLLAMA_URL}/api/embed",
        data=payload.encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as resp:
        result = json.loads(resp.read())
    return result["embeddings"][0]


def retrieve(query: str, n_results: int = 5, module: int | None = None,
             include_prereqs: bool = False) -> list[dict]:
    ontology = load_ontology()
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    collection = client.get_or_create_collection(
        name=COLLECTION_NAME, metadata={"hnsw:space": "cosine"}
    )

    where = None
    if module is not None:
        if include_prereqs:
            modules = ontology["modules"]
            all_modules = {module}
            to_visit = [module]
            while to_visit:
                m = to_visit.pop()
                for prereq in [int(p) for p in modules.get(str(m), {}).get("prerequisites", [])]:
                    if prereq not in all_modules:
                        all_modules.add(prereq)
                        to_visit.append(prereq)
            if len(all_modules) > 1:
                where = {"module": {"$in": list(all_modules)}}
            else:
                where = {"module": {"$eq": module}}
        else:
            where = {"module": {"$eq": module}}

    query_embedding = embed_query(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
        where=where,
        include=["documents", "metadatas", "distances"],
    )

    formatted = []
    for doc, meta, dist in zip(
        results["documents"][0], results["metadatas"][0], results["distances"][0]
    ):
        formatted.append({
            "text": doc,
            "module": meta.get("module", 0),
            "source_file": meta.get("source_file", "unknown"),
            "distance": dist,
        })
    # Confidence guard: if top result distance > 0.50, no relevant chunks
    if formatted and formatted[0]["distance"] > 0.7:
        return []
    return formatted


def main():
    if len(sys.argv) < 2:
        print("Usage: python retrieve.py \"question\" [module] [--prereqs]")
        return

    query = sys.argv[1]
    module = None
    include_prereqs = False

    for arg in sys.argv[2:]:
        if arg == "--prereqs":
            include_prereqs = True
        elif arg.isdigit():
            module = int(arg)

    results = retrieve(query, n_results=5, module=module, include_prereqs=include_prereqs)

    print(f"\nQuery: {query}")
    if module:
        scope = f"module {module}" + (" + prerequisites" if include_prereqs else "")
        print(f"Scope: {scope}")
    print(f"Results: {len(results)} chunks\n")

    for i, r in enumerate(results, 1):
        print(f"--- [{i}] {r['source_file']} (module {r['module']}, d={r['distance']:.4f}) ---")
        print(r["text"][:200] + ("..." if len(r["text"]) > 200 else ""))
        print()


if __name__ == "__main__":
    main()


def format_context(results: list[dict]) -> str:
    """Format retrieved chunks into a context string for the LLM."""
    if not results:
        return ""
    parts = []
    for i, r in enumerate(results, 1):
        parts.append(f"[{i}] ({r['source_file']})\n{r['text']}")
    # Rerank with cross-encoder
    reranked = rerank(query, "\n\n".join(parts) if isinstance("\n\n".join(parts), list) and len("\n\n".join(parts)) > 0 and isinstance("\n\n".join(parts)[0], str) else [c["text"] for c in "\n\n".join(parts)], top_k=5)
    return [chunk for chunk, score in reranked]
