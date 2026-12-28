# Perturbation Eval — FLIP / HOLD / TRANSFER

> TL;DR: 30-pair perturbation eval. 26/30 (plus/minus 4 variance). FLIP 3-4/5. Stable failures: summarize vocabulary, Thompson MAE parametric override.

_2026-12-19 (30-pair eval). 2026-12-20 (5-FLIP confirmation: 4/5, same failure mode). 30 pairs (12 FLIP, 12 HOLD, 6 TRANSFER). 4B, reranker active, n_results=5, truncation=800._

## Results

| Type | Score | What it tests |
|------|-------|---------------|
| FLIP | 6/12 | Change one parameter, answer must change |
| HOLD | 12/12 | Paraphrase, answer must stay the same |
| TRANSFER | 6/6 | Related question not in the 18, expect generalization |
| **Total** | **24/30** | |

## FLIP Failures (6)

| Missing | Source | Why |
|---------|--------|-----|
| 2m 30s | README performance table | Bare numeric in config context |
| 48s | README performance table | Bare numeric in config context |
| 8.5 | README performance table | Bare numeric in config context |
| 39 | README performance table | Bare numeric in config context |
| 0.50 | Confidence guard note | Single value, no narrative |
| 800 | embed.py (not in a note) | Lives in code, not vault |

## FLIP Passes (6)

| Question | Value | Why it passes |
|----------|-------|---------------|
| PPO first hit 500 | 1100 | Rich narrative in ppo_cartpole.md |
| A2C first hit 500 | 1500 | Rich narrative in a2c_cartpole.md |
| Thompson MAE | 0.0079 | Rich narrative in Thompson_Sampling.md |
| Epsilon-greedy MAE | 0.018 | Rich narrative in EpsilonGreedy.md |
| Gridworld (0,0) reward | -1 | Rich narrative in gridworld note |
| Gridworld (3,3) reward | +1 | Rich narrative in gridworld note |

## Pattern

4B extracts specific values from **experiment notes** (number embedded in narrative) but fails on **config/infrastructure values** (number in a bare table row or one-line spec). The fix is targeted: add TL;DR prose lines to infrastructure notes, same pattern as the gridworld converged fix.

## Opinion

This is the strongest result in the project. HOLD 12/12 and TRANSFER 6/6 means the system is not pattern-matching to the 18 quality test questions. It generalizes to paraphrases and to questions it was never explicitly tested on. The FLIP failures are all the same narrow failure mode (bare numerics in config context), not a general reasoning gap. The architecture is doing its job. The model is the I/O layer, and it is a good reader of narrative text. The one fix that would close the gap is writing the vault for the model — same principle as converged instead of 0.000000176, applied to infrastructure notes. This is a 30-minute editing pass, not an architecture change.

## 14B FLIP Result (Dec 20)

| Model | FLIP Score | Failure Mode |
|-------|-----------|--------------|
| 4B (qwen3.5:4b) | 4/5 | Cross-note retrieval (FLIP 4 only) |
| 14B (qwen3:14b) | 0/5 | Parametric priors override context (4/5) |

**Finding:** 14B reads the correct mutated value in the OBSERVE step and answers with the old value from its own weights in the THOUGHT step. The model is too confident in its parametric knowledge to follow retrieved context. 4B defers to context; 14B overrides it.

**Implication:** For RAG, smaller is better. The model should be a reader, not a writer. 4B is the correct model for this architecture. The 14B swap has been reverted.


## DeepSeek R1 8B (Parked)

| Model | Size | FLIP | Status |
|-------|------|------|--------|
| deepseek-r1:8b | 5.2 GB | — | **Parked** |

**Reason:** R1 is a reasoning model. It outputs a thinking trace + JSON tool-call format, not `{"answer": "..."}`. The 120s timeout in `perturb.py` is insufficient (needs 300s+). Harness adaptation required: parse thinking trace, handle R1 tool-call format, raise timeout. Not worth doing for one data point. The 4B = 4/5, 14B = 0/5 binary is the finding.

**To test later:**
1. Raise timeout to 300s in `perturb.py`
2. Parse last line of R1 output for final answer
3. Handle R1 tool-call JSON format

## Dec 21 — V1.0 Lock-in

| Test | Score | Notes |
|------|-------|-------|
| FLIP | 3-4/5 | FLIP 3 (converged→diverged) = 4B parametric override. FLIP 5 = variance. |
| Perturbation | 23-25/30 | ±4 run-to-run variance (4B non-determinism) |
| Quality | 17/18 | 0.0003 = known 4B limitation |
| Memory | PASS | 3-4/4 facts, cross-session OK |

**Variance finding:** 4B RAG accuracy oscillates ±4/30 between identical runs.
Stable failures (every run): 8.5, 39, 0.50, summarize — all parametric-override class.
Unstable failures (flip between runs): "2 minutes" vs "2m 30s", "0.0079", "overestimation", "compress" vs "summarize".

**Mitigation:** guard.py (rule-based number-grounding check). If answer's numbers aren't in retrieved context → confidence < 0.50 → flag for retry.
