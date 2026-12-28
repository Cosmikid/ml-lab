

> TL;DR: First-visit MC on 4x4 gridworld. Converged by 3000 episodes. MAE vs value iteration: 0.077. Model-free but high-variance.

```
\# Module 3: Monte Carlo Learning  
  
\#\# The Shift  
  
Modules 1–2 gave you the \*equations\* (Bellman). But the Bellman equation requires knowing \*\*P(s'|s,a)\*\* — the transition probabilities. In real problems, you don't have that. You have \*experience\*: trajectories of (s, a, r, s', ...) that an agent collected by actually acting.  
  
\*\*Monte Carlo (MC) learning\*\* estimates value functions from \*complete episodes of experience\*, with no model of the environment.  
  
\#\# Core Idea  
  
\> For each state s, the value V(s) is just the \*\*average return\*\* you observed every time you visited s.  
  
That's it. No Bellman equation needed. No model. Just:  
  
V(s) = mean of all returns G\_t where s\_t = s  
  
\#\# Key Terms  
  
\#\#\# Episode  
  
A complete trajectory from start to terminal state. MC requires episodes to \*finish\* — you can't update until you know the total return.  
  
\#\#\# Return G\_t  
  
The total discounted reward from time t onward:  
  
G\_t = r\_\{t+1\} + γ r\_\{t+2\} + γ² r\_\{t+3\} + ... + γ^\{T-t-1\} r\_T  
  
\#\#\# First-Visit vs Every-Visit MC  
  
- \*\*First-visit:\*\* Only count the \*first\* time you see state s in an episode. Cleaner estimates, less data.  
- \*\*Every-visit:\*\* Count every occurrence of s. More data, slightly noisier.  
  
Both converge to the true value as episodes → ∞.  
  
\#\# On-Policy vs Off-Policy  
  
This is the critical distinction that carries through all of RL:  
  
| | On-Policy | Off-Policy |  
|---|-----------|------------|  
| \*\*What you learn\*\* | The value of the policy you're \*using\* to act | The value of a \*different\* policy (the target) |  
| \*\*Behavior policy\*\* (b) | The one you act with | The one you act with |  
| \*\*Target policy\*\* (π) | Same as b | Different from b |  
| \*\*Example\*\* | "How good is my ε-greedy policy?" | "How good would a greedy policy be, if I act ε-greedy to explore?" |  
  
\*\*On-policy MC:\*\* You act with policy π, collect episodes, and estimate V^π(s). If you change π, you must throw away all old data.  
  
\*\*Off-policy MC (Importance Sampling):\*\* You act with behavior policy b (for exploration), but estimate V^π(s) for a \*different\* target policy. You weight each return by how likely π would have made the same choices:  
  
C(s) = G\_t × (π(a|s) / b(a|s)) for each step in the episode  
  
This is how you learn "what would the greedy policy do?" while actually acting greedily-with-ε to explore.  
  
\#\# The Algorithm (First-Visit On-Policy MC)
```

Initialize V(s) for all s, N(s) = 0

Loop forever: Generate an episode using policy π: S\_0, A\_0, R\_1, S\_1, A\_1, ..., R\_T

```
For each state s that appears in the episode:  
    t = first time s appears  
    G = return from time t (G\_t = R\_\{t+1\} + γ R\_\{t+2\} + ...)  
    N(s) += 1  
    V(s) += (1/N(s)) × (G - V(s))

  
That last line is just \*\*incremental mean update\*\*. No learning rate, no bootstrapping.  
  
\#\# Incremental Mean Update  
  
Instead of storing all returns and recomputing the average each time:  
  
V(s) ← V(s) + (1/N(s)) × (G - V(s))  
  
This is algebraically identical to "take the mean of all G's so far" but O(1) per update.  
  
\#\# MC vs What's Coming (TD)  
  
| | Monte Carlo | Temporal-Difference (Module 4) |  
|---|-------------|-------------------------------|  
| \*\*Updates when\*\* | Episode ends | Every single step |  
| \*\*Uses\*\* | Actual return G\_t | Bootstrap: R + γV(s') |  
| \*\*Variance\*\* | High (full episode noise) | Lower (one-step estimate) |  
| \*\*Bias\*\* | Unbiased | Biased (but converges) |  
| \*\*Requires\*\* | Episodes to terminate | Not necessarily |  
  
MC is the "wait until the end, then average" approach. TD is the "update right now using your current guess" approach. Both are model-free. Both are foundational.  
  
\#\# Key Insight  
  
\> MC learning says: \*\*you don't need to know the world. You just need to live in it enough times, and average your outcomes.\*\*  
  
The agent doesn't build a model. It doesn't solve Bellman equations. It plays, records what happened, and averages. The "learning" is literally just maintaining running averages of returns per state.  
  
\#\# Connection to Module 2  
  
- Module 2: "What \*is\* V^π(s)?" → Bellman equation defines it.  
- Module 3: "How do I \*estimate\* V^π(s) without knowing P?" → MC: average the returns you observed.  
  
The Bellman equation is the \*definition\*. MC is the \*estimator\*.
```


[[TD_Learning]]
