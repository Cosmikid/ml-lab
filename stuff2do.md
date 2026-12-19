## Done (Dec 19)

- [x] Reranker: cross-encoder/ms-marco-MiniLM-L6-v2 → bandits/rerank.py (62ms CPU)
- [x] Reranker wired into retrieve.py (top-5 → rerank → top-5)
- [x] Table → plain text: 180 markdown tables converted to Key: value format
- [x] Re-embed: 345 chunks
- [x] 18-question quality test: 17/18 (only 3e-4 failing, known 4B limitation)
- [x] rag_search fix: n_results 3→5, truncation 200→800
- [x] Pinned.md path fix (notes/Pinned.md)
- [x] Dead code removed from list_notes()

