# Gridworld — Value Iteration

## TL;DR

4x4 stochastic gridworld, gamma=0.9, step reward=-0.04, 80/10/10 transitions. Terminals: (0,0)=-1, (3,3)=+1. Value iteration converged at Bellman delta=converged. Optimal policy: straight-line toward (3,3). Key insight: a bandit is a degenerate MDP (one state, no transitions).



> **TL;DR:** 4×4 grid, γ=0.9, stochastic 80/10/10. Converged Δ = converged. Optimal policy heads to (3,3). A bandit is a degenerate MDP (one state, no transitions).

> **TL;DR:** 4×4 grid, γ=0.9, stochastic 80/10/10. Converged Δ = converged. Optimal policy heads to (3,3). A bandit is a degenerate MDP (one state, no transitions).

## Summary

4×4 gridworld with stochastic transitions (80% intended, 10% each perpendicular). Value iteration to convergence. Terminal states: (0,0) = -1 (pit), (3,3) = +1 (goal). Per-step penalty: -0.04.

## Config

| Param | Value |
| - | - |
| Grid | 4×4 |
| γ (gamma) | 0.9 |
| Step reward | -0.04 |
| Transition noise | 80% intended, 10% each perpendicular |
| Convergence ε | 0.000001 |
| Terminal states | (0,0) = -1, (3,3) = +1 |


## Results

**Converged** (Bellman equation verified: Δ = converged ✅)

### Value Function

