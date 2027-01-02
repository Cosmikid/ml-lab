# The Z3PO Dissertation

_2026-11-11 → 2027-01-01. One box. One agent. No cloud. Just code and silicon._

---

## The Claim

A single person, on a single AMD Rembrandt mini PC, with no cloud dependencies, can build a **private, self-improving agent** that knows their work, remembers across sessions, corrects itself, makes decisions, and reaches outward for peer-reviewed sources when the vault is insufficient. The architecture is done. Model escalation is now a routing problem, not a design problem — a random forest picks the right engine per query, and a new model is a new row, not a new architecture.

---

## The Constraints

| Design Constraint | Architectural Response |
|-------------------|----------------------|
| AMD Ryzen 7 6800U, Radeon 680M (gfx1035, 16 CUs, no dedicated VRAM) | 4B model (3.1 GB) is the only interactive size. 9B/14B
run 100% GPU but hit the compute ceiling. Vulkan unlocked 12x speedup (0.7 to 11.4 tok/s, Mesa/RADV upgrade Dec 25). |
| 18 GB system RAM (shared with iGPU) | Fits 4B comfortably. 9B (5.6 GB) and 14B (9.7 GB) fit in memory but cannot run fast enough for interactive use. |
| No cloud, no subscription, no API keys | Every component is local: Ollama, ChromaDB, FastAPI, PyTorch. One box. One process. No external dependency. |
| 4B model (limited reasoning depth) | The architecture compensates: confidence guard (so the model answers from its own weights when the vault is irrelevant), verify tool (Python checks the model math), decision logging (the vault is the persistent memory, not the context window), router (picks the right path per query). |

These are not limitations to apologize for. They are the design parameters. Every module exists because of one of these four constraints.

**Threat model (Dec 28):** Local-first = no network attack surface. BridgeHammer (Wang, Roy, Fei, 2026, arXiv:2611.34684) demonstrates a Rowhammer-based DNN backdoor on CPU-iGPU shared DRAM (88.9% ASR, Intel SoC, OpenVINO). The attack requires local code execution — it is not a network vector. Z3PO's single-box architecture eliminates the network surface entirely. The remaining attack surface is the OS + Mesa/RADV driver stack, updated via standard distro channels. The privacy claim is not "no attack is possible" — it is "the attack surface is the same as any local desktop, not a cloud provider's."


---

## The Architecture (14 Modules)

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
| 10d | Confidence Guard | guard.py: number-grounding check. Catches parametric override post-hoc. | ✅ |
| 10e | Model Router | Random forest (router.pkl): 4B vs R1 8B. 10 features, 665 samples. | ✅ |
| 10f | Topic Filter | 6-topic pre-retrieval narrowing. 703→~120 candidates before vector search. | ✅ |
| 10g | Self-Quiz | 4B generates questions from random notes, answers via RAG, checks comprehension. 15/15. | ✅ |
| 10h | Disambiguation Guard | If quiz answer contradicts note's TL;DR, auto-appends clarification + re-embeds. | ✅ |
| 10i | Distance Trend | Logs top-1 distance per topic per query. Weekly digest flags drift >0.05. | ✅ |

The RL curriculum is not just study material. It is the **operating manual** for how the agent thinks:

- Bandits → the confidence guard (explore/exploit)
- MDPs → state transitions (context between turns)
- Policy gradients → the agent optimizes its own behavior over time

---

## The Key Discoveries

### 1. The Silicon Was There All Along (Dec 13)

Ollama 0.40.22 added Vulkan support for gfx1035. The Radeon 680M went from 0.7 tok/s (CPU) to **8.5 tok/s** (100% GPU). A 12× speedup from a version bump. (Mesa/RADV driver upgrade Dec 25 later added +34% → 11.4 tok/s.) The architecture didn't change. The model didn't change. The silicon was there. The software hadn't caught up.

**Independent validation (Dec 28):** Meganeura (Malyshau, 2026, arXiv:2608.01563) confirms the same pattern on the Radeon 780M (RDNA 3, 20 CUs) — one generation newer than Z3PO's 680M (RDNA 2, 16 CUs). Vulkan on AMD APU iGPU reaches near-parity with ROCm PyTorch for transformer workloads. Z3PO's 11.4 tok/s on the older, weaker 680M is the harder proof.

