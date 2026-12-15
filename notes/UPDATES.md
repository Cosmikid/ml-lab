## Dec 15

- Router live in app.py: route() picks quick vs ask per query
- MAX_STEPS raised 6→8
- react_agent.py: all model refs switched qwen3:14b → qwen3.5:4b (ggml runner = CPU on gfx1035)
- 9B benchmark: 39s (too slow, not Vulkan-accelerated)
- 14B benchmark: 60s (CPU, unusable)
- Parked: 9B/14B upgrade — waiting on Ollama ggml Vulkan fix for gfx1035
