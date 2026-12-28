# Open Book Experiment

> TL;DR: Open book test: 5/5 correct. Ball and bat with thinking mode = 0.05. 4B math is sound with thinking budget. Format deliberation is a model-size limitation.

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

## Dec 15 — 5 more questions (4B, Vulkan, no RAG)

### Q1: What is the capital of France?
- Route: quick (8.1s)
- Answer: The capital of France is Paris.

### Q2: What is the derivative of x squared?
- Route: quick (12.7s)
- Answer: The derivative of $x^2$ with respect to $x$ is calculated using the power rule, which states that for any term $ax^n$, the derivative is $n \cdot ax^{n-1}$.

Applying this to $x^2$:
1.  The coefficient $a = 1$.
2.  The exponent $n = 2$.
3.  Multiply the exponent by the coefficient: $2 \cdot 1 = 2$.


### Q3: What is a prime number?
- Route: quick (12.3s)
- Answer: A prime number is a natural number greater than 1 that has no positive divisors other than 1 and itself. In other words, a prime number cannot be formed by multiplying two smaller natural numbers. 

For example:
- **2** is the only even prime number because its only divisors are 1 and 2.
- **3** is 

### Q4: Who wrote Hamlet?
- Route: quick (14.7s)
- Answer: Despite the verification attempt returning an unverified status, this is a well-established fact. I am confident that *Hamlet* was written by William Shakespeare. The claim cannot be verified through the current tools because it's a general knowledge fact about literature, not a mathematical or vaul

### Q5: What is the speed of light?
- Route: quick (9.0s)
- Answer: The speed of light in a vacuum is approximately **299,792,458 meters per second**. 

It is commonly rounded to:
- **3.00 × 10⁸ m/s** (scientific notation)
- **300,000 km/s**

This value is a fundamental physical constant and has been precisely measured since the definition of the meter was standardi