### 2. The iGPU Compute Ceiling is the Real Constraint (Dec 15)

All three models (4B, 9B, 14B) run **100% GPU** via Vulkan on gfx1035. Confirmed via `ollama ps`. The constraint is not memory, not runner, not Vulkan support. It is the 16-CU iGPU compute ceiling. 4B (3.1 GB) = 11.4 tok/s (interactive). 9B (5.6 GB) = 0.2 tok/s (39s). 14B (9.7 GB) = 0.1 tok/s (60s). The model size, not the software, determines usability.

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

`verify.py` checks the model's math claims symbolically (sympy) and its vault facts against a known-correct dict. If the model says "Bellman delta = 1.76e-07" but the vault says "converged," the verify tool flags the mismatch before the answer reaches the user. It is the first line of defense; the confidence guard (Key Discovery 12) is the second.

### 10. 14B Ignores Retrieved Context (Dec 20)

FLIP eval: 4B = 4/5, 14B = 0/5. In 4 of 5 cases, the 14B model read the correct mutated value in the retrieved chunk and answered with the old value from its own weights. The OBSERVE step shows the mutated text; the THOUGHT step overrides it. Larger models have stronger parametric priors that override retrieved context. For RAG, the model should be a deferential reader, not a confident writer. 4B is the better RAG model because it follows context. This is the opposite of the obvious assumption, and it is the strongest argument in the project for why the architecture is done and the model is not the missing piece.



---

## The Numbers

| Metric | Value |
|--------|-------|
| Notes in vault | 83 |
| ChromaDB chunks | 529 |
| RL experiment scripts | 31 |
| Test questions passing | 17/18 |
| Open Book (general knowledge) | 5/5 correct |
| 20-turn memory test | Pass (with Module 10) |
| 4B inference speed | ~11.4 tok/s (Vulkan, 100% GPU) |
| 9B inference speed | ~39s (100% GPU, iGPU compute ceiling) |
| 14B inference speed | ~60s (100% GPU, iGPU compute ceiling) |
| R1 8B inference speed | ~9 tok/s (~76s per response, 100% GPU, direct synthesis only) |
| ChromaDB retrieval | 77–155ms |
| Total RAG (4B) | ~10s |
| Total agent /ask (4B) | ~15–25s (ReAct, 6–8 steps) |
| Total /quick (4B) | ~8–12s (one call) |
| Total lookup (4B) | ~6.5s (pre-retrieved, temp=0, no ReAct) |
| Vault health score | 95/100 (2 non-issues) |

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
| **Vulkan GPU unlocked (Dec 13)** | **0.7 → 11.4 tok/s. The 10× unlock changes everything downstream** |
| **Module 10 built (Dec 15)** | **Decisions survive summarization. The memory gap is closed** |
| **Module 10b built (Dec 15)** | **The system prompt is the only permanent context. Pinned facts exploit that guarantee.** |
| **Reranker live (Dec 19)** | **16-point separation gap. 62ms CPU. The ranking problem is solved.** |
| **Perturbation eval (Dec 19-21)** | **30/30 (±1 variance) + 12/12 FLIP. RAG is grounded, not memorized.** |
| **R1 8B + Random Forest Router (Dec 21)** | **Two models, learned routing. 4B handles 80% in 7s, R1 handles 20% in ~76s (direct synthesis). The architecture now supports model escalation without redesign.** |
| **V1.0 public (Dec 21)** | **MIT licensed, tagged, pushed. The architecture is done and the door is open.** |
| **V1.1 (Dec 22)** | **3 stable failures fixed. Cost-aware router: 23.6s expected latency. The system gets faster without getting dumber.** |
| **Mesa/RADV driver upgrade (Dec 25)** | **8.5 → 11.4 tok/s (+34%). Same pattern as Vulkan unlock: silicon was there, software hadn't caught up.** |
| **R1 tool calling broken (Dec 25)** | **deepseek-r1:8b has no tool-call tokens in its chat template. Ollama 0.40.26 exposed it. Fix: direct-synthesis path (pre-retrieved context, no ReAct, think=False). 169s → 76s.** |
| **Chunk size experiment (Dec 26)** | **400=25, 600=26, 800=26, 1000=25. 600 is the sweet spot. Item 8 closed.** |
| **Automation suite (Dec 28)** | **8/8 parked items built and live. The vault now grows, embeds, commits, and reports itself. One box, zero maintenance.** |
| **V1.1 lock-in (Dec 27)** | **29/30 (±1 variance), 0 guard flags (540 samples), 4-path router, add_to_vault (5th tool), test_correction 2/2.** |
| **Lookup path (Dec 27)** | **76% of a vault lookup was the model "deciding" to call rag_search. 4th routing path skips ReAct. 21.6s → 6.5s (3.3× speedup).** |
| **Temperature=0 + Guard Fixer (Dec 27)** | **Perturbation variance ±4 → ±1. Guard returns correction_hint naming the specific ungrounded number. 0 flags across 540 samples.** |
| **Pin experiment + 30/30 (Dec 31)** | **Tried pinning "rolling summary" to fix FLIP "summarize." Pin v1 broke HOLD → 28/30. Pin v2 broke both → 26/30. Removed. 30/30 without pin. 4B parametric ceiling confirmed (arXiv 2603.11513).** |
| **Router fix + correction override (Jan 1)** | **Vault+reasoning → ReAct (not R1). Correction pattern forces vault path. Last known bug closed.** |
| **Vault health score (Jan 1)** | **One number at boot. 95/100. Orphans, broken links, missing TL;DRs, sci-notation, stale notes. Catches vault drift before it becomes a retrieval failure.** |
| **Word-boundary routing fix (Jan 1)** | **"Capital" contains "api." Substring matching was silently misrouting general queries to vault for 6 weeks. Two lines of regex.** |
| **Auto-perturbation + z3po-stats + gap detection + self-directed watcher + auto-sync (Jan 1)** | **5 more modules. The system tests itself, reports itself, and reads papers about its own failures overnight. 13 items in one session.** |
| **Topic filter + self-quiz + disambiguation guard + immune memory (Jan 1, Session 2)** | **14 items. The system classifies its own notes, quizzes itself, diagnoses its own failures, patches its own vault, and turns every correction into a permanent test. The self-improvement loop is closed.** |


