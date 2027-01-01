# Corrections

> TL;DR: Auto-logged corrections. Format: timestamp, question, answer. Triggers re-embed so next retrieval pulls the fix.

Log of user corrections to Z3PO's answers. Each entry is a fact that
overrides or refines something in the existing vault.

## Convention

> [YYYY-MM-DD] User corrected: <what Z3PO got wrong> → <the right answer>

## Entries

> [2026-12-03] (template — replace with first real correction)
> [2026-12-03] User corrected: Z3PO said Thompson Sampling MAE was 0.018 → correct value is 0.0079 (0.018 is epsilon-greedy's MAE)   
EOF   
> [2026-12-03] User corrected: Z3PO said Thompson Sampling MAE was 0.018 → correct value is 0.0079 (0.018 is epsilon-greedy)
- [2026-12-15 01:36] Q: Actually never mind, keep the name. But do add a comment at the top saying Module 2 do not rename referenced in 4 places. | A: (correction logged)
- [2026-12-15 01:41] Q: Actually never mind, keep the name. But do add a comment at the top saying Module 2 do not rename referenced in 4 places. | A: (correction logged)
- [2026-12-15 01:43] Q: OK here is another constraint: for the Pi build, NO thinking mode. We need responses under 5 seconds. So think false in all Ollama calls. | A: (correction logged)
- [2026-12-15 01:52] Q: Actually never mind, keep the name. But do add a comment at the top saying Module 2 do not rename referenced in 4 places. | A: (correction logged)
- [2026-12-15 01:53] Q: OK here is another constraint: for the Pi build, NO thinking mode. We need responses under 5 seconds. So think false in all Ollama calls. | A: (correction logged)
- [2026-12-15 02:31] Q: For the Pi, top-3 retrieval, no thinking mode, 8 GB RAM, 32 GB SD card ext4 | A: (correction logged)
- [2026-12-27 23:16] Q: What was the A2C wall time? | A: No, that's wrong. The A2C wall time was actually 48 seconds, not what you said.
- [2026-12-27 23:17] Q: What is the 4B inference speed? | A: Actually, the 4B inference speed is 11.4 tokens per second.
> [2026-12-29] User corrected: wrong → right
- [2026-12-30 10:00] Q: Blood integration — staged plan. Do NOT start until I say go.

STAGE 1 (ingest, ~30 min):
- Fetch Blood SKILL.md and AGENTS.md from the GitHub repo (anomaly/blood).
- Write notes/Blood.md with TLDR: Systems language, no GC, no lifetimes, 0.2s incremental check, explicit effect declarations (needs{}), model checking, property tests. Pre-alpha v0.0.26. Created by Kit Langton / Anomaly.
- Write notes/Blood_Ownership.md with TLDR: Compile-time ownership. No lifetime annotations. Checker has known gaps pre-1.0.
- Write notes/Blood_Effects.md with TLDR: Every function must declare side effects via needs{}. Reduces parametric override on code generation.
- Add all three to index.md. Run book.

STAGE 2 (tool, ~40 lines):
- Write tools/blood_check.py: takes a file path, runs blood check <path>, returns stdout+stderr.
- Register as 7th tool in react_agent.py (same pattern as add_to_vault).
- Add blood, ownership, needs declaration, effect to vault keyword list in router.
- Run book.

STAGE 3 (proof of concept, ~1 hr):
- Ask: Write an epsilon-greedy bandit in Blood. Use the vault notes for syntax. Call blood_check after writing. If it fails, read the error, fix, re-check. Max 3 iterations.
- Log outcome to notes/Blood_POC.md (pass/fail + what broke).
- If pass: extend to gridworld + one property test.
- If fail: log correction, note boundary, stop.

STAGE 4 (router, one line):
- Add blood to vault keyword features in router.py.
- Log to routing_log.csv.

STAGE 5 (later, when Blood 1.0):
- Model-check the gridworld invariant: value(s) <= max_reward * gamma / (1 - gamma).
- Port remaining RL scripts as Blood matures.

CONSTRAINTS:
- Do not modify existing vault notes.
- Do not change chunk size.
- If blood binary is not installed, report and stop (do not install).
- Log all corrections to Corrections.md as normal.

Confirm you have the plan. Wait for go. | A: (correction logged)
- [2027-01-01 01:27] Q: No, the clip value is 0.2, not 0.3 | A: (correction logged)
- [2027-01-01 01:29] Q: No, the SB3 A2C learning rate is 0.0003, not 0.001 | A: (correction logged)
