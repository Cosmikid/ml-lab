#!/usr/bin/env python3
"""RAG retrieval: query ChromaDB with optional module filter."""

import json
import sys
import urllib.request
from pathlib import Path

import chromadb
import datetime
from collections import defaultdict
from rerank import rerank

CHROMA_DIR = Path(__file__).parent.parent / "checkpoints" / "vector_db"
ONTOLOGY_PATH = Path(__file__).parent.parent / "ontology.json"
TOPICS_PATH = Path(__file__).parent.parent / "notes" / "topics.json"
COLLECTION_NAME = "wiki"
OLLAMA_URL = "http://localhost:11434"


def load_ontology() -> dict:
    with open(ONTOLOGY_PATH) as f:
        return json.load(f)


TOPIC_KEYWORDS = {
    "rl": ["ppo", "a2c", "dqn", "q-learning", "reinforcement", "policy gradient",
           "bandit", "epsilon", "thompson", "mdp", "markov", "td learning",
           "reward", "episode", "rollout", "gae", "clip", "exploration",
           "cartpole", "pendulum", "value iteration", "monte carlo"],
    "crypto": ["cardano", "midnight", "haskell", "plutus", "blockchain", "consensus",
               "ouroboros", "elliptic", "ecdsa", "secp256k1", "zk", "zero-knowledge",
               "rust", "solana", "polkadot", "icp", "internet computer", "canister",
               "post-quantum", "ml-dsa", "slh-dsa", "oracle", "pyth", "singularitynet",
               "jasmin", "coq", "utxo", "smart contract", "governance", "silverfire"],
    "science": ["physics", "chemistry", "mechanics", "robotics", "engineering",
                "quantum", "riemann", "langlands", "lagrangian", "thermodynamics",
                "battery", "solid-state", "slam", "kinematics", "control system",
                "signal processing", "materials", "mathematics", "p vs np"],
    "transformers": ["transformer", "attention", "bert", "gpt", "llm", "rag",
                     "retrieval-augmented", "embedding", "token", "context window",
                     "inference", "fine-tune", "prompt", "agent", "react",
                     "multi-hop", "agentic"],
    "infra": ["gpu", "ollama", "chroma", "duckdb", "fastapi", "uvicorn",
              "latency", "throughput", "kv cache", "quantiz", "gfx1035",
              "thermal", "memory", "deployment", "serving", "benchmark"],
}


def classify_topic(query: str) -> str | None:
    q = query.lower()
    scores = {}
    for topic, keywords in TOPIC_KEYWORDS.items():
        scores[topic] = sum(1 for kw in keywords if kw in q)
    best = max(scores, key=scores.get)
    return best if scores[best] >= 1 else None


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
             include_prereqs: bool = False, topic: str | None = None) -> list[dict]:
    ontology = load_ontology()
    if topic is None:
        topic = classify_topic(query)
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    collection = client.get_or_create_collection(
        name=COLLECTION_NAME, metadata={"hnsw:space": "cosine"}
    )

    where_clauses = []
    if topic is not None:
        where_clauses.append({"topic": {"$eq": topic}})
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
                where_clauses.append({"module": {"$in": list(all_modules)}})
            else:
                where_clauses.append({"module": {"$eq": module}})
        else:
            where_clauses.append({"module": {"$eq": module}})

    if len(where_clauses) == 1:
        where = where_clauses[0]
    elif len(where_clauses) > 1:
        where = {"$and": where_clauses}
    else:
        where = None

    query_embedding = embed_query(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
        where=where,
        include=["documents", "metadatas", "distances"],
    )

    if topic and len(results["documents"][0]) < 3:
        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results,
            where=None,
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
            "topic": meta.get("topic", "misc"),
            "distance": dist,
        })
    # Log top-1 distance per topic
    if formatted:
        _dist_log = Path(__file__).parent.parent / "bandits" / "distance_log.csv"
        _ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        _topic = formatted[0].get("topic", "misc")
        _is_new = not _dist_log.exists()
        with open(_dist_log, "a") as _f:
            if _is_new:
                _f.write("timestamp,topic,distance\n")

            _f.write(f"{_ts},{_topic},{formatted[0]['distance']:.4f}\n")


    # Confidence guard: if top result distance > 0.50, no relevant chunks
    if formatted and formatted[0]["distance"] > 0.7:
        return []
    return formatted


def format_context(results: list[dict], query: str) -> str:
    """Format retrieved chunks into a context string for the LLM."""
    if not results:
        return ""
    parts = [r['text'] for r in results]
    reranked = rerank(query, parts, top_k=5)
    # Map chunk text back to correct source_file (reranking reorders)
    text_to_file = {r['text']: r['source_file'] for r in results}
    return "\n\n".join(
        f"({text_to_file.get(chunk, 'unknown')})\n{chunk}"
        for chunk, score in reranked
    )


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
