
## Local-first machine learning experiments. No cloud dependencies.

A sandbox for testing ML pipelines on an AMD Ryzen 7 6800U with Radeon 680M (RDNA 2, 18 GB RAM). Everything runs locally — inference, embeddings, vector search.

## The Story

[From Blockchain to Machine Learning Local Silicon](STORY.md)

---

## Quick Start

### Prerequisites

| Component | Version | Location |
|-----------|---------|----------|
| Python | 3.14 (ml-lab), 3.12 (OpenWebUI) | system |
| Ollama | latest | `~/.ollama` |
| OpenWebUI | v0.13.5 | `~/openwebui/` |
| numpy | latest | `ml-lab/.venv` |
| Obsidian | latest | flatpak / AppImage |
| gymnasium | latest | `ml-lab/.venv` |
| torch | latest (CPU) | `ml-lab/.venv` | 

### Launch OpenWebUI (Z3PO + RAG)

```bash
~/projects/ml-lab/start-webui.sh
```

→ **http://localhost:8080** (admin login)

### Run the Epsilon-Greedy Agent

```bash
cd ~/ml_projects/bandits
pip install numpy  # first time only
python epsilon_greedy.py
```

### Run REINFORCE on CartPole

```bash
  cd ~/projects/ml-lab
source .venv/bin/activate
python reinforce_cartpole.py
```

### Open Obsidian Vault

```bash
flatpak run md.obsidian.Obsidian
```
→ Open folder as vault: `~/projects/ml-lab/notes/`

---

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│  AMD Ryzen 7 6800U / Radeon 680M (Vulkan) / 18 GB RAM      │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Ollama (qwen3.5:9b)                                       │
│       │                                                     │
│       ▼                                                     │
│  OpenWebUI v0.13.5 (port 8080)                             │
│       │                                                     │
│       ├── Knowledge (RAG)                                   │
│       │     ├── rl-modules/ (6 module .md files)            │
│       │     ├── embed.py (chunk + nomic-embed-text)         │
│       │     ├── ChromaDB (file-based vector store)          │
│       │     ├── retrieve.py (top-5 chunks)                  │
│       │     └── generate.py (Z3PO context → answer)         │
│       │                                                     │
│       └── Z3PO (agent with Intent)                          │
│                                                             │
│  Obsidian vault (~/projects/ml-lab/notes/)                  │
│       │                                                     │
│       ├── 01-bandits/ (ε-greedy, UCB1, Thompson Sampling)   │
│       ├── 02-mdps/                                          │
│       ├── 03-monte-carlo/                                   │
│       ├── 04-td-learning/                                   │
│       ├── 05-policy-gradients/                              │
│       ├── 06-pytorch/                                       │
│       └── experiments/ (results, reward curves)             │
│                                                             │
│  epsilon_greedy.py (standalone, CPU)                        │
│  reinforce_cartpole.py (REINFORCE, CPU)  
│  bandits/ppo_cartpole.py (PPO, CPU)
│  bandits/a2c_cartpole.py (A2C, CPU)
│  app.py (FastAPI RAG server, port 8000)                     │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### RAG Pipeline

```
notes/*.md (RL curriculum modules)
    → embed.py (chunk 1500 chars, paragraph-aware + nomic-embed-text 768-dim)
    → ChromaDB (persistent, file-based, no server)
    → retrieve.py (top-5 most relevant chunks)
    → generate.py (injects context → Z3PO via Ollama → answer)
```

- **`embed.py`** — chunks source files, runs through `nomic-embed-text` (274 MB, GPU), stores in ChromaDB
- **`retrieve.py`** — takes a question, queries ChromaDB, returns top-5 chunks
- **`generate.py`** — takes retrieved chunks + question, calls Ollama, returns Z3PO's answer
- **Knowledge base:** `rl-modules` (6 module files, uploaded to Open WebUI)

### Notes Vault (Obsidian)

Structure follows a local-first wiki pattern (index + log + wikilinks, no plugins):

- **`index.md`** — catalog of all notes, their topics, and outgoing links
- **`log.md`** — append-only changelog (newest first): what was added, when, and what it links to
- **`[[wikilinks]]`** — cross-references between modules (visible in Graph View)
- **No plugins, no cloud sync** — plain `.md` files, git-versioned, readable anywhere

Rationale: the vault is both Z3PO's knowledge base (RAG) and a human-readable curriculum. One source of truth, two consumers. The index/log pattern keeps it lintable without tooling.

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

### Z3PO Verification (RAG Test)

