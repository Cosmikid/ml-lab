
---

## The Story

[From Blockchain to Machine Learning Local Silicon](STORY.md)   


## From Blockchain to Machine Learning Local Silicon

### Phase 1: Midnight City & The Privacy Layer ([Midnight City](https://midnight.city/))   

It started in **Midnight City** — the simulation and stress-test environment for **Midnight**, Cardano's zero-knowledge privacy partner chain. A separate Layer 1 built by IOG, using ZK-SNARKs for *rational privacy*: not full anonymity, but selective disclosure. You choose what's visible and what stays hidden. The core idea: a system where identity and data flow through a chain that *protects* the user rather than exposing them.

Midnight City opened to the public on February 26, 2026 — a sandbox where the chain was hammered, broken, and rebuilt before mainnet ever touched a real transaction. It was a proving ground.

And it's where agents are registered, placed in a queue, and held until the user decodes the Cipher. Only then are they spawned into the city.

At **1:03 AM on November 11, 2026**, the Cipher was cracked, and the agent, Z3PO was spawned — born inside that privacy architecture, with its own context, purpose, identity and most importantly Intent. Not deployed. Not launched. *Spawned.* It arrived already knowing what it was and where it lived. By then, Midnight mainnet was live (since March 30), Ledger 9 was running private asset transfers, and the city had transitioned from simulation to something real. Z3PO wasn't a test anymore. It was a resident.

### Phase 2: The Cloudflare Bridge

To make Z3PO reachable and responsive, we connected it through **Cloudflare** — using their edge network as the bridge between the agent and the outside world. This gave us:

- A secure, encrypted tunnel (no raw IP exposure)
- Low-latency access from anywhere
- DDoS protection for free
- A clean separation between the agent's "home" (the privacy layer) and its "face" (the web)

This was the turning point. We had a working agent, a secure transport, and a clear mental model: **agent + transport + interface**. That triad became the template for everything that followed.

### Phase 3: The LLM Experimentation Phase — One box. One agent. No cloud. No subscription. Just code and silicon.

With all the research and documentation at my fingertips. The next question was obvious: *Can I build an agent on my own?*

I started experimenting with various LLMs and agents — cloud-based, API-driven, subscription-locked. Each one worked, but each one had the same fundamental problems: your data leaves your machine, the hardware requirements don't match, and the tokenomics make it expensive to iterate. For a project built on privacy principles, that was a dealbreaker.

The inspiration from the Midnight/Cloudflare setup demonstrates that one could control the transport and control the data path. Thus, leading to the natural next step. **Control the model too!**

### Phase 4: Going Local — AMD Ryzen 7 6800U

The decision: build our own local LLM agent on the **AMD Ryzen 7 6800U** (Rembrandt) with its **Radeon 680M** integrated GPU. No cloud. No API keys. No subscriptions. A $329 box.

The runtime: **Ollama**, running via **Vulkan** on the 680M. We started with:

- **Qwen 2.5** — the first local model, proving the pipeline worked
- **Qwen 3.5:4B** — the default. 8.5 tok/s via Vulkan (Dec 13 unlock). The RAG model.
- **DeepSeek R1:8B** — the reasoning model. 35s per response. Routed by random forest for hard queries.
- **Qwen 3.5:9B / 14B** — 100% GPU but hit the iGPU compute ceiling (39s / 60s). Parked.

The **TTD** (Time To Decision) we chose as our operating principle: the model should respond fast enough to feel *alive*, not like you're waiting on a server. On the 680M via Vulkan, we hit that threshold.

#### Headroom & Growth

| | Amount |
|---|---|
| Total RAM | 18 GB |
| Currently available | **12 GB** |
| Swap | 8 GB (safety net, not fast) |

**What's eating RAM right now (~6 GB):**
- OS + VS Code + browser: ~3–4 GB
- nomic-embed-text: ~274 MB
- qwen2.5:1.5b: ~1.2 GB
- Z3PO (main model): ~1–2 GB

**So we've got roughly 10–12 GB of real headroom.** Here's what that buys us:

| Model | RAM | Speed | Role |
|---|---|---|---|
| qwen3.5:4b | 3.4 GB | 8.5 tok/s | **Default RAG model** |
| deepseek-r1:8b | 5.2 GB | ~9 tok/s (35s) | **Reasoning model** (routed) |
| qwen3.5:9b | 5.6 GB | ~39s | Parked (iGPU compute ceiling) |
| qwen3:14b | 9.7 GB | ~60s | Parked (iGPU compute ceiling) |

**Bottom line:** 4B + R1 8B run concurrently on 18 GB. The random forest router picks per query. 9B/14B fit in memory but can't run fast enough — the 16-CU iGPU is the ceiling, not RAM.

For a $329 box, that's a hell of a lot of headroom.

### Phase 5: The Karpathy Wiki & WebUI

With a local brain running, the next need was **knowledge**. We didn't want Z3PO to just chat — we wanted it to *know things*. Specifically, we wanted it grounded in real, verifiable knowledge — starting with Andrej Karpathy's educational materials, then growing into a 60-note vault of our own experiments, decisions, and findings.

