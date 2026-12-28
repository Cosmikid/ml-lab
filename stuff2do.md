# Z3PO — Stuff to Do

_Last updated: Dec 27, 2026_

## Done (Dec 27)

- [x] Pin "summarize" vocabulary in Pinned.md (plain sentence, not table row)
- [x] Fix format_context zip bug in retrieve.py (map by content, not position)
- [x] Temperature=0 on RAG path (final answer step + R1 direct synthesis)
- [x] bandits/run_eval.py (proper eval script, --quiet, --output csv)
- [x] book script → ~/bin/book (embed + eval + git add -A + commit + push)
- [x] Three-path router in app.py (general | vault | reasoning, pre_react distance check)
- [x] Guard fixer: correction_hint in guard.py, injected into retry prompt
- [x] Vault linter: bandits/lint_vault.py (sci-notation, TL;DR, orphans, wikilinks)
- [x] TL;DR lines on all 62 notes
- [x] Scientific notation rewrites (3e-4→0.0003, 1.76e-07→0.000000176, etc.)
- [x] Silverfire.md stub (fixes 7 broken wikilinks)
- [x] Chunk_Size_Experiment.md added to index.md (orphan fixed)
- [x] search_papers tool (arXiv API, 4th tool in ReAct loop)
- [x] TransformerAttention.md TL;DR updated with Vaswani et al. 2017 citation
- [x] System prompt: "transformer/attention" → OMIT module parameter
- [x] arXiv timeout 15→30s
- [x] z3po-status command (~/bin/z3po-status, one-glance system health)
- [x] start-z3po.sh: z3po-status appended after "Z3PO is online"
- [x] KVBits.md parked note (2KB int4 KV cache, NVIDIA-only, parked)
- [x] Feynman.md parked note (Companion research agent, different domain)
- [x] V1.1 lock-in: 28/30, guard 0 flags (424 samples), variance 25-28

- [x] Latency breakdown (time.time() in run_react) → revealed 16.4s step-1 waste
- [x] 4-path router: general/lookup/vault/reasoning (lookup = 6.5s direct synthesis)
- [x] is_paper_question routing (paper questions skip lookup → ReAct)
- [x] Lookup fallback: "not in context" → run_react (has search_papers)
- [x] add_to_vault tool (5th tool, arXiv ID → note → index → embed)
- [x] Proactive save prompt: "Save to vault? [y/n]" after search_papers
- [x] y/yes handler in app.py (buf.turns → arXiv ID → add_to_vault)
- [x] Attention_Is_All_You_Need.md (first paper added via add_to_vault)
- [x] PPO + GAE citations in ppo_cartpole.md TL;DR
- [x] test_correction.py: 2/2 PASS (Module 9 proven end-to-end)


---

## V1.1 Test Lock-in (Dec 27)

| Test | V1.0 (Dec 21) | V1.1 (Dec 27) |
|------|---------------|---------------|
| Perturbation | 26/30 (±4 variance) | **28/30 (±1 variance)** |
| Guard flags | Regular | **0 / 424 samples** |
| FLIP | 3-4/5 | 3-4/5 |
| Quality | 17/18 | 17/18 |
| Memory | PASS | PASS |

**Remaining 2 failures (4B ceiling):**
- FLIP "11.4" — model sometimes reads latency column instead of tok/s
- TRANSFER "DQN overfit" — R1 says "not in context" when answer is in chunks

- [x] Latency breakdown (time.time() in run_react) → revealed 16.4s step-1 waste
- [x] 4-path router: general/lookup/vault/reasoning (lookup = 6.5s direct synthesis)
- [x] is_paper_question routing (paper questions skip lookup → ReAct)
- [x] Lookup fallback: "not in context" → run_react (has search_papers)
- [x] add_to_vault tool (5th tool, arXiv ID → note → index → embed)
- [x] Proactive save prompt: "Save to vault? [y/n]" after search_papers
- [x] y/yes handler in app.py (buf.turns → arXiv ID → add_to_vault)
- [x] Attention_Is_All_You_Need.md (first paper added via add_to_vault)
- [x] PPO + GAE citations in ppo_cartpole.md TL;DR
- [x] test_correction.py: 2/2 PASS (Module 9 proven end-to-end)


---

## Next

| # | What | Effort | Impact | Status |
|---|------|--------|--------|--------|
| 28 | Latency breakdown per query | 30 min | Revealed 16.4s step-1 waste → lookup path | ✅ Done |
| 29 | add_to_vault tool (5th tool) | 45 min | Vault self-expansion, loop proven | ✅ Done |
| 30 | Multi-turn correction eval | 60 min | 2/2 PASS. Module 9 proven. | ✅ Done |

