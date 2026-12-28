"""LinUCB — Contextual Bandit (ridge regression + confidence width).

The router is a contextual bandit. Ridge regression is the linear case.
The random forest is the non-linear case. Same problem, different function class.
"""

import numpy as np


def linucb(n_arms=3, d=5, n_rounds=2000, alpha=1.0, seed=42):
    rng = np.random.default_rng(seed)
    true_w = rng.normal(0, 1, (n_arms, d))
    A = [np.eye(d) for _ in range(n_arms)]
    b = [np.zeros(d) for _ in range(n_arms)]
    counts = np.zeros(n_arms)
    cumulative_reward = 0.0
    cumulative_optimal = 0.0

    for t in range(n_rounds):
        x = rng.normal(0, 1, d)
        rewards = true_w @ x + rng.normal(0, 0.1)
        optimal = rewards.max()
        cumulative_optimal += optimal

        scores = np.zeros(n_arms)
        for a in range(n_arms):
            A_inv = np.linalg.inv(A[a])
            theta = A_inv @ b[a]
            mu = theta @ x
            width = alpha * np.sqrt(x @ A_inv @ x)
            scores[a] = mu + width
        a = np.argmax(scores)
        r = rewards[a]
        cumulative_reward += r

        A[a] += np.outer(x, x)
        b[a] += r * x
        counts[a] += 1

    regret = cumulative_optimal - cumulative_reward
    return counts, regret, n_rounds


if __name__ == "__main__":
    for alpha in [0.5, 1.0, 2.0]:
        counts, regret, T = linucb(alpha=alpha)
        print(f"alpha={alpha}: regret={regret:.2f}, counts={counts.astype(int)}")
