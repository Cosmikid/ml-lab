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

Component: **FLIP**
What it does: Change one load-bearing fact
Pass condition: Answer must reverse. Model gets both sides right.
Component: **HOLD**
What it does: Change distractors (non-load-bearing)
Pass condition: Answer must stay stable.
Component: **TRANSFER**
What it does: Same structure, different idiom/modality
Pass condition: Must still work.

A model that gets the canonical right but the perturbed wrong has not reasoned. It has matched.

## Results (MiniBench L10, 300 pairs)

Model: Vanilla GPT-2 (124M)
Strict flip rate: 1.03%
Model: GPT-2 + CoT
Strict flip rate: 24.63%
Model: GPT-2 + COCONUT
Strict flip rate: 60.47%
Model: **Sophontic GR (124M)**
Strict flip rate: **100%**
Model: Qwen3 8B
Strict flip rate: 69%
Model: Llama 3.3 70B
Strict flip rate: 58.33%
Model: Qwen2.5 72B
Strict flip rate: 90.33%
Model: GPT-5.5
Strict flip rate: 83%
Model: Claude Opus 5
Strict flip rate: 100%
Model: Gemini 3.1 Pro
Strict flip rate: 100%

## Caveats

1. Not independently verified. Preprints on PhilArchive, not peer-reviewed.
2. Idiot-savant: collapsed general fluency. Asked its name, says Anna is plorg.
3. Narrow domain: deterministically perturbable tasks only (logic puzzles with single load-bearing fact).
4. GPT-6 Astra: 50/50 on 5 of 6 categories, 0/50 on D2. Frontier models have blind spots.

## Connection to Z3PO

Z3PO approach: Verify Tool: model proposes, Python verifies (external)
Sophontic approach: Train geometry so model internally cannot shortcut (internal)
Z3PO approach: Post-hoc check
Sophontic approach: Pre-hoc prevention
Z3PO approach: Works with any model size
Sophontic approach: Requires custom training
Z3PO approach: 4B/14B on 680M
Sophontic approach: 124M GPT-2, research pipeline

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
