# Epsilon-Greedy Multi-Armed Bandit

> **TL;DR:** 5 arms, 50k steps, ε=0.1 → MAE 0.018, best arm identified. Fixed ε leaks O(εT) regret; 1/√t schedule recovers near-optimal. Z3PO's confidence guard (threshold 0.50) is the same explore/exploit pattern.

## Implementation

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


## Why Fixed ε Leaks Linear Regret

Even after the best arm is obvious, you still waste ε fraction of pulls on random arms forever. That's not a constant offset — it's a *rate*. Every step after convergence still costs ε × (best − random) in expected regret. Multiply by T and you get O(εT). The bound isn't a label; it's the arithmetic of never stopping exploration.

## Decaying ε

The fix: make ε a function of time.

Schedule: Fixed
Formula: ε_t = 0.1
Regret: O(εT) — linear
Schedule: Polynomial
Formula: ε_t = 1/(1+t)^α
Regret: O(T^(1-α/2)) for α < 1
Schedule: 1/√t
Formula: ε_t = 1/√t
Regret: O(√T log T) — near-optimal
Schedule: Exponential
Formula: ε_t = ε₀ · e^(-γt)
Regret: O(log T) if γ tuned right, O(T) if not

1/√t is the sweet spot for the 5-arm, 50k-step setup: explores enough early to identify the best arm, then exploits almost exclusively. No hyperparameter to tune (unlike exponential, where γ is a knife-edge).

## The Exploration Quality Problem

ε-greedy explores *uniformly at random*. It pulls arm 4 (true mean 0.094) just as eagerly as arm 0 (true mean 0.774) whenever the coin flips. It has no notion of *which* arm is uncertain.

Strategy: ε-Greedy
What it explores: Random arm (uniform)
Why it's better: Simple, but wastes pulls on known-bad arms
Strategy: UCB1
What it explores: Arm with highest *confidence upper bound*
Why it's better: Explores the *most uncertain* arm, not a random one
Strategy: Thompson
What it explores: Arm with highest *posterior probability of being best*
Why it's better: Explores in proportion to what's still plausible

This is why Thompson Sampling won your experiment (MAE 0.0079 vs 0.018): it never wastes a pull on an arm it's already confident is bad.

## Edge Cases

ε: 0
Behavior: Pure greedy (argmax)
Failure mode: Gets stuck if early samples mislead (e.g. arm 3 gets a lucky first pull, never re-explored)
ε: 1
Behavior: Pure random
Failure mode: Never exploits; regret = T × (best − mean of all arms)
ε: 0.1 (ours)
Behavior: 90% exploit, 10% explore
Failure mode: Fine for 5 arms; gets worse as K grows (random exploration hits the right arm with probability 1/K)

## Z3PO Connection: The Confidence Guard IS ε-Greedy

Z3PO's two-layer guard is the same pattern:

Z3PO: Similarity distance < 0.50 → inject chunks (exploit vault)
ε-Greedy: ε_t coin flip → exploit (argmax)
Z3PO: Similarity distance > 0.50 → answer from weights (skip retrieval)
ε-Greedy: ε_t coin flip → explore (random arm)
Z3PO: Gray zone 0.44–0.50 → pass chunks, let model judge
ε-Greedy: — (no direct equivalent; closest is a "soft" ε)
Z3PO: Threshold 0.50
ε-Greedy: ε itself

The threshold is your ε. Lower it → more retrieval (more exploration of the vault). Raise it → more direct answers (more exploitation of the model's weights). The guard is not a bug fix; it's the explore/exploit trade-off applied to a knowledge base.

> **Key Insight:** ε-greedy is the simplest policy that balances "use what you know" against "check if you're wrong." Every more sophisticated strategy (UCB, Thompson, Thompson-with-prior) is a refinement of *which* arm to explore, not a rejection of the trade-off itself. Z3PO's guard is the same trade-off with the "arms" being retrieval vs. direct answer.