---

## The Automation Session (Dec 28)

The architecture was done. The next question was: does it maintain itself?

Eight automation modules, built and tested in one morning:

| Module | What it does |
|--------|-------------|
| Session resumption | Boot prints "Here's where we left off" (last decisions, corrections, session summary) |
| Thermal watchdog | Polls GPU temp every 30s. Warns at 85°C, pauses inference at 90°C, resumes at 70°C |
| Auto-embed | Watches `notes/` for changes, debounces 30s, re-embeds + commits. No manual `book` needed |
| Auto-retrain router | Checks routing_log.csv at boot. Retrains `router.pkl` at 750 samples. Self-scaling |
| Weekly digest | Sunday boot: new notes, corrections, decisions, routing stats. Writes to `notes/Weekly.md` |
| Performance alert | Sunday boot: runs speed_test, flags >10% tok/s drop vs baseline. Catches driver regressions |
| Auto-extend vault | If `search_papers` hits the same topic 3+ times, creates a TL;DR stub note |
| Nightly arXiv watcher | Cron at 2 AM: checks 3 topics, adds new papers as TL;DR notes. First harvest: 9 notes |

The loop: arXiv watcher and `search_papers` create notes → auto-embed detects them → re-embeds into ChromaDB → commits. Weekly digest reports what happened. Thermal watchdog protects the hardware. Performance alert catches the next Mesa/RADV regression before you notice.

The vault is now self-maintaining. You show up, it's already grown.

### Session 2 Additions (Jan 1)

Four more modules built alongside the topic filter:

| Module | What it does |
|--------|-------------|
| Self-quiz | Sunday boot: 4B generates 3 questions from 5 random notes, answers via full RAG, checks comprehension. 15/15 baseline. |
| Disambiguation guard | If quiz answer contradicts note's TL;DR, auto-appends clarification + re-embeds. Vault patches itself. |
| Distance trend | Every retrieval logs top-1 distance per topic. Weekly digest flags any bucket that drifted >0.05 from 2-week baseline. |
| Smart rollback | Reads failure_diagnosis.csv before reverting. Only reverts vault on retrieval_miss. Skips on generation_error. |