- [x] Latency breakdown (time.time() in run_react) → revealed 16.4s step-1 waste
- [x] 4-path router: general/lookup/vault/reasoning (lookup = 6.5s direct synthesis)
- [x] is_paper_question routing (paper questions skip lookup → ReAct)
- [x] Lookup fallback: "not in context" → run_react (has search_papers)
- [x] add_to_vault tool (5th tool, arXiv ID → note → index → embed)
- [x] Proactive save prompt: "Save to vault? [y/n]" after search_papers
- [x] y/yes handler in app.py (buf.turns → arXiv ID → add_to_vault)
- [x] Attention_Is_All_You_Need.md (first paper added via add_to_vault)
- [x] PPO + GAE citations in ppo_cartpole.md TL;DR
- [x] test_correction.py: 2/2 PASS (Module 9 proven end-to-end)


---

## Parked / Long-term

| # | What | Why | When |
|---|------|-----|------|
| 24 | 14B quantized (Q4_K_M) on 18 GB | Would fit in RAM. Test when Mesa/RADV improves. | When Ollama ships better gfx1035 14B support |
| 25 | Fine-tune router with real usage data | 424 samples now (330 4B, 64 R1). Well past 100 threshold. | Next session |
| 26 | Multi-model: add 1B for trivial lookups | Single-fact lookups in 2s. | When curious |
| 27 | DuckDB analysis pipeline | Query routing_log.csv: latency by model, pass rate by module. | When 500+ samples |
| KVBits | 2KB int4 KV cache (NVIDIA-only) | Solves serving throughput, not single-stream iGPU compute. | When 9B+ or batch serving |
| Feynman | Companion research agent | Different domain. search_papers covers the citation use case. | When multi-step lit review needed |

- [x] Latency breakdown (time.time() in run_react) → revealed 16.4s step-1 waste
- [x] 4-path router: general/lookup/vault/reasoning (lookup = 6.5s direct synthesis)
- [x] is_paper_question routing (paper questions skip lookup → ReAct)
- [x] Lookup fallback: "not in context" → run_react (has search_papers)
- [x] add_to_vault tool (5th tool, arXiv ID → note → index → embed)
- [x] Proactive save prompt: "Save to vault? [y/n]" after search_papers
- [x] y/yes handler in app.py (buf.turns → arXiv ID → add_to_vault)
- [x] Attention_Is_All_You_Need.md (first paper added via add_to_vault)
- [x] PPO + GAE citations in ppo_cartpole.md TL;DR
- [x] test_correction.py: 2/2 PASS (Module 9 proven end-to-end)


---

## Vault Status (Dec 27)

| Metric | Value |
|--------|-------|
| Notes | 63 |
| Chunks | 656 |
| CHUNK_SIZE | 600 |
| Model | qwen3.5:4b (11.4 tok/s) + deepseek-r1:8b (9 tok/s, direct synthesis) |
| Router | router.pkl (465 real samples, 363 4B / 72 R1) |
| Perturbation | 28/30 (±1 variance) |
| Quality | 17/18 |
| FLIP | 3-4/5 |
| Memory | PASS |
| Guard | 0 flags / 465 samples |
| Tools | rag_search, list_notes, verify, search_papers, add_to_vault |
| Git | 8977492, pushed |

- [x] Latency breakdown (time.time() in run_react) → revealed 16.4s step-1 waste
- [x] 4-path router: general/lookup/vault/reasoning (lookup = 6.5s direct synthesis)
- [x] is_paper_question routing (paper questions skip lookup → ReAct)
- [x] Lookup fallback: "not in context" → run_react (has search_papers)
- [x] add_to_vault tool (5th tool, arXiv ID → note → index → embed)
- [x] Proactive save prompt: "Save to vault? [y/n]" after search_papers
- [x] y/yes handler in app.py (buf.turns → arXiv ID → add_to_vault)
- [x] Attention_Is_All_You_Need.md (first paper added via add_to_vault)
- [x] PPO + GAE citations in ppo_cartpole.md TL;DR
- [x] test_correction.py: 2/2 PASS (Module 9 proven end-to-end)


---

## Session Handoff Notes (Dec 27)

- **V1.1 locked in.** 28/30, 0 guard flags, variance range tightened from ±4 to ±1.
- **search_papers live.** arXiv API, 4th tool. Model calls it for citations not in vault.
- **Three-path router live.** General questions skip ReAct entirely (~5s vs ~15s).
- **Guard is a fixer now.** correction_hint tells the model which numbers are wrong.
- **Temperature=0 on final answer.** Biggest single variance fix.
- **Next session:** router retrain (465 samples), 1B model for trivial lookups, DuckDB analysis pipeline.
- **Router retrain ready.** 424 real samples, well past the 100 threshold.
