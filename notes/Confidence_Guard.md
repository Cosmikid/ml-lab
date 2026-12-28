# Confidence Guard

> TL;DR: Confidence guard: top-5 distance above 0.50 means skip retrieval (Layer 1). Gray zone 0.44-0.50: pass chunks, system prompt says ignore irrelevant ones (Layer 2).

> **TL;DR:** The confidence guard threshold is 0.50 cosine distance. Below 0.50, chunks are injected into context. Above 0.50, the model answers from its own weights. Gray zone (0.44 to 0.50) passes chunks but tells the model to ignore irrelevant ones.

## Design

- Threshold: 0.50 (cosine distance, not similarity)
- Layer 1: d > 0.50 → skip retrieval entirely, model answers from weights
- Layer 2: 0.44 < d < 0.50 → pass chunks, system prompt says "ignore if irrelevant"
- Layer 3: d < 0.44 → inject chunks, grounded answer

## Why 0.50

Calibrated for a 53-note vault on 8.5 tok/s. spark-rag-guardrail uses 0.40 for larger vaults. Ours is tighter because the vault is small and specific.

## Test Results (Dec 7)

| Query | Distance | Result |
|-------|----------|--------|
| Multi-head attention | 0.291 | Grounded |
| PPO | 0.376 | Grounded |
| What is a dog? | 0.463 | Gray zone, Layer 2 |
| Capital of France | 0.547 | GUARDED |
| Restaurant near me | 0.575 | GUARDED |
NOTE   