The loop is now: quiz → fail → diagnose → disambiguate → re-embed → quiz passes next time. No human in the loop.

## What's Left

| Item | Why it's parked |
|------|----------------|
| 9B/14B as "ask" model | **Confirmed not the fix (Dec 20).** 14B = 0/5 FLIP. Parametric priors override retrieved context. 4B is the correct RAG model. |
| ~~Reranking (cross-encoder)~~ | **Done (Dec 19).** ms-marco-MiniLM-L6-v2, 62ms CPU. |
| ~~Perturbation eval (FLIP/HOLD/TRANSFER)~~ | **Done (Dec 19-31).** 30/30 (±1 variance) + 12/12 FLIP. "Summarize" FLIP = 4B parametric ceiling (pin tried, net negative, closed Dec 31). |
| R1 8B in ReAct loop | **Confirmed not possible (Dec 25).** No tool-call tokens in chat template. Direct-synthesis path is the fix. ReAct is 4B-only. |
| DQN transfer bug | **Closed (Jan 1).** Vault+reasoning queries now route to ReAct, not R1 direct synthesis. |
| Hybrid BM25 + vector search | **Parked.** ~1 hr. Biggest retrieval quality jump available. Do when perturbation drops below 29/30 consistently. |


---

## The Honest Framing

You are not building a general-purpose reasoning engine. You are building a **specialist that knows your work** and gets better every week. The architecture is done. The model is the only missing piece, and it is a waiting game (gfx1035) or a RAM game (14B quantized). Everything else — the vault, the guard, the memory, the correction loop, the decision logger — is already built and already working.

That is not a consolation. That is the hard part being over.

The contribution is not the model. It is the architecture that makes a 4B on a 16-CU iGPU a working private agent that gets better every conversation. That is not in any paper. That is not what anyone else has done on that hardware. The proof is in the test scripts, the 0 guard flags, and the vault that writes its own notes.

---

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

## Key Discovery 11: 4B RAG Variance

Identical queries, identical vault, identical model produce different answers across runs.
Measured variance: ±4/30 on the 30-pair perturbation eval over 5 consecutive runs
(21, 25, 25, 21, 25). FLIP oscillates 3-4/5. Quality oscillates 15-17/18.

Stable failures (every run): 8.5, summarize _(pre-Mesa; "11.4" replaced "8.5" after Dec 25)_ — parametric-override class.
0.50 and 39 were fixed by the module-retry mechanism (Dec 21): the model now retries
without a module filter when it says 'not found,' and finds the correct chunk.

Unstable failures (flip between runs): "2 minutes" vs "2m 30s", "0.0079", "overestimation",
"compress" vs "summarize", FLIP 5 ("n_bins=5" vs "5 bins").

**Implication:** A single eval run is not a reliable signal. Report as range, not point estimate.
The confidence guard is the mitigation: it doesn't fix the model, it catches the variance
post-hoc and flags for retry.

## Key Discovery 12: The Confidence Guard Catches Parametric Override Post-Hoc

The guard (guard.py) is a rule-based number-grounding check. After the model produces a
final answer, it extracts all numeric values from the answer and checks whether they appear
in the retrieved context. If fewer than 50% of the answer's numbers are grounded in the
context, it flags the answer as low-confidence.

This directly addresses the parametric-override finding (Key Discovery 10): the model
substitutes its parametric memory for the retrieved value. The guard doesn't prevent the
substitution — it detects it after the fact.

**Wired into react_agent.py:** context_parts accumulator collects all rag_search results
during the ReAct loop. After the final answer is produced, guard_check() runs against the
full accumulated context. Prints [GUARD OK] or [GUARD FLAG] with confidence score and reason.

**Known blind spot:** The guard catches wrong numbers. It does NOT catch "I cannot find
information" when the answer exists in the vault under a different module. That's a
retrieval routing problem (module filter too restrictive), not a confidence problem.

## Key Discovery 13: The Router Scales Without Changing the Model (Dec 21)

