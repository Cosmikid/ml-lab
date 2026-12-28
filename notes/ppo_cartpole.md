# PPO on CartPole

> TL;DR: Custom PPO (clipped surrogate, GAE lambda=0.95) hit 500 at episode 1100, wall time 2m 30s. Final eval: 500x5. The clip is what makes PPO proximal. Original paper: "Proximal Policy Optimization Algorithms" by Schulman et al., 2017 (arXiv:1707.06347). GAE paper: "High-Dimensional Continuous Control Using Generalized Advantage Estimation" by Schulman, Wolski, Dhariwal, Radford, Klimov, 2015 (arXiv:1506.02438, ICLR 2016).

## TL;DR

PPO hit 500 at episode 1100 (vs A2C at 1500). Final eval: 500 x 5 clean (A2C wobbled 500->60->500). Wall time: 2m 30s. Key mechanism: clipped surrogate (clip=0.2, 4 epochs) bounds policy shift to 1+/-0.2. GAE(lambda=0.95) reduces advantage variance. Shared trunk 2x128 Tanh, lr=0.0003, rollout=512.



> **TL;DR:** First 500 at ep 1100, wall time 2m 30s. Clip=0.2, GAE(λ=0.95), 4 epochs, rollout=512. Final eval: 500 × 5 (clean). The clip bounds the ratio to 1±0.2 — that's what makes it "proximal."

> **TL;DR:** First 500 at ep 1100, wall time 2m 30s. Clip=0.2, GAE(λ=0.95), 4 epochs, rollout=512. Final eval: 500 × 5 (clean). The clip bounds the ratio to 1±0.2 — that's what makes it "proximal."

## Summary

Custom PPO implementation (clipped surrogate + GAE) on CartPole-v1, CPU-only. Discrete action space (Categorical policy).

## Config

| Param | Value |
| - | - |
| lr | 0.0003 |
| gamma | 0.99 |
| gae\_lambda | 0.95 |
| clip\_eps | 0.2 |
| ent\_coef | 0.01 |
| vf\_coef | 0.5 |
| max\_grad\_norm | 0.5 |
| n\_epochs | 4 |
| batch\_size | 64 |
| rollout\_len | 512 |
| n\_episodes | 2000 |
| Architecture | Shared trunk (2×128 Tanh), separate actor/critic heads |


## Results

| Episode | Reward |
| - | - |
| 100 | 28 |
| 500 | 72 |
| 1000 | 252 |
| **1100** | **500** |
| 1300 | 460 |
| 1500 | 202 |
| 800 | 182 |
| **2000** | **500** |


**Final Eval (greedy, 5 episodes):** 500 × 5 **Wall time:** 2m 30s

## Full Method Comparison

| Method | Best Result | First 500 at | Timesteps | Time |
| - | - | - | - | - |
| Tabular Q | Broken | — | 5000 ep | — |
| DQN (SB3) | ~160 | — | 200k | ~3 min |
| REINFORCE | 500 (sporadic) | ~1000 | ~5000 ep | ~5 min |
| A2C (custom) | 500 (wobbly) | ~1500 | ~150k | ~3 min |
| A2C (SB3) | 500 × 5 | — | 50k | 48 sec |
| **PPO (custom)** | **500 × 5** | **~1100** | **~200k** | **2m 30s** |


## Key Differences vs A2C

|  | A2C | PPO |
| - | - | - |
| Update rule | Single gradient step | Clipped surrogate (multiple epochs) |
| Advantage | GAE | GAE (same) |
| Stability | Can diverge if ratio gets large | Bounded by clip (1±0.2) |
| Wobble at eval | 500→60→500 | 500 × 5 (clean) |


## Lesson Logged

> PPO's clip is the key difference from A2C. When the policy changes too much in one update, the ratio `π\_new/π\_old` spikes and the gradient can be destructive. The clip (`min(ratio×A, clamp(ratio)×A)`) caps how much the policy can shift per update. Combined with GAE, you get smooth convergence without the wobble. First 500 at episode 1100 — faster than A2C custom (1500) — and the eval is clean: no 500→60→500 pattern.

## Links

- → [PolicyGradients](https://en.wikipedia.org/wiki/PolicyGradients) (Module 5)

- → [a2c\_cartpole](https://en.wikipedia.org/wiki/a2c_cartpole) (A2C comparison)

- → [PyTorch](https://en.wikipedia.org/wiki/PyTorch) (Module 6)

