# Z3PO — Local-First AI Agent

_A private, self-improving AI agent built on a single AMD Rembrandt mini PC. No cloud. 10 modules. The default model is 4B. 9B/14B run on the same GPU but hit the iGPU compute ceiling. The architecture compensates. I identified four failure modes not documented anywhere and engineered specific fixes for each under a hardware constraint._

**Stack:** Python 3.14 · Ollama (Vulkan) · ChromaDB · FastAPI · PyTorch · DuckDB

| Lookup path | 21.6s (ReAct) | **6.5s** (direct synthesis) |
| Tools | 4 | **5** (+add_to_vault) |
| Correction eval | Not tested | **2/2 PASS** |
| Vault self-expansion | Manual | **Automatic** (add_to_vault) |
| Paper questions | No routing | **is_paper_question** → ReAct (has search_papers) |

---

## What It Does

| Capability | How |
|-----------|-----|
| Knows your work | RAG over 63 notes, 656 chunks, nomic-embed-text |
| Decides its own steps | ReAct loop, 5 tools (rag_search, list_notes, verify, search_papers, add_to_vault) |
| Routes queries | Random forest router (router.pkl): 4B for lookups, R1 8B for reasoning/comparisons |
| Remembers across sessions | Rolling summary + ChromaDB session store |
| Corrects itself | Regex detect, auto-log to Corrections.md, re-embed |
| Logs decisions | Regex detect, auto-log to Decisions.md, re-embed |
| Verifies math | Sympy + FACTS dict. Auto-verifies numeric answers. |

| Lookup path | 21.6s (ReAct) | **6.5s** (direct synthesis) |
| Tools | 4 | **5** (+add_to_vault) |
| Correction eval | Not tested | **2/2 PASS** |
| Vault self-expansion | Manual | **Automatic** (add_to_vault) |
| Paper questions | No routing | **is_paper_question** → ReAct (has search_papers) |

---


| Lookup path | 21.6s (ReAct) | **6.5s** (direct synthesis) |
| Tools | 4 | **5** (+add_to_vault) |
| Correction eval | Not tested | **2/2 PASS** |
| Vault self-expansion | Manual | **Automatic** (add_to_vault) |
| Paper questions | No routing | **is_paper_question** → ReAct (has search_papers) |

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

| Lookup path | 21.6s (ReAct) | **6.5s** (direct synthesis) |
| Tools | 4 | **5** (+add_to_vault) |
| Correction eval | Not tested | **2/2 PASS** |
| Vault self-expansion | Manual | **Automatic** (add_to_vault) |
| Paper questions | No routing | **is_paper_question** → ReAct (has search_papers) |

---

## Performance

| Metric | Value |
|--------|-------|
| 4B (qwen3.5:4b) | ~11.4 tok/s (Vulkan, 100% GPU, Mesa/RADV Dec 25) |
| 9B (qwen3.5:9b) | ~39s (100% GPU, iGPU compute ceiling) |
| 14B (qwen3:14b) | ~60s (100% GPU, iGPU compute ceiling) |
| R1 8B (deepseek-r1:8b) | ~9 tok/s (76s per response, 100% GPU, direct synthesis only) |
| 9B quality vs 4B | 14/18 vs 17/18. Model size is not the fix. |
| 4B RAG variance: ±4/30 run-to-run on identical vault. Single eval run is not a reliable signal. | Empirical discovery |
| Rule-based confidence guard (number-grounding check) catches parametric override post-hoc | Mechanism |
| Random forest model router: 424 real samples, 10 features, routes 4B vs R1 per query. New model = new row, not new architecture. | Mechanism |
| ChromaDB retrieval | 77-155 ms |
| /ask (ReAct, 6-8 steps) | ~15-25 s |
| /ask (lookup, direct synthesis) | **~6.5 s** |
| /quick (direct) | ~8-12 s |
| Context window | 256K |
| Hardware | Ryzen 7 6800U, Radeon 680M, 18 GB RAM |

