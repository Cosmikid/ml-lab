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

#: 1
Question: What is a dog?
Z3PO Answer (free): Domesticated mammal, Canidae family, loyalty, intelligence, companionship
Correct?: YES
Correction?: N/A
Re-ask Distance: N/A
Re-ask Correct?: N/A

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

#: 1
Question: Capital of France?
Answer (truncated): ERROR: HTTP Error 422: Unprocessable Content
Time: 0.0s
#: 2
Question: Derivative of x squared?
Answer (truncated): ERROR: HTTP Error 422: Unprocessable Content
Time: 0.0s
#: 3
Question: What is a prime number?
Answer (truncated): ERROR: HTTP Error 422: Unprocessable Content
Time: 0.0s
#: 4
Question: Who wrote Hamlet?
Answer (truncated): ERROR: HTTP Error 422: Unprocessable Content
Time: 0.0s
#: 5
Question: What is the speed of light?
Answer (truncated): ERROR: HTTP Error 422: Unprocessable Content
Time: 0.0s


## Run 2 — Dec 8 (5 questions, /quick)

#: 1
Question: Capital of France?
Answer (truncated): Paris is the capital of France.
Time: 100.9s
#: 2
Question: Derivative of x squared?
Answer (truncated): The derivative of $x^2$ is $2x$.
Time: 42.4s
#: 3
Question: What is a prime number?
Answer (truncated): A prime number is a positive integer greater than 1 that has no positive divisor
Time: 80.1s
#: 4
Question: Who wrote Hamlet?
Answer (truncated): William Shakespeare wrote Hamlet.
Time: 50.7s
#: 5
Question: What is the speed of light?
Answer (truncated): 299,792,458 meters per second in a vacuum.
Time: 74.1s


### Dec 10 — Ball and Bat (Thinking Mode)

Question: Ball + bat = $1.10, bat = ball + $1.00
Mode: Thinking
Answer: $0.05
Correct?: YES
Time: ~2 min

Model showed full algebra (substitution, solved for B). Thinking mode handles multi-step math correctly at 4B.

Verify tool proof: sympy solve([B+T=1.10, T=B+1.00]) -> {B: 0.05, T: 1.05}

## Dec 14 Batch (4B, /quick, no thinking)

#: 1
Question: Capital of France?
Answer: Paris
Result: OK
#: 2
Question: Derivative of x squared?
Answer: 2x
Result: OK
#: 3
Question: What is a prime number?
Answer: Natural number >1, divisors only 1 and itself
Result: OK
#: 4
Question: Who wrote Hamlet?
Answer: William Shakespeare
Result: OK
#: 5
Question: Speed of light in vacuum?
Answer: 299,792,458 m/s
Result: OK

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

