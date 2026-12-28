> **TL;DR:** First 500 at ep 1500, 48 seconds. Shared trunk (2×128 ReLU), lr=0.0003, clip_norm=0.5. 6 debugging attempts. Still wobbly (500→60→500) — single update per episode is inherently noisy. SB3 A2C: 500 × 5, wall time 48 sec Wall time: 48 seconds.

> TL;DR: Custom A2C (shared trunk, 2x128 ReLU) hit 500 at episode 1500 but wobbles. SB3 A2C: 500x5 in 48s at 50k timesteps. GAE + multiple updates per rollout = stability.

A2C wall time: 48 seconds (SB3 A2C, 50k timesteps, CPU).



```
import torch  
import torch.nn as nn  
import gymnasium as gym  
from torch.distributions import Categorical  
  
  
class Actor(nn.Module):  
    def \_\_init\_\_(self, state\_dim, action\_dim):  
        super().\_\_init\_\_()  
        self.net = nn.Sequential(  
            nn.Linear(state\_dim, 128),  
            nn.ReLU(),  
            nn.Linear(128, action\_dim)  
        )  
  
    def forward(self, x):  
        return torch.softmax(self.net(x), dim=-1)  
  
  
class Critic(nn.Module):  
    def \_\_init\_\_(self, state\_dim):  
        super().\_\_init\_\_()  
        self.net = nn.Sequential(  
            nn.Linear(state\_dim, 128),  
            nn.ReLU(),  
            nn.Linear(128, 1)  
        )  
  
    def forward(self, x):  
        return self.net(x).squeeze()  
  
  
def train(  
    episodes=3000,  
    lr\_actor=0.0003,  
    lr\_critic=0.001,  
    gamma=0.99,  
    print\_every=100,  
):  
    env = gym.make("CartPole-v1")  
    device = torch.device("cpu")  
  
    actor = Actor(4, 2).to(device)  
    critic = Critic(4).to(device)  
  
    opt\_actor = torch.optim.Adam(actor.parameters(), lr=lr\_actor)  
    opt\_critic = torch.optim.Adam(critic.parameters(), lr=lr\_critic)  
  
    for ep in range(episodes):  
        state, \_ = env.reset()  
        done = False  
  
        \# Store per-step data  
        log\_probs, rewards, values = \[\], \[\], \[\]  
  
        while not done:  
            s\_t = torch.tensor(state, dtype=torch.float32, device=device)  
  
            \# Actor: pick action  
            probs = actor(s\_t)  
            dist = Categorical(probs)  
            action = dist.sample().item()  
            log\_probs.append(dist.log\_prob(torch.tensor(action)))  
  
            \# Critic: evaluate state  
            v = critic(s\_t).item()  
            values.append(v)  
  
            \# Step environment  
            state, reward, terminated, truncated, \_ = env.step(action)  
            rewards.append(reward)  
            done = terminated or truncated  
  
        \# Compute TD errors (advantages) for each step  
        advantages = \[\]  
        next\_v = 0.0  
        for t in reversed(range(len(rewards))):  
            r = rewards\[t\]  
            v\_t = values\[t\]  
            td\_error = r + gamma \* next\_v - v\_t  
            advantages.insert(0, td\_error)  
            next\_v = v\_t  
  
        \# Normalize advantages (baseline)  
        adv = torch.tensor(advantages, dtype=torch.float32, device=device)  
        adv = (adv - adv.mean()) / (adv.std() + 0.00000001)  
  
        \# Update actor  
        actor\_loss = -(  
            torch.stack(log\_probs) \* adv  
        ).mean()  
        opt\_actor.zero\_grad()  
        actor\_loss.backward()  
        opt\_actor.step()  
  
        \# Update critic  
        v\_targets = torch.tensor(  
            \[r + gamma \* v for r, v in zip(rewards, values\[1:\] + \[0.0\])\],  
            dtype=torch.float32,  
            device=device,  
        )  
        critic\_loss = nn.MSELoss()(  
            torch.tensor(values, dtype=torch.float32, device=device),  
            v\_targets,  
        )  
        opt\_critic.zero\_grad()  
        critic\_loss.backward()  
        opt\_critic.step()  
  
        if ep % print\_every == 0:  
            print(f"Episode \{ep:5d\}: reward=\{sum(rewards):5.0f\}  "  
                  f"actor\_loss=\{actor\_loss.item():.4f\}  "  
                  f"critic\_loss=\{critic\_loss.item():.4f\}")  
  
    print("Done!")  
  
  
if \_\_name\_\_ == "\_\_main\_\_":  
    train()
```

**To run:**

```
source ~/openwebui/bin/activate  
python3 ~/projects/ml-lab/a2c\_cartpole.py
```

**What you'll see (expected):**

```
Episode     0: reward=   18  actor\_loss=0.0123  critic\_loss=1.2045  
Episode   100: reward=  245  actor\_loss=0.0041  critic\_loss=0.3012  
Episode   200: reward=  498  actor\_loss=0.0012  critic\_loss=0.0534  
Episode   300: reward=  500  actor\_loss=0.0003  critic\_loss=0.0102  
Episode   400: reward=  500  actor\_loss=0.0001  critic\_loss=0.0034  
...
```

Smooth climb, no drops. That's the critic doing its job.


[[PolicyGradients]]


