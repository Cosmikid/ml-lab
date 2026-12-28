

> TL;DR: Policy gradients optimize behavior directly. REINFORCE is high-variance. A2C uses TD error as advantage. PPO adds a clip (1 plus/minus 0.2) to bound updates.

```
\# Module 5: Policy Gradients  
  
\#\# The Shift  
  
Modules 3–4 learned a \*\*value function\*\* (V or Q) and derived a policy from it (greedy over Q). But what if you skip the value function entirely and just learn the \*\*policy directly\*\*?  
  
\*\*Policy Gradient methods\*\* parameterize the policy as a differentiable function (e.g., a neural network) and optimize it with gradient descent. The gradient points in the direction that increases expected reward.  
  
\#\# The Policy  
  
A stochastic policy π\_θ(a|s) is a probability distribution over actions, parameterized by θ (e.g., neural network weights).  
  
- \*\*Deterministic policy:\*\* π(s) = a (no randomness, not differentiable in a useful way)  
- \*\*Stochastic policy:\*\* π\_θ(a|s) = softmax(f\_θ(s))\_a (random, differentiable, can explore)  
  
The stochastic policy is the workhorse. It's differentiable, it explores naturally, and it's what PPO/RLHF uses.  
  
\#\# The Objective  
  
Maximize expected return:  
  
J(θ) = E\_π\[Σ\_t γ^t R\_t\]  
  
Take the gradient: ∇\_θ J(θ). That's your update direction.  
  
\#\# REINFORCE — The Basic Policy Gradient  
  
The \*\*policy gradient theorem\*\* gives:  
  
∇\_θ J(θ) = E\_π\[Σ\_t ∇\_θ log π\_θ(A\_t|S\_t) × G\_t\]  
  
Read it left to right:  
- \*\*∇\_θ log π\_θ(A\_t|S\_t):\*\* "How much did I increase the probability of the action I actually took?" (the score function)  
- \*\*G\_t:\*\* "And how good was that action?" (the return from that point on)  
  
\*\*The algorithm:\*\*
```

Initialize θ randomly

Loop forever: Generate an episode using π\_θ: S\_0, A\_0, R\_1, S\_1, ..., R\_T