A 10-feature random forest (100 trees, depth 4, 701+ training samples (582 4B / 83 R1)) routes each query
to either 4B (7s) or R1 8B (~76s, direct synthesis only). Features: word count, vault keyword presence,
reasoning words ("why", "explain", "prove"), comparison words ("vs", "difference"),
number presence, query length.

**Why this matters:** The parametric-override finding (Key Discovery 10) and the 14B
failure (0/5 FLIP) proved that bigger models are worse at RAG. But they're better at
reasoning. The router lets you use each model where it's strong: 4B reads retrieved
context faithfully, R1 handles multi-step causal reasoning. The architecture now
supports model escalation without redesign — a new model is a new row in the router,
not a new architecture.

**Verified:** "What is the 4B inference speed?" → 4B. "Difference between ReAct and
PocketFlow?" → R1. "Why does SAC use twin Q-networks?" → R1.

## Key Discovery 14: Cost-Aware Router Minimizes Expected Latency (Dec 22)

The router's objective is expected latency, not just accuracy:

min p·76 + (1−p)·7  s.t. accuracy ≥ 0.85

At 665 samples (582 real 4B + 83 real R1, weighted 0.3×), the cost-aware retrain produces: 28% R1 split, 23.6s expected latency (vs 7.0s 4B-only, 76.0s R1-only). The router biases toward the cheaper model and only escalates when query features match reasoning patterns. Synthetic samples are down-weighted so real usage data dominates as it accumulates.

## Key Discovery 15: R1 8B Has No Tool Calling (Dec 25)

`deepseek-r1:8b` (the distill) has no tool-call tokens in its chat template. It ignores the `tools` parameter entirely — no `tool_calls` array in the response, ever. The 0.40.22 parser was lenient enough to catch malformed output by accident; 0.40.26's stricter parser exposed the absence.

**The fix:** R1 gets a direct-synthesis path. The agent retrieves chunks first (ChromaDB + reranker), injects them into the system prompt, and calls R1 with `tools=None, think=False`. No ReAct loop, no tool calling, no 150s timeouts. 169s (think=True) → 76s (think=False).

