import numpy as np


def thompson_sampling(n_arms=5, n_steps=1000, seed=42):
    rng = np.random.default_rng(seed)
    true_means = rng.uniform(0, 1, n_arms)
    alpha = np.ones(n_arms)   # successes
    beta = np.ones(n_arms)    # failures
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


actions, means, final_vals = thompson_sampling(n_steps=50000)
print(f"True means:  {means.round(3)}")
print(f"Estimates:   {final_vals.round(3)}")
print(f"Best arm:    {np.argmax(means)}, estimated best: {np.argmax(final_vals)}")

mae = np.abs(means - final_vals).mean()
print(f"MAE:         {mae:.4f}")   
