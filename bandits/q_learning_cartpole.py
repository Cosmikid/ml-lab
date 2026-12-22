import gymnasium as gym
import numpy as np

env = gym.make("CartPole-v1")
n_bins = 10
alpha = 0.1
gamma = 0.99
epsilon_start = 1.0
epsilon_end = 0.01
epsilon_decay = 0.995


def discretize(state):
    x, v, theta, omega = state
    x_bin = min(int((x + 2.4) / 4.8 * n_bins), n_bins - 1)
    v_bin = min(int((v + 2.0) / 4.0 * n_bins), n_bins - 1)
    t_bin = min(int((theta + np.pi / 2) / np.pi * n_bins), n_bins - 1)
    w_bin = min(int((omega + 4.0) / 8.0 * n_bins), n_bins - 1)
    return (x_bin, v_bin, t_bin, w_bin)


def state_index(s):
    x_bin, v_bin, t_bin, w_bin = s
    return ((x_bin * n_bins + v_bin) * n_bins + t_bin) * n_bins + w_bin


n_states = n_bins**4
n_actions = 2
Q = np.zeros((n_states, n_actions))
epsilon = epsilon_start

results = []

for episode in range(5000):
    state, _ = env.reset()
    done = False

    while not done:
        s = state_index(discretize(state))

        if np.random.random() < epsilon:
            action = np.random.randint(n_actions)
        else:
            action = np.argmax(Q[s])

        next_state, reward, terminated, truncated, _ = env.step(action)
        ns = state_index(discretize(next_state))
        done = terminated or truncated

        Q[s, action] += alpha * (
            reward + gamma * (0 if done else Q[ns].max()) - Q[s, action]
        )

        state = next_state

    epsilon = max(epsilon_end, epsilon * epsilon_decay)

    if episode % 200 == 0:
        s, _ = env.reset()
        d = False
        steps = 0
        while not d:
            sd = state_index(discretize(s))
            a = np.argmax(Q[sd])
            s, _, t, tr, _ = env.step(a)
            steps += 1
            d = t or tr
        print(f"Episode {episode:5d}: eval={steps:3d}  eps={epsilon:.3f}")
        results.append((episode, int(steps)))

print("\n--- Test (greedy) ---")
for i in range(5):
    state, _ = env.reset()
    done = False
    steps = 0
    while not done:
        s = state_index(discretize(state))
        action = np.argmax(Q[s])
        state, _, terminated, truncated, _ = env.step(action)
        steps += 1
        done = terminated or truncated
    print(f"Episode {i + 1}: {steps} steps")

print("\nDone!")

import csv

with open("q_learning_results.csv", "w") as f:
    w = csv.writer(f)
    w.writerow(['episode', 'eval_steps'])
    for ep, r in results:
        w.writerow([ep, r])
print(f"Saved {len(results)} rows to q_learning_results.csv")