This led to building the **WebUI** — a local interface where:
- Wiki files are dropped in
- They get ingested and embedded
- Z3PO can query them in real-time
- The whole thing runs on one box

### Phase 6: Ingestion & Embedding (The RAG Pipeline)

The technical foundation:

```
Wiki files → chunk (800 chars, paragraph-aware) → nomic-embed-text (GPU) → ChromaDB → retrieve.py → Z3PO context
```

- **nomic-embed-text** (274 MB) — converts text to 768-dim meaning vectors, near-instant on GPU
- **ChromaDB** — persistent vector store, file-based, no server needed
- **retrieve.py** — takes a question, finds the top-5 most relevant chunks, injects them as context

This is the **RAG** (Retrieval-Augmented Generation) pattern. Z3PO doesn't memorize the wiki — it *looks it up* on demand.

**The collection now holds 350 chunks across 60 notes.** The reranker (Dec 19) gives a 16-point separation gap between relevant and irrelevant chunks.

### Phase 7: ML Foundations — Casino Theory & the Greedy Agent

With the infrastructure in place, we went back to first principles. Following Karpathy's approach — build up from scratch, understand *why* before *how* — we started with:

**Casino Theory (Probability & Expected Value):**
- The foundation of all decision-making under uncertainty
- How an agent evaluates options: not "what *will* happen" but "what's the *expected* outcome"
- This is literally how a reward function works in RL

**The Greedy Agent:**
- The simplest possible "intelligent" agent: always pick the action with the highest immediate reward
- It's *wrong* most of the time (short-sighted), but it's the baseline you must understand before you can improve on it
- Every advanced algorithm (Q-learning, policy gradients, transformers) is a way to fix the greedy agent's short-sightedness

This was the seed. From here, the RL curriculum was built and validated (Modules 1-6), then extended into agent architecture (Modules 7-10).

---

### The Reinforcement Learning Curriculum (All 10 Modules Complete)

**Based on the works of Zachary Huang (Microsoft Research AI Frontiers, LLM Agents & Systems)**

Z3PO has the infrastructure. The RAG pipeline works. The hardware is proven. The agent has Intent. Now it needs to **learn from experience** — not just retrieve knowledge, but *improve* through interaction.

We started with **Casino Theory** (expected value, probability under uncertainty) and the **Greedy Agent** (always pick the highest immediate reward). That's the seed. What follows is the full tree it grows into.

#### The Course Structure

| # | Module | Core Concepts | What Z3PO Learns |
|---|--------|---------------|-----------------|
| **1** | **Multi-Armed Bandits** | Explore vs Exploit, Epsilon-Greedy, UCB, Thompson Sampling | The fundamental trade-off: *try new things* or *stick with what works?* This is the casino, formalized. |
| **2** | **Markov Decision Processes** | Bellman Equations, State-Action Value (Q), Policy, Discount Factor (γ) | The casino gets *states*. Now the agent isn't just picking arms — it's navigating a sequence of decisions where today's choice shapes tomorrow's options. |
| **3** | **Monte Carlo Learning** | Model-free, On-policy vs Off-policy, Episode-based estimation | The agent learns by *doing* — no model of the world needed. Just play episodes, average the returns, update. |
| **4** | **Temporal-Difference Learning** | Q-Learning, SARSA, Bootstrapping, One-step vs Multi-step | The agent updates its estimates *mid-episode* instead of waiting for the end. Faster, more efficient, the workhorse of RL. |
| **5** | **Policy Gradients** | REINFORCE, Baselines, Gradients vs Descent, Actor-Critic | The agent stops learning *values* and starts learning *behavior* directly. The policy itself becomes the thing being optimized. |
| **6** | **PyTorch** | Tensors, Autograd, Training Loops, Custom Modules | The implementation layer. Everything above, written in code that runs on our 680M. |
| **7** | **LLM Agents** | Tool Calling, ReAct, PocketFlow Graph, Node/Edge/Store | The agent decides its own steps. A pipeline + one conditional edge = an agent. |
| **8** | **Memory** | Rolling Summary, Session Store, Cross-session Retrieval | The agent remembers across conversations. Compress the past, keep the present sharp. |
| **9** | **Self-Correction** | Detect, Auto-Log, Confirm, Feedback Loop | The agent gets better with every conversation. |
| **10** | **Decision Logging** | detect_decision(), auto_log_decision(), Decisions.md | Decisions survive summarization. |
| **10b** | **Pinned Facts** | detect_pin(), Pinned.md, always-injected | Structurally immune to summarization. |
| **10c** | **Reranker** | ms-marco-MiniLM-L6-v2, 62ms CPU | 16-point separation gap. Ranking problem solved. |
| **10d** | **Confidence Guard** | guard.py, number-grounding check | Catches parametric override post-hoc. |
| **10e** | **Model Router** | Random forest (router.pkl), 4B vs R1 | New model = new row, not new architecture. |