Asked via OpenWebUI: *"What parameters are in the webui?"*

Z3PO (`qwen3.5:9b-rl`) responded:

> The epsilon_greedy function has the following parameters:
>
> - `n_arms` (default: 5): Number of arms in the multi-armed bandit
> - `n_steps` (default: 1000): Number of steps/iterations to run the simulation
> - `eps` (default: 0.1): Exploration rate (epsilon) - probability of random action
> - `seed` (default: 42): Random seed for reproducibility
>
> The function returns a tuple containing `actions` (list of chosen actions), `true_means` (actual reward means), and `values` (running estimates).

All four parameters and the return signature correctly retrieved from the source file via the RAG pipeline.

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

**Result:** Hit 500 (max) by episode 1000. Wobble (500→225→500) is classic REINFORCE variance — full-return gradient is unbiased but noisy.

### Key Observations

| Observation | RL Concept |
|-------------|-----------|
| Hits 500, then drops to 20 | **High variance** in REINFORCE (full-return gradient) |
| Gets better over time but wobbly | Unbiased but noisy → converges slowly |
| Hidden layer converges 3× faster | Policy needs capacity to represent the mapping |
| Would be smoother with A2C/PPO | **TD error as advantage** reduces variance (Module 5) |

### Next Steps

- [x] Lower LR to 3e-4 to reduce wobble
- [x] Implement A2C (actor-critic with TD error baseline)
- [x] Implement PPO (clipped surrogate objective)
- [x] Try Pendulum-v1 (continuous actions — requires policy gradients)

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
   

## RL Curriculum — Roadmap

Based on the works of Zachary Huang (Microsoft Research AI Frontiers, LLM Agents & Systems).

| # | Module | Core Concepts | What Z3PO Learns | Status |
|---|--------|---------------|-----------------|--------|
| **1** | **Multi-Armed Bandits** | Explore vs Exploit, Epsilon-Greedy, UCB, Thompson Sampling | The fundamental trade-off: *try new things* or *stick with what works?* | ✅ Complete |
| **2** | **Markov Decision Processes** | Bellman Equations, State-Action Value (Q), Policy, Discount Factor (gamma) | The casino gets *states*. Today's choice shapes tomorrow's options. | ✅ Complete |
| **3** | **Monte Carlo Learning** | Model-free, On-policy vs Off-policy, Episode-based estimation | The agent learns by *doing* — no model of the world needed. | ✅ Complete |
| **4** | **Temporal-Difference Learning** | Q-Learning, SARSA, Bootstrapping, One-step vs Multi-step | The agent updates estimates *mid-episode*. Faster, more efficient. | ✅ Complete |
| **5** | **Policy Gradients** | REINFORCE, Baselines, Actor-Critic, PPO | The agent learns *behavior* directly. The policy is what gets optimized. | ✅ Complete |
| **6** | **PyTorch** | Tensors, Autograd, Training Loops, Custom Modules | The implementation layer. Everything above, running on CPU. | ✅ Complete |

### Practical Plan

| Module | What We Build | Runs On | Status |
|--------|--------------|---------|--------|
| #1 Bandits | Epsilon-greedy + UCB + Thompson Sampling in Python, 10 arms, plot regret | CPU | ✅ Done |
| #2 MDP | Gridworld solver, Bellman backup, value iteration | CPU | ✅ Done |
| #3 Monte Carlo | Episode-based policy evaluation on Gridworld | CPU | ⬜ |
| #4 TD | Q-Learning on CartPole (Gymnasium) | CPU | ⬜ |
| #5 Policy Gradients | REINFORCE + A2C (custom + SB3) on CartPole | CPU | ✅ Done |
| #6 PyTorch | Neural network policy, Actor-Critic, PPO | CPU | ✅ Done | 

### Z3PO ↔ RL Mapping

| Z3PO Concept | RL Equivalent |
|---|---|
| Intent | Policy (pi) |
| Context (RAG retrieval) | State (s) |
| Action it takes | Action (a) |
| User feedback / task success | Reward (r) |
| Learning from past conversations | Experience replay / TD updates |
| Choosing between responses | Explore vs Exploit |

---

## Z3PO Knowledge Base — Test Questions

Each module has a verification question that tests whether Z3PO's RAG retrieval is pulling from the correct chunk.

