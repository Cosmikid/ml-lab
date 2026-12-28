# 9B vs 4B A/B Benchmark

> TL;DR: 4B = 11.4 tok/s (Vulkan, 100% GPU). 9B scored 14/18 vs 4B at 17/18, at 2.3x latency. For RAG, the model should be a deferential reader, not a confident writer. 4B follows context; 9B overrides it.
n> **TL;DR:** 9B takes 39 seconds per response — 4.6x slower than 4B. It scored 14/18 on the quality test. Bigger model did not fix retrieval; the failure modes (compress, n_arms, same, summary) are identical to 4B.


_2026-12-19. Same retrieval pipeline, same 18 questions, same reranker._

## Results

| Model | Score | Latency | Failing Questions |
|-------|-------|---------|-------------------|
| qwen3.5:4b | **17/18** | ~10-15s | 0.0003 (sci-notation, known limitation) |
| qwen3.5:9b | 14/18 | ~39s per inference | compress, n_arms, same, summary |

## Finding

9B is 5x slower AND 3 questions worse. The bigger model fixed the sci-notation
issue (0.0003) but lost three questions 4B passes.

**Why:** 9B is a stronger reasoner but a worse retrieval consumer. It
second-guesses retrieved chunks, paraphrases around exact values, and hedges.
4B is dumb enough to read the chunk and repeat what it sees. For RAG where the
answer is in the context, literal reading beats creative synthesis.

## Implication

For vault-grounded retrieval, model size is not just "not the fix" — it is
actively harmful. The model should be a reader, not a writer. 4B is the correct
choice for this architecture. 9B/14B are permanently parked.
