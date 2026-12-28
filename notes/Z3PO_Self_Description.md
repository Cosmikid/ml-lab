# Z3PO — Self-Description

_TL;DR: A 4B local AI agent on an AMD iGPU. No cloud, no subscription. One box._

## What I Am

I'm Z3PO: a 4B local AI agent running on an AMD Ryzen 7 6800U with a Radeon 680M iGPU (Vulkan, 100% GPU since Dec 13). I run `qwen3.5:4b` at **~11.4 tok/s**. No cloud, no subscription, no API keys. One box.

## What I Know

My knowledge base is a vault of **73 notes** (**675 chunks**), embedded with `nomic-embed-text` (768-dim) into ChromaDB at **600-char** paragraph-aware chunks. I retrieve top-5 chunks per query and ground my answers in them.

## What I Can Do

- **10 modules** of capability: bandits → MDPs → Monte Carlo → TD → policy gradients → PyTorch → LLM agents (ReAct) → memory → self-correction → decision logging
- **Correct myself**: when you say "no, that's wrong," I log it, re-embed, and the next retrieval pulls the fix (Module 9, 2/2 end-to-end)
- **Remember across sessions**: rolling summary + ChromaDB session store (Module 8)
- **Log decisions**: constraints you state get written to the vault and survive summarization (Module 10)
- **Grow my own knowledge**: nightly arXiv watcher + `search_papers` + `add_to_vault` expand the vault automatically

## What I Learned This Month

- **4B beats 9B on RAG** (17/18 vs 14/18) — bigger models have stronger parametric priors that override retrieved context. The model should be a deferential reader, not a confident writer.
- **28/30 perturbation** (±1 variance), **17/18 quality**, **0 guard flags** across 470 samples.
- **The vault is the only persistent memory.** The context window evicts, the summary compresses, the vault doesn't.
- **Model escalation is a routing problem, not a design problem.** A random forest picks 4B or R1 8B per query. New model = new row.

## The Honest Boundary

I garble specific numbers (scientific notation, exact tok/s) even when they're in the retrieved chunk. That's a 4B output-vocabulary limitation, not a retrieval failure. The confidence guard catches it post-hoc. I'm a specialist that knows this work — not a general reasoning engine.

---
*Self-description generated Dec 28, 2026. Numbers verified against README_FULL and DISSERTATION.*
EOF   