| Module | Test Question | Why It Works |
|--------|--------------|--------------|
| **1: Bandits** | "What was the empirical MAE for Thompson Sampling vs UCB1 vs epsilon-greedy in our experiments, and why does Thompson Sampling have the best regret?" | Specific MAE numbers (0.018, 0.037) only exist in our notes. Tests retrieval of the comparison table + explanation. |
| **2: MDP** | "According to our notes, how is a bandit a special case of an MDP, and what does the Bellman equation collapse to in that case?" | The "degenerate MDP" framing and `V(s₀) = max_a R(s₀, a)` is our notes' language. Tests the "Connection to Module 1" section. |
| **3: Monte Carlo** | "What's the difference between first-visit and every-visit Monte Carlo, and what's the importance sampling weight used for off-policy MC?" | First-visit/every-visit distinction + the formula `C(s) = G_t × (π(a|s) / b(a|s))` is specific to our notes. |
| **4: TD Learning** | "What's the bias-variance tradeoff between MC and TD(0), and why does TD have lower variance?" | Tests the comparison table and the "one-step bootstrap vs full episode noise" explanation. |
| **5: Policy Gradients** | "In RLHF what is the state, the action, and the reward? And what is the PPO clip loss formula?" | The state/action/reward mapping for LLMs + the PPO clip formula is our notes' specific framing. |
| **6: PyTorch** | "What's the difference between how the TD error is used in Module 4 vs Module 5?" | Tests the "same number, different target" connection at the bottom of the notes. |
| **7: A2C** | "In A2C, why does the critic use a higher learning rate than the actor, and what happens if the critic loss stays high?" | Tests the LR asymmetry rationale + the "critic must be good enough" dependency. |
| **8: Q-Learning/DQN** | "According to our notes, why did tabular Q-Learning fail on CartPole, and why is DQN the wrong tool for this environment even though it scales?" | Tests the specific failure mode (10k states, unvisited → Q=0) + the "generalization vs speed" distinction. |
| **9: PPO** | "According to our notes, at what episode did PPO first hit 500, what was the wall time, and why does PPO produce a clean 500×5 eval while A2C custom wobbles?" | Episode 1100, 2m 30s, and the 500→60→500 A2C pattern are specific to our notes. Tests cross-note retrieval (PPO + A2C). |   

### Retrieval Results (Nov 29–30, 2026)

| Module | Result |
|--------|--------|
| 1: Bandits | ✅ Pulled MAE numbers + explained conjugate prior |
| 2: MDP | ✅ Pulled all three bullet points + added explanation |
| 3: Monte Carlo | ✅ Pulled formula + first-visit/every-visit + on/off-policy |
| 4: TD Learning | ✅ Pulled bias-variance table + explained lower variance |
| 5: Policy Gradients | ✅ Pulled state/action/reward mapping + PPO clip formula |
| 6: PyTorch | ✅ Pulled "same number, different target" + actor/critic distinction |
| 7: A2C | ✅ Pulled LR rationale + critic loss consequences + TD error dependency | 
| 8: Q-Learning/DQN | ✅ Pulled failure mode + non-uniform distribution + "wrong tool" conclusion |  
| 9: PPO | ✅ Pulled ep 1100, 2m 30s, clip formula + A2C wobble cross-reference |   
---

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

### Debugging Log (the real lesson)

| Attempt | Bug | Fix |
|---------|-----|-----|
| 1 | `.item()` severed computation graph → `RuntimeError: does not require grad` | Store tensors, call `.item()` only in TD loop |
| 2 | Separate actor/critic, lr_critic=1e-3 → critic oscillated (0.3 → 28 → 0.3) | Lower lr_critic to 3e-4 |
| 3 | lr_critic=3e-4 → critic too slow, stuck at reward ~10 for 2700 episodes | Add gradient clipping, raise lr back |
| 4 | Gradient clipping + lr_critic=1e-3 → still oscillated (critic chasing own bootstrap) | Switch to shared trunk architecture |
| 5 | Shared trunk, normalized advantages as critic target → value loss exploded (50 → 897) | Use raw TD targets: `r + γV(s')` |
| 6 | Shared trunk, raw TD targets → hit 500, still wobbly | Accept: single-update-per-episode is inherently noisy |

### Experiment 4: SB3 A2C (stable-baselines3)

**Config:** `A2C("MlpPolicy")`, 50,000 timesteps, default hyperparams, CPU

**Training metrics (final):**
- `value_loss: 2.45e-06`
- `policy_loss: -6.26e-05`
- `entropy_loss: -0.147`
- `time_elapsed: 48 sec`

**Test episodes (post-training):**
```
Episode 1: 500 steps
Episode 2: 500 steps
Episode 3: 500 steps
Episode 4: 500 steps
Episode 5: 500 steps
```
### Custom A2C vs SB3 A2C

