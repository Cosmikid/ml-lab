# Z3PO — Local-First AI Agent

_A private, self-improving AI agent built on a single AMD Rembrandt mini PC. No cloud. 14 modules. The default model is 4B. 9B/14B run on the same GPU but hit the iGPU compute ceiling. The architecture compensates. I identified four failure modes not documented anywhere and engineered specific fixes for each under a hardware constraint._

**Stack:** Python 3.14 · Ollama (Vulkan) · ChromaDB · FastAPI · PyTorch · DuckDB

| | V1.0 (Dec 21) | V1.1 (Dec 27) | V1.3 (Dec 28) | V1.4 (Jan 1) |
|---|---|---|---|---|
| Lookup path | 21.6s (ReAct) | **8-12s** (direct synthesis) | **~6.5s** (lookup path) | **~6.5s** + topic pre-filter |
| Tools | 3 | **6** | **6** | **6** |
| Correction eval | Not tested | **2/2 PASS** | **2/2 PASS** | **2/2 PASS** + auto-test gen |
| Vault self-expansion | Manual | **Automatic** | **Automatic** | **Automatic** + auto-TL;DR + auto-wikilinks |
| Paper questions | No routing | **is_paper_question** | **is_paper_question** | **is_paper_question** |
| Perturbation | 26/30 (±4) | 29/30 (±1) | **30/30 (±1)** | **29/30 (±1)** + **15/15 self-quiz** |
| Guard flags | Regular | 0/540 | **0/540** | **0/540** |
| Router paths | 2 | 4 | **4** | **4** (RF, 701+ samples) |
| Automation | — | — | **8 modules live** | **12+ modules live** |
| Self-diagnosis | — | — | — | **retrieval vs generation** |
| Smart rollback | — | — | blind revert | **diagnosis-aware** |
| Topics | — | — | — | **6 (rl, crypto, science, transformers, infra, misc)** |
| Notes | — | — | 77 | **83** |
---

## What It Does

| Capability | How |
|-----------|-----|
| Knows your work | RAG over 83 notes, 529 chunks, 6 topics, nomic-embed-text |
| Decides its own steps | ReAct loop, 6 tools (rag_search, list_notes, verify, search_papers, add_to_vault, update_note) |
| Routes queries | Random forest router (router.pkl): 4B for lookups, R1 8B for reasoning/comparisons |
| Remembers across sessions | Rolling summary + ChromaDB session store |
| Corrects itself | Regex detect, auto-log to Corrections.md, re-embed |
| Logs decisions | Regex detect, auto-log to Decisions.md, re-embed |
| Verifies math | Sympy + FACTS dict. Auto-verifies numeric answers. |
| Self-maintains | 8 automation modules: auto-embed, arXiv watcher, thermal watchdog, weekly digest, perf alert, auto-retrain, session resumption, auto-extend vault |
| Multi-hop retrieval | 2+ vault keywords → separate retrieval per keyword, merge context |
| Vault health | 0-100 score at boot (orphans, broken links, missing TL;DRs, sci-notation) |
| Self-tests | Auto-perturbation Sunday boot, auto-rollback on regression |
| Observability | `z3po-stats` (DuckDB: path distribution, latency, guard rate, top topics) |
| Topic-filtered retrieval | 6-topic pre-filter narrows 703→~120 candidates before vector search |
| Auto-ingest pipeline | New notes get topic tag, TL;DR, and wikilinks automatically |
| Self-quiz (comprehension) | 4B generates questions from random notes, answers via RAG, checks understanding |
| Disambiguation guard | If quiz answer contradicts note's TL;DR, auto-appends clarification to vault |
| Immune memory | Every correction auto-generates a permanent perturbation test |
| Self-diagnosis | Failed evals classified: retrieval_miss vs generation_error |
| Distance drift alert | Weekly digest flags any topic bucket whose avg distance drifted >0.05 |
| Self-directed learning | arXiv watcher reads papers about its own failure modes overnight |

---

---

## Original Contributions

