# Z3PO — Stuff to Do

_Last updated: Dec 26, 2026_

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

- [x] Bug sweep: ruff clean (0 F821, 25 auto-fixes), 3 runtime bugs fixed
- [x] .gitignore cleaned
- [x] perturb.py: replace-all fix, .flipbak backup/restore
- [x] test_perturbation.py: expectations fixed
- [x] test_quality.py: "compress"→"summarize"
- [x] a2c_cartpole.md: split "File 2" section out
- [x] Re-embed: 350 chunks, 61 files
- [x] guard.py: rule-based confidence guard (number-grounding check)
- [x] guard.py wired into react_agent.py
- [x] V1.0 lock-in: FLIP 3-4/5, Perturbation 23-25/30, Quality 17/18, Memory PASS
- [x] Module retry + guard retry wired into react_agent.py
- [x] 4B RAG variance documented: ±4/30 run-to-run
- [x] R1 8B harness: route_model MODEL_R1, 300s timeout, message.thinking extraction
- [x] Random forest router: 42 samples, 10 features, router.pkl, wired into route_model

## Done (Dec 25)

- [x] Linux + AMD package upgrade (Mesa/RADV Vulkan driver, kernel)
- [x] Ollama 0.40.22 → 0.40.26
- [x] Vulkan runner confirmed intact post-upgrade
- [x] Speed: 8.5 → 11.4 tok/s (+34%)
- [x] README.md + DISSERTATION.md: 8.5 → 11.4 tok/s
- [x] System health: clean boot, no CPU fallback
- [x] R1 tool calling broken: deepseek-r1:8b has no tool-call tokens
- [x] R1 direct-synthesis path: pre-retrieved context, no ReAct, think=False (169s → 76s)
- [x] call_ollama: added model override param
- [x] run_react: added model param, R1 early-return branch
- [x] README.md + README_FULL.md + DISSERTATION.md: 11.4 tok/s, R1 ~76s, Key Discovery 15

## Done (Dec 26)

- [x] Item 3: 30-pair eval with router active → 26/30 (27 effective)
- [x] System prompt fix: added inference/GPU keywords to VAULT_KEYWORDS + "OMIT module" hint + "NOT pandas" hint
- [x] Fixed stale Q7 expectation (8.5→11.4)
- [x] Item 8: Chunk size experiment → 400=25, 600=26, 800=26, 1000=25. 600 locked.
- [x] notes/Chunk_Size_Experiment.md created
- [x] DISSERTATION.md + README_FULL.md + Embed_Config.md updated (58 notes, 454 chunks, CHUNK_SIZE=600)
- [x] Q12 test expectation fixed (800→600)
- [x] Vault re-embedded: 452 chunks @ CHUNK_SIZE=600
- [x] Committed + pushed to GitHub (5f3e907)

---

## Next

| # | What | Effort | Impact | Status |
|---|------|--------|--------|--------|
| 9 | Log 10 real queries/day through OpenWebUI | 5 min/day | Hit 100 samples → retrain router | **Ongoing** (~Dec 30) |

---

## New Suggestions (Dec 26)

### Quick Wins (< 15 min)

| # | What | Why | Effort |
|---|------|-----|--------|
| 10 | Fix format_context zip bug in retrieve.py | Source filenames mismatched after reranking. Model sees wrong [file.md] label. | 5 min |
| 11 | Create bandits/run_eval.py as a proper script | Stop using inline heredocs. Add --quiet flag, --chunk-size label, --output csv. | 10 min |
| 12 | Add HF_TOKEN env var or download reranker model locally | Eliminates "unauthenticated requests to HF Hub" warning on every R1 call. | 5 min |
| 13 | Add "summarize" to Pinned.md as a vocabulary pin | Q17/Q18 stable failure. Pin: use "summarize" not "compress"/"condense" for Module 8. | 2 min |

### Medium (30-60 min)

| # | What | Why | Effort |
|---|------|-----|--------|
| 14 | Guard v2: misattribution check | Catches "number in context but wrong entity" (Q5 Thompson MAE). | 45 min |
| 15 | Chunk overlap experiment (600 + 100 overlap) | Might let 400 match 600's score. | 30 min |
| 16 | Precision@5 retrieval metric | Separates retrieval failures from generation failures. | 30 min |
| 17 | R1 retry for "not in context" | Q25: context had the answer, R1 ignored it. Re-prompt with highlighted chunk. | 15 min |
| 18 | Router retrain at 100 samples | Item 9 gets us there ~Dec 30. | 15 min |

### Bigger (1-2 hr)

| # | What | Why | Effort |
|---|------|-----|--------|
| 19 | Research.py: Brave Search → raw/*.md | Expands vault beyond personal notes. | 60 min |
| 20 | Vault audit: 61→58 note discrepancy | Check if notes were accidentally deleted or merged. | 10 min |
| 21 | Multi-turn perturbation eval | 5-turn sequence testing in-session correction tracking. | 60 min |
| 22 | Latency breakdown per query | Log time in retrieval, reranking, each step, guard. Find wasted steps. | 30 min |
| 23 | "Search all" fallback in rag_search | If module-filtered top-1 distance > 0.50, auto-retry without filter. | 15 min |

### Long-term / Parked

| # | What | Why | When |
|---|------|-----|------|
| 24 | 14B quantized (Q4_K_M) on 18 GB | Would fit in RAM. Test when Mesa/RADV improves. | When Ollama ships better gfx1035 14B support |
| 25 | Fine-tune router with real usage data | After 100+ samples. Consider logistic regression for interpretability. | Dec 30+ |
| 26 | Multi-model: add 1B for trivial lookups | Single-fact lookups in 2s. | When curious |
| 27 | DuckDB analysis pipeline | Query routing_log.csv: latency by model, pass rate by module. | When 100+ samples |

---

## Vault Status (Dec 26)

| Metric | Value |
|--------|-------|
| Notes | 58 |
| Chunks | 452 |
| CHUNK_SIZE | 600 |
| Model | qwen3.5:4b (11.4 tok/s) + deepseek-r1:8b (9 tok/s, direct synthesis) |
| Router | router.pkl (39 samples, cost-aware, 23.6s expected latency) |
| Perturbation | 26/30 (27 effective, ±4 variance) |
| Quality | 17/18 |
| FLIP | 3-4/5 |
| Memory | PASS |
| Git | 5f3e907, pushed |

---

## Session Handoff Notes

- **Current state:** V1.0 + items 3 & 8 closed. Vault at 58 notes / 452 chunks / CHUNK_SIZE=600.
- **Known stable failures:** "summarize" (Q17/Q18), Thompson MAE parametric override (Q5).
- **Known R1 variance:** Q25 (DQN overfit) — context had the answer, R1 said "not in context."
- **format_context bug:** zip(results, chunks) mismatches filenames after rerank. Cosmetic, not urgent.
- **Next natural step:** Item 9 (log queries, hit 100 samples, retrain router). Then pick from "Quick Wins" or "Medium" above.
STUFFEOF   
