# The Z3PO Dissertation

_2026-11-11 → 2026-12-20. One box. One agent. No cloud. Just code and silicon._

---

## The Claim

A single person, on a single AMD Rembrandt mini PC, with no cloud dependencies, can build a **private, self-improving agent** that knows their work, remembers across sessions, corrects itself, and makes decisions. The architecture is done. The model is the only missing piece, and it is a waiting game, not a design problem.

---

## The Constraints

| Design Constraint | Architectural Response |
|-------------------|----------------------|
| AMD Ryzen 7 6800U, Radeon 680M (gfx1035, 16 CUs, no dedicated VRAM) | 4B model (3.1 GB) is the only interactive size. 9B/14B
run 100% GPU but hit the compute ceiling. Vulkan unlocked 12x speedup (0.7 to 8.5 tok/s). |
| 18 GB system RAM (shared with iGPU) | Fits 4B comfortably. 9B (5.6 GB) and 14B (9.7 GB) fit in memory but cannot run fast enough for interactive use. |
| No cloud, no subscription, no API keys | Every component is local: Ollama, ChromaDB, FastAPI, PyTorch. One box. One process. No external dependency. |
| 4B model (limited reasoning depth) | The architecture compensates: confidence guard (so the model answers from its own weights when the vault is irrelevant), verify tool (Python checks the model math), decision logging (the vault is the persistent memory, not the context window), router (picks the right path per query). |

These are not limitations to apologize for. They are the design parameters. Every module exists because of one of these four constraints.

---

## The Architecture (10 Modules)

| # | Module | What it does | Status |
|---|--------|-------------|--------|
| 1 | Multi-Armed Bandits | Epsilon-greedy, UCB1, Thompson Sampling. The explore/exploit trade-off. | ✅ |
| 2 | MDPs | Bellman equations, value iteration, gridworld. States, transitions, discounting. | ✅ |
| 3 | Monte Carlo | Model-free, episode-based. Unbiased but high-variance. | ✅ |
| 4 | TD Learning | Q-learning, SARSA, bootstrapping. Mid-episode updates. | ✅ |
| 5 | Policy Gradients | REINFORCE, A2C, PPO. The policy is what gets optimized. | ✅ |
| 6 | PyTorch | Tensors, autograd, training loops. The implementation layer. | ✅ |
| 7 | LLM Agents | Tool calling, ReAct loop, PocketFlow graph. The agent decides its own steps. | ✅ |
| 8 | Memory | Rolling summary, ChromaDB session store, cross-session retrieval. | ✅ |
| 9 | Self-Correction | Detects "no, that's wrong" → logs to Corrections.md → re-embeds. | ✅ |
| 10 | Decision Logging | Detects constraints → logs to Decisions.md → re-embeds. Decisions survive summarization. | ✅ |
| 10c | Cross-Encoder Reranker | ms-marco-MiniLM-L6-v2 reranks top-5 chunks. 62ms CPU. Attacks ranking failure mode. | ✅ |
| 10b | Pinned Facts | detect_pin() + auto_log_pin() + Pinned.md. Always-injected constraints, structurally immune to summarization. | ✅ |

The RL curriculum is not just study material. It is the **operating manual** for how the agent thinks:

- Bandits → the confidence guard (explore/exploit)
- MDPs → state transitions (context between turns)
- Policy gradients → the agent optimizes its own behavior over time

---

## The Key Discoveries

### 1. The Silicon Was There All Along (Dec 13)

Ollama 0.40.22 added Vulkan support for gfx1035. The Radeon 680M went from 0.7 tok/s (CPU) to **8.5 tok/s** (100% GPU). A 12× speedup from a version bump. The architecture didn't change. The model didn't change. The silicon was there. The software hadn't caught up.

### 2. The iGPU Compute Ceiling is the Real Constraint (Dec 15)

All three models (4B, 9B, 14B) run **100% GPU** via Vulkan on gfx1035. Confirmed via `ollama ps`. The constraint is not memory, not runner, not Vulkan support. It is the 16-CU iGPU compute ceiling. 4B (3.1 GB) = 8.5 tok/s (interactive). 9B (5.6 GB) = 0.2 tok/s (39s). 14B (9.7 GB) = 0.1 tok/s (60s). The model size, not the software, determines usability.

