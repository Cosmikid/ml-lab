# Ollama gfx1035 (RDNA 2 iGPU) — Not Supported

## The Problem

I have an AMD Ryzen 7 6800U with Radeon 680M (gfx1035, RDNA 2, integrated). Ollama 0.40.16 detects the GPU but cannot use it for inference via either backend:

- **ROCm:** `no rocblas support for gfx target` (gfx1035 not in supported list)
- **Vulkan:** `compute=0.0` (RADV driver doesn't expose compute capability)

## What I Tried

Attempt: 1
Env Vars: Default
Result: GPU dropped, CPU only
Attempt: 2
Env Vars: `HSA_OVERRIDE_GFX_VERSION=10.3.0`
Result: ROCm sees gfx1030 but drops as iGPU
Attempt: 3
Env Vars: `HSA_OVERRIDE_GFX_VERSION=10.3.0 OLLAMA_IGPU_ENABLE=1`
Result: Still dropped, `inference compute id=cpu` only
Attempt: 4
Env Vars: `OLLAMA_IGPU_ENABLE=1` (Vulkan path)
Result: `compute=0.0`, dropped

## Current Performance (CPU-only, 8 threads)

Model: qwen3.5:4b
Speed: 0.7 tok/s
Notes: ~75s per 50-token answer
Model: qwen3.5:9b
Speed: 0.4 tok/s
Notes: Chokes on long RAG context

## What I Need

gfx1035 (RDNA 2 iGPU) support in Ollama's bundled ROCm runtime, or a working Vulkan compute path for RADV on Rembrandt.

## What I Have

- 18 GB RAM (14 GB available)
- 8 cores / 16 threads
- Ollama 0.40.16
- Ubuntu 24.04, latest AMD drivers

## TL;DR

The silicon is there. The RAM is there. The threads are there. The software just hasn't caught up. When gfx1035 support lands, this setup goes from 0.7 to 5+ tok/s with zero code changes.   
