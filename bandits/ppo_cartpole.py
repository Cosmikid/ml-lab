"""PPO on CartPole — Clipped Surrogate + GAE (Discrete Actions)."""

import torch
import torch.nn as nn
import numpy as np
import gymnasium as gym

# ─── Hyperparameters ───────────────────────────────────────────────
lr = 3e-4
gamma = 0.99
gae_lambda = 0.95
clip_eps = 0.2
ent_coef = 0.01
vf_coef = 0.5
max_grad_norm = 0.5
n_epochs = 4
batch_size = 64
rollout_len = 512
n_episodes = 2000


# ─── Model ─────────────────────────────────────────────────────────
class ActorCritic(nn.Module):
    def __init__(self, obs_dim, act_dim):
        super().__init__()
        self.trunk = nn.Sequential(
            nn.Linear(obs_dim, 128), nn.Tanh(),
            nn.Linear(128, 128), nn.Tanh(),
        )
        self.actor = nn.Linear(128, act_dim)
        self.critic = nn.Linear(128, 1)

    def forward(self, x):
        h = self.trunk(x)
        logits = self.actor(h)
        value = self.critic(h)
        return logits, value

    def get_action_and_value(self, x, action=None):
        logits, value = self.forward(x)
        dist = torch.distributions.Categorical(logits=logits)
        if action is None:
            action = dist.sample()
        log_prob = dist.log_prob(action)
        entropy = dist.entropy()
        return action, log_prob, entropy, value


# ─── GAE ───────────────────────────────────────────────────────────
def compute_gae(rewards, values, dones, last_value):
    advantages = torch.zeros(len(rewards))
    gae = 0
    for t in reversed(range(len(rewards))):
        next_value = last_value if t == len(rewards) - 1 else values[t + 1]
        delta = rewards[t] + gamma * next_value * (1 - dones[t]) - values[t]
        gae = delta + gamma * gae_lambda * (1 - dones[t]) * gae
        advantages[t] = gae
    returns = advantages + values
    return advantages, returns


# ─── Training Loop ─────────────────────────────────────────────────
def main():
    env = gym.make("CartPole-v1")
    obs_dim = env.observation_space.shape[0]
    act_dim = env.action_space.n

    model = ActorCritic(obs_dim, act_dim)
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)

    episode = 0
    obs, _ = env.reset(seed=42)
    ep_reward = 0

    buffer_obs = []
    buffer_actions = []
    buffer_rewards = []
    buffer_dones = []
    buffer_log_probs = []
    buffer_values = []

    while episode < n_episodes:
        action, log_prob, entropy, value = model.get_action_and_value(
            torch.tensor(obs, dtype=torch.float32).unsqueeze(0)
        )
        action = action.squeeze(0).item()

        next_obs, reward, terminated, truncated, _ = env.step(action)
        done = terminated or truncated

        buffer_obs.append(obs)
        buffer_actions.append(action)
        buffer_rewards.append(reward)
        buffer_dones.append(float(done))
        buffer_log_probs.append(log_prob.item())
        buffer_values.append(value.item())

        ep_reward += reward
        obs = next_obs

        if done:
            episode += 1
            if episode % 100 == 0:
                print(f"Episode {episode:4d} | Reward: {ep_reward:3.0f}")
            ep_reward = 0
            obs, _ = env.reset()
            continue

        if len(buffer_rewards) >= rollout_len:
            with torch.no_grad():
                last_value = model.get_action_and_value(
                    torch.tensor(obs, dtype=torch.float32).unsqueeze(0)
                )[1].item()

            obs_t = torch.tensor(buffer_obs, dtype=torch.float32)
            act_t = torch.tensor(buffer_actions, dtype=torch.long)
            rew_t = torch.tensor(buffer_rewards, dtype=torch.float32)
            done_t = torch.tensor(buffer_dones, dtype=torch.float32)
            logp_t = torch.tensor(buffer_log_probs, dtype=torch.float32)
            val_t = torch.tensor(buffer_values, dtype=torch.float32)

            advantages, returns = compute_gae(rew_t, val_t, done_t, last_value)
            advantages = (advantages - advantages.mean()) / (advantages.std() + 1e-8)

            n = len(buffer_rewards)
            for epoch in range(n_epochs):
                indices = torch.randperm(n)
                for start in range(0, n, batch_size):
                    mb = indices[start:start + batch_size]

                    logits, new_value = model(obs_t[mb])
                    dist = torch.distributions.Categorical(logits=logits)
                    new_log_prob = dist.log_prob(act_t[mb])
                    entropy = dist.entropy()

                    ratio = torch.exp(new_log_prob - logp_t[mb])
                    surr1 = ratio * advantages[mb]
                    surr2 = torch.clamp(ratio, 1 - clip_eps, 1 + clip_eps) * advantages[mb]
                    policy_loss = -torch.min(surr1, surr2).mean()

                    value_loss = nn.functional.mse_loss(new_value.squeeze(-1), returns[mb])
                    entropy_loss = entropy.mean()

                    loss = policy_loss + vf_coef * value_loss - ent_coef * entropy_loss
                    optimizer.zero_grad()
                    loss.backward()
                    nn.utils.clip_grad_norm_(model.parameters(), max_grad_norm)
                    optimizer.step()

            buffer_obs, buffer_actions = [], []
            buffer_rewards, buffer_dones = [], []
            buffer_log_probs, buffer_values = [], []

    print("\n── Final Eval (5 episodes) ──")
    results = []
    for i in range(5):
        obs, _ = env.reset(seed=100 + i)
        ep_reward = 0
        done = False
        while not done:
            with torch.no_grad():
                logits, _ = model(
                    torch.tensor(obs, dtype=torch.float32).unsqueeze(0)
                )
            action = torch.distributions.Categorical(logits=logits).mode.item()
            obs, reward, terminated, truncated, _ = env.step(action)
            ep_reward += reward
            done = terminated or truncated
        print(f"  Episode {i+1}: {ep_reward:.0f}")

        results.append((i+1, int(ep_reward)))
    env.close()
import csv
with open("ppo_results.csv", "w") as f:
    w = csv.writer(f)
    w.writerow(['episode', 'reward'])
    for ep, r in results:
        w.writerow([ep, r])
print(f"Saved {len(results)} rows to ppo_results.csv")



if __name__ == "__main__":
    main()   
import csv
with open("ppo_results.csv", "w") as f:
    w = csv.writer(f)
    w.writerow(["episode", "reward"])
    for ep, r in results:
        w.writerow([ep, r])
print(f"Saved {len(results)} rows to ppo_results.csv")
