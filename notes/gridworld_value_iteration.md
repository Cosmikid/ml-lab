# Gridworld — Value Iteration

## TL;DR

4x4 stochastic gridworld, gamma=0.9, step reward=-0.04, 80/10/10 transitions. Terminals: (0,0)=-1, (3,3)=+1. Value iteration converged at Bellman delta=converged. Optimal policy: straight-line toward (3,3). Key insight: a bandit is a degenerate MDP (one state, no transitions).



> **TL;DR:** 4×4 grid, γ=0.9, stochastic 80/10/10. Converged Δ = converged. Optimal policy heads to (3,3). A bandit is a degenerate MDP (one state, no transitions).

> **TL;DR:** 4×4 grid, γ=0.9, stochastic 80/10/10. Converged Δ = converged. Optimal policy heads to (3,3). A bandit is a degenerate MDP (one state, no transitions).

## Summary

4×4 gridworld with stochastic transitions (80% intended, 10% each perpendicular). Value iteration to convergence. Terminal states: (0,0) = -1 (pit), (3,3) = +1 (goal). Per-step penalty: -0.04.

## Config

Param: Grid
Value: 4×4
Param: γ (gamma)
Value: 0.9
Param: Step reward
Value: -0.04
Param: Transition noise
Value: 80% intended, 10% each perpendicular
Param: Convergence ε
Value: 1e-6
Param: Terminal states
Value: (0,0) = -1, (3,3) = +1


## Results

**Converged** (Bellman equation verified: Δ = converged ✅)

### Value Function

