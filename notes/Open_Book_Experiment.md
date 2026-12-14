# Open Book Experiment

## Purpose

Test Z3PO general knowledge WITHOUT vault grounding. Measure the 4B ceiling. When wrong, correct via Module 9 (self-correction). Re-ask to verify retrieval picks up the fix.

This is the RL loop: explore (answer freely) -> reward (user correction) -> update (log to vault) -> exploit (next retrieval pulls the fix).

## Rules

1. Ask a question NOT in the vault
2. Record Z3PO answer
3. If wrong/incomplete: correct it (Module 9 auto-logs)
4. Re-ask same question
5. Record: did retrieval pull the correction? What distance?

## Results

| # | Question | Z3PO Answer (free) | Correct? | Correction? | Re-ask Distance | Re-ask Correct? |
|---|----------|--------------------|----------|-------------|-----------------|-----------------|
| 1 | What is a dog? | Domesticated mammal, Canidae family, loyalty, intelligence, companionship | YES | N/A | N/A | N/A |

## Observations

- 4B general knowledge is solid for common facts (animals, geography, basic science)
- Fails on: specific project values, niche technical details, anything post-training-cutoff
- The guard (0.50 threshold) + Layer 2 (model judgment) correctly routes general questions to free-answer mode

## Next Questions to Test

- [ ] What is the capital of France?
- [ ] Derivative of x squared?
- [ ] What is a prime number?
- [ ] Who wrote Hamlet?
- [ ] What is the speed of light?
- [ ] What is photosynthesis?
- [ ] What is the difference between TCP and UDP?
- [ ] What is a neural network?

## Links

- [[Self_Correction]]
- [[Memory_Management]]
- [[z3po-api]]

## Run 2 — Dec 8 (5 questions, /quick)

| # | Question | Answer (truncated) | Time |
|---|----------|--------------------|----|
| 1 | Capital of France? | ERROR: HTTP Error 422: Unprocessable Content | 0.0s |
| 2 | Derivative of x squared? | ERROR: HTTP Error 422: Unprocessable Content | 0.0s |
| 3 | What is a prime number? | ERROR: HTTP Error 422: Unprocessable Content | 0.0s |
| 4 | Who wrote Hamlet? | ERROR: HTTP Error 422: Unprocessable Content | 0.0s |
| 5 | What is the speed of light? | ERROR: HTTP Error 422: Unprocessable Content | 0.0s |


## Run 2 — Dec 8 (5 questions, /quick)

| # | Question | Answer (truncated) | Time |
|---|----------|--------------------|----|
| 1 | Capital of France? | Paris is the capital of France. | 100.9s |
| 2 | Derivative of x squared? | The derivative of $x^2$ is $2x$. | 42.4s |
| 3 | What is a prime number? | A prime number is a positive integer greater than 1 that has no positive divisor | 80.1s |
| 4 | Who wrote Hamlet? | William Shakespeare wrote Hamlet. | 50.7s |
| 5 | What is the speed of light? | 299,792,458 meters per second in a vacuum. | 74.1s |


### Dec 10 — Ball and Bat (Thinking Mode)

| Question | Mode | Answer | Correct? | Time |
|----------|------|--------|----------|------|
| Ball + bat = $1.10, bat = ball + $1.00 | Thinking | $0.05 | YES | ~2 min |

Model showed full algebra (substitution, solved for B). Thinking mode handles multi-step math correctly at 4B.

Verify tool proof: sympy solve([B+T=1.10, T=B+1.00]) -> {B: 0.05, T: 1.05}

## Dec 14 Batch (4B, /quick, no thinking)

| # | Question | Answer | Result |
|---|----------|--------|--------|
| 1 | Capital of France? | Paris | OK |
| 2 | Derivative of x squared? | 2x | OK |
| 3 | What is a prime number? | Natural number >1, divisors only 1 and itself | OK |
| 4 | Who wrote Hamlet? | William Shakespeare | OK |
| 5 | Speed of light in vacuum? | 299,792,458 m/s | OK |

**Score: 5/5.** 4B general knowledge is solid on factual recall. No thinking mode needed. ~16s per answer on Vulkan GPU.
