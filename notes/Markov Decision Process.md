# Module 2: Markov Decision Processes

> TL;DR: 4x4 stochastic gridworld. Value iteration converged (delta = 0.00000176). Optimal policy moves toward (3,3). A bandit is a degenerate MDP with one state.

## The Problem with Bandits

In a bandit, every pull is **independent**. Pulling arm 3 today doesn't change what arm 3 gives you tomorrow. There are no *states* — the world doesn't change based on your actions.

An MDP adds **states**. Today's action changes tomorrow's options. You're not just picking a slot machine — you're navigating a sequence of decisions where each choice reshapes the board.

## The 5-Tuple: (S, A, P, R, γ)

| Symbol | Name | What it is |
| - | - | - |
| **S** | States | Every possible situation the agent can be in |
| **A** | Actions | Every possible move the agent can make |
| **P(s'|s,a)** | Transition | Probability of landing in state s' given you're in s and took a |
| **R(s,a)** | Reward | Immediate reward for taking action a in state s |
| **γ** | Discount factor | How much you value future rewards vs. now (0 to 1) |


## The Markov Property

> The future is independent of the past **given the present state.**

If you know the current state, you don't need to know *how you got here*. This is what makes the problem tractable — you can write recursive equations.

## Value Functions

### State-Value: V(s)

"Starting from state s and following policy π, how much total reward can I expect?"

### State-Action Value: Q(s, a)

"Starting from state s, taking action a **first**, then following π, how much total reward can I expect?"

These are the two most important numbers in RL. Everything else is built on them.

## The Bellman Equation

The core recursion. It says: **the value of a state equals the immediate reward plus the discounted value of the next state.**

### State-Value Bellman Equation:

V^π(s) = Σ\_a π(a|s) Σ\_\{s'\} P(s'|s,a) \[R(s,a) + γ V^π(s')\]

### State-Action-Value Bellman Equation:

Q^π(s,a) = Σ\_\{s'\} P(s'|s,a) \[R(s,a) + γ Σ\_\{a'\} π(a'|s') Q^π(s',a')\]

**Intuition:** "My value here = what I get right now + γ × (what I expect to get next, on average)."

## Policy

A policy π is a mapping from states to actions (or distributions over actions).

- **Deterministic:** π(s) = a (always do the same thing in the same state)

- **Stochastic:** π(a|s) = 0.7 (70% chance of doing this, 30% of that)

The **goal** of RL: find the policy π\* that maximizes expected total reward.

## The Discount Factor γ

| γ | Meaning |
| - | - |
| 0 | "I only care about the next reward." Myopic. |
| 1 | "I care about all future rewards equally." Can diverge if rewards don't decay. |
| 0.9 (typical) | "I care about the future, but not infinitely." |


**Effective horizon** ≈ 1/(1-γ). With γ=0.9, you care about ~10 steps ahead. With γ=0.99, ~100 steps.

## The Bellman Optimality Equation

Once you have the *optimal* policy, the value satisfies:

V\*(s) = max\_a Σ\_\{s'\} P(s'|s,a) \[R(s,a) + γ V\*(s')\]

Q\*(s,a) = Σ\_\{s'\} P(s'|s,a) \[R(s,a) + γ max\_\{a'\} Q\*(s',a')\]

**This is the equation that defines "optimal."** If you can solve it, you've solved the problem. (You usually can't — that's what the next modules are for.)

## Key Insight

> A bandit asks: "Which arm is best?" An MDP asks: "What's the best **sequence** of actions?"

The casino now has rooms, doors, and keys. Pulling a lever might unlock a new room. Your choice today literally changes what's available tomorrow. The Bellman equation is the math that captures this: **value = now + γ × future.**

## Connection to Module 1

A bandit is a **degenerate MDP** with:

- One state (S = \{s₀\})

- No transitions (you stay in the same state forever)

- The Bellman equation collapses to: V(s₀) = max\_a R(s₀, a)

So everything in Module 1 is a special case of Module 2.

[[MonteCarlo]]