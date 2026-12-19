> **TL;DR:** Tabular Q on CartPole: n_bins=10, 10,000 states, BROKEN (most unvisited). DQN (SB3): 157-175 steps at 200k. A2C wins.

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

Episode: 0
Eval (greedy): 10
Epsilon: 0.995
Episode: 400
Eval (greedy): 139
Epsilon: 0.134
Episode: 1600
Eval (greedy): 206
Epsilon: 0.010
Episode: 3600
Eval (greedy): 423
Epsilon: 0.010
Episode: 4800
Eval (greedy): 197
Epsilon: 0.010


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

Timesteps: 50k
Result: 69-103 steps
Time: ~15 sec
Timesteps: 200k
Result: 157-175 steps
Time: ~60 sec
Timesteps: 500k
Result: 18-32 steps (overtrained)
Time: ~150 sec


**Result: Converges slowly, overfits at high timesteps.** DQN is the wrong tool for CartPole.

## The Comparison (the real lesson)

Method: **A2C (SB3)**
Best Result: **500 x 5**
Timesteps: 50k (48 sec)
Why: On-policy, direct gradient, fast
Method: **DQN (SB3)**
Best Result: ~160
Timesteps: 200k
Why: Off-policy, replay buffer lag
Method: **Tabular Q**
Best Result: Broken (34-118)
Timesteps: 5000 episodes
Why: Can't visit 10k states


### When to Use Which

Scenario: Small discrete state space (\< 1000 states)
Best Method: Tabular Q-Learning
Scenario: Medium discrete/continuous, need speed
Best Method: **A2C / PPO** (on-policy)
Scenario: Large continuous, pixel inputs, sample efficiency matters
Best Method: **DQN / SAC** (off-policy)
Scenario: Continuous actions, high-dim
Best Method: SAC / PPO (not DQN)


### Key Insight

> Tabular Q-Learning: "I need to see every state to know what to do." DQN: "I've seen *similar* states, so I can guess." A2C: "I don't need to guess — I just need enough fresh experience."

DQN solves the **generalization** problem. A2C solves the **speed** problem. They're different tools for different jobs. CartPole is too simple for DQN to shine — it needs Atari or robotics to justify its complexity.

## Connection to Module 4 (TD Learning)

- Q-Learning update: Q\[s,a\] += alpha \* (r + gamma \* max Q\[s'\] - Q\[s,a\])

- The **max** makes it off-policy (learns the greedy policy regardless of behavior)

- DQN = Q-Learning + neural net + replay buffer + target network

- The TD error (r + gamma \* max Q\[s'\] - Q\[s,a\]) is the same signal that drives the critic in A2C

[[TD_Learning]]