# Self-Correction

> TL;DR: Regex detects corrections (no, wrong, actually, correct me). Auto-logs to Corrections.md, re-embeds. 5/5 detection tests passing.

## Problem

Z3PO only learns when the user manually runs learn.sh. The model itself never adapts. When a user says no, that is wrong, it is actually X, the correction is lost unless the user remembers to log it.

## Design: Detect - Log - Confirm

Pipeline:
1. Detect: pattern-match user message for correction signals
2. Log: auto-write correction to vault + re-embed
3. Confirm: tell the user it is logged

## Trigger Patterns

| Signal | Example |
|---|---|
| Negation + correction | No, that is wrong. It is actually... |
| Direct correction | Actually, the answer is... |
| Explicit correction | Correct me: the real value is... |
| learn.sh equivalent | The correct answer is... |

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

| Operation | Time |
|---|---|
| Regex detect | 0ms |
| Write to Corrections.md | 0ms |
| Re-embed 1 file | ~2s |
| Confirm response | 0ms (static string) |

Total: ~2s. No LLM call needed for detection.

## Implementation Plan

| Step | What | File |
|---|---|---|
| 1 | detect_correction(msg) function | app.py |
| 2 | Auto-log: append to Corrections.md + re-embed | app.py |
| 3 | Wire into /ask: check before run_react() | app.py |
| 4 | Return confirmation in response | app.py |
| 5 | Test: wrong answer, correct it, ask again | manual |

## Test Questions

| # | Question | Expected |
|---|---|---|
| 19 | What triggers Z3PO self-correction? | Pattern match for negation + correction signals |
| 20 | Where does a correction get stored? | Corrections.md in vault + rolling summary |
| 21 | What is the cost of a self-correction? | ~2s (regex + write + re-embed, no LLM call) |

## Key Insight

> A chatbot answers. An agent that corrects itself gets better with every conversation. The loop is: wrong answer -> user correction -> auto-log -> next retrieval pulls the fix. That is learning.

## Links

- [[Memory_Management]]
- [[z3po-api]]
- [[Corrections]]
