# DuckDB Cross-Algorithm Comparison

> TL;DR: DuckDB for cross-algorithm RL comparison. CSV to SQL to DataFrame. Local analytics without a server.

_Generated: 2026-12-15. All 100% GPU (Vulkan, gfx1035)._

| Algo | First 500 | Avg | Best |
|---|---|---|---|
| Reinforce | 400 | 458.7 | 500 |
| Q Learning | - | 145.0 | 316 |
| Dqn | - | 118.2 | 130 |



| Algorithm | Rows | Avg | Max |
|-----------|------|-----|-----|
| REINFORCE | 50 | 458.7 | 500 |
| Q_LEARNING | 25 | 145.0 | 316 |
| DQN | 5 | 118.2 | 130 |
| PPO | 5 | 279.8 | 318 |
| A2C | 3000 | 136.6 | 500 |

> **Note:** Row counts differ because each script captures differently (eval checkpoints vs training episodes). Comparison reflects best observed performance, not training curve shape. Dec 16 update: PPO and A2C added.