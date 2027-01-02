
# ml-lab

Last updated: 2027-01-01 — V1.4. 4-path router (general/lookup/vault/reasoning). 6 tools. 6-topic pre-filter. Self-quiz 15/15. 29/30 perturbation (±1). 12/12 FLIP. 0 guard flags (540 samples). 17/18 quality. 14 modules._

## Local-first machine learning experiments. No cloud dependencies.

A sandbox for testing ML pipelines on an AMD Rembrandt mini PC (Ryzen 7 6800U, Radeon 680M, RDNA 2, 18 GB RAM). Everything runs locally — inference, embeddings, vector search.

## The Story

[**The Z3PO Dissertation**](DISSERTATION.md) — the full arc, Nov 11 → Jan 1.

[From Blockchain to Machine Learning Local Silicon](STORY.md)

---

## Quick Start

### Prerequisites


| Component | Version | Location |
|-----------|---------|----------|
| Python | 3.14 | system |
| Ollama | 0.40.26 | systemd |
| Swagger (FastAPI docs) | built-in | http://localhost:8000/docs |
| numpy | latest | `ml-lab/.venv` |
| gymnasium | latest | `ml-lab/.venv` |
| torch | latest (CPU) | `ml-lab/.venv` |
| chromadb | 1.5.9 | `ml-lab/.venv` |
| duckdb | latest | `ml-lab/.venv` |

### Workflow Scripts

| Command | What it does |
|---------|-------------|
| `~/projects/ml-lab/start-z3po.sh` | Boot: Ollama + OpenWebUI + FastAPI, system/vault/git health, opens browser |
| `~/projects/ml-lab/stop-z3po.sh` | Shutdown: kills all three services |
| `~/projects/ml-lab/learn.sh "wrong" "right"` | Log correction → re-embed → test retrieval |
| `~/projects/ml-lab/new-note.sh "Name" "Topic" "Links"` | Create note + update index/log + re-embed + commit |
| `~/projects/ml-lab/vault-status.sh` | Health check: note count, chunk count, orphan check, git status |   

### Ollama Startup (Vulkan - Dec 13)

```bash
# Managed by systemd (sudo systemctl edit ollama):
#   Environment="OLLAMA_VULKAN=1"
#   Environment="OLLAMA_IGPU_ENABLE=1"
#   Environment="OLLAMA_CONTEXT_LENGTH=8192"
#   Environment="OLLAMA_KEEP_ALIVE=30m"
#   Environment="OLLAMA_HOST=127.0.0.1"
#   Environment="OLLAMA_MAX_LOADED_MODELS=3"
#   Environment="LLAMA_ARG_CACHE_RAM=0"

sudo systemctl start ollama
```

> **Note:** The Radeon 680M (gfx1035) runs 100% GPU via Vulkan (Dec 13). ~11.4 tok/s on 4B. See [GPU-Issue.md](notes/GPU-Issue.md).


### RAG API (FastAPI + Swagger)

Started by `start-z3po.sh`. Access at **http://localhost:8000/docs**.

```bash
# Manual (if needed):
cd ~/projects/ml-lab && source .venv/bin/activate && uvicorn app:app --host 0.0.0.0 --port 8000
```

### Run the Epsilon-Greedy Agent

```bash
cd ~/projects/ml-lab/bandits
source ~/projects/ml-lab/.venv/bin/activate
python epsilon_greedy.py
```

### Run REINFORCE on CartPole

```bash
cd ~/projects/ml-lab/bandits
source ~/projects/ml-lab/.venv/bin/activate
python reinforce_cartpole.py
```


