

> TL;DR: TD learning bootstraps from its own estimates. Q-learning is off-policy, SARSA is on-policy. TD(0) has lower variance than MC but adds bias.

```
\# Module 4: Temporal-Difference Learning  
  
\#\# The Problem with Monte Carlo  
  
MC waits for the episode to \*\*end\*\* before it updates anything. If your episode is 10,000 steps long, you get zero learning signal for 10,000 steps. Worse, if episodes never terminate (a robot running forever, a game with no "game over"), MC \*\*never updates at all\*\*.  
  
\*\*Temporal-Difference (TD) learning\*\* fixes this: update \*\*every single step\*\*, using your current estimate of the future as a "bootstrap."  
  
\#\# The Core Idea  
  
Instead of waiting for the true return G\_t, TD uses:  
  
\*\*Target = R\_\{t+1\} + γ V(S\_\{t+1\})\*\*  
  
That's: "what I actually got right now + γ × my current guess for the next state's value."  
  
You're using your own estimate to teach yourself. This is called \*\*bootstrapping\*\*.  
  
\#\# TD(0) — The One-Step Update
```

V(S\_t) ← V(S\_t) + α \[R\_\{t+1\} + γ V(S\_\{t+1\}) - V(S\_t)\]

```
  
| Term | Name | Meaning |  
|------|------|---------|  
| \`V(S\_t)\` | Old estimate | What you thought before |  
| \`R\_\{t+1\} + γ V(S\_\{t+1\})\` | TD target | What you "should" think after seeing one step |  
| \`R\_\{t+1\} + γ V(S\_\{t+1\}) - V(S\_t)\` | \*\*TD error (δ)\*\* | Surprise: how wrong you were |  
| \`α\` | Learning rate | How much of the surprise to absorb (0 \< α ≤ 1) |  
  
\*\*The TD error is the learning signal.\*\* If δ = 0, you were perfectly calibrated. If δ \> 0, the future was better than you expected. If δ \< 0, worse.  
  
\#\# Q-Learning — Off-Policy TD on Q-Values  
  
This is the big one. Q-Learning learns \*\*Q(s,a)\*\* directly, and it's \*\*off-policy\*\*: you can explore with any behavior policy, but the update assumes you'll be greedy in the future.
```

Q(S\_t, A\_t) ← Q(S\_t, A\_t) + α \[R\_\{t+1\} + γ max\_a Q(S\_\{t+1\}, a) - Q(S\_t, A\_t)\]

```
  
The critical difference from TD(0) on V: notice the \*\*max\*\* over next actions. Q-Learning says "assume that from the next state onward, you'll pick the best action." That's what makes it off-policy — the update is for the \*greedy\* policy regardless of what you actually did.  
  
\#\#\# Why the max matters  
  
| | TD(0) on V | Q-Learning |  
|---|-----------|------------|  
| \*\*Target\*\* | R + γ V(S') | R + γ \*\*max\*\* Q(S', ·) |  
| \*\*Policy\*\* | On-policy (learns V^π for the policy you're using) | Off-policy (learns Q\* regardless of behavior) |  
| \*\*Exploration\*\* | Must be built into π (e.g., ε-greedy) | Can be anything (ε-greedy, random, whatever) |  
| \*\*What it converges to\*\* | V^π (value of your current policy) | Q\* (optimal Q-values) |  
  
\#\# SARSA — On-Policy TD on Q-Values  
  
SARSA is the on-policy twin of Q-Learning. The update:
```

Q(S\_t, A\_t) ← Q(S\_t, A\_t) + α \[R\_\{t+1\} + γ Q(S\_\{t+1\}, A\_\{t+1\}) - Q(S\_t, A\_t)\]

```
  
The difference: SARSA uses \*\*Q(S', A')\*\* — the Q-value of the action you \*actually took\* next. Q-Learning uses \*\*max Q(S', ·)\*\* — the best action you \*would\* take.  
  
| | Q-Learning | SARSA |  
|---|-----------|-------|  
| \*\*Name origin\*\* | (S, A, R, S, \*\*A\*\*) — but the last A is "the best one" | (S, A, R, S, \*\*A\*\*) — the last A is "the one I actually took" |  
| \*\*Policy\*\* | Off-policy | On-policy |  
| \*\*Behavior\*\* | "I'll explore now, but assume I'll be greedy later" | "I'll explore now AND later, so my Q-values reflect that" |  
| \*\*When to use\*\* | You want the optimal policy | The optimal policy is dangerous (e.g., a robot that shouldn't always go to the edge of a cliff) |  
  
\*\*The cliffwalking example:\*\* In a gridworld with a cliff, Q-Learning learns "go along the cliff edge" (optimal if you never fall). SARSA learns "stay away from the cliff" (safer, because it accounts for the fact that ε-greedy exploration \*will\* sometimes fall).  
  
\#\# The Full Spectrum: TD(λ)  
  
TD(0) uses one step. MC uses all steps. \*\*TD(λ)\*\* interpolates:  
  
- λ = 0 → TD(0) (one-step bootstrap)  
- λ = 1 → Monte Carlo (full return)  
- 0 \< λ \< 1 → weighted average of n-step returns  
  
\*\*Eligibility traces\*\* are the mechanism: recent state-action pairs get credit for the current TD error, with decay factor λ per step.
```

e(S\_t, A\_t) += δ\_t × (γλ)^\{T-t\} Q(s,a) += α × e(s,a) × δ\_t   for all (s,a) e(s,a) \*= γλ                  for all (s,a)

```
  
In practice, λ ≈ 0.8–0.95 is common. You get most of MC's low variance with most of TD's fast updates.  
  
\#\# Bias-Variance Tradeoff  
  
| Method | Bias | Variance | Why |  
|--------|------|----------|-----|  
| MC (λ=1) | \*\*Zero\*\* (unbiased) | \*\*High\*\* (averages full noisy returns) | No bootstrapping, but full episode noise |  
| TD(0) (λ=0) | \*\*High\*\* (bootstrap is wrong) | \*\*Low\*\* (one step, less noise) | Uses a wrong estimate, but it's a small one |  
| TD(λ) | Medium | Medium | Sweet spot |  
  
As you go from MC → TD, you trade variance for bias. Both converge to the right answer given enough data.  
  
\#\# Key Insight  
  
\> MC says: "Wait until the end, then average."  
\> TD says: "Update right now using your best guess."  
\> Q-Learning says: "Update right now, and assume you'll be perfect from here on out."  
  
The \*\*TD error\*\* (δ) is the atomic unit of RL learning. Every algorithm from here on — DQN, Actor-Critic, PPO — is built on this one number: \*how surprised am I by what just happened?\*  
  
\#\# Connection to Module 3  
  
- Module 3 (MC): "Average the returns you observed." → Unbiased, high variance, needs episodes to end.  
- Module 4 (TD): "Update every step using your current estimate." → Biased, low variance, works on infinite episodes.  
  
Both are \*\*model-free\*\*. Both converge to the right answer. TD is just \*faster\* at getting there.  
  
\#\# What's Coming Next  
  
Module 5 (Policy Gradients) flips the approach: instead of learning a \*\*value function\*\* and deriving a policy from it, you directly learn the \*\*policy\*\* as a parameterized function and optimize it with gradient descent. TD errors become the \*signal\* for the gradient.
```

[[MonteCarlo]]
[[PolicyGradients]]