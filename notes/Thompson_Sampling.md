> **TL;DR:** Thompson Sampling empirical result: MAE = 0.0079. This is the Thompson Sampling answer. 50k steps, 5 arms, seed=42. Best of the three bandit algorithms.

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

ε-Greedy: **What it tracks**
UCB1: Point estimate $\hat{\mu}_i$
Thompson Sampling: Point estimate + bonus
col3: Full distribution $\text{Beta}(\alpha_i, \beta_i)$
ε-Greedy: **How it explores**
UCB1: Coin flip (prob ε)
Thompson Sampling: Deterministic: max of mean + bonus
col3: Random draw from posteriors
ε-Greedy: **Tuning**
UCB1: ε (and decay)
Thompson Sampling: None
col3: None (prior only)
ε-Greedy: **Regret**
UCB1: $O(\epsilon T)$ fixed; $O(\log T)$ with oracle decay
Thompson Sampling: $O(K \log T)$
col3: $O(K \log T)$ — **matches lower bound**
ε-Greedy: **Empirical regret**
UCB1: Worst
Thompson Sampling: Middle
col3: **Best** (consistently lowest)
ε-Greedy: **Empirical MAE**
UCB1: 0.018
Thompson Sampling: 0.037
col3: **0.0079**
ε-Greedy: **Randomness**
UCB1: Stochastic
Thompson Sampling: Deterministic
col3: Stochastic
ε-Greedy: **Weakness**
UCB1: Wastes exploration
Thompson Sampling: Over-explores early
col3: Requires conjugate prior (or MCMC for general rewards)

## Results (50,000 steps, 5 arms, seed=42)

Arm: 0
True Mean: 0.774
Estimate: 0.769
Abs Error: 0.005
Arm: 1
True Mean: 0.439
Estimate: 0.438
Abs Error: 0.001
Arm: 2
True Mean: 0.859
Estimate: 0.871
Abs Error: 0.012
Arm: 3
True Mean: 0.697
Estimate: 0.680
Abs Error: 0.017
Arm: 4
True Mean: 0.094
Estimate: 0.091
Abs Error: 0.003

- Optimal arm identified: arm 2
- Mean absolute error: 0.0079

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
