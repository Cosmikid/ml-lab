# Ollama gfx1035 (RDNA 2 iGPU) — Not Supported

> TL;DR: Vulkan on gfx1035: 0.7 to 11.4 tok/s (12x). Mesa/RADV driver upgrade Dec 25: 8.5 to 11.4 (+34%). The silicon was there, software had not caught up.
n> **TL;DR:** 4B runs at 8.5 tokens per second (8.5 tok/s) on the Radeon 680M via Vulkan. That is 12x faster than the CPU-only path (0.7 tok/s). The silicon was there; Ollama just had not caught up.


## The Problem

I have an AMD Ryzen 7 6800U with Radeon 680M (gfx1035, RDNA 2, integrated). Ollama 0.40.16 detects the GPU but cannot use it for inference via either backend:

- **ROCm:** `no rocblas support for gfx target` (gfx1035 not in supported list)
- **Vulkan:** `compute=0.0` (RADV driver doesn't expose compute capability)

## What I Tried

| Attempt | Env Vars | Result |
|---------|----------|--------|
| 1 | Default | GPU dropped, CPU only |
| 2 | `HSA_OVERRIDE_GFX_VERSION=10.3.0` | ROCm sees gfx1030 but drops as iGPU |
| 3 | `HSA_OVERRIDE_GFX_VERSION=10.3.0 OLLAMA_IGPU_ENABLE=1` | Still dropped, `inference compute id=cpu` only |
| 4 | `OLLAMA_IGPU_ENABLE=1` (Vulkan path) | `compute=0.0`, dropped |

## Current Performance (CPU-only, 8 threads)

| Model | Speed | Notes |
|-------|-------|-------|
| qwen3.5:4b | 0.7 tok/s | ~75s per 50-token answer |
| qwen3.5:9b | 0.4 tok/s | Chokes on long RAG context |

## What I Need

gfx1035 (RDNA 2 iGPU) support in Ollama's bundled ROCm runtime, or a working Vulkan compute path for RADV on Rembrandt.

## What I Have

- 18 GB RAM (14 GB available)
- 8 cores / 16 threads
- Ollama 0.40.16
- Ubuntu 24.04, latest AMD drivers

## TL;DR

The silicon is there. The RAM is there. The threads are there. The software just hasn't caught up. When gfx1035 support lands, this setup goes from 0.7 to 5+ tok/s with zero code changes.   
test
