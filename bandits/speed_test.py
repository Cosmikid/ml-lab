"""Speed test: LLM inference, embeddings, and full RAG pipeline."""

import time
import numpy as np
import chromadb
from ollama import Client

OLLAMA_URL = "http://localhost:11434"
DB_DIR = "../checkpoints/vector_db"
client = Client(host=OLLAMA_URL)

# --- 1. LLM Inference (tokens/sec) ---
print("=== LLM Inference (qwen3.5:9b) ===")
prompt = "Explain what a Markov Decision Process is in two sentences."
start = time.perf_counter()
resp = client.chat(model="qwen3.5:9b", messages=[{"role": "user", "content": prompt}])
elapsed = time.perf_counter() - start
text = resp["message"]["content"]
tokens = len(text.split())
print(f"  Time: {elapsed:.2f}s")
print(f"  Output: {tokens} tokens")
print(f"  Speed: {tokens/elapsed:.1f} tokens/sec")
print(f"  TTFT (approx): {elapsed:.2f}s (no streaming)")

# --- 2. Embedding (nomic-embed-text) ---
print("\n=== Embedding (nomic-embed-text) ===")
test_text = "The epsilon-greedy algorithm balances exploration and exploitation in multi-armed bandit problems."
start = time.perf_counter()
emb = client.embeddings(model="nomic-embed-text", prompt=test_text)
elapsed = time.perf_counter() - start
print(f"  Time: {elapsed*1000:.1f}ms")
print(f"  Dimensions: {len(emb['embedding'])}")

# --- 3. RAG Pipeline (retrieve + generate) ---
print("\n=== RAG Pipeline (retrieve + generate) ===")
chroma = chromadb.PersistentClient(path=DB_DIR)
collection = chroma.get_or_create_collection("wiki", metadata={"hnsw:space": "cosine"})

question = "What was the empirical MAE for Thompson Sampling?"
start_total = time.perf_counter()

# Retrieve
start = time.perf_counter()
q_emb = client.embeddings(model="nomic-embed-text", prompt=question)
results = collection.query(query_embeddings=[q_emb["embedding"]], n_results=5)
retrieve_time = time.perf_counter() - start
print(f"  Retrieve: {retrieve_time*1000:.1f}ms ({len(results['ids'][0])} chunks)")

# Generate
start = time.perf_counter()
context = "\n\n".join(results["documents"][0])
prompt = f"Context:\n{context}\n\nQuestion: {question}\nAnswer:"
resp = client.chat(model="qwen3.5:9b", messages=[{"role": "user", "content": prompt}])
generate_time = time.perf_counter() - start
text = resp["message"]["content"]
tokens = len(text.split())
print(f"  Generate: {generate_time:.2f}s ({tokens} tokens, {tokens/generate_time:.1f} tok/s)")

total = time.perf_counter() - start_total
print(f"  Total RAG: {total:.2f}s")

print("\n=== Done ===")   
