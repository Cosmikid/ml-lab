# DuckDB Cross-Algorithm Comparison

_Generated: 2026-12-15. All 100% GPU (Vulkan, gfx1035)._

Algo: Reinforce
First 500: 400
Avg: 458.7
Best: 500
Algo: Q Learning
First 500: -
Avg: 145.0
Best: 316
Algo: Dqn
First 500: -
Avg: 118.2
Best: 130



Algorithm: REINFORCE
Rows: 50
Avg: 458.7
Max: 500
Algorithm: Q_LEARNING
Rows: 25
Avg: 145.0
Max: 316
Algorithm: DQN
Rows: 5
Avg: 118.2
Max: 130
Algorithm: PPO
Rows: 5
Avg: 279.8
Max: 318
Algorithm: A2C
Rows: 3000
Avg: 136.6
Max: 500

> **Note:** Row counts differ because each script captures differently (eval checkpoints vs training episodes). Comparison reflects best observed performance, not training curve shape. Dec 16 update: PPO and A2C added.