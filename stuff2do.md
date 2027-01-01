# Z3PO — Stuff to Do

_Last updated: Jan 01, 2027_

## Done (Dec 27)

- [x] FLIP "summarize" — pin tried (net negative, broke HOLD), removed. 4B ceiling. Closed. (Dec 31)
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
- [x] V1.1 lock-in: 29/30, guard 0 flags (540 samples), variance 25-28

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
| Perturbation | 26/30 (±4 variance) | **29/30 (±1 variance)** |
| Guard flags | Regular | **0 / 540 samples** |
| FLIP | 11/12 (±1) | 3-4/5 |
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
- [x] z3po-diff alias (git diff v1.2..HEAD -- notes/)
- [x] Confidence score in /ask JSON response (0ms cost, epistemic honesty as a number)

**Remaining 1 failure (4B ceiling):**
- [x] FLIP "11.4" — **Fixed (Dec 28).** Duplicate TL;DR removed from GPU-Issue.md
- [x] TRANSFER "DQN overfit" — **Fixed (Jan 1).** Vault+reasoning → ReAct (not R1 direct synthesis).



---

## Done (Jan 01)

- [x] #64 multi-hop retrieval (2+ vault keywords -> separate retrieval per keyword)
- [x] #63 auto-rollback on perturbation regression
- [x] #62 RF router wired into live path (word-boundary features, 665 samples, acc=0.96)
- [x] routing log: Jan 1 samples
- [x] stuff2do: Jan 2 plan (RF, rollback, multi-hop, hierarchy)
- [x] README_FULL: Jan 1 updates (numbers, contributions, Through-Line, file structure)
- [x] Portfolio: numbers current
- [x] Dissertation: dedupe + Jan 1 Through-Line
- [x] README: 78 notes, 7 weeks, Jan 1
- [x] #57 auto-sync docs (README scores)
- [x] #57 auto-sync docs (README scores)
- [x] #50 self-directed arXiv watcher (failure topics)
- [x] Dissertation: KD24 (substring routing) + 61 done
- [x] vault: auto-embed 2 changed note(s)
- [x] #61 gap detection + word-boundary routing fix
- [x] #56 done
- [x] #56 auto-perturbation on Sunday boot
- [x] Dissertation: #59 vault health score
- [x] #59 vault health score at boot + mark done
- [x] vault: auto-embed 1 changed note(s)

## Next

| # | What | Effort | Impact | Status |
|---|------|--------|--------|--------|
| 50 | Self-directed arXiv watcher (failure topics → dynamic watcher) | 30 min | Agent reads papers about its own failure modes overnight | ✅ Done (Jan 01) |
| 51 | "The vault IS the weight update" table in dissertation | 20 min | ML concept → Z3PO equivalent. "I fine-tuned the vault, not the model." | ✅ Done (Jan 1) |
| 52 | Test correction → update_note in live /ask (end-to-end) | 30 min | Proves the full loop via the API | ✅ Done (Jan 1) |
| 53 | Ingest Blood SKILL.md + AGENTS.md as vault notes | 30 min | 4B has Blood syntax in retrieval context | Open |
| 54 | blood_check tool (run blood check, return stdout) | 40 lines | Tighter ReAct loop for code, 0.2s feedback | Open |
| 55 | Port epsilon-greedy bandit to Blood (POC) | 1 hr | Proves 4B can produce valid Blood from vault context | Open |   




---

## Next (Jan 1 — Tomorrow)

| # | What | Effort | Impact | Status |
|---|------|--------|--------|--------|
| 62 | Wire RF router into live path (replace pre_route heuristic) | 30 min | Biggest accuracy jump. RF has 99% acc on 540 samples. Re-extract features with word boundaries, retrain, swap. | ✅ Done (Jan 01) |
| 63 | Auto-rollback on perturbation regression | 15 min | Sunday test catches <29/30, auto-reverts last vault commit + re-embeds. Closes the loop. | ✅ Done (Jan 1) |
| 64 | Multi-hop retrieval (2+ vault keywords → 2 retrievals, merge context) | 45 min | Fixes "why did X AND what was Y" class. No ReAct needed. | ✅ Done (Jan 1) |
| 65 | Vault hierarchy (topic → subtopic, filter before vector search) | 2 hr | Structural. 700 chunks → ~50 candidates. Reranker works on tighter set. | Open |


