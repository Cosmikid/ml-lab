## 2026-12-20

- FLIP eval confirmed: 4/5 (PPO ep, Thompson MAE, Gridworld converged, Q bins). 1 FAIL (A2C wall time — cross-note retrieval, documented limitation).
- Created Confidence_Guard.md (0.50 threshold, 3-layer design, test results).
- Created Embed_Config.md (800-char chunks, nomic-embed-text 768-dim, ChromaDB wiki collection).
- Added TL;DR lines to GPU-Issue.md (8.5 tok/s) and 9B_vs_4B_Benchmark.md (39s, 14/18).
- Perturbation_Eval.md updated with Dec 20 confirmation.
## 2026-12-20

- FLIP eval confirmed: 4/5 (PPO ep, Thompson MAE, Gridworld converged, Q bins). 1 FAIL (A2C wall time — cross-note retrieval, documented limitation).
- Created Confidence_Guard.md (0.50 threshold, 3-layer design, test results).
- Created Embed_Config.md (800-char chunks, nomic-embed-text 768-dim, ChromaDB wiki collection).
- Added TL;DR lines to GPU-Issue.md (8.5 tok/s) and 9B_vs_4B_Benchmark.md (39s, 14/18).
- Perturbation_Eval.md updated with Dec 20 confirmation.
## 2026-12-20

- FLIP eval confirmed: 4/5 (PPO ep, Thompson MAE, Gridworld converged, Q bins). 1 FAIL (A2C wall time — cross-note retrieval, documented limitation).
- Created Confidence_Guard.md (0.50 threshold, 3-layer design, test results).
- Created Embed_Config.md (800-char chunks, nomic-embed-text 768-dim, ChromaDB wiki collection).
- Added TL;DR lines to GPU-Issue.md (8.5 tok/s) and 9B_vs_4B_Benchmark.md (39s, 14/18).
- Perturbation_Eval.md updated with Dec 20 confirmation.
- Perturbation eval: 24/30 (FLIP 6/12, HOLD 12/12, TRANSFER 6/6)
- HOLD + TRANSFER perfect: system generalizes, not pattern-matching
- FLIP failures all bare numerics in config context (same fix as gridworld converged)
- notes/Perturbation_Eval.md created


- 9B perturbation A/B: 21/30 (FLIP 6/12, HOLD 10/12, TRANSFER 5/6)
- FLIP identical to 4B: same 6 failures, same values. Reading limitation, not reasoning.
- HOLD regression: 9B paraphrases around compress. Bigger model, worse reader.
- Confirms: for RAG, model should be a reader not a writer. 4B is correct choice.


## 2026-12-19
- 9B vs 4B A/B test: 9B scored 14/18, 4B scored 17/18
- 9B is 5x slower AND 3 questions worse on vault-grounded retrieval
- Finding: bigger model paraphrases/hedges instead of reading chunks literally
- rag_search fix: n_results 3->5, truncation 200->800 (full chunk)
- Pinned.md path fixed (notes/Pinned.md)
- Dead code removed from list_notes()


## Dec 17 — Router, Ontology, 9B Benchmark

- Router active in /ask (general→quick, vault→ReAct)
- Module map: modules 1-10 in system prompt
- Ontology: LLM_Agents=7, Memory=8, Self_Correction=9, Decisions=10, z3po-api=7
- Thompson TL;DR rewording: 4B now extracts 0.0079 (was guessing)
- ChromaDB rebuilt: 335 chunks, modules 0-10
- test_quality.py: checks specific values in answers (not just non-empty)
- 9B benchmark: 10/18 (same as 4B), 2.3x slower. Model size is not the fix.
- 4B quality: 10-13/18 (variance). Bottleneck: retrieval ranking + table parsing.

## Dec 17 — Router + Module Map + TL;DR

- Router now active in /ask (general→quick 7.5s, vault→ReAct 12-15s)
- System prompt: module map added (bandits=1, MDP=2, MC=3, TD=4, PG=5, PyTorch=6)
- Thompson_Sampling.md: TL;DR line added (MAE: 0.0079)
- ChromaDB rebuilt (334 chunks, clean)
- Known limitation confirmed: 4B cannot extract specific values from table chunks (retrieval correct, model is bottleneck)
- France: 7.5s (was 14s). Thompson: retrieval perfect, model still guesses value.

