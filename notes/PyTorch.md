

> TL;DR: PyTorch tensors, autograd, training loops. The implementation layer for all RL experiments. Learning rate 0.0003 for actor, 0.001 for critic in custom A2C.

```
  
\# Module 6: PyTorch — The Implementation Layer  
  
\#\# Why PyTorch  
  
Modules 1-5 were math. This module is the \*\*code that makes it run\*\*. PyTorch is the dominant framework for RL research because:  
  
- \*\*Autograd:\*\* Automatic differentiation (you get gradients for free)  
- \*\*Tensors:\*\* GPU-accelerated arrays  
- \*\*Dynamic graphs:\*\* Normal Python control flow (if/else, loops) with gradients  
- \*\*Ecosystem:\*\* torch.nn for neural networks, torch.optim for gradient descent, Gymnasium for environments  
  
\#\# Core Concepts  
  
\#\#\# Tensors  
  
\`\`\`python  
import torch  
  
x = torch.tensor(\[1.0, 2.0, 3.0\])  
x = torch.randn(4, 3)  
x = torch.zeros(2, 2, requires\_grad=True)
```

### Autograd

```
x = torch.tensor(3.0, requires\_grad=True)  
y = x \*\* 2 + 2 \* x  
y.backward()  
print(x.grad)  \# tensor(10.)  -\>  2x + 2 at x=3
```

This is how you get the policy gradient. Build the log-probability as a tensor expression, call `.backward()`, PyTorch gives you the gradient.

### Neural Network Modules

```
import torch.nn as nn  
  
class PolicyNet(nn.Module):  
    def \_\_init\_\_(self, state\_dim, action\_dim):  
        super().\_\_init\_\_()  
        self.net = nn.Sequential(  
            nn.Linear(state\_dim, 128),  
            nn.ReLU(),  
            nn.Linear(128, action\_dim)  
        )  
  
    def forward(self, x):  
        return torch.softmax(self.net(x), dim=-1)  
  
class ValueNet(nn.Module):  
    def \_\_init\_\_(self, state\_dim):  
        super().\_\_init\_\_()  
        self.net = nn.Sequential(  
            nn.Linear(state\_dim, 128),  
            nn.ReLU(),  
            nn.Linear(128, 1)  
        )  
  
    def forward(self, x):  
        return self.net(x).squeeze()
```

### Training Loop Pattern

```
optimizer = torch.optim.Adam(policy\_net.parameters(), lr=0.0003)  
  
for episode in range(10000):  
    state = env.reset()  
    done = False  
  
    while not done:  
        probs = policy\_net(state)  
        action = torch.multinomial(probs, 1).item()  
        next\_state, reward, done, \_, \_ = env.step(action)  
        trajectory.append((state, action, reward))  
        state = next\_state  
  
    update(trajectory)
```

## Mapping Modules to Code

| Module | What you implement in PyTorch |
| - | - |
| **1 (Bandits)** | Arrays for alpha, beta, mu, n. `torch.distributions.Beta` for Thompson Sampling. |
| **2 (MDPs)** | Define the environment: states, actions, transitions, rewards. Or use Gymnasium. |
| **3 (Monte Carlo)** | Store episodes in a list. Compute returns with a backward loop. Update V(s) with incremental mean. |
| **4 (TD / Q-Learning)** | A Q tensor or nn.Module. Update: `Q\[s,a\] += alpha \* (r + gamma \* Q\[s',a'\].max() - Q\[s,a\])` |
| **5 (Policy Gradients)** | PolicyNet + ValueNet. `loss = -(log\_prob \* advantage).mean()`, `loss.backward()`, `optimizer.step()` |


## Gymnasium (the Environment API)

```
import gymnasium as gym  
  
env = gym.make("CartPole-v1")  
state, \_ = env.reset()  
state, reward, terminated, truncated, info = env.step(action)
```

Common environments:

- `CartPole-v1` — 4D state, 2 actions. Classic.

- `LunarLander-v2` — 8D state, 4 actions. Harder.

- `Pendulum-v1` — 3D state, **continuous** action. Requires policy gradients.

## Your Hardware: AMD Rembrandt (Radeon 680M iGPU)

- **ROCm is NOT officially supported** on the Rembrandt iGPU for PyTorch training.

- For all RL learning exercises (CartPole, LunarLander, bandits), **CPU is fine.**

- `device = torch.device("cpu")`

- You will NOT see `torch.cuda.is\_available() -\> True` on this machine.

- The GPU matters when training a 9B parameter LLM — not when learning what a TD error is.

## A Complete REINFORCE Example (CartPole)

```
import torch  
import torch.nn as nn  
import gymnasium as gym  
from torch.distributions import Categorical  
  
class Policy(nn.Module):  
    def \_\_init\_\_(self, state\_dim, action\_dim):  
        super().\_\_init\_\_()  
        self.net = nn.Sequential(  
            nn.Linear(state\_dim, 128),  
            nn.ReLU(),  
            nn.Linear(128, action\_dim)  
        )  
  
    def forward(self, x):  
        return torch.softmax(self.net(x), dim=-1)  
  
env = gym.make("CartPole-v1")  
policy = Policy(4, 2)  
optimizer = torch.optim.Adam(policy.parameters(), lr=0.001)  
gamma = 0.99  
device = torch.device("cpu")  
  
for episode in range(5000):  
    state, \_ = env.reset()  
    log\_probs, rewards = \[\], \[\]  
    done = False  
  
    while not done:  
        state\_t = torch.tensor(state, dtype=torch.float32, device=device)  
        probs = policy(state\_t)  
        dist = Categorical(probs)  
        action = dist.sample().item()  
        log\_probs.append(dist.log\_prob(torch.tensor(action)))  
        state, reward, terminated, truncated, \_ = env.step(action)  
        rewards.append(reward)  
        done = terminated or truncated  
  
    G = 0  
    returns = \[\]  
    for r in reversed(rewards):  
        G = r + gamma \* G  
        returns.insert(0, G)  
  
    returns = torch.tensor(returns, dtype=torch.float32, device=device)  
    returns = (returns - returns.mean()) / (returns.std() + 0.00000001)  
  
    loss = 0  
    for lp, ret in zip(log\_probs, returns):  
        loss -= lp \* ret  
    loss.backward()  
    optimizer.step()  
    optimizer.zero\_grad()  
  
    if episode % 100 == 0:  
        print(f"Episode \{episode\}: \{sum(rewards):.0f\}")  
  
print("Done!")
```

## Key Insight

> The math in Modules 1-5 is **what** you're doing. PyTorch is **how** you do it. Every algorithm is: build a tensor graph -\> call `.backward()` -\> step the optimizer. The "learning" is just gradient descent on a loss that encodes your RL objective.

## What You Can Build Now

With all 6 modules, you can implement:

1. **Thompson Sampling** for a real A/B test (10 lines, no PyTorch needed)

2. **Q-Learning** on CartPole (tabular, 30 lines)

3. **REINFORCE / A2C** on CartPole (neural, 50 lines)

4. **PPO** on LunarLander (100+ lines, or use `stable-baselines3`)

The next step: pick an environment, implement one algorithm end-to-end, and watch the reward curve climb.

## Connection to Module 5

- Module 4 (TD): delta = R + gamma\*V(S') - V(S) -\> used to update the **value function**

- Module 5 (PG): delta = R + gamma\*V(S') - V(S) -\> used to update the **policy** (as the advantage signal)

**Same number, different target.** The critic learns V. The actor learns pi. They work together. 

[[PolicyGradients]]

[[TD_Learning]]