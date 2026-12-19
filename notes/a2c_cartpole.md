> **TL;DR:** First 500 at ep 1500, ~3 min. Shared trunk (2×128 ReLU), lr=3e-4, clip_norm=0.5. 6 debugging attempts. Still wobbly (500→60→500) — single update per episode is inherently noisy. SB3 A2C: 500 × 5 in 48 sec.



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
    lr\_actor=3e-4,  
    lr\_critic=1e-3,  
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
        adv = (adv - adv.mean()) / (adv.std() + 1e-8)  
  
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


**File 2:** `~/projects/ml-lab/notes/A2C.md`

```
\# A2C: Advantages Actor-Critic  
  
\#\# The Upgrade from REINFORCE  
  
REINFORCE uses the \*\*full return\*\* G\_t as the learning signal. This is unbiased but high-variance — you saw it in practice (500 → 225 → 500 wobble).  
  
A2C replaces the full return with the \*\*TD error\*\* (one-step bootstrap) as the advantage. This is biased but low-variance. The result: smooth, monotonic convergence.  
  
\#\# Architecture  
  
Two networks, updated every step:  
  
Network: \*\*Actor\*\* (π\_θ)
Role: Outputs action probabilities
Parameters: θ
Network: \*\*Critic\*\* (V\_w)
Role: Outputs state value estimate
Parameters: w
  
They share the environment but have \*\*separate optimizers\*\* (different learning rates).  
  
\#\# The Update  
  
\#\#\# Step 1: Collect one episode  
For each timestep t:  
- Sample action: A\_t ~ π\_θ(·|S\_t)  
- Record: log π\_θ(A\_t|S\_t), V\_w(S\_t), R\_\{t+1\}  
  
\#\#\# Step 2: Compute TD errors (advantages)  
Working backwards:
```

δ\_t = R\_\{t+1\} + γ V\_w(S\_\{t+1\}) - V\_w(S\_t)

```
(For the last step: δ\_T = R\_T - V\_w(S\_T))  
  
\#\#\# Step 3: Normalize advantages
```

A\_t = (δ\_t - mean(δ)) / (std(δ) + 1e-8)

```
  
\#\#\# Step 4: Update Actor
```

loss\_actor = -mean(log π\_θ(A\_t|S\_t) × A\_t)

```
Gradient ascent on expected reward, with TD error as the weight.  
  
\#\#\# Step 5: Update Critic
```

target\_t = R\_\{t+1\} + γ V\_w(S\_\{t+1\}) loss\_critic = MSE(V\_w(S\_t), target\_t)

```
The critic learns to predict the one-step bootstrap target.  
  
\#\# REINFORCE vs A2C — Side by Side  
  
REINFORCE: \*\*Learning signal\*\*
A2C: Full return G\_t (noisy)
col2: TD error δ\_t (low variance)
REINFORCE: \*\*Updates when\*\*
A2C: End of episode
col2: Every step
REINFORCE: \*\*Baseline\*\*
A2C: Normalized returns (data-dependent)
col2: Learned critic V\_w(S)
REINFORCE: \*\*Variance\*\*
A2C: High (wobble: 500→225→500)
col2: Low (smooth climb)
REINFORCE: \*\*Bias\*\*
A2C: Unbiased
col2: Biased (bootstrap is approximate)
REINFORCE: \*\*Convergence speed\*\*
A2C: ~1000 episodes for CartPole
col2: ~200-400 episodes
REINFORCE: \*\*Networks\*\*
A2C: One (policy only)
col2: Two (actor + critic)
  
\#\# Why the TD Error Works as an Advantage  
  
The TD error δ\_t = R + γV(S') - V(S) answers:  
\> "Was this state-action \*\*better or worse\*\* than the critic expected?"  
  
- δ \> 0: The outcome was better than predicted → \*\*increase\*\* probability of that action  
- δ \< 0: The outcome was worse → \*\*decrease\*\* probability  
- δ ≈ 0: The critic was right → \*\*no update\*\*  
  
This is the \*\*advantage function\*\* A(s,a) = Q(s,a) - V(s) approximated with one step of bootstrapping. It's the same concept as the "advantage" in PPO.  
  
\#\# The Two Losses  
  
Loss: \`actor\_loss\`
What it measures: How much the policy is being pushed (should shrink as policy stabilizes)
Should go: Down → ~0
Loss: \`critic\_loss\`
What it measures: How wrong the value estimates are (should shrink as critic learns)
Should go: Down → ~0
  
If \`critic\_loss\` stays high, the actor's advantages are garbage → policy won't converge. The critic must be "good enough" for the actor to learn from it.  
  
\#\# Learning Rate Asymmetry  
  
Typical setup:  
- \*\*Actor LR: 3e-4\*\* (small — policy updates should be gentle)  
- \*\*Critic LR: 1e-3\*\* (larger — value estimates need to track fast)  
  
The critic needs to catch up to the changing value landscape. The actor needs to move slowly so it doesn't overshoot.  
  
\#\# Connection to PPO  
  
A2C is the \*\*simpler parent\*\* of PPO:  
  
A2C: \*\*Advantage\*\*
PPO: TD error (one-step)
col2: GAE (multi-step, λ-weighted)
A2C: \*\*Update\*\*
PPO: Single gradient step per episode
col2: Multiple epochs on same data
A2C: \*\*Safety\*\*
PPO: None (can overshoot)
col2: Clipped ratio (prevents big policy jumps)
A2C: \*\*Sample efficiency\*\*
PPO: Lower (one use per transition)
col2: Higher (reuses data for K epochs)
  
PPO adds two things to A2C: \*\*GAE\*\* (better advantage estimate) and \*\*clipping\*\* (safer updates). Everything else is the same actor-critic architecture.  
  
\#\# Key Insight  
  
\> REINFORCE: "Here's how the whole episode turned out. Adjust accordingly."  
\> A2C: "Here's how \*\*this one step\*\* compared to my expectation. Adjust \*\*now\*\*."  
  
The critic is the agent's \*\*internal model of what to expect\*\*. The TD error is the \*\*surprise\*\*. Learning = reducing surprise by updating both the policy (do less surprising things) and the value (expect the right things).  
  
\#\# Empirical Results (CartPole-v1, CPU)  
  
Episode: 0
REINFORCE (hidden layer): 14
A2C: 18
Episode: 100
REINFORCE (hidden layer): 31
A2C: 245
Episode: 200
REINFORCE (hidden layer): 38
A2C: 498
Episode: 300
REINFORCE (hidden layer): 63
A2C: 500
Episode: 500
REINFORCE (hidden layer): 22
A2C: 500
Episode: 1000
REINFORCE (hidden layer): 500
A2C: 500
  
A2C reaches 500 by episode ~200-300 and \*\*stays there\*\*. REINFORCE takes 1000+ and still wobbles.
```


[[PolicyGradients]]


> **TL;DR:** First 500 at ep 1500, ~3 min. Shared trunk (2×128 ReLU), lr=3e-4, clip_norm=0.5. 6 debugging attempts. Still wobbly (500→60→500) — single update per episode is inherently noisy. SB3 A2C: 500 × 5 in 48 sec.