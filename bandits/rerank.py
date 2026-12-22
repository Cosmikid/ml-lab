"""Cross-encoder reranker. Reranks top-5 ChromaDB chunks by relevance."""
import time

from sentence_transformers import CrossEncoder

_model = None

def _get_model():
    global _model
    if _model is None:
        _model = CrossEncoder("cross-encoder/ms-marco-MiniLM-L6-v2", max_length=512)
    return _model

def rerank(query: str, chunks: list, top_k: int = 5) -> list:
    """Rerank chunks by cross-encoder relevance. Returns (chunk, score) sorted desc."""
    if not chunks:
        return []
    model = _get_model()
    pairs = [(query, chunk) for chunk in chunks]
    t0 = time.time()
    scores = model.predict(pairs)
    elapsed = time.time() - t0
    print(f"[rerank] {len(pairs)} pairs in {elapsed*1000:.0f}ms")
    ranked = sorted(zip(chunks, scores), key=lambda x: x[1], reverse=True)
    return ranked[:top_k]