```
For each timestep t:  
    G\_t = R\_\{t+1\} + γ R\_\{t+2\} + ... (full return from t)  
    θ ← θ + α × ∇\_θ log π\_θ(A\_t|S\_t) × G\_t

  
That's it. It's MC (uses full returns G\_t) applied to the policy instead of the value function.  
  
\#\#\# Why it works (intuition)  
  
- If G\_t \> 0 (good outcome): \*\*increase\*\* the probability of the actions taken.  
- If G\_t \< 0 (bad outcome): \*\*decrease\*\* the probability of the actions taken.  
- The magnitude of the update is proportional to how good/bad the outcome was.  
  
\#\#\# The problem with REINFORCE  
  
\*\*High variance.\*\* G\_t is a full return — it includes all the noise from every future step, most of which had nothing to do with the action at time t. One lucky or unlucky episode can send θ in a wildly wrong direction.  
  
\#\# Baselines — Reducing Variance  
  
Subtract a \*\*baseline\*\* b(S\_t) from the return:  
  
∇\_θ J(θ) = E\_π\[Σ\_t ∇\_θ log π\_θ(A\_t|S\_t) × (G\_t - b(S\_t))\]  
  
- \*\*Unbiased:\*\* Subtracting any state-dependent baseline doesn't change the expected gradient (it's zero in expectation).  
- \*\*Lower variance:\*\* You're no longer rewarding/punishing an action based on the \*absolute\* return, but on how much \*better/worse\* it was than the state's average.  
  
\*\*Best baseline:\*\* V^π(S\_t) — the state-value function. This gives you the \*\*advantage\*\*:  
  
A^π(S\_t, A\_t) = Q^π(S\_t, A\_t) - V^π(S\_t)  
  
"Was this action better or worse than the average action in this state?"  
  
\#\# Actor-Critic  
  
This is the architecture that ties everything together:  
  
| Component | Role | What it learns |  
|-----------|------|----------------|  
| \*\*Actor\*\* (π\_θ) | Chooses actions | The policy (parameters θ) |  
| \*\*Critic\*\* (V\_w or Q\_w) | Evaluates states/actions | The value function (parameters w) |  
  
\*\*The loop:\*\*  
1. \*\*Actor\*\* picks an action: A\_t ~ π\_θ(·|S\_t)  
2. Environment gives reward R\_\{t+1\} and next state S\_\{t+1\}  
3. \*\*Critic\*\* computes the TD error: δ\_t = R\_\{t+1\} + γ V\_w(S\_\{t+1\}) - V\_w(S\_t)  
4. \*\*Critic\*\* updates itself: V\_w(S\_t) ← V\_w(S\_t) + α\_c × δ\_t  
5. \*\*Actor\*\* updates using the TD error as the baseline-adjusted signal:  
   θ ← θ + α\_a × ∇\_θ log π\_θ(A\_t|S\_t) × δ\_t  
  
\*\*Why it's better than REINFORCE:\*\*  
- Uses \*\*TD error\*\* (one-step) instead of full return → lower variance  
- Critic provides the \*\*baseline\*\* for free  
- Both actor and critic learn simultaneously  
  
\*\*Why it's better than pure Q-Learning:\*\*  
- Policy is \*\*stochastic\*\* → natural exploration, no ε hack  
- Works in \*\*continuous action spaces\*\* (Q-Learning needs discrete actions for the max)  
- Scales to \*\*neural networks\*\* (tabular Q is limited)  
  
\#\# From Actor-Critic to Modern RL  
  
| Algorithm | Key Idea |  
|-----------|----------|  
| \*\*REINFORCE\*\* | Full returns, high variance, no critic |  
| \*\*A2C\*\* (Advantage Actor-Critic) | TD error as advantage, synchronous updates |  
| \*\*A3C\*\* (Asynchronous) | Multiple workers, async gradient updates |  
| \*\*PPO\*\* (Proximal Policy Optimization) | Clipped surrogate objective — prevents the actor from updating too aggressively. The workhorse of modern RLHF. |  
| \*\*TRPO\*\* (Trust Region) | KL-divergence constraint on policy updates. PPO's predecessor. |  
  
\#\#\# PPO in one sentence  
  
PPO says: "Update the policy, but \*\*clip\*\* the probability ratio so you can't change the policy too much in one step." This makes training stable without the complexity of TRPO's second-order math.
```

ratio = π\_θ(a|s) / π\_θ\_old(a|s) loss = -min(ratio × A, clip(ratio, 1-ε, 1+ε) × A)

```
  
\#\# The LLM Connection  
  
This is where your RL modules connect to what you've been using all along:  
  
- \*\*RLHF (Reinforcement Learning from Human Feedback):\*\*  
  1. Train a \*\*reward model\*\* on human preference data  
  2. Use \*\*PPO\*\* to fine-tune the LLM (the "actor") to maximize the reward model's score  
  3. The "critic" is a value network that estimates expected reward for partial completions  
  4. The "environment" is the LLM generating tokens, one at a time (state = context so far, action = next token)  
  
- \*\*The "state"\*\* in LLM RLHF = the prompt + tokens generated so far  
- \*\*The "action"\*\* = the next token  
- \*\*The "reward"\*\* = the reward model's score (usually only given at the end of the full response)  
- \*\*The "policy"\*\* = the LLM itself (parameterized by θ)  
  
So when you chat with an RLHF-tuned model, you're talking to the \*\*actor\*\* in an actor-critic system that was trained with PPO.  
  
\#\# Key Insight  
  
\> Modules 3–4: "Learn a value function, then act greedily."  
\> Module 5: "Learn the policy directly. The value function is just a helper (the critic) to reduce variance."  
  
The \*\*TD error\*\* (δ) from Module 4 is now the \*\*learning signal for the policy\*\*. The \*\*advantage\*\* (A = Q - V) is the \*\*baseline-adjusted surprise\*\*. Everything connects.  
  
\#\# Connection to Module 4  
  
- Module 4 (TD): δ = R + γV(S') - V(S) → used to update the \*\*value function\*\*  
- Module 5 (PG): δ = R + γV(S') - V(S) → used to update the \*\*policy\*\* (as the advantage signal)  
  
Same number, different target. The critic learns V. The actor learns π. They work together.
```


[[TD_Learning]]