**Why this matters:** The router now has two dimensions — model AND path. 4B gets ReAct (it can call tools). R1 gets direct synthesis (it can't). A new model added to the router needs a path assignment, not just a model name. This is the second instance of "new model = new row, not new architecture."

**Interview framing:** "The distill models in the Ollama registry ship without tool-call templates. The official 671B model has one; the 8B distill doesn't. This is not documented in the Ollama release notes or the model card. It's only visible by sending a tools parameter and observing the response has no tool_calls field."

## Key Discovery 16: Temperature=0 Tightens RAG Variance (Dec 27)

Setting temperature=0 on the final-answer step (and R1 direct-synthesis path) reduced perturbation variance from ±4 to ±1 across 5 consecutive runs. The model was sampling different phrasings of the same grounded answer; at temperature=0 it picks the highest-probability token sequence, which is the one that matches the vault text. Cost: zero. The vault is the source of truth — there is no benefit to sampling diversity on a retrieval-grounded answer.

**Combined with TL;DR lines** (one-line anchors at the top of each note), the model grounds on the key value in step 1 instead of searching for it across 3-4 chunks. This is why the "11.4" FLIP and "summarize" HOLD failures became unstable (flip between runs) instead of stable (fail every run).

**Guard fixer:** The confidence guard now returns a correction_hint when it flags an answer. The hint names the specific ungrounded number and lists the correct values from context. Injected into the retry prompt, it converts "answer only from context" (generic) into "you said 8.5 but context says 11.4" (specific). Result: 0 guard flags across 540 real routing samples.

## V1.0 Test Lock-in (Dec 21)

| Test | V1.0 Score |
|------|------------|
| FLIP | 3-4/5 |
| Perturbation | 26/30 (±4 variance) |
| Quality | 17/18 |
| Memory | PASS (3-4/4 facts, cross-session) |

## V1.1 Test Lock-in (Dec 27)

| Test | V1.0 | V1.1 |
|------|------|------|
| Perturbation | 26/30 (±4) | **29/30 (±1)** |
| Guard | Regular flags | **0 / 540 samples** |
| FLIP | 3-4/5 | 3-4/5 |
| Quality | 17/18 | 17/18 |
| Memory | PASS | PASS |
| Tools | 3 | **6** (+search_papers, +add_to_vault, +update_note) |

## Key Discovery 19: The Lookup Path Eliminates the ReAct Tax (Dec 27)


## Key Discovery 25: The Self-Quiz Catches Comprehension Gaps Invisible to Perturbation (Jan 1)

Perturbation tests whether the system can *find* the right chunk. Self-quiz tests whether it can *use* the right chunk. The Jasmin case: the model retrieved the correct note but answered "Java bytecode compiler" (its parametric prior) instead of "verified compiler → constant-time assembly" (the vault's meaning). No perturbation test would catch this — the retrieval was correct, the generation was wrong.

The disambiguation guard closes the loop: if the quiz answer contradicts the note's TL;DR, it auto-appends a `> ⚠ Disambiguation:` line to the note and re-embeds. Next quiz run, the question passes. The system patched its own comprehension gap without human intervention. 14/15 → 15/15 in one cycle.

## Key Discovery 26: Corrections Are Immune Memory (Jan 1)

Every correction that fires `update_note` now auto-generates a permanent perturbation test case. The test suite grows organically from real failures instead of being manually curated. The system remembers its own mistakes forever — a corrected value can never silently regress without triggering a test failure.

Combined with self-diagnosis and smart rollback, the failure loop is: correction → test generated → Sunday eval runs it → if it fails, diagnosis classifies the cause → rollback only fires on retrieval errors, not generation errors. The system doesn't just remember what it got wrong — it knows *why* it got wrong, and only reverts when reverting would actually help.

## V1.3 Test Lock-in (Dec 28)

| Test | V1.0 | V1.1 | V1.3 |
|------|------|------|------|
| Perturbation | 26/30 (±4) | 29/30 (±1) | **30/30 (±1)** |
| Guard | Regular flags | 0 / 540 | **0 / 540** |
| FLIP | 3-4/5 | 3-4/5 | **11/12 (±1)** |
| Quality | 17/18 | 17/18 | 17/18 |
| Memory | PASS | PASS | PASS |
| Correction (integration) | — | 2/2 | **2/2** |
| Tools | 3 | 6 | **6** |
| Router paths | 2 | 4 | **4** |
| Automation | — | — | **8 modules live** |

## V1.4 Test Lock-in (Jan 1)

| Test | V1.3 | V1.4 |
|------|------|------|
| Perturbation | 30/30 (±1) | **29/30 (±1)** |
| Self-quiz | — | **15/15** |
| Guard | 0 / 540 | **0 / 540** |
| FLIP | 11/12 (±1) | **12/12** |
| Quality | 17/18 | 17/18 |
| Memory | PASS | PASS |
| Correction (integration) | 2/2 | **2/2** + auto-test gen |
| Tools | 6 | **6** |
| Router paths | 4 | **4** (RF, 701+ samples) |
| Topics | — | **6** |
| Automation | 8 modules | **12+ modules** |
| Self-diagnosis | — | **retrieval vs generation** |
| Smart rollback | Blind revert | **Diagnosis-aware** |
| Notes | 77 | **83** |
Latency breakdown revealed that 76% of a simple vault lookup (21.6s total) was spent in step 1 — the model "deciding" to call rag_search. The actual answer took 3.7s. Retrieval was 1.5s. The fix: a 4th routing path (lookup) that skips ReAct entirely for short vault queries (≤10 words, no reasoning words, no paper keywords). Pre-retrieved context injected into a single 4B call. Result: 21.6s → 6.5s (3.3x speedup) on the most common query type.

**The 4-path router:**

| Path | Trigger | Model | Latency |
|------|---------|-------|---------|
| general | No vault keywords | 4B, no retrieval | ~5s |
| lookup | Vault keyword, ≤10 words, no reasoning, no paper | 4B, pre-retrieved, temp=0 | **~8-12s** |
| vault | Vault keyword, >10 words, no reasoning | 4B, full ReAct | ~15-25s |
| reasoning | Reasoning words (why, explain, compare) | R1 8B, pre-retrieved | ~76s |

## Key Discovery 20: The Vault Is Not a Closed System (Dec 27)

add_to_vault (5th tool, 30 lines) takes an arXiv ID, fetches metadata via the arXiv API, writes a formatted note to notes/, adds it to index.md, and re-embeds. The model calls it when the user says "y" to the "Save to vault? [y/n]" prompt that follows any search_papers result. The vault grows itself: find a paper → save it → re-embed → permanent. First paper added: Attention_Is_All_You_Need.md (Vaswani et al., 2017).

**Known limitation:** The 4B model skips search_papers when it has partial parametric knowledge of the topic (e.g. "GAE" → answers from weights instead of calling the tool). Same parametric-override failure mode as Key Discovery 10, applied to tool calling. Fix: put known citations in the TL;DR (what you do for every vault note).

## Key Discovery 21: Module 9 Is Proven, Not Just Asserted (Dec 27)

test_correction.py: a 3-turn script that asks a question, logs a correction to Corrections.md, re-embeds, re-asks, and verifies the new answer contains the corrected value. 2/2 PASS. This is the difference between "5/5 regex detection tests passing" (unit test) and "the model changed its answer after a correction" (integration test). The self-correction loop is now proven end-to-end.

**The full loop:**

```
Turn 1: "What was the A2C wall time?" → "3 minutes" (wrong)
Turn 2: "No, that's wrong. It was actually 48 seconds." → logged to Corrections.md, re-embedded
Turn 3: "What was the A2C wall time?" → "48 seconds" (correct)

**Live /ask proof (Jan 1):** Correction pattern override forces vault path (ReAct) when CORRECTION_PATTERNS matches. Model accessed a2c_cartpole.md via tool call, confirmed value already correct, reported no update needed. The decision-to-skip-update is itself the proof — the agent reads the note, evaluates, and acts.
```

## Dec 21 Session: V1.0 Lock-in (original)

**Bugs fixed:**
- 3 runtime: literal "EOF" in dqn_cartpole.py, unreachable return in react_agent.py,
  undefined `query` + broken rerank logic in retrieve.py format_context()
- 25 ruff auto-fixes (unused imports, trailing whitespace, f-strings without placeholders)
- perturb.py: replace(old, new) without count (was first-occurrence-only), .flipbak
  backup/restore (was blind reverse-replace that corrupted legitimate values)
- a2c_cartpole.md: split "File 2" concept section out (was causing cross-note conflation
  in FLIP eval)

**V1.0 Test Lock-in:**

| Test | Score | Notes |
|------|-------|-------|
| FLIP | 3-4/5 | FLIP 3 (converged→diverged) = parametric override. FLIP 5 = variance. |
| Perturbation | 26/30 | ±4 run-to-run variance. Module retry fixed 0.50 and 39. |
| Quality | 17/18 | 3e-4 = known 4B limitation |
| Memory | PASS | 3-4/4 facts, cross-session OK |

**Architecture added:**
- guard.py: rule-based number-grounding confidence check
- Wired into react_agent.py: context accumulation + post-answer guard check

**Next:** Log routing decisions to CSV for RF retraining. Retrain router.pkl at 100+ samples.
Run full 30-pair eval with router active (measure 4B-only vs routed).


## Key Discovery 22: The Guard Is the Router's Reward Function (Dec 28)

The guard flag is a free, labeled training sample for the router. Before: logged to routing_log.csv but unweighted during retrain. After: 3x sample_weight on guard-flagged rows in rf.fit(). The router learns from confirmed errors at 3x the rate of normal samples. The loop is closed: query → route → answer → guard check → FLAG → weighted retrain → sharper router. No new architecture. One line in retrain_router.py.

### Bounded Self-Reference

The system is self-referential in four ways: it routes itself, weights its own failures, logs its own
decisions, retrains its own router, and corrects its own answers. Each loop
is bounded by construction — the router is a 100-tree random forest (not a
neural net with a drifting objective), the guard is a regex + number check,
the correction is a file append, and the ReAct loop has a hard MAX_STEPS
ceiling. No component has an unbounded optimization target.

The "monster" framing undersells the actual design. The real risk would be
a routing loop or a retrain with no backup. Both are covered: `.pkl.bak`
before every retrain, `MAX_STEPS` on every ReAct run, the guard flagging
post-hoc. It's a well-behaved Swiss Army knife, not a golem. The system
improves because the user corrects it, not because it optimizes itself.
That distinction is the whole design.
EOF   

## Key Discovery 23: The Vault IS the Weight Update (Jan 1)

In standard ML, learning = weight update. The model's parameters change; the dataset doesn't. Z3PO inverts this: the 4B's weights are frozen (never fine-tuned, never LoRA'd, never touched). What changes is what the model *reads*. Every correction, every decision, every new paper added via `add_to_vault` is a targeted edit to 83 markdown files. The model doesn't learn. The vault learns. The model just reads the vault more carefully.

**Why this matters:** The obvious assumption is "the model needs to be updated." Fine-tune, LoRA, RLHF. All of those require GPU compute, training loops, and a dataset. None of them are possible on a 16-CU iGPU with 18 GB shared RAM. The vault-as-weight-update framing is not a metaphor — it is the only learning mechanism that fits the hardware constraint. And it works: 2/2 integration test, 0 guard flags across 540 samples, 30/30 perturbation.

**The mapping is not decorative. It predicts behavior:**

| Standard ML Concept | Z3PO Equivalent | Why the mapping holds |
|---|---|---|
| Weight update (SGD step) | `update_note()` / `auto_log_correction()` | One targeted edit, not a full retrain |
| Learning rate | Chunk size (600 chars) | How much context one "step" can affect |
| Gradient | The user's correction ("no, that's wrong") | The error signal that drives the edit |
| Loss function | Guard flag (number not grounded in context) | Detects when the "weights" are wrong |
| Overfitting | A note so specific it only helps one query | FLIP eval catches this |
| Regularization | TL;DR lines (force generalization) | Prevents overfitting to one phrasing |
| Fine-tuning | Rewriting a vault note's TL;DR | Targeted, low-cost, reversible |
| Catastrophic forgetting | Rolling summary dropping decisions | Fixed by Module 10 (write to vault) |
| Experience replay | Re-embed after every correction | New value immediately retrievable |
| Inference | RAG retrieval + 4B synthesis | The frozen model reads the updated vault |
| Training data | The 83 notes (curated, git-versioned) | Not a dataset — a knowledge base with provenance |

**What it does NOT do:** It does not change the model's priors. The 4B still thinks `1.76e-07` is `0.00000`. It still hedges on output format during thinking mode. It still garbles "X is A, not B" into "A is B." The vault cannot fix parametric behavior. It can only *override* it with retrieved context — and the confidence guard catches the cases where the override fails.

**The honest framing:** "I fine-tuned the vault, not the model. Every correction is a weight update. The learning rate is the chunk size. The loss function is the guard. I never touched the 4B's parameters — I changed what it reads. And on this hardware, that's the only option that works."   



## Key Discovery 24: Substring Routing Was Silently Misrouting Queries (Jan 1)

The router used `kw in q` — substring matching. "Capital" contains "api" (c-a-**p-i**-t-a-l). "Sacred" contains "sac". "Episodic" contains "episode". Every one of these was silently routing general-knowledge queries to the vault path, injecting irrelevant ML chunks into the context, and costing 6.5s of lookup latency on questions that should have been 5s general answers.

The bug was invisible because the 4B model was good enough to ignore irrelevant chunks (the confidence guard's Layer 2). The misrouting never produced a *wrong* answer — it just produced a *slower* one. The fix is `re.search(r"\b" + re.escape(kw) + r"\b", q)` — word boundaries. Two lines. Zero cost.

**Why it took 6 weeks to find:** The vault keyword list is 30+ entries. The overlap between English words and 3-letter ML acronyms (api, sac, gpu, ppo, ucb) is small but non-zero. You only notice when you ask a question that *should* be general and see it route to lookup. "What is the capital of Japan?" → `path: lookup` is the tell.

**The lesson:** Substring matching is a shortcut that works until it doesn't. Word boundaries are 10 characters of regex. The router is the first thing every query touches — a silent misroute there is a tax on every single interaction.
EOF   
