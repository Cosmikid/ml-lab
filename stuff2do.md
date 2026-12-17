# Stuff to Do

## Done (Dec 7)

- [x] Test react_agent.py and agent_graph.py
- [x] Wire tool calling into OpenWebUI
- [x] Add test question #15 (ReAct vs PocketFlow)
- [x] Check Ollama for gfx1035 support (still CPU-only)
- [x] Fix book alias
- [x] Add Agents_Schema.md note + README cross-reference
- [x] .vscode/settings.json: added bandits to extraPaths
- [x] Design + Build Module 8: Memory (memory.py, ChromaDB sessions, cross-session retrieval)
- [x] Upgrade list_notes() to return index.md content
- [x] agent_graph.py full validation (4B cannot self-verify, same ceiling as ReAct)
- [x] README audit (44 notes, 252 chunks, 21 scripts, Module 8 built, Obsidian->notes vault)
- [x] Fivetran credit note
- [x] Remove stray Memory_Management.mdx

## Done (Dec 8)

- [x] Build Module 9: Self-Correction
  - detect_correction() + auto_log_correction() in app.py
  - Regex pattern match (no, wrong, actually, correct me)
  - Auto-logs to Corrections.md + re-embeds
  - 5/5 detection tests passing
  - Design saved as notes/Self_Correction.md
- [x] Confidence guard built + tested (two-layer)
  - Layer 1: cosine distance > 0.50 returns empty (retrieve.py)
  - Layer 2: system prompt tells model to ignore irrelevant chunks
  - Test: PPO d=0.376 (pass), Dog d=0.463 (gray zone, Layer 2), France d=0.547 (guarded)
  - Live test: What is a dog? -> model recognized irrelevant chunks, answered correctly
- [x] /quick endpoint built + tested
  - Direct Ollama call, no ReAct, no tools, no retrieval
  - Factual prompt (no philosophy, no thinking dump)
  - What is a dog? -> textbook definition, ~15s, one call
- [x] System prompt: skip rag_search for non-vault topics
- [x] Design Logic section added to README (6 subsections)
- [x] Cross-References: spark-rag-guardrail + semantic-router
- [x] Open_Book_Experiment.md created (4B general knowledge test + correction loop)
- [x] UPDATES.md created (dated project changelog)
- [x] log.md, index.md updated

## Next (Dec 9+)

### 1. test_memory.py - 30-turn integration test
- [x] bandits/test_memory.py: simulate 30-turn conversation
- [x] Verify summary preserves key facts after summarization triggers
- [x] Verify cross-session retrieval pulls correct past session

### 2. Use memory in real OpenWebUI session
- [x] Boot z3po, have a 20+ turn conversation
- [x] Observe when summarization triggers
- [x] Check quality of summary: decisions NOT preserved → fixed with Module 10
- [x] Fixed via Module 10 (Decisions.md) instead of prompt tuning

### 3. Document agent_graph.py result in LLM_Agents.md
- [ ] Append validation results alongside ReAct results
- [ ] Note: 4B cannot self-verify. Architecture works, model is the bottleneck.

### 4. Open Book Experiment - run 5 more questions
- [x] Capital of France?
- [x] Derivative of x squared?
- [x] What is a prime number?
- [x] Who wrote Hamlet?
- [x] What is the speed of light?
- [x] Log results in notes/Open_Book_Experiment.md (5/5 correct, Dec 15)

### 5. TL;DR lines at top of each note
- [x] Add one-line summary with key numbers to top of each .md note (already present)
- [x] Fixes Bellman delta extraction problem (4B cannot pull specific values from long chunks)
- [x] Start with: gridworld_value_iteration.md, ppo_cartpole.md, a2c_cartpole.md

### 6. Re-check Ollama gfx1035 (weekly) - DONE (Dec 13)
- [x] Upgraded 0.40.16 to 0.40.22
- [x] Vulkan 100% GPU confirmed on gfx1035
- [x] ~8.5 tok/s measured (was 0.7 CPU)
- [x] start-z3po.sh updated (systemd, no manual flags)
- [x] README + log.md + GPU-Issue.md updated

## Next (Dec 13+)

### 8. Benchmark 14B on Vulkan - DONE (Dec 13)
- [x] ollama pull qwen3:14b (9.3 GB, Q4_K_M)
- [x] 14B benchmark: 60s (CPU, ggml runner, no Vulkan on gfx1035)
- [x] Hybrid routing viable: /quick 4B + /ask 14b
- [x] Build router in app.py (keyword/complexity heuristic)
- [x] Update README performance table: 14B = 60s CPU (not 3 tok/s GPU)

### 9. Re-tune for GPU speed
- [x] Raise MAX_STEPS from 6 to 8 (no longer time-constrained)
- [x] Test 20-turn session (Dec 15): summary drops decisions → fixed with Module 10 (Decisions.md)
- [x] Context window: already 256K (Ollama default for qwen3.5:4b). No change needed.


