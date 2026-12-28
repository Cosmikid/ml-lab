# Chunk Size Experiment

> TL;DR: 600 chars is the sweet spot. 400=25, 600=26, 800=26, 1000=25. Locked at CHUNK_SIZE=600.

> **TL;DR:** Tested 400/600/800/1000. 600 is the sweet spot for a 58-note vault. 400 splits facts across boundaries; 1000 dilutes retrieval precision.

## Results (Dec 26)

| Chunk Size | Chunks | Score | FLIP | HOLD | TRANSFER |
|-----------|--------|-------|------|------|----------|
| 400 | 634 | 25/30 | 9/12 | 10/12 | 6/6 |
| **600** | **454** | **26/30** | **11/12** | **10/12** | **5/6** |
| 800 | 350 | 26/30 | 11/12 | 10/12 | 5/6 |
| 1000 | 281 | 25/30 | 9/12 | 10/12 | 6/6 |

## Failure Modes by Size

| Size | New Failures | Cause |
|------|-------------|-------|
| 400 | Q2 (A2C 48s), Q7 (11.4), Q15 (converged) | Chunk-boundary splits: facts separated from context |
| 1000 | Q2 (A2C 48s), Q7 (11.4), Q24 (empty) | Dilution: fact buried in large chunk; context bloat hits MAX_STEPS |

## Decision

CHUNK_SIZE = 600. Smallest size that keeps facts intact in a single chunk while maintaining retrieval granularity. 800 is equally good but produces fewer chunks.

## Context

- 800 baseline from Dec 21 (V1.0 lock-in): 26/30
- 600 baseline from Dec 26: 26/30 (27 effective after Q7 stale expectation fix)
- Both runs include: reranker, guard, module retry, router (4B + R1)
- ±4 variance applies (Key Discovery 11)
