> **TL;DR:** Tabular Q on CartPole: n_bins=10, 10,000 states, BROKEN (most unvisited). DQN (SB3): 157-175 steps at 200k. A2C wins.

> TL;DR: Tabular Q-learning with 10 bins (10000 states) is broken on CartPole. DQN converges slowly and overfits at 500k. A2C is the sweet spot for small environments.

# Module 4 Practical: Q-Learning & DQN on CartPole

## Tabular Q-Learning

### The Approach

- Discretize CartPole's 4D state into bins

- Store Q-values in a lookup table: Q\[state\_index, action\]

- Update: Q\[s,a\] += alpha \* (r + gamma \* max(Q\[s'\]) - Q\[s,a\])

- Policy: argmax\_a Q\[s,a\] (greedy)

- Exploration: epsilon-greedy with decay

### Experiment: 10 bins per dimension (10,000 states)

**Config:** n\_bins=10, alpha=0.1, gamma=0.99, eps decay 0.995, 5000 episodes

| Episode | Eval (greedy) | Epsilon |
| - | - | - |
| 0 | 10 | 0.995 |
| 400 | 139 | 0.134 |
| 1600 | 206 | 0.010 |
| 3600 | 423 | 0.010 |
| 4800 | 197 | 0.010 |


**Test (greedy):** 34, 69, 31, 118, 34 steps

**Result: BROKEN.** Most of the 10,000 states are never visited. Unvisited states have Q=0, so the greedy policy is random in unexplored regions.

### Why It Fails

- 10,000 states × 5000 episodes × ~50 steps/episode = ~250,000 total transitions

- But states are distributed non-uniformly (agent clusters in certain regions)

- Many states get 0 or 1 visits → Q-values are noise

- **Tabular methods need state space \< ~1000 to work reliably**

## DQN (Deep Q-Network)

### The Fix

Replace the table with a neural network. The network **generalizes** to unvisited states based on similarity to visited ones.

- Same Q-Learning update rule

- Neural net approximates Q(s,a)

- Experience replay: store (s, a, r, s') tuples, sample random minibatches

- Target network: separate frozen copy for stable targets

### Experiment: SB3 DQN on CartPole

| Timesteps | Result | Time |
| - | - | - |
| 50k | 69-103 steps | ~15 sec |
| 200k | 157-175 steps | ~60 sec |
| 500k | 18-32 steps (overtrained) | ~150 sec |


**Result: Converges slowly, overfits at high timesteps.** DQN is the wrong tool for CartPole.

## The Comparison (the real lesson)

| Method | Best Result | Timesteps | Why |
| - | - | - | - |
| **A2C (SB3)** | **500 x 5** | 50k (48 sec) | On-policy, direct gradient, fast |
| **DQN (SB3)** | ~160 | 200k | Off-policy, replay buffer lag |
| **Tabular Q** | Broken (34-118) | 5000 episodes | Can't visit 10k states |


### When to Use Which

| Scenario | Best Method |
| - | - |
| Small discrete state space (\< 1000 states) | Tabular Q-Learning |
| Medium discrete/continuous, need speed | **A2C / PPO** (on-policy) |
| Large continuous, pixel inputs, sample efficiency matters | **DQN / SAC** (off-policy) |
| Continuous actions, high-dim | SAC / PPO (not DQN) |


### Key Insight

> Tabular Q-Learning: "I need to see every state to know what to do." DQN: "I've seen *similar* states, so I can guess." A2C: "I don't need to guess — I just need enough fresh experience."

DQN solves the **generalization** problem. A2C solves the **speed** problem. They're different tools for different jobs. CartPole is too simple for DQN to shine — it needs Atari or robotics to justify its complexity.

## Connection to Module 4 (TD Learning)

- Q-Learning update: Q\[s,a\] += alpha \* (r + gamma \* max Q\[s'\] - Q\[s,a\])

- The **max** makes it off-policy (learns the greedy policy regardless of behavior)

- DQN = Q-Learning + neural net + replay buffer + target network

- The TD error (r + gamma \* max Q\[s'\] - Q\[s,a\]) is the same signal that drives the critic in A2C

[[TD_Learning]]