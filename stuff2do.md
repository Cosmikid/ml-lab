## Done (Dec 19)

- [x] Reranker: cross-encoder/ms-marco-MiniLM-L6-v2 → bandits/rerank.py (62ms CPU)
- [x] Reranker wired into retrieve.py (top-5 → rerank → top-5)
- [x] Table → plain text: 180 markdown tables converted to Key: value format
- [x] Re-embed: 345 chunks
- [x] 18-question quality test: 17/18 (only 3e-4 failing, known 4B limitation)
- [x] rag_search fix: n_results 3→5, truncation 200→800
- [x] Pinned.md path fix (notes/Pinned.md)
- [x] Dead code removed from list_notes()
- [x] 9B vs 4B A/B test: 9B=14/18, 4B=17/18. 9B is 5x slower AND 3 questions worse.
- [x] 9B permanently parked. Finding: for RAG, model should be a reader not a writer.
- [x] notes/9B_vs_4B_Benchmark.md created


## Done (Dec 20)

- [x] FLIP eval 5-mutation confirmation: 4/5 (1 FAIL = cross-note retrieval, documented)
- [x] Confidence_Guard.md created (0.50 threshold, 3-layer design)
- [x] Embed_Config.md created (800-char chunks, nomic-embed-text 768-dim)
- [x] TL;DR lines added: GPU-Issue.md (8.5 tok/s), 9B_vs_4B_Benchmark.md (39s, 14/18)
- [x] Perturbation_Eval.md updated with Dec 20 confirmation
- [x] Re-embed: 353 chunks, 58 files

## Next

- [ ] GitHub repo: clean init, push, tag v1.0
- [ ] Portfolio.md: 30-second version (link from README)
- [ ] STORY.md: final pass
- [ ] 14B: wait for Ollama Vulkan tuning or discrete GPU
EOF   
- [x] 14B FLIP eval: 0/5. Parametric priors override retrieved context. 14B is worse at RAG than 4B. Reverted to 4B.
- [x] Key Discovery 10 added to DISSERTATION.md
- [x] Perturbation_Eval.md updated with 14B result
- [x] Magnitude hardware profile: independent hardware validation (CPU, RAM, GPU topology confirmed)
- [ ] DeepSeek R1 8B FLIP eval: **Parked.** Reasoning model needs harness adaptation (300s timeout, thinking trace parsing, R1 tool-call format). 4B=4/5, 14B=0/5 binary is the finding.

## Next (Dec 20 — where we left off)

| # | What | Effort | Impact |
|---|------|--------|--------|
| 1 | Re-run full 30-pair eval after TL;DR fixes | 15 min | Proves 6 FLIP failures → 10-12/12 |
| 2 | Fix FLIP 4 (cross-note retrieval): add disambiguation line to a2c_cartpole.md | 30 min | Closes last 4B FLIP failure → 5/5 |
| 3 | DeepSeek R1 8B harness adaptation (300s timeout, thinking trace parsing) | 2-3 hrs | One data point. Parked. |
| 4 | Research.py (Brave Search → vault) | 1-2 hrs | Agent pulls external knowledge |
| 5 | AMI image + hardware bundle | 4-6 hrs | Distribution. Portfolio multiplier |

**Plan:** Do #1 and #2 next session (45 min). Target: 28-30/30 perturbation + 5/5 FLIP. Zero known failures. Then apply.

