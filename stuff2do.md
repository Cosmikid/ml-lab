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


## Done (Dec 21)

- [x] Bug sweep: ruff clean (0 F821, 25 auto-fixes), 3 runtime bugs fixed (EOF in dqn_cartpole.py, dead return in react_agent.py, format_context in retrieve.py)
- [x] .gitignore cleaned (removed EOF, deduped checkpoints/, removed stale .bak/.rerank)
- [x] perturb.py: replace-all fix, .flipbak backup/restore, FLIP 1 old="1100", FLIP 4 note→ppo_cartpole.md
- [x] test_perturbation.py: expectations fixed (2 minutes, 48, summarize)
- [x] test_quality.py: "compress"→"summarize"
- [x] a2c_cartpole.md: split "File 2" section out (was causing cross-note conflation)
- [x] Re-embed: 350 chunks, 61 files
- [x] guard.py: rule-based confidence guard (number-grounding check)
- [x] guard.py wired into react_agent.py (context_parts accumulator + post-answer check)
- [x] V1.0 lock-in: FLIP 3-4/5, Perturbation 23-25/30, Quality 17/18, Memory PASS
- [x] Module retry + guard retry wired into react_agent.py (fixed 0.50, 39; perturbation 26/30)
- [x] 4B RAG variance documented: ±4/30 run-to-run, stable failures = parametric override

## Next (Dec 21 — where we left off)

| # | What | Effort | Impact |
|---|------|--------|--------|
| 1 | Fix module routing: retry without module filter if model says "not found" | 30 min | Catches "I can't find it" when answer exists in vault |
| 2 | Guard retry: if FLAG → re-prompt with "Answer ONLY from context" | 30 min | Converts FLAG → correct answer on retry |
| 3 | XGBoost model router (4B vs reasoning model) | 2-3 hrs | Scales to R1 8B without 300s on easy queries |
| 4 | GitHub repo: clean init, push, tag v1.0 | 30 min | Distribution |
| 5 | Portfolio.md: 30-second version | 30 min | Link from README |
| 6 | STORY.md: final pass | 1 hr | Narrative |
