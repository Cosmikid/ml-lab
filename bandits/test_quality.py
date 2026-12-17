#!/usr/bin/env python3
"""Quality test: checks for specific values in answers (not just non-empty)."""
import sys
sys.path.insert(0, 'bandits')
from react_agent import run_react

# (question, [strings that MUST appear in a grounded answer])
tests = [
    ("What was the empirical MAE for Thompson Sampling vs UCB1 vs epsilon-greedy in our experiments?",
     ["0.0079", "0.037", "0.018"]),
    ("How is a bandit a special case of an MDP?",
     ["one state"]),
    ("What's the difference between first-visit and every-visit Monte Carlo?",
     ["first", "every"]),
    ("What's the bias-variance tradeoff between MC and TD(0)?",
     ["bias", "variance"]),
    ("In RLHF what is the state, the action, and the reward?",
     ["state", "action", "reward"]),
    ("What's the difference between how the TD error is used in Module 4 vs Module 5?",
     ["Q", "policy"]),
    ("Why does the critic use a higher learning rate than the actor in A2C?",
     ["3e-4", "same"]),
    ("Why did tabular Q-Learning fail on CartPole?",
     ["10,000", "discretiz"]),
    ("At what episode did PPO first hit 500, and what was the wall time?",
     ["1100", "2 minutes"]),
    ("Did our gridworld value iteration converge? What was the stopping criterion?",
     ["converged"]),
    ("Why does SAC win on continuous control?",
     ["entropy"]),
    ("How does multi-head attention work?",
     ["head", "attention"]),
    ("What does the POST /ask endpoint do?",
     ["query", "ReAct"]),
    ("What parameters are in the epsilon_greedy function?",
     ["n_arms"]),
    ("Explain the difference between ReAct and PocketFlow. What is a conditional edge?",
     ["graph", "conditional"]),
    ("How does Z3PO rolling summary differ from sliding window?",
     ["compress", "window"]),
    ("What triggers summarization in Module 8?",
     ["20", "turn"]),
    ("What is stored in ChromaDB for cross-session memory?",
     ["session", "summary"]),
]

passed = 0
for i, (q, expected) in enumerate(tests, 1):
    print(f"\n--- Q{i}: {q[:60]}...")
    a = run_react(q)
    if not a:
        print("    FAIL (empty)")
        continue
    a_lower = a.lower()
    missing = [e for e in expected if e.lower() not in a_lower]
    if missing:
        print(f"    FAIL — missing: {missing}")
        print(f"    Got: {a[:120]}...")
    else:
        passed += 1
        print(f"    PASS — all {len(expected)} key values found")

print(f"\n{'='*50}")
print(f"QUALITY SCORE: {passed}/18 fully grounded")
print(f"{'='*50}")   
