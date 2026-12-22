import gymnasium as gym
import torch
from torch import nn
from torch.distributions import Categorical


class Policy(nn.Module):
    def __init__(self, state_dim, action_dim):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(state_dim, 128), nn.ReLU(), nn.Linear(128, action_dim)
        )

    def forward(self, x):
        return torch.softmax(self.net(x), dim=-1)


env = gym.make("CartPole-v1")
policy = Policy(4, 2)
optimizer = torch.optim.Adam(policy.parameters(), lr=1e-3)
gamma = 0.99
device = torch.device("cpu")

results = []

for episode in range(5000):
    state, _ = env.reset()
    log_probs, rewards = [], []
    done = False

    while not done:
        state_t = torch.tensor(state, dtype=torch.float32, device=device)
        probs = policy(state_t)
        dist = Categorical(probs)
        action = dist.sample().item()

        log_probs.append(dist.log_prob(torch.tensor(action)))
        state, reward, terminated, truncated, _ = env.step(action)
        rewards.append(reward)
        done = terminated or truncated

    # Compute discounted returns
    G = 0
    returns = []
    for r in reversed(rewards):
        G = r + gamma * G
        returns.insert(0, G)

    # Normalize (baseline)
    returns = torch.tensor(returns, dtype=torch.float32, device=device)
    returns = (returns - returns.mean()) / (returns.std() + 1e-8)

    # Update
    loss = 0
    for lp, ret in zip(log_probs, returns):
        loss -= lp * ret
    loss.backward()
    optimizer.step()
    optimizer.zero_grad()

    if episode % 100 == 0:
        print(f"Episode {episode}: {sum(rewards):.0f}")
        results.append((episode, int(sum(rewards))))

print("Done!")

import csv

with open("reinforce_results.csv", "w") as f:
    w = csv.writer(f)
    w.writerow(['episode', 'reward'])
    for ep, r in results:
        w.writerow([ep, r])
print(f"Saved {len(results)} rows to reinforce_results.csv")