## Done (Dec 15)

- [x] Module 10b: Pinned Facts Layer (detect_pin, auto_log_pin, short-circuit, system prompt injection)

- [x] Router live in app.py: route() picks quick vs ask per query (threshold 1)
- [x] call_ollama dict fix (message.content extraction)
- [x] react_agent.py: all model refs → qwen3.5:4b (only interactive model on iGPU)
- [x] 9B benchmark: 39s (100% GPU, iGPU compute ceiling)
- [x] 14B benchmark: 60s (100% GPU, iGPU compute ceiling)
- [x] verify tool description: MUST call for scientific notation
- [x] gridworld TL;DR: "converged" (4B can't output 1.76e-07)
- [x] Auto-verify post-processing in app.py
- [x] Module 10: Decision logging (detect_decision + auto_log_decision + Decisions.md)
- [x] 20-turn test: confirmed summary drops decisions → Module 10 fixes it
- [x] README: 536 chunks, 0.40.22, Vulkan note, cross-refs, limitations
- [x] UPDATES.md: Dec 15 entry

### Open (Dec 15+)

- [x] Update README performance table: 14B = 60s CPU (not 3 tok/s GPU) — DONE Dec 16
- [x] Context window: already 256K (Ollama default). No change needed.
- [x] Open Book Experiment: 5/5 correct (Dec 15)
- [x] Document agent_graph.py result in LLM_Agents.md — DONE Dec 16
- [x] DuckDB: CSV output (REINFORCE, Q-learning, DQN done. PPO/A2C patch pending)
- [x] DuckDB: cross-algorithm comparison (3 algos, notes/DuckDB_Comparison.md)
- [x] Original Contributions section in README (5 novel findings)
- [x] Pinned facts layer (user identity, hard constraints that never get summarized)

## Parking Lot (later)

> **Recurring:** Check parked notes weekly. If any item is now unblocked (GPU, model, time), promote it to Next.
- Reranking: cross-encoder or Z3PO-scored relevance on top-5 chunks
- Research.py in tools/ (Brave Search to raw/*.md) - parked, not urgent
- [x] Speed test after Vulkan upgrade (Dec 13): ~8.5 tok/s on 4B
- Tweet/LinkedIn tagging @Fivetran (optional outreach)
- Perturbation eval (FLIP/HOLD/TRANSFER) for Z3PO test questions — wait for 14B to be the default on /ask
- /quick + /ask auto-router (keyword match to pick endpoint automatically)

### 7. Verify Tool (Layer 2) - DONE (Dec 14)
- [x] bandits/verify.py: sympy (math) + FACTS dict (vault), returns str
- [x] Registered as 4th tool in react_agent.py
- [x] System prompt nudge: call verify after math answers
- [x] 14B calls verify() reliably (6.6s + 28s = 34.7s total)
- [x] 4B does NOT call verify (model-size limitation)
- [x] Unit tests: 4/5 pass (France intentionally unverified)
- Goal: Z3PO proposes, Python disposes. Self-verifying local agent. LIVE.

## Done (Dec 16)

- [x] Doc sync: DISSERTATION.md, README.md, LLM_Agents.md, stuff2do.md
- [x] Fix Path import in react_agent.py (module-level, was indented at line 107)
- [x] /ask endpoint restored, all 3 endpoints healthy
- [x] 2 orphan notes added to index.md (20turn_recall, 20turn_test)

## Done (Dec 16)

- [x] Doc sync (dissertation, README, LLM_Agents)
- [x] Fix Path import in react_agent.py
- [x] /ask restored, all endpoints healthy
- [x] Clean re-embed: 569→332 chunks (removed stale data)
- [x] PPO CSV output (ppo_results.csv) — verified
- [x] A2C CSV output (a2c_results.csv, 3000 rows) — verified
- [x] All 5 algorithms now have CSV output for DuckDB

## Done (Dec 17)

- [x] Router active in /ask (general→quick, vault→ReAct)
- [x] Module map in system prompt (4B topic→module lookup)
- [x] Thompson_Sampling.md TL;DR added
- [x] ChromaDB rebuilt (334 chunks)
- [x] Known limitation documented: 4B can't extract values from table chunks

## Job Prep (Dec 17+)

- [ ] Write blog post: 'I Built a Local AI Agent on a $300 Mini PC'
- [ ] Add Dockerfile + GitHub Actions CI
- [ ] Update PORTFOLIO.md with 14B benchmark result
- [ ] Apply to 10 remote AI/ML roles (Wellfound, HN Who's Hiring, Remote OK)
- [ ] 14B benchmark result → add to DISSERTATION.md Key Discoveries