| | Custom A2C | SB3 A2C |
|---|---|---|
| **Timesteps** | ~150k (3000 episodes) | 50k |
| **Final reward** | Wobbly (50–500) | **500 × 5** |
| **Value loss** | Oscillated (0.2 → 83.8) | **2.45e-06** |
| **Time** | ~3 min | **48 sec** |
| **Updates per rollout** | 1 | Multiple (every 20 steps) |
| **Advantage estimate** | Raw TD error | GAE (λ-weighted multi-step) |

### Why SB3 Wins

- **Multiple gradient updates per rollout** — averages out single-step noise
- **GAE (Generalized Advantage Estimation)** — smoother advantage than raw one-step TD
- **Entropy bonus scheduling** — controlled exploration that decays over training
- **Proper vectorization** — batched forward passes, better gradient estimates

### Lesson Logged

> A2C is harder than the textbook makes it look. The critic is a moving target that bootstraps from itself. One update per episode is not enough. The debugging process (6 attempts) taught more than any clean run would have. You now understand *why* gradient clipping, shared trunks, and GAE exist.

## Q-Learning & DQN on CartPole

### Experiment 5: Tabular Q-Learning (10 bins, 10,000 states)

**Config:** n_bins=10, alpha=0.1, gamma=0.99, eps decay 0.995, 5000 episodes, CPU

| Episode | Eval (greedy) | Epsilon |
|---------|--------------|---------|
| 0 | 10 | 0.995 |
| 400 | 139 | 0.134 |
| 1600 | 206 | 0.010 |
| 3600 | 423 | 0.010 |

**Test (greedy):** 34, 69, 31, 118, 34 steps

**Result: BROKEN.** 10,000 states, most unvisited. Greedy policy is random in unexplored regions.

### Experiment 6: DQN (SB3)

| Timesteps | Result |
|-----------|--------|
| 50k | 69-103 steps |
| 200k | 157-175 steps |
| 500k | 18-32 steps (overtrained) |

**Result: Converges slowly, overfits at high timesteps. Wrong tool for CartPole.**

### Full Comparison

| Method | Best Result | Timesteps | Verdict |
|--------|------------|-----------|---------|
| **A2C (SB3)** | **500 x 5** | 50k (48 sec) | Best for small discrete/continuous |
| **DQN (SB3)** | ~160 | 200k | Overkill; shines on Atari/robotics |
| **Tabular Q** | Broken | 5000 episodes | Only works < ~1000 states |

### Lesson Logged

> Tabular Q can't scale. DQN scales but is slower on simple tasks. A2C is the sweet spot for small environments. Each tool for a different job — CartPole is too simple for DQN to shine.   

## Pendulum-v1 (Continuous Actions)

### Why This Environment Is Different

CartPole: action = 2 choices (left/right). Pendulum: action = **any number from -1.0 to +1.0** (torque). No Q-table, no DQN. Only policy gradients work.

### Experiment 7: A2C on Pendulum (500k timesteps)

| Episode | Reward |
|---------|--------|
| 1 | -922.4 |
| 2 | -988.3 |
| 3 | -651.8 |
| 4 | -943.6 |
| 5 | -650.0 |

### Experiment 8: SAC on Pendulum (500k timesteps)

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
| **A2C** | **500 x 5** (48 sec) | -650 to -1000 | Discrete actions |
| **SAC** | N/A | **-120 to -242** | **Continuous actions** |

### Lesson Logged

> Each algorithm is a tool for a specific job. A2C for discrete. SAC for continuous. Tabular Q can't scale. DQN is overkill on simple tasks. Knowing which tool to reach for is the skill.

## PPO on CartPole

### Experiment 9: Custom PPO (Clipped Surrogate + GAE)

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

> The clip is what makes PPO "proximal." Without it, a large policy shift in one update can destroy what the agent learned. The clip says: "you can improve, but not by more than 20% in one step." Combined with GAE, you get faster convergence than A2C custom with a clean eval. No wobble.  

## The Through-Line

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
| RL Curriculum (6 modules) | The agent doesn't just know — it *learns* |
| REINFORCE CartPole | You felt the variance. Now you know why A2C exists. |
| A2C debugging (6 attempts) | The critic is a moving target. Clipping, shared trunks, and GAE exist for a reason. |
| PPO (clipped surrogate) | The clip is the whole point. Bounded updates = no wobble. |

> One box. One agent. No cloud. No subscription. Just code and silicon.   

EOF   
