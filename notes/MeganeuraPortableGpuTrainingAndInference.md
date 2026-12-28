# Meganeura: Portable GPU Training and Inference through Vulkan and Metal

> TL;DR: Independent validation that Vulkan on AMD APU iGPUs achieves near-parity with vendor ROCm PyTorch for transformer workloads. Tests on Radeon 780M (RDNA 3, 20 CUs) — one generation newer than Z3PO's 680M (RDNA 2, 16 CUs). Confirms the iGPU compute ceiling is a hardware limit, not a software gap.

**arXiv:** 2608.01563
**Published:** 2026-08-03
**Author:** Dzmitry Malyshau (Independent Researcher)
**Code:** https://github.com/kvark/meganeura
**Stack:** Rust, 34.5 KLOC + 6.1 KLOC WGSL shaders. 13 MiB stripped binary. No CUDA, no ROCm, no Python runtime.

## What It Does

One compact native compiler that spans both inference and training on consumer GPUs via Vulkan (Linux/Windows/Android) and Metal (Apple). Inference and training are modes of one compiler — training differentiates the forward graph, appends gradient outputs, applies SGD/Adam in the same static session. Checkpoints transfer to a fresh inference session.

## Why It Matters for Z3PO

| Meganeura finding | Z3PO parallel |
|---|---|
| Tests on **Radeon 780M APU** (RDNA 3, 20 CUs, Vulkan, Mesa 25.2.8) | Z3PO runs on **Radeon 680M** (RDNA 2, 16 CUs, Vulkan, Mesa/RADV). One generation apart, same driver stack. |
| Vulkan on AMD APU reaches near-parity with ROCm PyTorch for transformer workloads | Z3PO's Dec 13 Vulkan unlock: 0.7 → 11.4 tok/s (12x). Same discovery, made independently on an older, weaker APU. |
| "No CUDA, no ROCm, no vendor lock-in" | Z3PO: "No cloud, no subscription, no API keys." Same philosophy at the application layer. |
| iGPU compute ceiling is the binding constraint | Z3PO: 4B interactive (11.4 tok/s), 9B/14B hit the ceiling (39s/60s). Same conclusion: model size, not software, determines usability. |
| Transformer workloads (SmolLM, SmolVLA, Whisper) win on APU; convolution workloads lose | Z3PO's workload is a transformer (Qwen 4B) — the class where Vulkan on AMD APU is competitive. |
| 48/50 device-workload-mode cells pass correctness gates | Z3PO: 28/30 perturbation, 17/18 quality, 0 guard flags. Same pattern: most cells pass, failures are localized and documented. |

## Key Numbers (780M APU, Vulkan)

| Workload | Inference (Meganeura vs ROCm) | Training (Meganeura vs ROCm) |
|---|---|---|
| SmolLM2-135M | **0.72x** (faster) | 0.95x |
| SmolVLA | **0.72x** (faster) | 0.94x |
| Diffusion U-Net | 2.07x (slower) | 1.62x (slower) |
| ResNet-50 | 1.84x (slower) | 1.60x (slower) |
| Whisper-tiny | 0.70x (faster) | 0.98x |

## The Through-Line

Meganeura's thesis: "One compact native compiler can span both phases on consumer GPUs via the graphics API." Z3PO's thesis: "One 4B model on a 16-CU iGPU, via Vulkan, is a working private agent." Same bet, different layer. Meganeura proves the compiler/runtime layer. Z3PO proves the application layer. Together: **Vulkan on AMD iGPU is a viable ML stack, not a workaround.**

The Dec 13 Vulkan unlock (0.7 → 11.4 tok/s) and the Dec 25 Mesa/RADV upgrade (8.5 → 11.4 tok/s) are the same pattern Meganeura documents: the silicon was there, the software hadn't caught up.

## The Harder Case

Meganeura validates Vulkan on the **780M** (RDNA 3, 20 CUs). Z3PO runs on the **680M** (RDNA 2, 16 CUs) — one generation older, 20% fewer CUs. If the newer chip works, the older chip working is the stronger result. Z3PO's 11.4 tok/s on the 680M is the harder proof.

## Open Question

If the 680M could run Meganeura's SmolLM2-135M benchmark, it would give a direct comparison: "Z3PO's 680M at X tok/s for Qwen 4B vs Meganeura's 780M at Y tok/s for SmolLM 135M." Expect ~75-80% of 780M performance (16 CUs vs 20 CUs).

---
*Note expanded from auto-generated stub (Dec 28). Prior art comparison for Z3PO dissertation.*
