# Pendulum-v1: Continuous Control

> TL;DR: Pendulum-v1 requires continuous actions. A2C scores -650 to -1000. SAC scores -120 to -242. SAC wins: deterministic policy + entropy bonus + twin Q-networks.

## Why This Environment Is Different

CartPole: action = 2 choices (left/right). Pendulum: action = **any number from -1.0 to +1.0** (torque). No Q-table, no DQN, no argmax. Only policy gradients work.

## The Problem

With continuous actions, you can't compute `max_a Q(s, a)` over an infinite range. The policy network must output a value directly:

- **Stochastic policy (A2C):** outputs Gaussian mean + std, samples from it
- **Deterministic policy (SAC):** outputs one value, adds exploration noise separately

## A2C on Pendulum (500k timesteps)

| Episode | Reward |
|---------|--------|
| 1 | -922.4 |
| 2 | -988.3 |
| 3 | -651.8 |
| 4 | -943.6 |
| 5 | -650.0 |

**Result: Struggling.** Barely above random (~-1600).

## SAC on Pendulum (500k timesteps)

| Episode | Reward |
|---------|--------|
| 1 | -242.6 |
| 2 | -120.3 |
| 3 | -128.6 |
| 4 | -124.1 |
| 5 | -121.5 |

**Result: 5x better than A2C.** Consistently above -130.

## Why SAC Wins

| | A2C | SAC |
|---|-----|-----|
| **Policy** | Stochastic (Gaussian) | Deterministic + exploration noise |
| **Objective** | Maximize reward | Maximize reward + entropy (max-entropy) |
| **Critic** | One (value) | Two (twin Q-networks, min to prevent overestimation) |
| **Off-policy?** | No | Yes (replay buffer) |
| **Best for** | Discrete actions | Continuous actions, robotics |

The max-entropy bonus keeps the policy exploratory. The twin critics prevent Q-value overestimation.

## Connection to Policy Gradients

- SAC is an **actor-critic** method (Module 5 architecture)
- The actor outputs a deterministic action (not a distribution)
- The critic uses **two** Q-networks (twin critics)
- The entropy term in the objective is what makes it "soft" — it regularizes toward exploration

[[PolicyGradients]]
[[TD_Learning]]
EOF   
