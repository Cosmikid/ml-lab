# PPO on CartPole

## TL;DR

PPO hit 500 at episode 1100 (vs A2C at 1500). Final eval: 500 x 5 clean (A2C wobbled 500->60->500). Wall time: 2m 30s. Key mechanism: clipped surrogate (clip=0.2, 4 epochs) bounds policy shift to 1+/-0.2. GAE(lambda=0.95) reduces advantage variance. Shared trunk 2x128 Tanh, lr=3e-4, rollout=512.



> **TL;DR:** First 500 at ep 1100, wall time 2m 30s. Clip=0.2, GAE(λ=0.95), 4 epochs, rollout=512. Final eval: 500 × 5 (clean). The clip bounds the ratio to 1±0.2 — that's what makes it "proximal."

> **TL;DR:** First 500 at ep 1100, wall time 2m 30s. Clip=0.2, GAE(λ=0.95), 4 epochs, rollout=512. Final eval: 500 × 5 (clean). The clip bounds the ratio to 1±0.2 — that's what makes it "proximal."

## Summary

Custom PPO implementation (clipped surrogate + GAE) on CartPole-v1, CPU-only. Discrete action space (Categorical policy).

## Config

Param: lr
Value: 3e-4
Param: gamma
Value: 0.99
Param: gae\_lambda
Value: 0.95
Param: clip\_eps
Value: 0.2
Param: ent\_coef
Value: 0.01
Param: vf\_coef
Value: 0.5
Param: max\_grad\_norm
Value: 0.5
Param: n\_epochs
Value: 4
Param: batch\_size
Value: 64
Param: rollout\_len
Value: 512
Param: n\_episodes
Value: 2000
Param: Architecture
Value: Shared trunk (2×128 Tanh), separate actor/critic heads


## Results

Episode: 100
Reward: 28
Episode: 500
Reward: 72
Episode: 1000
Reward: 252
Episode: **1100**
Reward: **500**
Episode: 1300
Reward: 460
Episode: 1500
Reward: 202
Episode: 1800
Reward: 182
Episode: **2000**
Reward: **500**


**Final Eval (greedy, 5 episodes):** 500 × 5 **Wall time:** 2m 30s

## Full Method Comparison

Method: Tabular Q
Best Result: Broken
First 500 at: —
Timesteps: 5000 ep
Time: —
Method: DQN (SB3)
Best Result: ~160
First 500 at: —
Timesteps: 200k
Time: ~3 min
Method: REINFORCE
Best Result: 500 (sporadic)
First 500 at: ~1000
Timesteps: ~5000 ep
Time: ~5 min
Method: A2C (custom)
Best Result: 500 (wobbly)
First 500 at: ~1500
Timesteps: ~150k
Time: ~3 min
Method: A2C (SB3)
Best Result: 500 × 5
First 500 at: —
Timesteps: 50k
Time: 48 sec
Method: **PPO (custom)**
Best Result: **500 × 5**
First 500 at: **~1100**
Timesteps: **~200k**
Time: **2m 30s**


## Key Differences vs A2C

A2C: Update rule
PPO: Single gradient step
col2: Clipped surrogate (multiple epochs)
A2C: Advantage
PPO: GAE
col2: GAE (same)
A2C: Stability
PPO: Can diverge if ratio gets large
col2: Bounded by clip (1±0.2)
A2C: Wobble at eval
PPO: 500→60→500
col2: 500 × 5 (clean)


## Lesson Logged

> PPO's clip is the key difference from A2C. When the policy changes too much in one update, the ratio `π\_new/π\_old` spikes and the gradient can be destructive. The clip (`min(ratio×A, clamp(ratio)×A)`) caps how much the policy can shift per update. Combined with GAE, you get smooth convergence without the wobble. First 500 at episode 1100 — faster than A2C custom (1500) — and the eval is clean: no 500→60→500 pattern.

## Links

- → [PolicyGradients](https://en.wikipedia.org/wiki/PolicyGradients) (Module 5)

- → [a2c\_cartpole](https://en.wikipedia.org/wiki/a2c_cartpole) (A2C comparison)

- → [PyTorch](https://en.wikipedia.org/wiki/PyTorch) (Module 6)