### 3. 4B Cannot Handle Scientific Notation (Dec 15)

The model reads `1.76e-07` from a chunk and outputs `0.00000` or `0.9` (gamma). No amount of prompt engineering fixes this. The fix is to write the vault for the model's output vocabulary: "converged" instead of "1.76e-07". The exact value stays in the README for humans.

### 4. The Rolling Summary Eats Decisions (Dec 10, confirmed Dec 15)

The 20-turn test proved it twice. You plant 5 constraints in turns 5–15. The summary fires at turn 12–15. Compresses them into "user discussed Pi deployment." The specifics are gone. The vault never had them because they were never written to a note.

**The fix (Module 10):** `detect_decision()` + `auto_log_decision()` + `Decisions.md`. When the user states a constraint, it gets written to the vault and re-embedded. Retrieval finds it regardless of what the summary keeps. The memory gap is closed.

### 5. The Router Is the Biggest Perceived Quality Jump (Dec 15)

One function, 5 lines. If the query has a vault-specific word ("bellman", "ppo", "a2c"), it goes to the full ReAct loop. Otherwise, it goes to a direct Ollama call. The model picks its own engine per question. Simple questions are fast. Hard questions get the full treatment.

### 6. Cross-Encoder Reranking Solves the Ranking Problem (Dec 19)

ms-marco-MiniLM-L6-v2 reranks top-5 ChromaDB chunks in 62ms on CPU. Separation between relevant and irrelevant chunks: 4.75 vs -11.4 (16-point gap). ChromaDB cosine similarity gave 0.3–0.5 range where things got fuzzy. The reranker makes the distinction unambiguous. Cost: 0.4% of total query time.

### 7. Model Size Is Not the Fix (Dec 17)

9B (5.6 GB, 100% GPU) scored 14/18 on the quality test — identical to 4B's low end, at 2.3x the latency. The model that doesn't search (Q7, Q8) still doesn't search at 9B. The model that misreads tables (Q1) still misreads them. The bottleneck is retrieval ranking and table parsing, not parameter count.

### 8. The System Prompt Is the Only Permanent Context (Dec 15)

The rolling summary compresses, the context window evicts, the session store
retrieves on demand. The system prompt is the one part of the context that is
never summarized, compressed, or evicted. Pinned facts (Module 10b) exploit
that structural guarantee: identity, unit preferences, "never do X" rules live
in the system prompt, not in retrieval. They are present on every turn at a
fixed cost of ~50–100 tokens. No retrieval needed. No summarization risk.

### 9. The Verify Tool Is the Safety Net (Dec 14)

### 10. 14B Ignores Retrieved Context (Dec 20)

FLIP eval: 4B = 4/5, 14B = 0/5. In 4 of 5 cases, the 14B model read the correct mutated value in the retrieved chunk and answered with the old value from its own weights. The OBSERVE step shows the mutated text; the THOUGHT step overrides it. Larger models have stronger parametric priors that override retrieved context. For RAG, the model should be a deferential reader, not a confident writer. 4B is the better RAG model because it follows context. This is the opposite of the obvious assumption, and it is the strongest argument in the project for why the architecture is done and the model is not the missing piece.


The model proposes, Python disposes. `verify()` checks math claims against sympy and vault facts against a FACTS dict. 4B won't call it reliably (model-size limitation), so the app auto-verifies any answer containing a number in scientific notation. The architecture compensates for the model's weakness.

---

## The Numbers

| Metric | Value |
|--------|-------|
| Notes in vault | 58 |
| ChromaDB chunks | 351 |
| RL experiment scripts | 21 |
| Test questions passing | 17/18 |
| Open Book (general knowledge) | 5/5 correct |
| 20-turn memory test | Pass (with Module 10) |
| 4B inference speed | ~8.5 tok/s (Vulkan, 100% GPU) |
| 9B inference speed | ~39s (100% GPU, iGPU compute ceiling) |
| 14B inference speed | ~60s (100% GPU, iGPU compute ceiling) |
| ChromaDB retrieval | 77–158ms |
| Total RAG (4B) | ~10s |
| Total agent /ask (4B) | ~15–25s (ReAct, 6–8 steps) |
| Total /quick (4B) | ~8–12s (one call) |

