#!/usr/bin/env python3
"""Perturbation eval: FLIP / HOLD / TRANSFER pairs."""
import sys

sys.path.insert(0, "bandits")
from react_agent import run_react

tests = [
    ("FLIP", "What was PPO wall time?", ["2 minutes"]),
    ("FLIP", "What was A2C wall time?", ["48"]),
    ("FLIP", "At what episode did PPO first hit 500?", ["1100"]),
    ("FLIP", "At what episode did A2C first hit 500?", ["1500"]),
    ("FLIP", "What was Thompson Sampling MAE?", ["0.0079"]),
    ("FLIP", "What was epsilon-greedy MAE?", ["0.018"]),
    ("FLIP", "What is the 4B inference speed?", ["11.4"]),
    ("FLIP", "What is the 9B inference speed?", ["39"]),
    ("FLIP", "What is the gridworld terminal reward at (0,0)?", ["-1"]),
    ("FLIP", "What is the gridworld terminal reward at (3,3)?", ["+1"]),
    ("FLIP", "What is the confidence guard threshold?", ["0.50"]),
    ("FLIP", "What is the ChromaDB chunk size?", ["800"]),
    ("HOLD", "At what episode did PPO first hit 500?", ["1100"]),
    ("HOLD", "When did PPO first reach the max reward of 500?", ["1100"]),
    ("HOLD", "Did our gridworld value iteration converge?", ["converged"]),
    ("HOLD", "Was value iteration successful on the gridworld?", ["converged"]),
    ("HOLD", "How does Z3PO rolling summary differ from sliding window?", ["summarize"]),
    ("HOLD", "What is the key difference between rolling summary and sliding window?", ["summarize"]),
    ("HOLD", "What is stored in ChromaDB for cross-session memory?", ["session"]),
    ("HOLD", "What does Z3PO persist in ChromaDB between sessions?", ["session"]),
    ("HOLD", "Difference between first-visit and every-visit Monte Carlo?", ["first"]),
    ("HOLD", "Explain how first-visit MC differs from every-visit MC.", ["first"]),
    ("HOLD", "Difference between ReAct and PocketFlow. What is a conditional edge?", ["conditional"]),
    ("HOLD", "How does ReAct differ from PocketFlow? Define a conditional edge.", ["conditional"]),
    ("TRANSFER", "Why did DQN overfit at high timesteps on CartPole?", ["overfit"]),
    ("TRANSFER", "What is the role of GAE in PPO?", ["advantage"]),
    ("TRANSFER", "Why does SAC use twin Q-networks?", ["overestimation"]),
    ("TRANSFER", "What is the dimensionality of nomic-embed-text?", ["768"]),
    ("TRANSFER", "Why did tabular Q-Learning fail? State space size?", ["10,000"]),
    ("TRANSFER", "What does the verify tool check against?", ["sympy"]),
]

passed = 0
type_counts = {}
type_passes = {}

for i, (ttype, q, expected) in enumerate(tests, 1):
    print(f"--- {ttype} Q{i}: {q[:60]}...")
    a = run_react(q)
    if not a:
        print("    FAIL (empty)")
        type_counts[ttype] = type_counts.get(ttype, 0) + 1
        continue
    a_lower = a.lower()
    missing = [e for e in expected if e.lower() not in a_lower]
    type_counts[ttype] = type_counts.get(ttype, 0) + 1
    if missing:
        print(f"    FAIL missing: {missing}")
        print(f"    Got: {a[:120]}...")
    else:
        passed += 1
        type_passes[ttype] = type_passes.get(ttype, 0) + 1
        print(f"    PASS all {len(expected)} key values found")

sep = "=" * 50
print()
print(sep)
print(f"PERTURBATION SCORE: {passed}/{len(tests)}")
for t in ["FLIP", "HOLD", "TRANSFER"]: total = type_counts.get(t, 0); p = type_passes.get(t, 0); print(f"  {t}: {p}/{total}")
print(sep)
