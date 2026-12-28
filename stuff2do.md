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

## Done (Dec 28)
- [x] update_note tool (6th tool, source-fix + re-embed)
- [x] Correction → update_note wiring (system prompt instruction)
- [x] LinUCB.py + EXP3.py (contextual + adversarial bandits)
- [x] LinUCB.md + EXP3.md vault notes
- [x] book: eval removed (embed + commit + push only)
- [x] Router retrained on 540 samples (acc=0.99)
- [x] 9B TL;DR fix (FLIP Q8: tok/s vs seconds disambiguation)
- [x] Query tip in system prompt (DQN TRANSFER fix)
- [x] Key Discovery 22 (guard as router reward function)
- [x] Threat model paragraph (BridgeHammer, arXiv:2611.34684)
- [x] V1.3 tagged


- [x] Session resumption prompt at boot (#42)
- [x] Thermal watchdog — GPU temp, auto-pause at 90°C (#40)
- [x] Auto-embed on vault edit, debounced 30s (#41)
- [x] Auto-retrain router at 750 samples (#38)
- [x] Weekly digest — Sunday boot summary (#39)
- [x] Performance regression alert — weekly speed check (#44)
- [x] Auto-extend vault from repeated search_papers (#43)
- [x] Nightly arXiv watcher — 3 topics, first harvest: 9 notes (#37)
- [x] Weekly.md excluded from auto-embed (no RAG pollution)
- [x] Dissertation: Automation Session section added

**Remaining 1 failure (4B ceiling):**
- [x] FLIP "11.4" — **Fixed (Dec 28).** Duplicate TL;DR removed from GPU-Issue.md
- TRANSFER "DQN overfit" — R1 says "not in context" when answer is in chunks



---

## Next

| # | What | Effort | Impact | Status |
|---|------|--------|--------|--------|
| 48 | z3po-diff alias (git diff v1.2..HEAD -- notes/) | 5 min | "What Z3PO learned" as a visible git diff | Open |
| 49 | Confidence score in /ask JSON response | 15 min | Epistemic honesty as a number, not a hedge. 0ms cost. | Open |
| 50 | Self-directed arXiv watcher (failure topics → dynamic watcher) | 30 min | Agent reads papers about its own failure modes overnight | Open |
| 51 | "The vault IS the weight update" table in dissertation | 20 min | ML concept → Z3PO equivalent. "I fine-tuned the vault, not the model." | Open |
| 52 | Test correction → update_note in live /ask (end-to-end) | 30 min | Proves the full loop via the API | Open |


| # | What | Effort | Impact | Status |
|---|------|--------|--------|--------|



---

## Parked / Long-term

| # | What | Why | When |
|---|------|-----|------|
| 24 | 14B quantized (Q4_K_M) on 18 GB | Would fit in RAM. Test when Mesa/RADV improves. | When Ollama ships better gfx1035 14B support |
| 45 | Tag V1.2 | 1 min | ✅ Done (Dec 28) |
| 25 | Fine-tune router with real usage data | 424 samples now (330 4B, 64 R1). Well past 100 threshold. | Next session |
| 26 | Multi-model: add 1B for trivial lookups | Single-fact lookups in 2s. | When curious |
| 27 | DuckDB analysis pipeline | Query routing_log.csv: latency by model, pass rate by module. | When 500+ samples |
| KVBits | 2KB int4 KV cache (NVIDIA-only) | Solves serving throughput, not single-stream iGPU compute. | When 9B+ or batch serving |
| Feynman | Companion research agent | Different domain. search_papers covers the citation use case. | When multi-step lit review needed |

### Automation (Parked)

| # | What | Effort | Why it's cool | When |
|---|------|--------|---------------|------|
| 37 | **Nightly arXiv watcher** — cron job checks 3 topics (RL, local LLMs, iGPU inference), adds new papers as TL;DR notes to vault | 45 min | Vault grows overnight while you sleep. Wake up to 2-3 new notes. | After search_papers has 10+ calls logged |
| 38 | **Auto-retrain router** — when routing_log.csv hits 750/1000 samples, retrain + swap router.pkl automatically | 20 min | The router gets smarter with every query. No manual retrain. | 470 now → 750 (~2 weeks at 20 q/day) |
| 39 | **Weekly digest** — Sunday night: new notes, corrections, decisions, routing stats, eval score. Prints to terminal + writes to notes/Weekly.md | 30 min | "Here's what Z3PO learned this week." The vault is a living document. | After 37 |
| 40 | **Thermal watchdog** — if GPU > 85°C, log warning + auto-reduce Ollama concurrency. If > 90°C, pause inference. Log duration above threshold. | 15 min | Protects the hardware. No more "why did the eval take 2x as long?" | QoL |
| 41 | **Auto-embed on vault edit** — debounced: if a .md file in notes/ changes, wait 30s, then embed + commit. No manual `book` command needed. | 20 min | The vault stays fresh without ritual. | QoL |
| 42 | **Session resumption prompt** — on `z3po` boot, reads last session summary + Decisions.md + last 3 Corrections.md. Prints: "Here's where we left off." | 15 min | Z3PO feels like a continuing assistant, not a stateless API. | QoL |
| 43 | **Auto-extend vault from repeated search_papers** — if the model calls search_papers 3+ times on the same topic across sessions, auto-add a TL;DR note | 30 min | The vault learns what you keep asking about. Self-curating. | After 37 |
| 44 | **Performance regression alert** — weekly (Sunday, alongside #39) speed_test.py. If tok/s drops >10% from baseline, log warning + check driver version. | 20 min | Catches Mesa/RADV regressions before you notice. Same pattern as the Dec 25 driver upgrade. | After 40 |


---

## Vault Status (Dec 27)

| Metric | Value |
|--------|-------|
| Notes | 76 |
| Chunks | ~700 |
| CHUNK_SIZE | 600 |
| Model | qwen3.5:4b (11.4 tok/s) + deepseek-r1:8b (9 tok/s, direct synthesis) |
| Router | router.pkl (540 real samples, 457 4B / 83 R1) |
| Perturbation | 28/30 (±1 variance) |
| Quality | 17/18 |
| FLIP | 3-4/5 |
| Memory | PASS |
| Guard | 0 flags / 540 samples |
| Tools | rag_search, list_notes, verify, search_papers, add_to_vault, update_note |
| Git | 8977492, pushed |



---

## Session Handoff Notes (Dec 27)

- **V1.1 locked in.** 28/30, 0 guard flags, variance range tightened from ±4 to ±1.
- **search_papers live.** arXiv API, 4th tool. Model calls it for citations not in vault.
- **Three-path router live.** General questions skip ReAct entirely (~5s vs ~15s).
- **Guard is a fixer now.** correction_hint tells the model which numbers are wrong.
- **Temperature=0 on final answer.** Biggest single variance fix.
- **Next session:** router retrain (540 samples), 1B model for trivial lookups, DuckDB analysis pipeline.
- **Router retrain ready.** 424 real samples, well past the 100 threshold.