| Lookup path | 21.6s (ReAct) | **6.5s** (direct synthesis) |
| Tools | 4 | **5** (+add_to_vault) |
| Correction eval | Not tested | **2/2 PASS** |
| Vault self-expansion | Manual | **Automatic** (add_to_vault) |
| Paper questions | No routing | **is_paper_question** → ReAct (has search_papers) |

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

| Lookup path | 21.6s (ReAct) | **6.5s** (direct synthesis) |
| Tools | 4 | **5** (+add_to_vault) |
| Correction eval | Not tested | **2/2 PASS** |
| Vault self-expansion | Manual | **Automatic** (add_to_vault) |
| Paper questions | No routing | **is_paper_question** → ReAct (has search_papers) |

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

| Lookup path | 21.6s (ReAct) | **6.5s** (direct synthesis) |
| Tools | 4 | **5** (+add_to_vault) |
| Correction eval | Not tested | **2/2 PASS** |
| Vault self-expansion | Manual | **Automatic** (add_to_vault) |
| Paper questions | No routing | **is_paper_question** → ReAct (has search_papers) |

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
| 4B + R1 8B, random forest routes per query | 4B for lookups (7s), R1 for reasoning (35s). New model = new row in router, not new architecture. |
| Local, not cloud | Privacy is architecture, not a feature. |

| Lookup path | 21.6s (ReAct) | **6.5s** (direct synthesis) |
| Tools | 4 | **5** (+add_to_vault) |
| Correction eval | Not tested | **2/2 PASS** |
| Vault self-expansion | Manual | **Automatic** (add_to_vault) |
| Paper questions | No routing | **is_paper_question** → ReAct (has search_papers) |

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
| Perturbation eval (FLIP/HOLD/TRANSFER) | 28/30 (±1 variance) + 3-4/5 FLIP |



| Lookup path | 21.6s (ReAct) | **6.5s** (direct synthesis) |
| Tools | 4 | **5** (+add_to_vault) |
| Correction eval | Not tested | **2/2 PASS** |
| Vault self-expansion | Manual | **Automatic** (add_to_vault) |
| Paper questions | No routing | **is_paper_question** → ReAct (has search_papers) |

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

| Lookup path | 21.6s (ReAct) | **6.5s** (direct synthesis) |
| Tools | 4 | **5** (+add_to_vault) |
| Correction eval | Not tested | **2/2 PASS** |
| Vault self-expansion | Manual | **Automatic** (add_to_vault) |
| Paper questions | No routing | **is_paper_question** → ReAct (has search_papers) |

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

| Lookup path | 21.6s (ReAct) | **6.5s** (direct synthesis) |
| Tools | 4 | **5** (+add_to_vault) |
| Correction eval | Not tested | **2/2 PASS** |
| Vault self-expansion | Manual | **Automatic** (add_to_vault) |
| Paper questions | No routing | **is_paper_question** → ReAct (has search_papers) |

---

## Quick Start

    z3po      # Boot: Ollama + FastAPI + health checks, opens browser
    z3poff    # Shutdown

| Lookup path | 21.6s (ReAct) | **6.5s** (direct synthesis) |
| Tools | 4 | **5** (+add_to_vault) |
| Correction eval | Not tested | **2/2 PASS** |
| Vault self-expansion | Manual | **Automatic** (add_to_vault) |
| Paper questions | No routing | **is_paper_question** → ReAct (has search_papers) |

---

## Full Record

- [README_FULL.md](README_FULL.md) - every experiment, every debugging log, every number
- [DISSERTATION.md](DISSERTATION.md) - the narrative arc, Nov 11 to Dec 27
- [stuff2do.md](stuff2do.md) - every task, every date, every commit

| Lookup path | 21.6s (ReAct) | **6.5s** (direct synthesis) |
| Tools | 4 | **5** (+add_to_vault) |
| Correction eval | Not tested | **2/2 PASS** |
| Vault self-expansion | Manual | **Automatic** (add_to_vault) |
| Paper questions | No routing | **is_paper_question** → ReAct (has search_papers) |

---

_One box. One agent. No cloud. No subscription. Just code and silicon._
