# Self-Correction

## Problem

Z3PO only learns when the user manually runs learn.sh. The model itself never adapts. When a user says no, that is wrong, it is actually X, the correction is lost unless the user remembers to log it.

## Design: Detect - Log - Confirm

Pipeline:
1. Detect: pattern-match user message for correction signals
2. Log: auto-write correction to vault + re-embed
3. Confirm: tell the user it is logged

## Trigger Patterns

Signal: Negation + correction
Example: No, that is wrong. It is actually...
Signal: Direct correction
Example: Actually, the answer is...
Signal: Explicit correction
Example: Correct me: the real value is...
Signal: learn.sh equivalent
Example: The correct answer is...

Detection: regex first (fast, free). Optional: LLM classification if regex misses (costs one 4B call, ~5s).

## Action

On detection:
1. Extract the corrected fact from the message
2. Write to notes/Corrections.md (append)
3. Re-embed (call embed.py on the changed file)
4. Update log.md
5. Return: Logged. I will use that correction next time.

## Memory Interaction

- Correction goes into BOTH: rolling summary (Module 8) AND vault (RAG)
- Summary: so the current session remembers immediately
- Vault: so future sessions retrieve it via RAG

## Cost

Operation: Regex detect
Time: 0ms
Operation: Write to Corrections.md
Time: 0ms
Operation: Re-embed 1 file
Time: ~2s
Operation: Confirm response
Time: 0ms (static string)

Total: ~2s. No LLM call needed for detection.

## Implementation Plan

Step: 1
What: detect_correction(msg) function
File: app.py
Step: 2
What: Auto-log: append to Corrections.md + re-embed
File: app.py
Step: 3
What: Wire into /ask: check before run_react()
File: app.py
Step: 4
What: Return confirmation in response
File: app.py
Step: 5
What: Test: wrong answer, correct it, ask again
File: manual

## Test Questions

#: 19
Question: What triggers Z3PO self-correction?
Expected: Pattern match for negation + correction signals
#: 20
Question: Where does a correction get stored?
Expected: Corrections.md in vault + rolling summary
#: 21
Question: What is the cost of a self-correction?
Expected: ~2s (regex + write + re-embed, no LLM call)

## Key Insight

> A chatbot answers. An agent that corrects itself gets better with every conversation. The loop is: wrong answer -> user correction -> auto-log -> next retrieval pulls the fix. That is learning.

## Links

- [[Memory_Management]]
- [[z3po-api]]
- [[Corrections]]
