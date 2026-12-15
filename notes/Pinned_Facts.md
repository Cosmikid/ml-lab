# Pinned Facts

_These facts are NEVER summarized, NEVER dropped, NEVER compressed._

## User Identity

- Name: Daily
- Machine: AMD Rembrandt mini PC (Ryzen 7 6800U, Radeon 680M, 18 GB RAM)
- Project: ml-lab (local-first ML experiments + Z3PO agent)
- Philosophy: Privacy is architecture, not a feature. One box. No cloud.

## Hard Constraints

- No cloud dependencies. Ever.
- All inference local (Ollama, Vulkan, gfx1035)
- Model: qwen3.5:4b (Vulkan-confirmed). 9B/14B parked (no Vulkan on gfx1035).
- Context window: 256K (Ollama default)
- MAX_STEPS: 8

## Standing Decisions

- Top-5 retrieval (top-3 for Pi deployment, not yet active)
- No thinking mode for Pi deployment (not yet active)
- 32 GB SD card, ext4, for Pi deployment (not yet active)
- gridworld_value_iteration.py: do not rename, referenced in 4 places

## Model Limitations (Known)

- 4B cannot output scientific notation (1.76e-07 → "0.00000")
- 4B cannot call verify() reliably
- 4B cannot do file operations
- All models (4B/9B/14B) run 100% GPU on gfx1035
- iGPU compute ceiling: 4B = 8.5 tok/s, 9B = 0.2 tok/s, 14B = 0.1 tok/s
