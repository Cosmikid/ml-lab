# Pendulum-v1: Continuous Control

## Why This Environment Is Different

CartPole: action = 2 choices (left/right). Pendulum: action = **any number from -1.0 to +1.0** (torque). No Q-table, no DQN, no argmax. Only policy gradients work.

## The Problem

With continuous actions, you can't compute `max_a Q(s, a)` over an infinite range. The policy network must output a value directly:

- **Stochastic policy (A2C):** outputs Gaussian mean + std, samples from it
- **Deterministic policy (SAC):** outputs one value, adds exploration noise separately

## A2C on Pendulum (500k timesteps)

Episode: 1
Reward: -922.4
Episode: 2
Reward: -988.3
Episode: 3
Reward: -651.8
Episode: 4
Reward: -943.6
Episode: 5
Reward: -650.0

**Result: Struggling.** Barely above random (~-1600).

## SAC on Pendulum (500k timesteps)

Episode: 1
Reward: -242.6
Episode: 2
Reward: -120.3
Episode: 3
Reward: -128.6
Episode: 4
Reward: -124.1
Episode: 5
Reward: -121.5

**Result: 5x better than A2C.** Consistently above -130.

## Why SAC Wins

A2C: **Policy**
SAC: Stochastic (Gaussian)
col2: Deterministic + exploration noise
A2C: **Objective**
SAC: Maximize reward
col2: Maximize reward + entropy (max-entropy)
A2C: **Critic**
SAC: One (value)
col2: Two (twin Q-networks, min to prevent overestimation)
A2C: **Off-policy?**
SAC: No
col2: Yes (replay buffer)
A2C: **Best for**
SAC: Discrete actions
col2: Continuous actions, robotics

The max-entropy bonus keeps the policy exploratory. The twin critics prevent Q-value overestimation.

## Connection to Policy Gradients

- SAC is an **actor-critic** method (Module 5 architecture)
- The actor outputs a deterministic action (not a distribution)
- The critic uses **two** Q-networks (twin critics)
- The entropy term in the objective is what makes it "soft" — it regularizes toward exploration

[[PolicyGradients]]
[[TD_Learning]]
EOF   
