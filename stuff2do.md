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
- [x] Module retry + guard retry wired into react_agent.py (fixed 0.50, 39; perturbation 26/30)
- [x] R1 8B harness: route_model MODEL_R1, 300s timeout, message.thinking extraction
- [x] Random forest router: 42 samples, 10 features, router.pkl, wired into route_model

## Done (Dec 25)

- [x] Linux + AMD package upgrade (Mesa/RADV Vulkan driver, kernel)
- [x] Ollama 0.40.22 → 0.40.26 (tool-calling parsers, MLX, no gfx1035/Vulkan changes)
- [x] Vulkan runner confirmed intact post-upgrade (RADV REMBRANDT, 18 GiB iGPU)
- [x] Speed: 8.5 → 11.4 tok/s (+34%, Mesa/RADV driver improvement)
- [x] README.md + DISSERTATION.md: 8.5 → 11.4 tok/s (7 replacements, commit a23a81e)
- [x] System health: clean boot, no CPU fallback, all env vars intact
- [x] R1 tool calling broken: deepseek-r1:8b has no tool-call tokens in chat template (Ollama 0.40.26 exposed it)
- [x] R1 direct-synthesis path: pre-retrieved context, no ReAct, no tools, think=False (169s → 76s)
- [x] call_ollama: added model override param
- [x] run_react: added model param, R1 early-return branch
- [x] README.md + README_FULL.md + DISSERTATION.md: 11.4 tok/s, R1 ~76s, Key Discovery 15, Mesa/RADV entry

## Next (Dec 22 — where we left off)

| # | What | Effort | Impact |
|---|------|--------|--------|
| 1 | ~~Log routing decisions to CSV~~ | ✅ Done | routing_log.py + 3 samples |
| 2 | ~~Retrain router.pkl when 100+ samples accumulated~~ | ✅ Done (39 samples, cost-aware) | 23.6s expected latency (R1 direct synthesis ~76s) |
| 3 | Full 30-pair eval with router active (measure 4B-only vs routed) | 30 min | Proves router improves score |
| 4 | ~~GitHub repo: push, tag v1.0~~ | ✅ Done | MIT licensed, v1.0 tagged, pushed |
| 5 | ~~Portfolio.md: 30-second version~~ | ✅ Done | Portfolio.md created |
| 6 | ~~STORY.md: final pass~~ | ✅ Done | Cleanup + honest framing + bounded self-reference |
| 7 | ~~Run 5 consecutive perturbation evals (variance range)~~ | ✅ Done | 21, 25, 25, 21, 25 → ±4 documented |
| 8 | Chunk size experiment (400, 600, 1000) | 45 min | Find optimal precision@5 vs context tokens |
| 9 | Log 10 real queries/day through OpenWebUI | 5 min/day | Hit 100 samples by ~Dec 30 |
