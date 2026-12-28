"""EXP3 — Exponential Weights for Adversarial Bandits.

No stochasticity assumption. Rewards assigned by an adversary.
Regret: O(sqrt(nT log n)) vs O(log T) for UCB/TS.
Shows *why* the stochastic assumption matters.
"""

import numpy as np


def exp3(n_arms=5, n_rounds=5000, eta=0.1, seed=42, adversarial=False):
    rng = np.random.default_rng(seed)
    true_means = rng.uniform(0, 1, n_arms)
    weights = np.ones(n_arms)
    cumulative_reward = 0.0
    cumulative_optimal = 0.0
    counts = np.zeros(n_arms)

    for t in range(n_rounds):
        if rng.random() < eta:
            a = rng.integers(n_arms)
            p = np.ones(n_arms) / n_arms
        else:
            p = weights / weights.sum()
            a = rng.choice(n_arms, p=p)

        if adversarial:
            reward = 0.0 if a == np.argmin(true_means) else 1.0
            optimal = 1.0
        else:
            reward = rng.normal(true_means[a], 0.1)
            optimal = true_means.max()

        cumulative_reward += reward
        cumulative_optimal += optimal
        counts[a] += 1

        for j in range(n_arms):
            weights[j] *= np.exp(eta * reward / p[j])
        weights /= weights.sum()

    regret = cumulative_optimal - cumulative_reward
    return counts, regret, n_rounds


if __name__ == "__main__":
    print("=== Stochastic (same regime as UCB/TS) ===")
    for eta in [0.05, 0.1, 0.2]:
        counts, regret, T = exp3(eta=eta, adversarial=False)
        print(f"eta={eta}: regret={regret:.2f}, counts={counts.astype(int)}")

    print("\n=== Adversarial (no stochasticity) ===")
    for eta in [0.05, 0.1, 0.2]:
        counts, regret, T = exp3(eta=eta, adversarial=True)
        print(f"eta={eta}: regret={regret:.2f}, counts={counts.astype(int)}")