| # | What | Effort | Impact | Status |
|---|------|--------|--------|--------|
| 56 | Auto-perturbation on Sunday boot (flag if <29/30 in weekly digest) | 30 min | Closes self-test loop. Would have caught pin regression automatically. | ✅ Done (Jan 1) |
| 57 | Auto-sync docs after eval (README, README_FULL, DISSERTATION, PORTFOLIO, stuff2do) | 45 min | No more manual 5-file sync after every score change. | ✅ Done (Jan 1) |
| 58 | Router confidence fallback (RF prob <0.7 → 4B ReAct) | 20 min | Catches misrouting without full retrain. Safer default. | ✅ Done (Jan 1) |
| 59 | Vault health score at boot (0-100: orphans, TL;DR gaps, broken links, stale notes) | 30 min | One glance tells you if the vault is degrading. | ✅ Done (Jan 1) |
| 60 | `z3po-stats` command (DuckDB: path distribution, latency, guard rate, top topics) | 40 min | One command, one table. See what the system is actually doing. | ✅ Done (Jan 1) |
| 61 | General-path gap detection (3+ same-topic queries → auto-stub note) | 30 min | Vault grows from your questions, not just arXiv. | ✅ Done (Jan 1) |

## Parked / Long-term

| # | What | Why | When |
|---|------|-----|------|
| 24 | 14B quantized (Q4_K_M) on 18 GB | Would fit in RAM. Test when Mesa/RADV improves. | When Ollama ships better gfx1035 14B support |
| 25 | Fine-tune router with real usage data | 540 samples now (457 4B / 83 R1). Well past 100 threshold. | Next session |
| 26 | Multi-model: add 1B for trivial lookups | Single-fact lookups in 2s. | When curious |
| 27 | DuckDB analysis pipeline | Query routing_log.csv: latency by model, pass rate by module. | When 500+ samples |
| KVBits | 2KB int4 KV cache (NVIDIA-only) | Solves serving throughput, not single-stream iGPU compute. | When 9B+ or batch serving |
| Feynman | Companion research agent | Different domain. search_papers covers the citation use case. | When multi-step lit review needed |
| Blood | Watch Blood changelog (daily) | Pre-1.0 breaking changes will invalidate vault notes. Extend nightly watcher pattern. | Daily until 1.0 |   
> All automation items (37–44) shipped Dec 28. See Dissertation.

---

## Vault Status (Dec 31)

| Metric | Value |
|--------|-------|
| Notes | 79 |
| Chunks | 703 |
| CHUNK_SIZE | 600 |
| Model | qwen3.5:4b (11.4 tok/s) + deepseek-r1:8b (9 tok/s, direct synthesis) |
| Router | router.pkl (665 real samples, 582 4B / 83 R1, RF live) |
| Perturbation | 30/30 (±1 variance) |
| Quality | 17/18 |
| FLIP | 11/12 (±1) |
| Memory | PASS |
| Guard | 0 flags / 540 samples |
| Tools | rag_search, list_notes, verify, search_papers, add_to_vault, update_note |
| Git | 067003e, pushed |



---

## Session Handoff Notes (Dec 28)

- **Automation suite live.** 8/8 modules: session resumption, thermal watchdog, auto-embed, auto-retrain, weekly digest, perf alert, auto-extend vault, nightly arXiv watcher. The vault is self-maintaining.
- **Guard is the router reward function.** Guard-flagged rows get 3x sample_weight in rf.fit(). One line. The loop is closed.
- **FLIP 11.4 fixed.** Duplicate TL;DR removed from GPU-Issue.md.
- **V1.3 tagged.** 30/30, 0 guard flags (540), 6 tools, 4-path router, 77 notes, 698 chunks.
- **Remaining 1 failure:** TRANSFER DQN overfit — R1 says "not in context" when the answer is in chunks. 4B ceiling.
- **Open items:** 50 (self-directed arXiv watcher), 51 (vault-is-weight-update table), 52 (test correction to update_note via live /ask).

- [x] #64 multi-hop retrieval (2+ vault keywords -> separate retrieval per keyword)
- [x] #63 auto-rollback on perturbation regression
- [x] #62 RF router wired into live path (word-boundary features, 665 samples, acc=0.96)
- [x] routing log: Jan 1 samples
- [x] stuff2do: Jan 2 plan (RF, rollback, multi-hop, hierarchy)
- [x] README_FULL: Jan 1 updates (numbers, contributions, Through-Line, file structure)
- [x] Portfolio: numbers current
- [x] Dissertation: dedupe + Jan 1 Through-Line
- [x] README: 78 notes, 7 weeks, Jan 1
- [x] #57 auto-sync docs (README scores)
- [x] #57 auto-sync docs (README scores)
- [x] #50 self-directed arXiv watcher (failure topics)
- [x] Dissertation: KD24 (substring routing) + 61 done
- [x] vault: auto-embed 2 changed note(s)
- [x] #61 gap detection + word-boundary routing fix
- [x] #56 done
- [x] #56 auto-perturbation on Sunday boot
- [x] Dissertation: #59 vault health score
- [x] #59 vault health score at boot + mark done
- [x] vault: auto-embed 1 changed note(s)

