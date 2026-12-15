# Z3PO — Local-First AI Agent

_A private, self-improving AI agent built on a single AMD Rembrandt mini PC. No cloud. 10 modules. The model is 4B — the architecture compensates._

**Stack:** Python 3.14 · Ollama (Vulkan) · ChromaDB · FastAPI · PyTorch · DuckDB

---

## What It Does

| Capability | How |
|-----------|-----|
| Knows your work | RAG over 49 notes, 323 chunks, nomic-embed-text |
| Decides its own steps | ReAct loop, 4 tools (rag_search, read_file, verify, list_notes) |
| Routes queries | Keyword heuristic: fast path or full agent loop |
| Remembers across sessions | Rolling summary + ChromaDB session store |
| Corrects itself | Regex detect, auto-log to Corrections.md, re-embed |
| Logs decisions | Regex detect, auto-log to Decisions.md, re-embed |
| Verifies math | Sympy + FACTS dict. Auto-verifies numeric answers. |

---

## Performance

| Metric | Value |
|--------|-------|
| 4B (qwen3.5:4b) | ~8.5 tok/s (Vulkan, 100% GPU) |
| 9B (qwen3.5:9b) | ~39s (CPU, llamacpp, no Vulkan) |
| 14B (qwen3:14b) | ~60s (CPU, ggml, no Vulkan) |
| ChromaDB retrieval | 77-155 ms |
| /ask (ReAct, 6-8 steps) | ~15-25 s |
| /quick (direct) | ~8-12 s |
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

---

## RL Experiments (CartPole)

| Algorithm | First 500 | Final Eval | Wall Time |
|-----------|-----------|------------|-----------|
| PPO (custom) | Ep 1100 | 500 x 5 | 2m 30s |
| A2C (SB3) | - | 500 x 5 | 48 s |
| A2C (custom) | Ep 1500 | Wobbly | ~3 min |
| REINFORCE | Ep 1000 | Wobbly | ~4 min |
| DQN (SB3) | - | ~160 steps | 200k timesteps |
| Tabular Q | - | Broken | 5000 episodes |

---

## Design Decisions

| Decision | Rationale |
|----------|-----------|
| RAG, not fine-tuning | Keeps general knowledge intact. One source of truth. |
| Confidence guard (cosine > 0.50) | Prevents irrelevant chunk injection. |
| Rolling summary, not sliding window | Compresses old turns. Preserves decisions. |
| ChromaDB, not a database | File-based, no server. 77-155 ms queries. |
| Regex, not LLM classifier | 0 ms vs ~5 s. The LLM is for synthesis, not detection. |
| ReAct, not fixed graph | 4B does better with free-form loops. |
| 4B for all paths | 9B/14B = CPU on gfx1035. Not interactive. |
| Local, not cloud | Privacy is architecture, not a feature. |