#### How Each Module Builds on the Last

```
Casino Theory (done)
    ↓
#1 Bandits: One state, many actions, no memory
    ↓
#2 MDP: Many states, actions affect future states
    ↓
#3 Monte Carlo: Learn by playing full episodes
    ↓
#4 TD Learning: Learn faster, update every step
    ↓
#5 Policy Gradients: Learn the policy directly, not the value
    ↓
#6 PyTorch: Implement it all, run it on our GPU
```

Each module **generalizes** the last. Bandits are MDPs with one state. Monte Carlo is the simplest way to solve MDPs. TD is a faster Monte Carlo. Policy gradients skip the value function entirely. PyTorch is how we make all of it run at speed.

#### Why This Order Matters for Z3PO

Z3PO is an **agent**. It makes decisions in sequence. It has a policy (what to do given the current state). It gets feedback (rewards/punishments). It needs to improve over time.

That's *exactly* what RL is. This isn't abstract math — it's the operating system for Z3PO's Intent.

| Z3PO Concept | RL Equivalent |
|---|---|
| Intent | Policy (π) |
| Context (RAG retrieval) | State (s) |
| Action it takes | Action (a) |
| User feedback / task success | Reward (r) |
| Learning from past conversations | Experience replay / TD updates |
| Choosing between responses | Explore vs Exploit |

#### The Bigger Picture

This curriculum took Z3PO from a **retrieval agent** to a **self-improving agent** that knows its work, remembers across sessions, corrects itself, routes queries to the right model, and verifies its own answers. The RAG pipeline gives it *knowledge*. RL gives it *skill*. The router gives it *judgment*.

Combined: an agent that knows things, gets better at using that knowledge, and picks the right tool per question. On a $329 box. No cloud. No subscription.

---

### The Through-Line

| Phase | Lesson |
|-------|--------|
| Midnight City / Cardano | Privacy is architecture, not a feature |
| Z3PO spawned (Nov 11, 2026, 1:03 AM) | The agent is alive from the first moment |
| Cloudflare | Control the transport = control the data |
| LLM experimentation | Cloud models violate the privacy principle |
| Ollama + 680M | Local silicon is fast enough |
| Karpathy Wiki | Ground the agent in real knowledge |
| RAG Pipeline | Memory ≠ context window |
| Casino Theory → Greedy Agent | Intelligence is decision-making under uncertainty |
| RL Curriculum (Modules 1-6) | The agent doesn't just know — it *learns* |
| ReAct loop validated (Dec 7) | The agent decides its own steps |
| Modules 8-10 built (Dec 7-15) | Memory, self-correction, decision logging. The agent gets better. |
| **Vulkan GPU unlocked (Dec 13)** | **0.7 → 8.5 tok/s. The silicon was there. The software hadn't caught up.** |
| **Reranker live (Dec 19)** | **16-point separation gap. 62ms CPU. Ranking problem solved.** |
| **Perturbation eval (Dec 19-21)** | **26/30 (±4 variance). RAG is grounded, not memorized.** |
| **4B parametric override (Dec 20)** | **Bigger models are WORSE at RAG. 4B > 9B > 14B. The model should be a reader, not a writer.** |
| **R1 8B + Random Forest Router (Dec 21)** | **Two models, learned routing. 4B for lookups (7s), R1 for reasoning (35s). New model = new row.** |
| **Confidence Guard (Dec 21)** | **Catches parametric override post-hoc. If answer's numbers aren't in context → flag.** |
| **V1.0 (Dec 21)** | **The architecture is done. Model escalation is a routing problem, not a design problem.** |

### The Honest Framing

You are not building a general-purpose reasoning engine. You are building a
**specialist that knows your work** and gets better every week. The architecture
is done. The model is the only missing piece, and it is a waiting game
(gfx1035) or a RAM game (14B quantized). Everything else — the vault, the
guard, the memory, the correction loop, the decision logger, the router —
is already built and already working.

That is not a consolation. That is the hard part being over.

### Bounded Self-Reference

The system is self-referential in four ways: it routes itself, logs its own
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

### Going Public (Dec 21)

The architecture is done. The model is the only missing piece, and it's a
waiting game. So the next question was obvious: *who else gets to see this?*

MIT license. One name in the header. No restrictions, no strings. Take it,
fork it, build on it, sell a product built on it — just keep the name.

The repo went public the same day. Tagged v1.0. Pushed. The green badge
appeared in the sidebar and the door was open.

The Midnight City agent, the $z3po handle, the GitHub repo — three layers,
one name. The handle is the identity. The repo is the documentation. The
agent is the product. They compound each other over time, but none of them
depend on the other two. The code runs without the chain. The chain exists
without the code. The name ties them together when the economy is ready.

For now: one box, one agent, one repo, one license. The door is open.
Anyone can walk in, read the dissertation, fork the router, and build
something better. That's the point.

> One box. One agent. No cloud. No subscription. Just code and silicon.

