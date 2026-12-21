import gymnasium as gym
import torch
from torch import nn
from torch.distributions import Categorical


class ActorCritic(nn.Module):
    def __init__(self, state_dim, action_dim):
        super().__init__()
        self.trunk = nn.Sequential(
            nn.Linear(state_dim, 128),
            nn.ReLU(),
            nn.Linear(128, 128),
            nn.ReLU(),
        )
        self.actor_head = nn.Linear(128, action_dim)
        self.critic_head = nn.Linear(128, 1)

    def forward(self, x):
        features = self.trunk(x)
        return torch.softmax(self.actor_head(features), dim=-1), self.critic_head(
            features
        ).squeeze()


def train(
    episodes=3000,
    lr=3e-4,
    gamma=0.99,
    print_every=100,
):
    env = gym.make("CartPole-v1")
    device = torch.device("cpu")

    model = ActorCritic(4, 2).to(device)
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)

    results = []
    for ep in range(episodes):
        state, _ = env.reset()
        done = False

        log_probs, rewards, values = [], [], []

        while not done:
            s_t = torch.tensor(state, dtype=torch.float32, device=device)
            probs, v = model(s_t)
            dist = Categorical(probs)
            action = dist.sample().item()
            log_probs.append(dist.log_prob(torch.tensor(action)))
            values.append(v)

            state, reward, terminated, truncated, _ = env.step(action)
            rewards.append(reward)
            done = terminated or truncated

        # Raw TD errors
        raw_tds = []
        next_v = 0.0
        for t in reversed(range(len(rewards))):
            v_t = values[t].item()
            td = rewards[t] + gamma * next_v - v_t
            raw_tds.insert(0, td)
            next_v = v_t

        # Normalize for actor advantage
        adv = torch.tensor(raw_tds, dtype=torch.float32, device=device)
        adv = (adv - adv.mean()) / (adv.std() + 1e-8)

        # Actor loss
        policy_loss = -(torch.stack(log_probs) * adv).mean()

        # Critic loss: target = r + gamma*V(s') = raw_td + V(s)
        td_targets = (
            torch.tensor(raw_tds, dtype=torch.float32, device=device)
            + torch.stack(values).detach()
        )
        value_loss = nn.MSELoss()(torch.stack(values), td_targets)

        loss = policy_loss + 2.0 * value_loss

        optimizer.zero_grad()
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 0.5)
        optimizer.step()
        results.append((ep+1, int(sum(rewards))))

        if ep % print_every == 0:
            print(
                f"Episode {ep:5d}: reward={sum(rewards):5.0f}  "
                f"policy_loss={policy_loss.item():.4f}  "
                f"value_loss={value_loss.item():.4f}"
            )

    import csv
    with open("a2c_results.csv", "w") as f:
        w = csv.writer(f)
        w.writerow(['episode', 'reward'])
        for ep, r in results:
            w.writerow([ep, r])
    print(f"Saved {len(results)} rows to a2c_results.csv")
    print("Done!")


if __name__ == "__main__":
    train()
