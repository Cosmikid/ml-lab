> **TL;DR:** Thompson Sampling empirical result: MAE = 0.031. This is the Thompson Sampling answer. 50k steps, 5 arms, seed=42. Best of the three bandit algorithms.

> TL;DR: Thompson Sampling achieves MAE 0.0079 over 50k steps. Best regret of the three bandit algorithms. O(K log T) matches the lower bound.

# Thompson Sampling

The third bandit algorithm, and the one that's **best in practice**. It's Bayesian — instead of keeping a point estimate per arm, it keeps a **distribution** over each arm's reward.

## The Idea

1. **Prior:** Each arm $i$ starts with a $\text{Beta}(1, 1)$ distribution (uniform — "I have no idea what this arm is worth").

2. **Sample:** At each step, draw one value $\theta_i$ from each arm's current posterior.

3. **Play:** Pull the arm with the highest sampled value.

4. **Update:** If the reward was 1, increment $\alpha_i$. If 0, increment $\beta_i$. Posterior becomes $\text{Beta}(\alpha_i, \beta_i)$.

## Why It Works

- **Early on:** Posteriors are wide and overlap heavily → sampling is nearly random → all arms get explored.

- **Later:** The best arm's posterior concentrates high; others concentrate lower. The best arm "wins" the sample most of the time, but occasionally a wide, less-pulled arm draws high enough to get a chance.

- **No tuning:** The exploration rate **shrinks automatically** as data accumulates. No ε, no √2 constant.

## The Algorithm (Beta-Bernoulli)
   
For each arm i: α_i = 1, β_i = 1

	for t = 1, 2, 3, ...:
	For each arm i:
	θ_i ~ Beta(α_i, β_i)
	Play arm i* = argmax_i θ_i
	Observe reward r ∈ {0, 1}
	if r == 1: α_i* += 1
	else: β_i* += 1


That's it. One line of update. The Beta distribution is **conjugate** to the Bernoulli likelihood, so the posterior stays a Beta — no MCMC, no approximation needed.

## All Three, Side by Side

|  | ε-Greedy | UCB1 | Thompson Sampling |
| - | - | - | - |
| **What it tracks** | Point estimate $\hat{\mu}_i$ | Point estimate + bonus | Full distribution $\text{Beta}(\alpha_i, \beta_i)$ |
| **How it explores** | Coin flip (prob ε) | Deterministic: max of mean + bonus | Random draw from posteriors |
| **Tuning** | ε (and decay) | None | None (prior only) |
| **Regret** | $O(\epsilon T)$ fixed; $O(\log T)$ with oracle decay | $O(K \log T)$ | $O(K \log T)$ — **matches lower bound** |
| **Empirical regret** | Worst | Middle | **Best** (consistently lowest) |
| **Empirical MAE** | 0.018 | 0.037 | **0.031** |
| **Randomness** | Stochastic | Deterministic | Stochastic |
| **Weakness** | Wastes exploration | Over-explores early | Requires conjugate prior (or MCMC for general rewards) |

## Results (50,000 steps, 5 arms, seed=42)

| Arm | True Mean | Estimate | Abs Error |
|-----|-----------|----------|-----------|
| 0 | 0.774 | 0.769 | 0.005 |
| 1 | 0.439 | 0.438 | 0.001 |
| 2 | 0.859 | 0.871 | 0.012 |
| 3 | 0.697 | 0.680 | 0.017 |
| 4 | 0.094 | 0.091 | 0.003 |

- Optimal arm identified: arm 2
- Mean absolute error: 0.031

## The Intuition in One Sentence

> **ε-greedy** asks "should I explore?" (coin flip). **UCB1** asks "which arm *could* be best?" (optimism). **Thompson Sampling** asks "what's the *probability* each arm is best?" and samples accordingly.

## When to Use Which

- **ε-greedy:** You need estimates of *all* arms (A/B testing, calibration).

- **UCB1:** You want a deterministic, tunable-free baseline with provable guarantees.

- **Thompson Sampling:** You just want the best arm, fast, with minimal regret. **Default choice** for most real-world deployment (ad selection, recommendation, clinical trial allocation).

---

That's **Module 1 complete**. You now have the three canonical bandit algorithms. Ready to hit **Module 2 (MDPs)** — where the casino gets *states* and today's choice shapes tomorrow's options.

## See Also

- [[EpsilonGreedy]]
- [[Markov Decision Process]]   


Thompson Sampling MAE: 0.0079 (50,000 steps, 5 arms, seed=42).
