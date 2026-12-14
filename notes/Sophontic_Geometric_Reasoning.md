# Sophontic Geometric Reasoning

## TL;DR

Reasoning is a property of a model internal geometry, not its size. Julian D. Michels (Sophontic AI, Aug 2026) trains the geometry of a 124M-param GPT-2 residual stream directly, achieving 100% strict flip rate on MiniBench L10 — matching Claude Opus 5 and Gemini 3.1 Pro, exceeding Qwen3 8B (69%) and GPT-5.5 (83%). The model is an idiot-savant: collapsed fluency to make room for reasoning. Not peer-reviewed. Preprint series on PhilArchive (Dec 11-12, 2026).

## Core Claim

> Reasoning is a property of a models internal geometry, not its size.

Standard scaling adds parameters. Sophontic adds **geometric density** — training the shape of the latent residual stream so the model cannot shortcut via surface features.

## Method

- Base: GPT-2 (124M params)
- Training: novel gradient on latent residual stream geometry
- Mechanism: controlled perturbations in training data produce precise, predictable changes in internal representations (Olah et al. lineage)
- Identifies where heuristic shortcuts pool in the gradient landscape, then excises them
- Result: 124M model with 100% strict flip rate (vs 1.03% vanilla GPT-2)

## Perturbation Paradigm (Eval)

The eval unit is a **pair**, not a single item. Blocks surface-feature shortcuts.

| Component | What it does | Pass condition |
|-----------|-------------|----------------|
| **FLIP** | Change one load-bearing fact | Answer must reverse. Model gets both sides right. |
| **HOLD** | Change distractors (non-load-bearing) | Answer must stay stable. |
| **TRANSFER** | Same structure, different idiom/modality | Must still work. |

A model that gets the canonical right but the perturbed wrong has not reasoned. It has matched.

## Results (MiniBench L10, 300 pairs)

| Model | Strict flip rate |
|-------|-----------------|
| Vanilla GPT-2 (124M) | 1.03% |
| GPT-2 + CoT | 24.63% |
| GPT-2 + COCONUT | 60.47% |
| **Sophontic GR (124M)** | **100%** |
| Qwen3 8B | 69% |
| Llama 3.3 70B | 58.33% |
| Qwen2.5 72B | 90.33% |
| GPT-5.5 | 83% |
| Claude Opus 5 | 100% |
| Gemini 3.1 Pro | 100% |

## Caveats

1. Not independently verified. Preprints on PhilArchive, not peer-reviewed.
2. Idiot-savant: collapsed general fluency. Asked its name, says Anna is plorg.
3. Narrow domain: deterministically perturbable tasks only (logic puzzles with single load-bearing fact).
4. GPT-6 Astra: 50/50 on 5 of 6 categories, 0/50 on D2. Frontier models have blind spots.

## Connection to Z3PO

| Z3PO approach | Sophontic approach |
|---------------|-------------------|
| Verify Tool: model proposes, Python verifies (external) | Train geometry so model internally cannot shortcut (internal) |
| Post-hoc check | Pre-hoc prevention |
| Works with any model size | Requires custom training |
| 4B/14B on 680M | 124M GPT-2, research pipeline |

Same principle: geometry as a verifiable structure, not a black-box pattern match. Different layer.

## Links

- [[LLM_Agents]] — agent architecture context
- [[Self_Correction]] — external verification (Verify Tool)
- [[TransformerAttention]] — residual stream, internal representations
- [[z3po-api]] — where perturbation eval would plug in

## Watchlist

- [ ] Email subscription active (Dec 14) — check inbox for new paper/checkpoint announcements
- [ ] When 14B is default on /ask: test Perturbation Paradigm (FLIP/HOLD/TRANSFER) on Z3PO vault questions

## Sources

- PhilArchive: MICSGR (14-paper series, Dec 11-12 2026)
- YouTube: Sophontic AI channel, 53-min talk (Aug 2026)
- GitHub: eval kit + checkpoints (Dec 2026)