---

## The Through-Line

| Phase | Lesson |
|-------|--------|
| Midnight City / Cardano | Privacy is architecture, not a feature |
| Z3PO spawned (Nov 11, 2026, 1:03 AM) | The agent is alive from the first moment |
| Cloudflare | Control the transport = control the data |
| LLM experimentation | Cloud models violate the privacy principle |
| Ollama + 680M | Local silicon is fast enough (when the software supports it) |
| Karpathy Wiki | Ground the agent in real knowledge |
| RAG Pipeline | Memory ≠ context window |
| Casino Theory → Greedy Agent | Intelligence is decision-making under uncertainty |
| RL Curriculum (6 modules) | The agent doesn't just know — it learns |
| A2C debugging (6 attempts) | The critic is a moving target |
| PPO (clipped surrogate) | The clip is the whole point |
| GPU issue (gfx1035) | The silicon is there. The software hasn't caught up |
| ReAct loop validated (Dec 7) | The agent decides its own steps |
| Module 8 built (Dec 7) | Memory is not the context window |
| Module 9 built (Dec 7) | An agent that corrects itself gets better |
| **Vulkan GPU unlocked (Dec 13)** | **0.7 → 8.5 tok/s. The 10× unlock changes everything downstream** |
| **Module 10 built (Dec 15)** | **Decisions survive summarization. The memory gap is closed** |
| **Module 10b built (Dec 15)** | **The system prompt is the only permanent context. Pinned facts exploit that guarantee.** |
| **Reranker live (Dec 19)** | **16-point separation gap. 62ms CPU. The ranking problem is solved.** |
| **Perturbation eval (Dec 19-20)** | **24/30 + 4/5. RAG is grounded, not memorized. One documented failure mode.** |

---

## What's Left

| Item | Why it's parked |
|------|----------------|
| 9B/14B as "ask" model | **Confirmed not the fix (Dec 20).** 14B = 0/5 FLIP. Parametric priors override retrieved context. 4B is the correct RAG model. |
| ~~Reranking (cross-encoder)~~ | **Done (Dec 19).** ms-marco-MiniLM-L6-v2, 62ms CPU. |
| ~~Perturbation eval (FLIP/HOLD/TRANSFER)~~ | **Done (Dec 19-20).** 24/30 + 4/5 confirmation. FLIP failure mode: bare numerics in config context. |
| Research.py (Brave Search → raw/*.md) | Not urgent. |

---

## The Honest Framing

You are not building a general-purpose reasoning engine. You are building a **specialist that knows your work** and gets better every week. The architecture is done. The model is the only missing piece, and it is a waiting game (gfx1035) or a RAM game (14B quantized). Everything else — the vault, the guard, the memory, the correction loop, the decision logger — is already built and already working.

That is not a consolation. That is the hard part being over.

---

_One box. One agent. No cloud. No subscription. Just code and silicon._


## Module 10b: Pinned Facts (Dec 15)

### Problem
Module 10 (Decision Logging) solves the problem of decisions being lost to summarization
by writing them to the vault and relying on retrieval. But some facts are not
retrieval-dependent — they are permanent constraints on behavior: identity, unit
preferences, "never do X" rules. These should be present in every prompt, not just
when retrieval happens to surface them.

### Design

| | Module 10 (Decisions) | Module 10b (Pinned) |
|---|---|---|
| Storage | Decisions.md → re-embed → ChromaDB | Pinned.md → read directly |
| Injection | Retrieved when relevant (RAG) | Always in system prompt |
| Survival | Survives summarization via retrieval | Structurally immune (never enters buffer) |
| Cost | 0 (retrieval is on-demand) | ~50–100 tokens per prompt |

### Implementation
- `detect_pin()` — regex match on: remember that, always, never, my name is, i prefer, i use, constraint:
- `auto_log_pin()` — appends to notes/Pinned.md (no re-embed needed)
- Short-circuit: pin statements return `{"answer": "Pinned: ..."}` immediately, no ReAct
- `react_agent.py` line 136: system prompt f-string reads Pinned.md and prepends it

### Key Insight
The system prompt is the only part of the context that never gets summarized,
compressed, or evicted. Pinned facts exploit that structural guarantee.
