# Z3PO — 30-Second Version

A private, self-improving AI agent on one AMD mini PC. No cloud. No subscription.

## What it does

Knows your work (RAG over 60 notes), remembers across sessions, corrects
itself, logs your decisions, and picks the right model per query (4B for
lookups, R1 8B for reasoning) via a random forest router.

## What's novel

Three failure modes not documented anywhere, each with a specific fix:

1. **Rolling summaries eat decisions.** Fix: auto-log to vault, re-embed,
   retrieval finds it. The buffer is ephemeral; the vault is the only
   persistent memory.

2. **4B models garble scientific notation and bare config numerics.**
   Fix: write the vault for the model's output vocabulary. "Converged"
   instead of "1.76e-07". A rule-based confidence guard catches
   parametric override post-hoc.

3. **Ollama runner selection silently disables GPU acceleration on gfx1035.**
   Fix: Vulkan + llamacpp runner. 0.7 → 11.4 tok/s. 16x from a version bump + Mesa driver update.

## The counterintuitive finding

14B scored 0/5 on the FLIP eval. 4B scored 4/5. Larger models have stronger
parametric priors that override retrieved context. For RAG, the model should
be a deferential reader, not a confident writer. Model size is not the fix.

## The architecture is done

The scaling path is a data-collection problem (100+ routing samples for RF
retraining), not a design problem. A new model is a new row in the router,
not a new architecture.

## Stack

Python 3.14 · Ollama (Vulkan) · ChromaDB · FastAPI · PyTorch · DuckDB
Ryzen 7 6800U · Radeon 680M · 18 GB RAM

## Proof

| Test | Result |
|------|--------|
| Quality (18 questions) | 17/18 (4B), 14/18 (9B) |
| Perturbation (30 pairs) | 26/30 (±4 variance) |
| FLIP (5 pairs) | 3-4/5 (4B), 0/5 (14B) |
| Memory (20-turn) | Pass (with Module 10) |
| Open Book (5 questions) | 5/5 |

_One box. One agent. No cloud. No subscription. Just code and silicon._
EOF   