## Dec 16 — Doc Sync + Path Import Fix
- Synced docs to current state (53 notes, 332 chunks)
- Clean re-embed: removed 237 stale chunks (569→332)
- PPO CSV output added + verified (ppo_results.csv)
- A2C CSV output added + verified (a2c_results.csv, 3000 rows)
- Fixed Path import in react_agent.py (was indented, NameError on /ask)
- All 3 endpoints healthy

## Dec 16 — Doc Sync + Path Import Fix
- Synced docs to current state (53 notes, 565 chunks)
- Fixed Path import in react_agent.py (was indented, NameError on /ask)
- All 3 endpoints healthy

## Dec 15 — Module 10b: Pinned Facts Layer
- `detect_pin()` + `auto_log_pin()` in app.py
- Pinned.md read into system prompt every /ask call (react_agent.py)
- Short-circuit: pin statements return instantly, no ReAct loop
- Distinction from Module 10: decisions are retrieved (RAG), pins are always-injected
- Test: "Remember that my name is Daily" → Pinned.md updated, instant response

## 2026-12-14 - Why_This_Matters.md
## [2026-12-15] ingest | Decisions.md
- Module 10: Decision logging (detect_decision + auto_log_decision)
- Decisions.md created (auto-appended on constraint detection)
- Router live: route() threshold 1, quick/ask branch in /ask
- call_ollama dict fix (message.content extraction)
- react_agent.py: all model refs → qwen3.5:4b (ggml = CPU on gfx1035)
- MAX_STEPS 6→8
- verify tool: MUST call for scientific notation / vault values
- gridworld TL;DR: "converged" (4B can't output 1.76e-07)
- Auto-verify post-processing in app.py
- Open Book: 5/5 correct (Paris, 2x, prime, Shakespeare, 299792458 m/s)
- 20-turn test: summary drops decisions → Module 10 fixes it
- 9B: 39s CPU. 14B: 60s CPU. Parked (ggml no Vulkan on gfx1035)
- Context window: already 256K (no bump needed)
- Backlink: → Decisions.md, UPDATES.md


- New note: the thesis statement for the project
- One person, one machine, zero cloud, zero subscription
- The agent actually knows your work
- Links: [[STORY]], [[Self_AI_Business]], [[LLM_Agents]], [[Self_Correction]]

## 2026-12-14 - Sophontic Geometric Reasoning note

- New note: Sophontic_Geometric_Reasoning.md
- Core claim: reasoning is a property of internal geometry, not size
- Perturbation Paradigm (FLIP/HOLD/TRANSFER) noted for future eval
- Connection to Verify Tool: external vs internal verification
- Parked: perturbation eval for Z3PO (wait for 14B default)
- Links: [[LLM_Agents]], [[Self_Correction]], [[TransformerAttention]]

## 2026-12-13 — Vulkan GPU unlocked (gfx1035)

- Upgraded Ollama 0.40.16 → 0.40.22 (systemd-managed)
- Replaced dead ROCm path (HSA_OVERRIDE_GFX_VERSION=10.3.0) with Vulkan (OLLAMA_IGPU_ENABLE=1)
- ollama ps confirms **100% GPU** on Radeon 680M (gfx1035, RDNA 2)
- Benchmarked: **~8.5 tok/s** (was 0.7 CPU-only) — 10–12x speedup
- Root cause: Ollama 0.40.17+ fixed Vulkan iGPU pinned-memory allocation for shared-VRAM GPUs; 0.40.22 ships Vulkan as default backend
- start-z3po.sh updated: Ollama now via systemctl, no manual env flags
- Links: [[GPU-Issue]], [[z3po-api-startup]]

## 2026-12-07 (cont. 4)
## 2026-12-09 — test_memory.py: Module 8 Validated
- Wrote bandits/test_memory.py (31-turn integration test)
- 3/3 tests passing: summarization triggers, 4/4 facts survive, cross-session retrieval works
- Fixed 6 bugs in memory.py:
  - self.verbs -> self.turns (typo)
  - Unquoted dict keys in to_session_record()
  - Unquoted dict keys + [Summary] list literal in build_context()
  - summarize() never called ollama_fn (missing 2 lines)
  - Old /api/embeddings endpoint in save_session() and load_sessions()
- Module 8 status: BUILT -> VALIDATED
- Related: [[Memory_Management]]

## 2026-12-09 — Thinking Mode Enabled
- Added "think": True to call_ollama() in bandits/react_agent.py
- System prompt simplified: removed Z3PO persona, fixed contradictory instructions
- /quick endpoint now returns {"answer": ..., "thinking": ...}
- Verified: model reasons through Power Rule before answering (25-line thinking trace)
- Known issue: 4B hedges on output format (~10-15s overhead, acceptable)
- Next: Layer 2 verification tool (Python checker as external verifier)
- Related: [[Self_Correction]], [[LLM_Agents]]

## 2026-12-08 — Open Book Experiment Run 2
- 5 general-knowledge questions via /quick (no RAG, no ReAct)
- All 5 correct: Paris, 2x, prime def, Shakespeare, 299,792,458 m/s
- Times: 100.9s, 42.4s, ~40s, ~40s, ~40s (first is cold-start)
- Logged in notes/Open_Book_Experiment.md
- Related: [[Self_Correction]]


- Module 9 BUILT: Self-Correction. detect_correction() + auto_log_correction() in app.py. Regex pattern match. 5/5 tests passing.
- Design Logic section added to README (6 subsections: why RAG, why guard, why rolling summary, why ChromaDB, why regex, why local)
- Cross-References: added spark-rag-guardrail parallel
- Fivetran_Credit.md: independent implementation note + comparison table + outreach options
- UPDATES.md: dated project changelog created
- Links: [[Self_Correction]] [[Fivetran_Credit]] [[Memory_Management]]

## 2026-12-07 (cont. 3)

- Module 9 BUILT: Self-Correction. detect_correction() + auto_log_correction() in app.py. Regex pattern match for correction signals (no, wrong, actually, correct me). Auto-logs to Corrections.md + re-embeds. 5/5 detection tests passing.
- Links: [[Self_Correction]] [[Memory_Management]] [[Corrections]]

## 2026-12-07 (cont. 2)

- Module 8 BUILT: memory.py (MemoryBuffer + save_session + load_sessions), wired into app.py /ask, ChromaDB sessions collection (768-dim nomic-embed-text), cross-session retrieval working. Smoke test passed: save -> embed -> query -> correct result.
- Links: [[Memory_Management]] [[z3po-api]]

## 2026-12-07 (cont.)

- agent_graph.py validation: plan-retrieve-synthesize-verify (2 retries), ~100s. 4B could not verify, returned I need more information. Same ceiling as ReAct. PYEOF removed.
- list_notes() upgraded: returns index.md content (3941 chars, ~1000 tokens).
- Links: [[LLM_Agents]] [[Memory_Management]]

## 2026-12-07

- ReAct loop validated in UI: 5 steps, ~84s, correct headline + minor detail drift. 4B ceiling documented.
- Wired app.py /ask to run_react() (replaces fixed generate() pipeline).
- Fixed HTML escape in browser UI (line 70).
- Added test question #15 (ReAct vs PocketFlow, conditional edge). All 15 passing.
- Re-checked Ollama gfx1035: still CPU-only (0.40.16).
- Fixed book alias (push was skipped when commit had nothing to stage).
- Added Agents_Schema.md note + README cross-reference (Fivetran parallel).
- .vscode/settings.json: added bandits to extraPaths.
- Module 8 designed: Memory_Management.md - two-buffer rolling summary, ChromaDB session store, cross-session retrieval. 3 test questions defined (#16-18).
- Links: [[LLM_Agents]] [[Memory_Management]] [[z3po-api]]



# Log

## [2026-12-29] ingest | Name.md
- Added Topic
- Backlink: → Links

## [2026-12-28] ingest | EXP3.md
- Added Adversarial bandit (Module 1 extension)
- Backlink: → Thompson_Sampling, UCB1

## [2026-12-28] ingest | LinUCB.md
- Added Contextual bandit (Module 1 extension)
- Backlink: → Thompson_Sampling, Markov Decision Process

## [2026-12-04] ingest | Mechanics + Robotics + Engineering + NaturalScience
- Added mechanics (Newton, Lagrangian, thermodynamics, quantum, relativity, fluids)
- Added robotics (kinematics, control, perception, SLAM, sim-to-real, RL)
- Added engineering (control systems, signal processing, structural, materials)
- Added natural science (biology, genetics, neuroscience, ecology, evolution, earth science)
- Backlink: → all existing notes

## [2026-12-04] ingest | Chemistry2026.md
- Added chemistry frontier (solid-state batteries, sodium-ion, iron-air, AI + materials discovery)
- Backlink: → MathGuide, PyTorch, Physics2026, SingularityNET

## [2026-12-04] ingest | Physics2026.md
- Added physics frontier (quantum computing threshold, new states of matter, Shor optimization, condensed matter)
- Backlink: → PostQuantumCardano, EllipticCurveMath, MathGuide, Silverfire, Jasmin

## [2026-12-04] ingest | Glossary.md
- Added domain glossary (RL, crypto, blockchain, ML terms as used in this vault)
- Backlink: → MathGuide, Thompson_Sampling, EllipticCurveMath, Cardano, PyTorch

## [2026-12-04] ingest | MathGuide.md
- Added full math guide (arithmetic, algebra, calculus, linear algebra, probability, number theory, abstract algebra, topology, crypto math, category theory, open problems)
- Backlink: → EllipticCurveMath, Silverfire, Haskell, Thompson_Sampling, PyTorch, PostQuantumCardano

## [2026-12-04] ingest | SingularityNET.md
- Added SingularityNET (Ben Goertzel, decentralized AI, Cardano migration, ASI Alliance)
- Backlink: → Cardano, Haskell, Midnight, Pyth

## [2026-12-04] ingest | Pyth.md
- Added Pyth oracle (US Commerce GDP, Cardano Critical Integration, pull model, Pentad)
- Backlink: → Cardano, Ouroboros, EllipticCurveMath, Midnight, ICP

## [2026-12-04] ingest | PostQuantumCardano.md
- Added post-quantum migration roadmap (Dec 3, 2026, Hoskinson)
- CIP-0206, ML-DSA, SLH-DSA, verify-old-sign-new
- Backlink: → EllipticCurveMath, Silverfire, Cardano, Jasmin, Midnight

## [2026-12-04] ingest | ICP.md
- Added ICP reference (subnets, canisters, chain-key crypto, NNS, Wasm, comparison to Cardano)
- Backlink: → Cardano, Ouroboros, Rust, Haskell

## [2026-12-04] ingest | Ouroboros.md
- Added Ouroboros consensus (VRF, KES, provable security, 4-layer architecture)
- Backlink: → Cardano, Midnight, EllipticCurveMath, Jasmin

## [2026-12-03] ingest | EllipticCurveMath.md
- Added elliptic curve math (group law, scalar mult, ECDLP, ECDSA, secp256k1 vs P-256)
- Backlink: → Silverfire, Jasmin, Cardano, Rust

## [2026-12-03] ingest | Rust.md
- Added Rust reference (ownership, borrowing, why not Plutus, blockchain ecosystem)
- Backlink: → Haskell, Silverfire, Cardano, Jasmin

## [2026-12-03] ingest | Jasmin.md
- Added Jasmin reference (verified compiler, constant-time IR, Coq proofs)
- Backlink: → Silverfire, Cardano, Haskell

## [2026-12-03] ingest | Haskell.md
- Added Haskell reference (why Cardano chose it, ADTs, monads, lazy eval, Plutus pipeline)
- Backlink: → Cardano, Midnight, Silverfire

## [2026-12-03] ingest | Cardano.md + Midnight.md
- Added Cardano (Plutus, UTxO, van Rossem, formal verification)
- Added Midnight (programmable privacy, Compact, ZK, dual-state)
- Backlink: → Silverfire, Cardano ↔ Midnight

## [2026-12-03] session | workflow scripts
- Added start-z3po.sh, stop-z3po.sh, learn.sh, new-note.sh, vault-status.sh
- One-command boot/shutdown, feedback loop, note creation, vault health   

## [2026-12-03] ingest | Corrections.md
- Added feedback loop for Z3PO (experience replay)
- Rebuilt ChromaDB (83 chunks, removed stale Thompson Sampling.md chunks)
- Added monte_carlo_gridworld.py (Module 3 complete)
- Backlink: → all notes (corrections override vault)   

## [2026-12-02] ingest | EpsilonGreedy.md
- Added Module 1 epsilon-greedy bandit, params, results (MAE ~0.018), bandit→MDP connection
- Backlink: → Thompson Sampling, Markov Decision Process   

## [2026-12-02] ingest | gridworld_value_iteration.md
- Added Module 2 gridworld, value iteration, Bellman verification
- Backlink: → Markov Decision Process, TD_Learning

## [2026-12-02] ingest | ppo_cartpole.md
- Added PPO experiment, 500×5 in 2m30s, first 500 at ep 1100
- Backlink: → PolicyGradients, a2c_cartpole   

## [2026-12-01] session | z3po-api-session.md
- Logged GBrain decision, API setup, vault updates
- Backlink: → z3po-api, z3po-api-startup   

## [2026-12-01] ingest | z3po-api.md + z3po-api-startup.md
- Added FastAPI endpoint reference + uvicorn startup troubleshooting
- Backlink: → z3po-api-startup → z3po-api   

## [2026-11-30] ingest | Pendulum.md
- Added A2C vs SAC comparison on continuous control
- Backlinks: → PolicyGradients, → TD_Learning

## [2026-11-30] ingest | Q_Learning.md
- Added tabular Q + DQN comparison
- Backlink: → TD_Learning

## [2026-11-30] ingest | a2c_cartpole.md
- Added A2C experiment + 6-attempt debugging log
- Backlink: → PolicyGradients

## [2026-11-29] ingest | PyTorch.md
- Added Module 6, REINFORCE example
- Backlinks: → TD_Learning, → PolicyGradients

## [2026-11-29] ingest | PolicyGradients.md
- Added Module 5, REINFORCE, Actor-Critic, PPO
- Backlink: → TD_Learning

## [2026-11-29] ingest | TD_Learning.md
- Added Module 4, Q-Learning, SARSA, TD(λ)
- Backlinks: → MonteCarlo, → PolicyGradients

## [2026-11-29] ingest | MonteCarlo.md
- Added Module 3, on/off-policy, importance sampling
- Backlink: → TD_Learning

## [2026-11-29] ingest | Markov Decision Process.md
- Added Module 2, Bellman equations, value functions
- Backlink: → MonteCarlo

## [2026-11-29] ingest | Thompson Sampling.md
- Added Module 1, Beta-Bernoulli, comparison table
- Backlink: → Markov Decision Process
EOF   

## 2026-12-05 — LLM_Agents.md

Module 7: LLM Agents & Tool Use. ReAct loop, PocketFlow graph, tool calling via Ollama. Links: [[PolicyGradients]], [[PyTorch]].

## 2026-12-05 — Ontology layer + Module 7

- Added `ontology.json` (6 modules, 33 concepts, 41 file mappings)
- `embed.py` now attaches module metadata to all chunks
- `retrieve.py` supports `--prereqs` (multi-hop prerequisite expansion)
- `annotate.py` — self-annotation loop (Z3PO proposes new concepts)
- `learn.sh` now auto-triggers `annotate.py` on corrections
- `app.py` — added `/retrieve` endpoint for agent tool calls
- Module 7 scripts: `tool_call.py`, `react_agent.py`, `agent_graph.py`
- Re-embedded: 237 chunks, 41 files, all modules represented
EOF   
- 2026-12-07: README full rewrite — architecture diagram, performance table, GPU status, all 14 test questions verified
- 2026-12-07: LLM_Agents.md — ReAct loop validated, 4B ceiling documented
- 2026-12-07: OpenWebUI /ask now uses ReAct loop (run_react). First UI test: PPO vs A2C — correct headline, 3 supporting-detail hallucinations. 4B ceiling on RL nuance confirmed.
- 2026-12-07: Test question #15 (ReAct vs PocketFlow) passing. Fixed forced-answer on last step (tools=None at MAX_STEPS). UI rendering fix (HTML escape).

## Dec 16 — Doc Sync + Path Import Fix

- Synced DISSERTATION.md, README.md, LLM_Agents.md to current state (536→565 chunks, 49→53 notes, Module 10b added)
- Fixed `NameError: Path not defined` in `bandits/react_agent.py` (indented import → module-level)
- `/ask` endpoint restored. All 3 endpoints healthy (quick/ask-vault/ask-general)
- 2 orphan notes identified: 20turn_recall.md, 20turn_test.md (added to index)

## 2026-12-22 — V1.1: 3 Stable Failures Fixed + Cost-Aware Router

- Ruff sweep: 63 → 0 (34 safe auto-fixes, 7 unsafe, 2 EOF removals, 3 suppressed)
- Fixed stable failure: A2C wall time (added "wall time" phrase to TL;DR chunk, now retrieves top-3)
- Fixed stable failure: 8.5 tok/s (added "tok/s" abbreviation to GPU-Issue.md TL;DR)
- Fixed stable failure: 0.0079 MAE (added to Thompson_Sampling.md — was only in README)
- Cost-aware router: retrained with latency weighting (R1 misroutes cost 28s extra). 14.9s expected latency, 28% R1 split.
- routing_log.py: added source param (real/synthetic). Synthetic samples weighted 0.3× in retrain.
- optimize.py: new file (router retrain, guard ROC framework, chunk size sweep, summary length knee)
- Re-embed: 351 chunks (was 350)
- .gitignore: added interview-prep/ (nested repo)
- Known stable failure remaining: "summarize" vs "compress" (parametric override, model limitation)
EOF   