| Contribution | Type |
|--------------|------|
| "The vault is the only persistent memory; the buffer is ephemeral" | Design principle |
| Module 10: auto-log decisions, re-embed, survives summarization | Mechanism |
| "Write the vault for the model output vocabulary" | Design rule |
| iGPU compute ceiling determines model usability (not runner, not memory) | Empirical discovery |
| "A pipeline + one conditional edge = an agent" | Articulation |
| 9B = 14/18, 3 points below 4B (17/18), at 2.3x latency. Model size is not the fix. | Empirical discovery |
| FLIP eval: 4B extracts values from narrative but fails on bare config numerics | Empirical discovery |
| llamacpp vs ggml = 12× speed difference on gfx1035 | Empirical discovery |
| R1 8B has no tool calling (chat template lacks tool-call tokens) | Empirical discovery |
| Word-boundary routing: "capital" contains "api" — 6 weeks of silent misrouting | Empirical discovery + fix |
| "The vault IS the weight update" | Articulation |
| Vault health score (0-100) at boot | Mechanism |
| Multi-hop retrieval (2+ keywords → separate retrieval, merge) | Mechanism |
| | "Corrections are immune memory — every fix becomes a permanent test" | Mechanism |
| "Self-diagnosis: the system explains *why* it failed, not just *that* it failed" | Mechanism |
| "Disambiguation guard: the vault patches itself when the model pulls from the wrong prior" | Mechanism |
| Topic hierarchy as pre-retrieval filter (structural narrowing before vector search) | Mechanism |
| Self-quiz: the system tests whether it *understands* its own vault, not just retrieves it | Mechanism |
| Guard as failure-topic feed for arXiv watcher | Mechanism |

---

## Performance

| Metric | Value |
|--------|-------|
| 4B (qwen3.5:4b) | ~11.4 tok/s (Vulkan, 100% GPU, Mesa/RADV Dec 25) |
| 9B (qwen3.5:9b) | ~39s (100% GPU, iGPU compute ceiling) |
| 14B (qwen3:14b) | ~60s (100% GPU, iGPU compute ceiling) |
| R1 8B (deepseek-r1:8b) | ~9 tok/s (76s per response, 100% GPU, direct synthesis only) |
| 9B quality vs 4B | 14/18 vs 17/18. Model size is not the fix. |
| ChromaDB retrieval | 77-155 ms |
| /ask (ReAct, 6-8 steps) | ~15-25 s |
| /ask (lookup, direct synthesis) | **~6.5s** |
| /quick (direct) | ~6.5s |
| Context window | 256K |
| Hardware | Ryzen 7 6800U, Radeon 680M, 18 GB RAM |

---

## Architecture (10 Modules)

| # | Module | Status |
|---|--------|--------|
| 1 | Multi-Armed Bandits | Done |
| 2 | MDPs | Done |
| 3 | Monte Carlo | Done |
| 4 | TD Learning | Done |
| 5 | Policy Gradients (REINFORCE, A2C, PPO) | Done |
| 6 | PyTorch | Done |
| 7 | LLM Agents (ReAct, PocketFlow, verify) | Done |
| 8 | Memory (rolling summary, session store) | Done |
| 9 | Self-Correction (detect, log, re-embed) | Done |
| 10 | Decision Logging (detect, log, re-embed) | Live |
| 10b | Pinned Facts (always-injected, immune to summarization) | Live |
| 10c | Cross-Encoder Reranker (ms-marco-MiniLM-L6-v2, 62ms CPU) | Live |
| 10d | Confidence Guard (rule-based number-grounding, guard.py) | Live |
| 10e | Model Router (random forest, 4B vs R1 8B) | Live |
| 10f | Topic Filter (6-topic pre-retrieval narrowing) | Live |
| 10g | Self-Quiz (comprehension check, Sunday) | Live |
| 10h | Disambiguation Guard (auto-patch on quiz failure) | Live |
| 10i | Distance Trend (drift alert in weekly digest) | Live |

---

## RL Experiments (CartPole)

