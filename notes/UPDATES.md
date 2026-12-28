## Dec 15

> TL;DR: Changelog for the ml-lab project. Newest first. Tracks all module additions and architectural changes.

- Router live in app.py: route() picks quick vs ask per query
- MAX_STEPS raised 6→8
- react_agent.py: all model refs switched qwen3:14b → qwen3.5:4b (ggml runner = CPU on gfx1035)
- 9B benchmark: 39s (too slow, not Vulkan-accelerated)
- 14B benchmark: 60s (100% GPU, iGPU compute ceiling)
- Parked: 9B/14B upgrade — all 100% GPU, iGPU compute ceiling is the constraint
- DuckDB installed. PPO results CSV. Cross-algorithm comparison pipeline ready.
- DISSERTATION.md: full project arc (Nov 11 → Dec 15).
- Correction: AMD Rembrandt mini PC (not laptop).
