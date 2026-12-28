# KVBits

> TL;DR: 2KB int4 per-token KV cache compression (72x on Qwen3-4B). NVIDIA-only (CUDA/Triton). Parked: solves serving throughput, not single-stream iGPU compute. Relevant at 9B+ or if batch serving becomes a goal.

## What It Does

- Compresses all layers' K and V for a token into a single shared 2 KB int4 code
- 72x compression on Qwen3-4B: 147 KB per token to 2 KB
- Fused Triton/CUDA kernel attends directly to the code without unpacking to bf16
- 99.3% of bf16 accuracy on LongBench
- Unlocks 64 concurrent 32k sequences on 24 GB (up from 4)

## Why It's Parked for Z3PO

| KVBits assumption | Z3PO reality |
|---|---|
| NVIDIA GPU (CUDA/Triton) | AMD Radeon 680M, Vulkan via Ollama |
| Bottleneck: KV cache memory (batch serving) | Bottleneck: 16-CU iGPU compute (single stream) |
| 32k context, 64 concurrent seqs | 4-8k context, 1 user, 1 query |

Solves a **serving throughput** problem. Z3PO's ceiling is **single-stream latency** on 16 CUs. Even ported to Vulkan, it saves memory Z3PO is not running out of.

## When It Becomes Relevant

- Ollama ships KV-cache compression for gfx1035 (like vLLM FP8 KV for ROCm)
- Running 9B/14B where KV cache starts eating into 18 GB
- Batch serving becomes a goal (e.g. multiple concurrent agents)

## Reference

- Paper: "The 2KB Token: Attending Directly to a Shared Cross-Layer KV Cache"
- Authors: Lucian Bicsi et al.
- arXiv: 2612.40502 (Dec 24, 2026)