| Algorithm | First 500 | Final Eval | Wall Time |
|-----------|-----------|------------|-----------|
| PPO (custom) | Ep 1100 | 500 x 5 | 2m 30s |
| A2C (SB3) |  | 500 x 5 | 48 s |
| A2C (custom) | Ep 1500 | Wobbly | ~3 min |
| REINFORCE    | Ep 1000 | Wobbly | ~4 min |
| DQN (SB3) |  | ~160 steps | 200k timesteps |
| Tabular Q |  | Does not scale (10k states) | 5000 episodes |

---

## Design Decisions

| Decision | Rationale |
|----------|-----------|
| RAG, not fine-tuning | Keeps general knowledge intact. One source of truth. |
| Confidence guard (rule-based number-grounding, guard.py) | Catches parametric override: if answer's numbers aren't in context, flag for retry. |
| Rolling summary, not sliding window | Compresses old turns. Preserves decisions. |
| ChromaDB, not a database | File-based, no server. 77-155 ms queries. |
| Regex, not LLM classifier | 0 ms vs ~5 s. The LLM is for synthesis, not detection. |
| ReAct, not fixed graph | 4B does better with free-form loops. |
| 4B + R1 8B, random forest routes per query | 4B for lookups (7s), R1 for reasoning (~76s). New model = new row in router, not new architecture. |
| Local, not cloud | Privacy is architecture, not a feature. |

---

## Test Results

| Test | Result |
|------|--------|
| Vault retrieval (18 questions, quality test) | 17/18 (4B + reranker), 14/18 (9B) |
| Open Book (5 questions) | 5/5 |
| 20-turn memory (with Module 10) | Pass |
| 20-turn memory (without Module 10) | Fail |
| Confidence guard (7 queries) | 7/7 |
| Verify tool (unit tests) | 4/5 |
| Self-correction detection | 5/5 |
| Memory integration (31 turns) | 3/3 |
| Perturbation eval (FLIP/HOLD/TRANSFER) | 29/30 (±1 variance) + 11/12 FLIP |
| Self-quiz (comprehension, 5 notes × 3 questions) | 15/15 |



---

## Cross-References

| Our Work | External Work |
|----------|---------------|
| Agent loop | ReAct (Yao et al., 2022) |
| Graph alternative | PocketFlow |
| RL curriculum | Zachary Huang (MSR AI Frontiers) |
| Vault pattern | Karpathy |
| Confidence guard | spark-rag-guardrail |
| Query routing | semantic-router |
| PPO + GAE | Schulman et al. |
| Embeddings | nomic-embed-text |
| Model | Qwen3.5:4B (Alibaba) |
| Inference | Ollama (Vulkan, llamacpp) |
| RL baselines | stable-baselines3 |
| Analysis | DuckDB |
| Verification | sympy |
| Decision logging | Independent |
| Self-documenting entry point (index.md + list_notes) | Fivetran Agents Schema (AGENTS.ROOT) |

---

## Skills Demonstrated

- RAG pipeline design (chunking, embedding, retrieval, confidence guarding)
- Agent architecture (ReAct, tool calling, routing, self-correction, decision logging)
- Reinforcement learning (PPO, A2C, REINFORCE, DQN, Q-learning, SAC)
- Local LLM inference (Ollama, Vulkan, model selection, benchmarking)
- Memory systems (rolling summary, session store, cross-session retrieval)
- System design under hardware constraints
- Testing (integration, unit, regression, 20-turn memory test, quality gate with specific value checks)
- DuckDB for experiment analysis
- Documentation (dissertation, design logic, changelog)

---

## Quick Start

    z3po      # Boot: Ollama + FastAPI + health checks, opens browser
    z3poff    # Shutdown

---

## Full Record

- [README_FULL.md](README_FULL.md) - every experiment, every debugging log, every number
- [DISSERTATION.md](DISSERTATION.md) - the narrative arc, Nov 11 to Jan 1
- [stuff2do.md](stuff2do.md) - every task, every date, every commit

---

_One box. One agent. No cloud. No subscription. Just code and silicon._