---

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│  AMD Ryzen 7 6800    │
```
┌─────────────────────────────────────────────────────────────────┐
│  AMD Ryzen 7 6800U / Radeon 680M (gfx1035)                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Ollama 0.40.26 (qwen3.5:4b, deepseek-r1:8b, nomic-embed-text)  │
│       │                                                         │
│       ▼                                                         │
│  FastAPI + Swagger (port 8000) — http://localhost:8000/docs     │
│       │                                                         │
│       ├── Model Router (Module 10e — router.pkl)                │ 
│       │     ├── general → 4B direct (~5s)                       │
│       │     ├── lookup → 4B pre-retrieved, temp=0 (~6.5s)       │
│       │     ├── vault → 4B full ReAct (~15-25s)                 │
│       │     └── reasoning → R1 8B direct synthesis (~76s)       │
│       │                                                         │
│       ├── Knowledge (RAG)                                       │
│       │     ├── notes/ (83 .md files, flat)                     │
│       │     ├── embed.py (chunk 600, nomic-embed-text 768-dim)  │
│       │     ├── retrieve.py (top-5 chunks)                      │
│       │     ├── rerank.py (Module 10c: cross-encoder, 62ms)     │
│       │     └── generate.py (context → model → answer)          │
│       │                                                         │
│       ├── Agent Loop (ReAct — /ask → run_react)                 │
│       │     ├── 6 tools: rag_search, list_notes, verify,        │
│       │     │   search_papers, add_to_vault, update_note        │
│       │     └── MAX_STEPS=8                                     │
│       │                                                         │
│       ├── Memory (Module 8)                                     │
│       │     ├── memory.py (two-buffer rolling summary)          │
│       │     ├── sessions collection in ChromaDB                 │
│       │     └── Cross-session retrieval at session start        │
│       │                                                         │
│       ├── Self-Correction (Module 9)                            │
│       │     ├── detect_correction() → Corrections.md → re-embed │
│       │     └── test_correction.py (2/2 integration)            │
│       │                                                         │
│       ├── Decision Logging (Module 10)                          │
│       │     ├── detect_decision() → Decisions.md → re-embed     │
│       │     └── Pinned Facts (Module 10b) → Pinned.md → sysprompt│
│       │                                                        │
│       ├── Confidence Guard (Module 10d — guard.py)             │
│       │     ├── Number-grounding check post-answer             │
│       │     ├── correction_hint on flag → retry                │
│       │     └── 3× sample_weight in router retrain             │
│       │                                                        │
│       └── Automation Suite (Dec 28)                            │
│             ├── Session resumption, thermal watchdog           │
│             ├── Auto-embed, auto-retrain router                │
│             ├── Weekly digest, performance alert               │
│             └── Nightly arXiv watcher                          │
│                                                                │
│  Notes vault (~/projects/ml-lab/notes/)                        │
│       ├── 83 .md files (index.md, log.md, [[wikilinks]])       │
│       ├── Decisions.md, Pinned.md, Corrections.md              │
│       └── GPU-Issue.md, Confidence_Guard.md, etc.              │
│                                                                │
│  bandits/ (31 .py + router.pkl)                                │
│       ├── RL: epsilon_greedy, ucb1, thompson, reinforce,       │
│       │   a2c (custom+SB3), ppo, dqn, q_learning, gridworld,   │
│       │   monte_carlo, pendulum_a2c, pendulum_sac              │
│       ├── RAG: embed, retrieve, generate, rerank, guard        │
│       ├── Agent: tool_call, react_agent, agent_graph           │
│       ├── Eval: speed_test, perturb, test_perturbation,        │
│       │   test_correction, test_memory, test_quality           │
│       └── Tools: search_papers, add_to_vault, verify,          │
│           LinUCB, EXP3, annotate                               │
│                                                                │
│  Root: app.py (FastAPI + Swagger, port 8000)                   │
│  data → symlink to notes/                                      │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

```
notes/*.md (77 files, flat)
    → embed.py (chunk 600 chars, paragraph-aware + nomic-embed-text 768-dim)
    → ChromaDB (persistent, file-based, no server, 529 chunks)
    → retrieve.py (top-5 most relevant chunks)
    → generate.py (injects context → Z3PO via Ollama → answer)

> **Note (Dec 27):** The `/ask` endpoint uses a 4-path router (general/lookup/vault/reasoning). General → direct Ollama (~5s). Lookup → pre-retrieved, single call (~6.5s). Vault → full ReAct (~15-25s). Reasoning → R1 8B direct synthesis (~76s). The fixed pipeline still works via `generate.py` directly.
```

- **`embed.py`** — chunks source files from `data/` (symlink → `notes/`), runs through `nomic-embed-text` (274 MB), stores in ChromaDB at `checkpoints/vector_db`
- **`retrieve.py`** — takes a question, queries ChromaDB, returns top-5 chunks
- **`generate.py`** — takes retrieved chunks + question, calls Ollama, returns Z3PO's answer
- **Vector store:** 529 chunks, cosine similarity, collection name `wiki`

> **Note:** `tools/` contains an earlier iteration of the RAG scripts. `bandits/` versions are the active ones.

## Design Logic

Why the system is shaped the way it is. The reasoning behind each architectural decision.

### Why RAG and not fine-tuning

The 4B model already knows language, math, physics, and general facts. Fine-tuning would overwrite that with 83 notes of project-specific content. RAG keeps the model general knowledge intact and only injects vault-specific context when relevant. One source of truth (the vault), two consumers (human + agent).

### Why a confidence guard

Without it, every question forces retrieval. What is a dog? pulls 5 irrelevant ML chunks and the model either hallucinates or refuses. The model already knows what a dog is. The pipeline was blocking it.

The fix: if top-5 chunk similarity is below threshold (0.50), skip context injection (Layer 1). Gray zone (0.44–0.50): pass chunks, system prompt tells model to ignore irrelevant ones (Layer 2). The model answers from its own weights. If above threshold, inject the chunks. Grounded for vault questions, free for general ones.

Standard RAG guardrail pattern. Closest parallel: spark-rag-guardrail (ChromaDB + Ollama, threshold 0.40). Ours: simplest version, calibrated for 79-note vault on 11.4 tok/s GPU.

### Guard Test Results (Dec 7)

| Query | Type | Distance | Result |
|---|---|---|---|
| Multi-head attention | vault | 0.291 | 5 results, grounded |
| PPO | vault | 0.376 | 5 results, grounded |
| Cardano | vault | 0.379 | 5 results, grounded |
| What is a dog? | general | 0.463 | Gray zone, Layer 2 handles |
| Bellman delta | vault | 0.483 | 5 results, grounded |
| Capital of France | general | 0.547 | GUARDED |
| Restaurant near me | general | 0.575 | GUARDED |

Live test (dog): model searched 2x, recognized chunks were irrelevant, answered from own weights correctly. 3 steps, ~49s.

### Known Limitations (4B, Vulkan)

| Issue | What happens | Fix |
|---|---|---|
| MAX_STEPS (6) | Model runs out of steps before synthesizing specific values (e.g. Bellman delta 1.76e-07) | Raise to 8, or add TL;DR line to top of each note |
| Gray zone (d=0.44-0.50) | Guard passes irrelevant chunks, model must judge | Layer 2 (system prompt) handles it, costs 1 extra step |
| ~11.4 tok/s (4B) | 6-step ReAct loop = ~10-15s per query | Parked: 9B = 39s, 14B = 60s. All 100% GPU. iGPU compute ceiling, not a runner issue. |
| No weight update | Model never learns permanently without vault write | Module 9 (self-correction) + Module 8 (session store) |

### Why rolling summary and not a sliding window

A sliding window drops old turns entirely. A rolling summary compresses them. At 11.4 tok/s, re-reading 20 turns costs ~5s. A 300-token summary costs 0s (already in context). Preserves decisions, constraints, file paths. Drops greetings and failed tool noise.

### Why ChromaDB and not a database

File-based, no server, no daemon, no port. Persists to disk, loads in memory, queries in 77-155ms. For a single-user local agent, a database is overkill.

### Why regex and not an LLM classifier

A correction signal is a pattern. Regex catches it in 0ms. An LLM classifier costs ~5s to do what regex does for free. The LLM is for synthesis, not detection.

### Why thinking mode

Qwen3.5:4B has a built-in reasoning mode (`think`). Without it, the model pattern-matches to an answer. With it, the model works through the problem step by step before responding. The thinking trace is returned alongside the answer.

Cost: ~2x slower (~11.4 → ~4 tok/s). At 4B, the model still hedges on output format during thinking (~5-10s overhead on GPU). The math reasoning is sound; the format deliberation is a model-size limitation, not a prompt bug.

Next step (Layer 2): external verification tool. The model proposes, Python disposes. The thinking budget goes toward checking answers, not choosing sentence structure.

### Why local and not cloud

Privacy is architecture, not a feature. One box, one agent, no subscription. The 11.4 tok/s ceiling is a constraint, not a bug. Every design decision is a consequence of that constraint.

### Notes Vault

Plain .md files, git-versioned. Local-first wiki pattern (index + log + wikilinks, no plugins):

- **`index.md`** — catalog of all notes, their topics, and outgoing links
- **`log.md`** — append-only changelog (newest first): what was added, when, and what it links to
- **`[[wikilinks]]`** — cross-references between modules (visible in Graph View)
- **No plugins, no cloud sync** — plain `.md` files, git-versioned, readable anywhere

Rationale: the vault is both Z3PO's knowledge base (RAG) and a human-readable curriculum. One source of truth, two consumers. The index/log pattern keeps it lintable without tooling.

---

## Performance

Measured on AMD Ryzen 7 6800U, 8 threads, 4B on Vulkan (100% GPU, Dec 13).

| Metric | Value | Notes |
|--------|-------|-------|
| qwen3.5:4b inference | **~11.4 tok/s** | Vulkan, 100% GPU (Dec 13, Mesa/RADV upgrade Dec 25) |
| qwen3.5:9b inference | **~39s** | 100% GPU. iGPU compute ceiling. Parked. |
| deepseek-r1:8b inference | **~9 tok/s (~76s)** | 100% GPU. Direct synthesis only (no tool calling in chat template). Routed by random forest. |
| nomic-embed-text | **0.8–2.1s** per chunk | One-time cost during embed |
| ChromaDB retrieve | **77–155ms** | Instant |
| Total RAG (4B) | **~10s** | Was ~75s CPU |
| Total agent /ask (4B) | **~15–25s** | ReAct loop, 6–8 steps, GPU |
| Total lookup (4B) | **~6.5s** | No ReAct. Pre-retrieved context, single call, temp=0. |
| Total /quick (4B) | **~8–12s** | One call, no retrieval. |
| Total reasoning (R1 8B) | **~76s** | Direct synthesis, pre-retrieved, think=False. |

### GPU Status

| Component | Status |
|-----------|--------|
| Radeon 680M (gfx1035, RDNA 2) | **100% GPU via Vulkan** (Dec 13) |
| Backend | Vulkan (llamacpp runner) |
| Ollama version | 0.40.26 (systemd) |
| Required env | `OLLAMA_IGPU_ENABLE=1` |
| Measured speed | ~11.4 tok/s (4B, thinking mode, Mesa/RADV Dec 25) |

See [GPU-Issue.md](notes/GPU-Issue.md) for full diagnostic log.

### Model Selection

| Model | Speed | Path | Use Case |
|-------|-------|------|----------|
| **qwen3.5:4b** | ~11.4 tok/s | lookup, vault (ReAct), general | **Default. RAG + tool calling.** |
| qwen3.5:9b | ~39s | — | 100% GPU. iGPU compute ceiling. Parked. |
| qwen3:14b (4-bit) | ~60s | — | 100% GPU. iGPU compute ceiling. Parked. |
| **deepseek-r1:8b** | ~9 tok/s | reasoning | **Multi-step reasoning. Direct synthesis only (no tool calling).** |

---

## Greedy Agent — Epsilon-Greedy Multi-Armed Bandit

### Implementation

```python
import numpy as np


def epsilon_greedy(n_arms=5, n_steps=1000, eps=0.1, seed=42):
    rng = np.random.default_rng(seed)
    true_means = rng.uniform(0, 1, n_arms)
    counts = np.zeros(n_arms)
    values = np.zeros(n_arms)
    actions = []

    for t in range(n_steps):
        if rng.random() < eps:
            a = rng.integers(n_arms)
        else:
            a = np.argmax(values)
        reward = rng.normal(true_means[a], 1.0)
        counts[a] += 1
        values[a] += (reward - values[a]) / counts[a]
        actions.append(a)

    return actions, true_means, values


actions, means, final_vals = epsilon_greedy(n_steps=50000)
print(f"True means:  {means.round(3)}")
print(f"Estimates:   {final_vals.round(3)}")
print(f"Best arm:    {np.argmax(means)}, estimated best: {np.argmax(final_vals)}")
```

### Results (50,000 steps, epsilon=0.1, 5 arms, seed=42)

```
True means:  [0.774 0.439 0.859 0.697 0.094]
Estimates:   [0.779 0.403 0.85  0.732 0.087]
Best arm:    2, estimated best: 2
```

| Arm | True Mean | Estimate | Abs Error |
|-----|-----------|----------|-----------|
| 0 | 0.774 | 0.779 | 0.005 |
| 1 | 0.439 | 0.403 | 0.036 |
| **2** | **0.859** | **0.850** | **0.009** |
| 3 | 0.697 | 0.732 | 0.035 |
| 4 | 0.094 | 0.087 | 0.007 |

- **Optimal arm identified:** ✓ (arm 2)
- **Mean absolute error:** ~0.018 across all arms

---

## Thompson Sampling

### Implementation

```python
import numpy as np


def thompson_sampling(n_arms=5, n_steps=1000, seed=42):
    rng = np.random.default_rng(seed)
    true_means = rng.uniform(0, 1, n_arms)
    alpha = np.ones(n_arms)
    beta = np.ones(n_arms)
    counts = np.zeros(n_arms)
    values = np.zeros(n_arms)
    actions = []

    for t in range(n_steps):
        samples = rng.beta(alpha, beta)
        a = np.argmax(samples)
        reward = rng.normal(true_means[a], 1.0)
        counts[a] += 1
        values[a] += (reward - values[a]) / counts[a]
        alpha[a] += 1 if reward > true_means[a] else 0
        beta[a] += 1 if reward <= true_means[a] else 0
        actions.append(a)

    return actions, true_means, values
```

### Results (50,000 steps, 5 arms, seed=42)

```
True means:  [0.774 0.439 0.859 0.697 0.094]
Estimates:   [0.769 0.438 0.871 0.68  0.091]
Best arm:    2, estimated best: 2
MAE:         0.0079
```

| Arm | True Mean | Estimate | Abs Error |
|-----|-----------|----------|-----------|
| 0 | 0.774 | 0.769 | 0.005 |
| 1 | 0.439 | 0.438 | 0.001 |
| 2 | 0.859 | 0.871 | 0.012 |
| 3 | 0.697 | 0.680 | 0.017 |
| 4 | 0.094 | 0.091 | 0.003 |

- **Optimal arm identified:** ✓ (arm 2)
- **Mean absolute error:** 0.0079

### All Three, Side by Side

| | ε-Greedy | UCB1 | Thompson Sampling |
|---|---|---|---|
| **Empirical MAE** | 0.018 | 0.037 | **0.0079** |
| **Regret** | O(εT) | O(K log T) | O(K log T) — matches lower bound |
| **Empirical regret** | Worst | Middle | **Best** |

---

## REINFORCE on CartPole

### Experiment 1: Single Linear Layer

**Config:** `nn.Linear(4, 2)`, lr=1e-3, 5000 episodes, CPU

| Episode | Reward |
|---------|--------|
| 0 | 12 |
| 100 | 19 |
| 200 | 29 |
| 300 | 22 |
| 400 | 20 |
| 500 | 45 |
| 600 | 33 |
| 700 | 41 |
| 800 | 16 |
| 900 | 88 |

**Result:** Slow convergence, high variance. Hit 500 sporadically near the end.

### Experiment 2: Hidden Layer (128 units)

**Config:** `nn.Sequential(Linear(4,128), ReLU, Linear(128,2))`, lr=1e-3, 5000 episodes, CPU

| Episode | Reward |
|---------|--------|
| 0 | 14 |
| 100 | 31 |
| 200 | 38 |
| 300 | 63 |
| 400 | 94 |
| 500 | 22 |
| 600 | 84 |
| 700 | 273 |
| 800 | 147 |
| 900 | 180 |
| **1000** | **500** |
| 1100 | 225 |
| 1200 | 273 |
| **1300** | **500** |

**Result:** Hit 500 (max) by episode 1000. Wobble (500→225→500) is classic REINFORCE variance.

### Key Observations

| Observation | RL Concept |
|-------------|-----------|
| Hits 500, then drops to 20 | **High variance** in REINFORCE (full-return gradient) |
| Gets better over time but wobbly | Unbiased but noisy → converges slowly |
| Hidden layer converges 3× faster | Policy needs capacity to represent the mapping |
| Would be smoother with A2C/PPO | **TD error as advantage** reduces variance |

---

## Gridworld — Value Iteration (Module 2)

### Experiment: 4×4 Gridworld (Stochastic, CPU)

**Config:** 4×4 grid, γ=0.9, step reward=-0.04, 80/10/10 transitions, terminal: (0,0)=-1, (3,3)=+1

**Converged.** Bellman equation verified (Δ = 1.76e-07).

### Value Function

```
-1   +0.914  +1.076  +1.240
+0.914 +1.080 +1.281  +1.488
+1.076 +1.281 +1.514  +1.776
+1.240 +1.488 +1.776  +1
```

### Optimal Policy

```
 ·    →     ↓     ↓
 ↓    ↓     ↓     ↓
 →    →     ↓     ↓
 →    →     →     ·
```

### Key Insight

> A bandit is a degenerate MDP: one state, no transitions. `V(s₀) = max_a R(s₀, a)`. The gridworld adds multiple states, stochastic transitions, and discounting — the full Bellman optimality equation. Value iteration solves it exactly; TD learning (Module 4) will approximate it when the state space is too large.

---
## Monte Carlo — Policy Evaluation (Module 3)

### Experiment: First-Visit MC on 4×4 Gridworld

**Config:** Same grid as Module 2, fixed policy (toward (3,3)), 5000 episodes, CPU

| Episode | V(1,1) | V(2,2) | V(0,3) |
|---------|--------|--------|--------|
| 2000 | +1.110 | +1.609 | +1.336 |
| 3000 | +1.119 | +1.614 | +1.343 |
| 5000 | +1.110 | +1.612 | +1.338 |

**MC Value Function (5000 episodes):**
 0.000 +0.931 +1.156 +1.338
+0.695 +1.110 +1.347 +1.598
+1.087 +1.313 +1.612 +1.895
+1.313 +1.550 +1.844 0.000


**Result:** Converged by ~3000 episodes. MAE vs Module 2: **0.077**. Max error: 0.219.

### MC vs Value Iteration

| | Value Iteration (Mod 2) | Monte Carlo (Mod 3) |
|---|---|---|
| **Model** | Required (transition probs) | Not required |
| **Convergence** | Exact (Δ < threshold) | Asymptotic (more episodes → better) |
| **Variance** | Zero | High (each episode is one sample) |
| **MAE** | 1.76e-07 | 0.077 |
| **Best for** | Small, known environments | Large/unknown environments, real data |

### Key Insight

> MC is unbiased but high-variance. Each episode is an independent sample of the return — no bootstrapping, no model. It converges to V_π, but slowly, and you never get a "converged" signal like value iteration's Δ threshold. The cost of model-freeness is sample efficiency.   


## A2C on CartPole

### Experiment 3: Custom A2C (Shared Trunk, Gradient Clipping)

**Config:** Shared trunk (2×128 ReLU), separate actor/critic heads, lr=3e-4, clip_norm=0.5, 3000 episodes, CPU

| Episode | Reward | Value Loss |
|---------|--------|------------|
| 0 | 9 | 1.02 |
| 500 | 46 | 6.08 |
| 900 | 211 | 4.14 |
| 1500 | **500** | 3.40 |
| 2000 | 73 | 5.20 |
| 2500 | 102 | 0.38 |
| 2900 | 216 | 0.56 |

**Result:** Hit 500 at episode 1500. Still wobbly (500 → 60 → 500). Value loss spikes to 83.8.

### Debugging Log

| Attempt | Bug | Fix |
|---------|-----|-----|
| 1 | `.item()` severed computation graph | Store tensors, call `.item()` only in TD loop |
| 2 | Separate actor/critic, lr_critic=1e-3 → critic oscillated | Lower lr_critic to 3e-4 |
| 3 | lr_critic=3e-4 → critic too slow, stuck at reward ~10 | Add gradient clipping, raise lr back |
| 4 | Gradient clipping + lr_critic=1e-3 → still oscillated | Switch to shared trunk architecture |
| 5 | Shared trunk, normalized advantages → value loss exploded | Use raw TD targets: `r + γV(s')` |
| 6 | Shared trunk, raw TD targets → hit 500, still wobbly | Accept: single-update-per-episode is inherently noisy |

### Experiment 4: SB3 A2C (stable-baselines3)

**Config:** `A2C("MlpPolicy")`, 50,000 timesteps, default hyperparams, CPU

**Training metrics (final):**
- `value_loss: 2.45e-06`
- `policy_loss: -6.26e-05`
- `entropy_loss: -0.147`
- `time_elapsed: 48 sec`

**Test episodes (post-training):** 500 × 5

### Custom A2C vs SB3 A2C

| | Custom A2C | SB3 A2C |
|---|---|---|
| **Timesteps** | ~150k (3000 episodes) | 50k |
| **Final reward** | Wobbly (50–500) | **500 × 5** |
| **Value loss** | Oscillated (0.2 → 83.8) | **2.45e-06** |
| **Time** | ~3 min | **48 sec** |
| **Updates per rollout** | 1 | Multiple (every 20 steps) |
| **Advantage estimate** | Raw TD error | GAE (λ-weighted multi-step) |

### Lesson Logged

> A2C is harder than the textbook makes it look. The critic is a moving target that bootstraps from itself. One update per episode is not enough. The debugging process (6 attempts) taught more than any clean run would have.

---

## PPO on CartPole

### Experiment 5: Custom PPO (Clipped Surrogate + GAE)

**Config:** Shared trunk (2×128 Tanh), Categorical policy, lr=3e-4, clip=0.2, GAE(λ=0.95), 4 update epochs, rollout=512, 2000 episodes, CPU

| Episode | Reward |
|---------|--------|
| 100 | 28 |
| 500 | 72 |
| 1000 | 252 |
| **1100** | **500** |
| 1300 | 460 |
| 1500 | 202 |
| 1800 | 182 |
| **2000** | **500** |

**Final Eval (greedy):** 500 × 5
**Wall time:** 2m 30s

### PPO vs A2C (Custom)

| | A2C (custom) | PPO (custom) |
|---|---|---|
| First 500 | Episode 1500 | Episode 1100 |
| Eval | 500→60→500 (wobbly) | **500 × 5 (clean)** |
| Update rule | Single gradient step | Clipped surrogate (4 epochs) |
| Wall time | ~3 min | **2m 30s** |
| Why it's more stable | — | Ratio bounded by clip (1±0.2) |

### Lesson Logged

> The clip is what makes PPO "proximal." Without it, a large policy shift in one update can destroy what the agent learned. The clip says: "you can improve, but not by more than 20% in one step."

---

## Q-Learning & DQN on CartPole

### Experiment 6: Tabular Q-Learning (10 bins, 10,000 states)

**Config:** n_bins=10, alpha=0.1, gamma=0.99, eps decay 0.995, 5000 episodes, CPU

| Episode | Eval (greedy) | Epsilon |
|---------|--------------|---------|
| 0 | 10 | 0.995 |
| 400 | 139 | 0.134 |
| 1600 | 206 | 0.010 |
| 3600 | 423 | 0.010 |

**Test (greedy):** 34, 69, 31, 118, 34 steps

**Result: BROKEN.** 10,000 states, most unvisited. Greedy policy is random in unexplored regions.

### Experiment 7: DQN (SB3)

| Timesteps | Result |
|-----------|--------|
| 50k | 69–103 steps |
| 200k | 157–175 steps |
| 500k | 18–32 steps (overtrained) |

**Result: Converges slowly, overfits at high timesteps. Wrong tool for CartPole.**

### Full Comparison

| Method | Best Result | Timesteps | Verdict |
|--------|------------|-----------|---------|
| **A2C (SB3)** | **500 × 5** | 50k (48 sec) | Best for small discrete/continuous |
| **DQN (SB3)** | ~160 | 200k | Overkill; shines on Atari/robotics |
| **Tabular Q** | Broken | 5000 episodes | Only works < ~1000 states |

### Lesson Logged

> Tabular Q can't scale. DQN scales but is slower on simple tasks. A2C is the sweet spot for small environments. Each tool for a different job.

---

## Pendulum-v1 (Continuous Actions)

### Why This Environment Is Different

CartPole: action = 2 choices (left/right). Pendulum: action = **any number from -1.0 to +1.0** (torque). No Q-table, no DQN. Only policy gradients work.

### Experiment 8: A2C on Pendulum (500k timesteps)

| Episode | Reward |
|---------|--------|
| 1 | -922.4 |
| 2 | -988.3 |
| 3 | -651.8 |
| 4 | -943.6 |
| 5 | -650.0 |

### Experiment 9: SAC on Pendulum (500k timesteps)

| Episode | Reward |
|---------|--------|
| 1 | -242.6 |
| 2 | -120.3 |
| 3 | -128.6 |
| 4 | -124.1 |
| 5 | -121.5 |

### Why SAC Wins on Continuous Control

| | A2C | SAC |
|---|-----|-----|
| **Policy** | Stochastic (Gaussian) | Deterministic + exploration noise |
| **Objective** | Maximize reward | Maximize reward + entropy |
| **Critic** | One | Two (twin Q-networks) |
| **Best for** | Discrete actions | **Continuous actions, robotics** |

### Full Method Comparison

| Method | CartPole | Pendulum | Best For |
|--------|----------|----------|----------|
| Tabular Q | Broken | N/A | < 1000 states |
| DQN | ~160 (slow) | N/A | Pixel inputs, Atari |
| **A2C** | **500 × 5** (48 sec) | -650 to -1000 | Discrete actions |
| **SAC** | N/A | **-120 to -242** | **Continuous actions** |

### Lesson Logged

> Each algorithm is a tool for a specific job. A2C for discrete. SAC for continuous. Tabular Q can't scale. DQN is overkill on simple tasks. Knowing which tool to reach for is the skill.

---

## Self-Correction (Module 9)

### Design
- `detect_correction()` — regex match on: no, wrong, actually, correct me
- `auto_log_correction()` — writes to `Corrections.md`, re-embeds
- 5/5 detection tests passing

### Live Test
| Input | Detected | Logged |
|-------|----------|--------|
| "No, that's wrong" | ✓ | ✓ |
| "Actually, it's..." | ✓ | ✓ |
| "Correct me: ..." | ✓ | ✓ |

### Lesson Logged

> A chatbot answers. An agent that corrects itself gets better with every conversation.

---

## RL Curriculum — Roadmap

Based on the works of Zachary Huang (Microsoft Research AI Frontiers, LLM Agents & Systems).

| # | Module | Core Concepts | What Z3PO Learns | Status |
|---|--------|---------------|-----------------|--------|
| **1** | **Multi-Armed Bandits** | Explore vs Exploit, Epsilon-Greedy, UCB, Thompson Sampling | The fundamental trade-off: *try new things* or *stick with what works?* | ✅ Complete |
| **2** | **Markov Decision Processes** | Bellman Equations, State-Action Value (Q), Policy, Discount Factor | The casino gets *states*. Today's choice shapes tomorrow's options. | ✅ Complete |
| **3** | **Monte Carlo Learning** | Model-free, On-policy vs Off-policy, Episode-based estimation | The agent learns by *doing* — no model of the world needed. | ✅ Complete |
| **4** | **Temporal-Difference Learning** | Q-Learning, SARSA, Bootstrapping, One-step vs Multi-step | The agent updates estimates *mid-episode*. Faster, more efficient. | ✅ Complete |
| **5** | **Policy Gradients** | REINFORCE, Baselines, Actor-Critic, PPO | The agent learns *behavior* directly. The policy is what gets optimized. | ✅ Complete |
| **6** | **PyTorch** | Tensors, Autograd, Training Loops, Custom Modules | The implementation layer. Everything above, running on CPU. | ✅ Complete |

| **7** | **LLM Agents & Tool Use** | Tool Calling, ReAct, PocketFlow Graph, Node/Edge/Store | The agent decides its own steps. A pipeline + one conditional edge = an agent. | ✅ Complete |
| **8** | **Memory & Context Management** | Rolling Summary, Sliding Window, Session Store, Forgetting | The agent remembers across conversations. Compress the past, keep the present sharp. | ✅ Validated |
| **9** | **Self-Correction** | Detect, Auto-Log, Confirm, Feedback Loop | The agent gets better with every conversation. Wrong answer -> correction -> auto-log -> next retrieval pulls the fix. | ✅ Proven (2/2 integration) |
| **10** | **Decision Logging** | detect_decision(), auto_log_decision(), Decisions.md | Decisions survive summarization. User states constraint → auto-logged to vault → retrieval finds it. | ✅ Live |
| **10b** | **Pinned Facts** | detect_pin(), auto_log_pin(), Pinned.md | Always-injected constraints. Identity, hard rules. Structurally immune to summarization. | ✅ Live |
| **10c** | **Cross-Encoder Reranker** | ms-marco-MiniLM-L6-v2, 62ms CPU, 16-point separation gap | Ranking failure mode solved. Relevant vs irrelevant is now unambiguous. | ✅ Live |
| **10d** | **Confidence Guard** | guard.py: number-grounding check, correction_hint on flag | Catches parametric override post-hoc. 0 flags / 540 samples. | ✅ Live |
| **10e** | **Model Router** | Random forest (router.pkl), 10 features, 4-path routing | 4B / R1 / lookup / general. New model = new row. Cost-aware: 23.6s expected latency. | ✅ Live |

### Practical Plan

| Module | What We Build | Script | Status |
|--------|--------------|--------|--------|
| #1 Bandits | Epsilon-greedy + UCB1 + Thompson Sampling | `epsilon_greedy.py`, `ucb1.py`, `thompson_sampling.py` | ✅ Done |
| #2 MDP | Gridworld solver, Bellman backup, value iteration | `gridworld_value_iteration.py` | ✅ Done |
| #3 Monte Carlo | Episode-based policy evaluation on Gridworld | `monte_carlo_gridworld.py` | ✅ Done |
| #4 TD | Q-Learning on CartPole (Gymnasium) | `q_learning_cartpole.py` | ✅ Done |
| #5 Policy Gradients | REINFORCE + A2C + PPO on CartPole | `reinforce_cartpole.py`, `a2c_cartpole.py`, `ppo_cartpole.py` | ✅ Done |
| #6 PyTorch | Neural network policy, Actor-Critic, PPO | `a2c_sb3.py`, `dqn_cartpole.py`, `pendulum_a2c.py`, `pendulum_sac.py` | ✅ Done |

| #7 LLM Agents | Tool Calling, ReAct, PocketFlow Graph | `tool_call.py`, `react_agent.py`, `agent_graph.py` | ✅ Done |
| #8 Memory | Rolling summary buffer, session store in ChromaDB, cross-session retrieval | `memory.py` | ✅ Validated |
| #9 Self-Correction | detect_correction() + auto_log_correction() + test_correction.py | `app.py`, `test_correction.py` | ✅ Proven (2/2) |
| #10 Decision Logging | detect_decision() + auto_log_decision() + Decisions.md | `app.py` | ✅ Live |
| #10b Pinned Facts | detect_pin() + auto_log_pin() + Pinned.md → system prompt | `app.py` | ✅ Live |
| #10c Reranker | Cross-encoder reranker (ms-marco-MiniLM-L6-v2) | `rerank.py` | ✅ Live |
| #10d Confidence Guard | Number-grounding check + correction_hint | `guard.py` | ✅ Live |
| #10e Model Router | Random forest, 4-path routing, cost-aware | `router.pkl` | ✅ Live |
| #11 Automation Suite | Session resumption, thermal watchdog, auto-embed, auto-retrain, weekly digest, perf alert, arXiv watcher | `automation/` | ✅ Live (Dec 28) |

### Z3PO ↔ RL Mapping

| Z3PO Concept | RL Equivalent |
|---|---|
| Intent | Policy (π) |
| Context (RAG retrieval) | State (s) |
| Action it takes | Action (a) |
| User feedback / task success | Reward (r) |
| Learning from past conversations | Experience replay / TD updates |
| Choosing between responses | Explore vs Exploit |

---

## Z3PO Knowledge Base — Test Questions

Each module has a verification question that tests whether Z3PO's RAG retrieval is pulling from the correct chunk.

| Module | Test Question | Status |
|--------|--------------|--------|
| **1: Bandits** | "What was the empirical MAE for Thompson Sampling vs UCB1 vs epsilon-greedy in our experiments?" | ✅ 0.0079 / 0.037 / 0.018 |
| **2: MDP** | "How is a bandit a special case of an MDP?" | ✅ |
| **3: Monte Carlo** | "What's the difference between first-visit and every-visit Monte Carlo?" | ✅ |
| **4: TD Learning** | "What's the bias-variance tradeoff between MC and TD(0)?" | ✅ |
| **5: Policy Gradients** | "In RLHF what is the state, the action, and the reward?" | ✅ |
| **6: PyTorch** | "What's the difference between how the TD error is used in Module 4 vs Module 5?" | ✅ |
| **7: A2C** | "Why does the critic use a higher learning rate than the actor in A2C?" | ✅ |
| **8: Q-Learning/DQN** | "Why did tabular Q-Learning fail on CartPole?" | ✅ |
| **9: PPO** | "At what episode did PPO first hit 500, and what was the wall time?" | ✅ Ep 1100, 2m 30s |
| **10: Gridworld** | "Did our gridworld value iteration converge? What was the stopping criterion?" | ✅ Δ = 1.76e-07 |
| **11: Pendulum** | "Why does SAC win on continuous control?" | ✅ |
| **12: Transformer** | "How does multi-head attention work?" | ✅ |
| **13: Z3PO API** | "What does the POST /ask endpoint do?" | ✅ |
| **14: EpsilonGreedy** | "What parameters are in the epsilon_greedy function?" | ✅ All 4 params + return |
| **15: LLM Agents** | "Explain the difference between ReAct and PocketFlow. What is a conditional edge?" | ✅ |
| **16: Memory** | "How does Z3PO rolling summary differ from sliding window?" | ✅ |
| **17: Memory** | "What triggers summarization in Module 8?" | ✅ |
| **18: Memory** | "What is stored in ChromaDB for cross-session memory?" | ✅ |

**17/18 passing as of 2026-12-27.** (3e-4 = known 4B limitation)

**Multi-turn correction eval: 2/2 PASS.** (Dec 27) Correction → log → re-embed → re-ask → right answer. Module 9 proven end-to-end.

---


## Original Contributions

_What's novel vs. what's implemented from published work._

| Contribution | Type | Why it matters |
|---|---|---|
| "The vault is the only persistent memory; the buffer is ephemeral" | Design principle | Articulates *why* rolling summaries fail and what the fix actually is. Not stated this way in any published RAG/agent paper. |
| Module 10: auto-log decisions → re-embed → survives summarization | Mechanism | Closed loop: regex detect → append to vault → re-embed → retrieval finds it. No published parallel found. |
| "Write the vault for the model's output vocabulary" | Design rule | 4B garbles `1.76e-07` → `0.00000`. Write "converged" instead. The exact value stays in the README for humans. New constraint for small-model RAG source material. |
| llamacpp vs ggml = Vulkan vs CPU on gfx1035 | Empirical discovery | Not in Ollama release notes. Found by benchmarking. Same hardware, same flags, 12× difference based on runner. |
| "A pipeline + one conditional edge = an agent" | Articulation | Clearer than the PocketFlow docs. The verify→retry edge is what separates a workflow from an agent. |
| 9B = 14/18, 3 points below 4B (17/18), at 2.3x latency. Model size is not the fix. | Empirical discovery | Not in any published RAG benchmark. The obvious assumption (bigger model = better RAG) is wrong for retrieval-grounded systems. |
| FLIP eval: 4B extracts values from narrative but fails on bare config numerics | Empirical discovery | Identifies the exact boundary of what 4B can ground. Same failure mode as scientific notation, different surface. |
| 4B RAG variance: ±4/30 run-to-run. Single eval run is not a reliable signal. | Empirical discovery | No published RAG benchmark reports run-to-run variance for small models. Report as range, not point estimate. |
| Rule-based confidence guard (number-grounding) catches parametric override post-hoc | Mechanism | If answer's numbers aren't in retrieved context → flag. Catches the exact failure mode of Key Discovery 10. |
| Random forest model router: 701+ samples, 10 features, 4B vs R1 per query. New model = new row. | Mechanism | Model escalation without architecture redesign. The router is the scaling story. |
| R1 8B has no tool calling (chat template lacks tool-call tokens). Direct-synthesis path: pre-retrieved context, no ReAct, think=False. | Empirical discovery + mechanism | Ollama 0.40.26 stricter parser exposed it. 169s → 76s with think=False. The router's second dimension: model AND path. |
| Lookup path: 76% of a vault lookup was the model deciding to call rag_search. 4th routing path skips ReAct for ≤10-word queries. 21.6s → 6.5s. | Empirical discovery + mechanism | Latency breakdown revealed the tax. The fix is routing, not model speed. |
| Temperature=0 on final synthesis: perturbation variance ±4 → ±1. Zero cost. The vault is the source of truth — no benefit to sampling diversity on a retrieval-grounded answer. | Empirical discovery | Combined with TL;DR anchor lines, stable failures became unstable instead of permanent. |
| Guard as router reward function: guard-flagged rows get 3× sample_weight in rf.fit(). The router learns from confirmed errors at 3× the rate. One line in retrain_router.py. | Mechanism | The loop is closed: query → route → answer → guard → FLAG → weighted retrain → sharper router. No new architecture. |
| Automation suite: 8 modules (session resumption, thermal watchdog, auto-embed, auto-retrain, weekly digest, performance alert, auto-extend vault, nightly arXiv watcher). The vault is self-maintaining. | Mechanism | Built and tested in one morning. Zero maintenance. You show up, it's already grown. |
| Word-boundary routing: "capital" contains "api" — 6 weeks of silent misrouting, invisible because 4B ignored irrelevant chunks | Empirical discovery + fix | The router is the first thing every query touches. A silent misroute is a tax on every interaction. Two lines of regex. |
| Vault health score (0-100) at boot | Mechanism | One number tells you if the vault is degrading. Orphans, broken links, missing TL;DRs, sci-notation, stale notes. Catches drift before it becomes a retrieval failure. |
| Guard as failure-topic feed for arXiv watcher | Mechanism | The agent reads papers about its own failure modes overnight. The loop: guard flag → topic logged → nightly watcher searches arXiv → TL;DR note → re-embed. |
| "The vault IS the weight update" | Articulation | The 4B is frozen. What changes is what it reads. Every correction is a weight update. The learning rate is the chunk size. The loss function is the guard. Not a metaphor — the only learning mechanism that fits a 16-CU iGPU. |

"I didn't invent a new algorithm. I identified four failure modes not documented anywhere — rolling summaries dropping decisions, 4B models garbling scientific notation, Ollama runner selection silently disabling GPU acceleration, and distill models lacking tool-call tokens in their chat template — and engineered specific fixes for each under a hardware constraint. The contribution is the failure-mode identification and the mitigation design, not the underlying patterns."

## File Structure

```
~/projects/ml-lab/
├── README.md
├── STORY.md
├── start-webui.sh
├── app.py                    # FastAPI agent server (port 8000)
├── .venv/                    # Python 3.14 virtual environment
├── data → notes/             # Symlink (embed.py reads from here)
├── checkpoints/
│   └── vector_db/            # ChromaDB persistent store (529 chunks)
├── notes/                    # Notes vault + RAG source (83 .md files)
│   ├── index.md              # Catalog
│   ├── log.md                # Changelog (newest first)
│   ├── EpsilonGreedy.md
│   ├── Thompson_Sampling.md
│   ├── Markov Decision Process.md
│   ├── gridworld_value_iteration.md
│   ├── MonteCarlo.md
│   ├── TD_Learning.md
│   ├── PolicyGradients.md
│   ├── PyTorch.md
│   ├── a2c_cartpole.md
│   ├── ppo_cartpole.md
│   ├── Q_Learning.md
│   ├── Pendulum.md
│   ├── TransformerAttention.md
│   ├── z3po-api.md
│   ├── z3po-api-startup.md
│   ├── z3po-api-session.md
│   ├── Memory_Management.md
│   ├── GPU-Issue.md
│   ├── Confidence_Guard.md
│   ├── Embed_Config.md
│   ├── Perturbation_Eval.md
│   ├── 9B_vs_4B_Benchmark.md
│   ├── Pinned.md
│   ├── Decisions.md
│   └── Corrections.md
│   ├── Agents_Schema.md
│   ├── Self_Correction.md
│   ├── Open_Book_Experiment.md
│   ├── UPDATES.md
│   ├── NOTES.md
│   └── CHANGELOG.md
├── bandits/                  # Experiment scripts + RAG pipeline (31 .py + router.pkl)
│   ├── epsilon_greedy.py
│   ├── ucb1.py
│   ├── thompson_sampling.py
│   ├── reinforce_cartpole.py
│   ├── a2c_cartpole.py
│   ├── a2c_sb3.py
│   ├── ppo_cartpole.py
│   ├── dqn_cartpole.py
│   ├── q_learning_cartpole.py
│   ├── gridworld_value_iteration.py
│   ├── monte_carlo_gridworld.py
│   ├── pendulum_a2c.py
│   ├── pendulum_sac.py
│   ├── speed_test.py         # Benchmark: tok/s, embed latency, retrieval ms
│   ├── embed.py              # RAG: chunk + embed + upsert
│   ├── retrieve.py           # RAG: query ChromaDB
│   ├── generate.py           # RAG: context → Ollama → answer
│   ├── search_papers.py      # arXiv API, peer-reviewed sources
│   ├── add_to_vault.py       # arXiv ID → note → embed
│   ├── LinUCB.py             # Contextual bandit (ridge regression)
│   ├── EXP3.py               # Adversarial bandit (exponential weights)
│   ├── memory.py               # Module 8: two-buffer rolling summary
│   ├── test_memory.py          # Module 8: 31-turn integration test
│   ├── test_quality.py         # Quality test: checks specific values in answers
│   ├── test_correction.py    # Module 9 integration test (2/2)
│   ├── tool_call.py          # Module 7.1: tool call
│   ├── react_agent.py        # Module 7.2: ReAct loop
│   └── agent_graph.py        # Module 7.3: PocketFlow
│   ├── rerank.py                 # Module 10c: cross-encoder reranker
│   ├── guard.py                  # Module 10d: confidence guard (number-grounding)
│   ├── router.pkl                # Module 10e: random forest model router
│   ├── verify.py                 # Math + fact verification (sympy)
│   ├── perturb.py                # FLIP eval
│   ├── test_perturbation.py      # 30-pair perturbation eval
│   ├── │   ├── │   └── annotate.py               # Ontology annotation
│   ├── vault_health.py           # Vault health score (0-100)
│   ├── log_failure_topic.py      # Append topic to failure_topics.json
│   ├── sync_docs.py              # Auto-sync README scores after eval
│   └── failure_topics.json       # Dynamic arXiv watcher topics
└── tools/                    # Legacy RAG + utilities
    ├── __init__.py
    ├── RESEARCH.md           # Future-use doc for research.py
    ├── embed.py
    ├── retrieve.py
    ├── generate.py
    ├── research.py           # Brave Search → raw/*.md (parked)
    ├── gh_ops.py
    └── git_ops.py
```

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
| RL Curriculum (6 modules) | The agent doesn't just know — it *learns* |
| REINFORCE CartPole | You felt the variance. Now you know why A2C exists. |
| A2C debugging (6 attempts) | The critic is a moving target. Clipping, shared trunks, and GAE exist for a reason. |
| PPO (clipped surrogate) | The clip is the whole point. Bounded updates = no wobble. |
| GPU issue (gfx1035) | The silicon is there. The software hasn't caught up. |
| ReAct loop validated (Dec 7) | The agent decides its own steps. 5 steps, ~84s, correct answer. |
| Module 8 built (Dec 7) | Memory is not the context window. Rolling summary + ChromaDB session store. Cross-session retrieval working. |
| Module 9 built (Dec 7) | A chatbot answers. An agent that corrects itself gets better with every conversation. |
| Vulkan GPU unlocked (Dec 13) | The silicon was there all along. Ollama just hadn't caught up. 0.7 to 8.5 tok/s. The 10x unlock changes everything downstream. |
| Reranker live (Dec 19) | 16-point separation gap. 62ms CPU. Ranking problem solved. |
| Perturbation eval (Dec 19-21) | 30/30 (±1 variance) + 12/12 FLIP. Module retry fixed 0.50 and 39. Pin experiment (Dec 31) confirmed 4B ceiling on "summarize." |
| V1.0 public (Dec 21) | MIT licensed, tagged, pushed. The architecture is done and the door is open. |
| V1.1 (Dec 22) | 3 stable failures fixed. Cost-aware router: 23.6s expected latency. The system gets faster without getting dumber. |
| Mesa/RADV driver upgrade (Dec 25) | 8.5 → 11.4 tok/s (+34%). Same pattern as Vulkan unlock: silicon was there, software hadn't caught up. |
| R1 tool calling broken (Dec 25) | deepseek-r1:8b has no tool-call tokens in its chat template. Ollama 0.40.26 exposed it. Fix: direct-synthesis path (pre-retrieved context, no ReAct, think=False). 169s → 76s. |
| Chunk size experiment (Dec 26) | 400=25, 600=26, 800=26, 1000=25. 600 is the sweet spot. Item 8 closed. |
| V1.1 lock-in (Dec 27) | 29/30 (±1 variance), 0 guard flags (540 samples), 4-path router, add_to_vault (5th tool), test_correction 2/2. |
| Lookup path (Dec 27) | 76% of a simple vault lookup was the model "deciding" to call rag_search. 4th routing path skips ReAct for short queries. 21.6s → 6.5s (3.3× speedup). |
| Temperature=0 + Guard Fixer (Dec 27) | Perturbation variance ±4 → ±1. Guard returns correction_hint naming the specific ungrounded number. 0 flags across 540 samples. |
| Automation suite (Dec 28) | 8/8 parked items built and live. The vault now grows, embeds, commits, and reports itself. One box, zero maintenance. |
| **Jan 1 session (13 items)** | **Router fix, correction override, vault health score, auto-perturbation, z3po-stats, gap detection, self-directed watcher, auto-sync, KD23+KD24. "Capital" contains "api."** |
| Guard as router reward (Dec 28) | Guard-flagged rows get 3× sample_weight in rf.fit(). The router learns from confirmed errors at 3× the rate. The loop is closed. |
| Module 8 live test (Dec 10) | 20-turn session: rolling summary did NOT preserve planted decisions. Fix: auto-log decisions to vault (Option C). |
| Open Book Experiment complete (Dec 10) | 5/5 correct + ball & bat with thinking mode = $0.05. 4B math is sound with thinking budget. |
| Self AI business plan (Dec 10) | Five defensible "self" claims. Distribution: GitHub → AMI → hardware bundle. GPU unlock is the gate. |
> One box. One agent. No cloud. No subscription. Just code and silicon.



## The Session (Dec 10)

### What Z3PO Is

A local-first personal agent that:

- **Knows your stuff** (83 notes, 529 chunks, RAG retrieval)
- **Remembers across sessions** (rolling summary + ChromaDB session store)
- **Corrects itself** (detects "no, that's wrong" → logs → re-embeds → next retrieval pulls the fix)
- **Logs decisions** (detects constraints → writes to Decisions.md → re-embeds → survives summarization)
- **Decides its own steps** (ReAct loop: search, read, answer — not a fixed pipeline)
- **Never leaves your machine** (one box, no cloud, no subscription)

It's not a chatbot. It's not a search engine. It's a **decision-making system grounded in your knowledge** that gets better every time you correct it.

The RL curriculum isn't just study material — it's the operating manual for how the agent thinks. Bandits → explore/exploit (the confidence guard). MDPs → state transitions (context between turns). Policy gradients → the agent optimizes its own behavior over time.

One box. One agent. No cloud. Just code and silicon.

### "Can we build it like you?"

No. Not with a 4B model. The architecture is already right — the gap is the engine.

| Layer | Z3PO has | Frontier model has | Gap |
|-------|----------|--------------------|-----|
| Model | 4B, ~11.4 tok/s (Vulkan) | Frontier, ~100+ tok/s | **~88% of the gap** (speed closed, reasoning remains) |
| Reasoning depth | Hedges, loses thread past ~6 steps | Holds complex multi-step chains | Model size |
| Tool use | ReAct + 6 tools (works, but model fumbles) | Native, reliable, multi-tool | Model size |
| Speed | ~10-15s per answer | ~2s | Model size + GPU |
| Architecture | Vault, guard, memory, correction, ReAct | Same patterns | **Already built** |

**Three paths forward:**

1. **Bigger model, same box.** 18 GB RAM fits Qwen3.5:14B (4-bit, ~9 GB). Architecture doesn't change — just swap the model name.
2. **Hybrid routing. (DONE, Dec 21.)** Random forest router (router.pkl) picks 4B for lookups (7s) or R1 8B for reasoning (~76s) per query. 665 training samples (582 4B / 83 R1), 10 features. New model = new row in router, not new architecture.
3. **Wait for Ollama 14B Vulkan tuning.** Current llamacpp runner may not be fully optimized for 14B on iGPU yet.

**The honest framing:** You're not building a general-purpose reasoning engine with no memory of you. You're building a specialist that *knows your work* and gets better every week. The architecture is done. The model is the only missing piece, and it's a waiting game (gfx1035) or a RAM game (14B quantized). Everything else — the vault, the guard, the memory, the correction loop — is already built and already working.

That's not a consolation. That's the hard part being over.

## Cheat Sheet

| Command | What it does |
|---------|-------------|
| `z3po` | Boot everything |
| `z3poff` | Shutdown |
| `book` | Embed + commit + push |
| `./learn.sh "wrong" "right"` | Log a correction |
| `./new-note.sh "Name" "Topic" "Links"` | Create note + bookkeeping |
| `./vault-status.sh` | Health check |
| `brief` | Cat all key .md files for context (paste into new conversation) |
| `python bandits/routing_log.py` | Routing sample count + model split |
| `z3po-stats` | DuckDB dashboard: path distribution, latency, guard rate, top topics |

> **Note:** `book` is a shell alias in `~/.bashrc`, not a script file.

---

## Cross-References

_Documented: 2026-12-07 — independent implementation, external parallel noted for reference._

| Our Work | External Work | How it shaped Z3PO |
|----------|---------------|-------------------|
| Agent loop | **ReAct** (Yao et al., 2022) | Think→act→observe pattern. Chose free-form over fixed graph. |
| Graph alternative | **PocketFlow** | Validated, chose ReAct for 4B. Would flip at 14B+. |
| RL curriculum | **Zachary Huang** (MSR AI Frontiers) | Module structure: bandits → MDP → MC → TD → policy gradients. |
| Vault pattern | **Karpathy** (wiki/note approach) | Index + log + wikilinks. One source of truth, two consumers. |
| Confidence guard | **spark-rag-guardrail** | Same pattern (cosine threshold), different calibration (0.50 vs 0.40). |
| Query routing | **semantic-router** | Keyword/complexity heuristic, no LLM classifier. |
| PPO + GAE | **Schulman et al.** (2015, 2017) | Clipped surrogate + GAE(0.95). The clip insight → agent design. |
| Embeddings | **nomic-embed-text** (Nomic AI) | 768-dim, 274 MB, local. Chosen for size/speed on 18 GB. |
| Model | **Qwen3.5:4B** (Alibaba) | Thinking mode, tool calling, 256K context. Vulkan-confirmed. |
| Inference | **Ollama** (Vulkan, llamacpp runner) | Local, no cloud. Runner choice = 12× speed difference. |
| RL baselines | **stable-baselines3** | A2C, DQN, SAC comparisons. Custom vs library. |
| Analysis | **DuckDB** | Cross-algorithm comparison. CSV → SQL → DataFrame. |
| Verification | **sympy** | Math claims checked symbolically. Vault facts checked against dict. |
| Decision logging (Module 10) | — | Independent implementation. No external parallel found. |
| `index.md` + `list_notes()` | [Fivetran Agents Schema](https://fivetran.com/docs/transformations/context-layer/agents-schema) — `AGENTS.ROOT` | Self-documenting entry point for agent discovery |
| ChromaDB + nomic-embed-text | Fivetran search indexes | Semantic retrieval over structured context |
| `[[wikilinks]]` between notes | Fivetran Concepts / Entities / Edges | Knowledge graph via plain markdown |
| ReAct loop (`list_notes` → `rag_search`) | Agent queries ROOT → drills down | Same pattern, different substrate |

> Local-first equivalent of a warehouse context layer: one notes vault, one vector store, one agent. No cloud, no MCP, no multi-provider unification.

## V1.0 Test Lock-in (Dec 21)

| Test | Score |
|------|-------|
| FLIP | 3-4/5 |
| Perturbation | 26/30 (±4 variance) |
| Quality | 17/18 |
| Memory | PASS (3-4/4 facts, cross-session) |

**Bugs fixed this session:** 3 runtime (EOF in dqn_cartpole.py, dead return in react_agent.py, format_context in retrieve.py), 25 ruff auto-fixes, .flipbak backup/restore in perturb.py.

## V1.1 Test Lock-in (Dec 27)

| Test | Score |
|------|-------|
| Perturbation | **29/30 (±1)** |
| Guard | **0 / 540 samples** |
| FLIP | 3-4/5 |
| Quality | 17/18 |
| Memory | PASS |
| Correction (integration) | **2/2** |
| Tools | **6** |
| Router paths | **4** |

## V1.3 Test Lock-in (Dec 28)

| Test | V1.0 | V1.3 |
|------|------|------|
| Perturbation | 26/30 (±4) | **30/30 (±1)** |
| Guard | Regular flags | **0 / 540 samples** |
| FLIP | 3-4/5 | **11/12 (±1)** |
| Quality | 17/18 | 17/18 |
| Memory | PASS | PASS |
| Correction (integration) | — | **2/2** |
| Tools | 3 | **6** |
| Router paths | 2 | **4** |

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
| Quality | 17/18 | 17/18 |
| Memory | PASS | PASS |
| Correction (integration) | — | **2/2** |
| Tools | 3 | **6** |
| Router paths | 2 | **4** |

### Stack (data-flow order)

| Layer | What |
|-------|------|
| Hardware | AMD Ryzen 7 6800U, Radeon 680M (gfx1035, 16 CUs, RDNA 2) |
| OS / Driver | Linux, Mesa/RADV (Vulkan) |
| Inference runtime | Ollama 0.40.26 (llamacpp runner, Vulkan, 100% GPU) |
| Models | qwen3.5:4b (default), deepseek-r1:8b (reasoning), nomic-embed-text (embeddings) |
| Vector store | ChromaDB 1.5.9 (file-based, 529 chunks, 6 topics) |
| Reranker | ms-marco-MiniLM-L6-v2 (cross-encoder, 62ms CPU) |
| Router | Random forest (router.pkl, 10 features, 4-path) |
| Guard | guard.py (number-grounding, correction_hint) |
| Agent | ReAct loop (react_agent.py, 6 tools, MAX_STEPS=8) |
| API / UI | FastAPI + Swagger (port 8000) |
| Language | Python 3.14 |
| ML framework | PyTorch (CPU, RL experiments) |
| RL library | stable-baselines3 |
| Analysis | DuckDB (CSV to SQL to DataFrame) |
| Verification | sympy (math checks) |
| Vault | 83 .md files, git-versioned, wikilinks, 6 topics |
| Automation | inotify auto-embed, arXiv watcher (self-directed), thermal watchdog, weekly digest, perf alert, auto-perturbation, vault health score, z3po-stats, gap detection, auto-sync docs |
| VCS | Git to GitHub (Cosmikid/ml-lab) |
