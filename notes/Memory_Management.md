> **TL;DR:** Two-buffer rolling summary. Summarization triggers at 20 turns. ChromaDB sessions: write on end, retrieve top-3 at start.

> TL;DR: Two-buffer rolling summary summarizes old turns into 300 tokens. ChromaDB session store enables cross-session retrieval. Decisions auto-logged to vault survive summarization.

# Memory & Context Management

## Problem

Z3PO is stateless between chats. Each /ask call starts from zero context.
For long sessions, the message list grows unbounded.

## Design: Two-Buffer Rolling Summary

Layers:
- Pinned: system prompt, user identity, hard constraints (never evicted)
- Rolling summary: ~200-400 tokens, rewritten when buffer overflows
- Recent verbatim: last N turns, exact wording

### Trigger

Summarize when verbatim buffer exceeds 70% of context budget.

### Summarization Prompt

Condense the conversation. Preserve: decisions, constraints, file paths,
open questions, current plan. Drop: greetings, failed tool noise. Keep under 300 tokens.

### Incremental Update

Pass existing summary + new turns. Never summarize a summary alone.

## Cross-Session Memory (Phase 2)

- ChromaDB sessions collection: write summary on session end after 20 turns, retrieve top-3 at start
- notes/ vault: durable lessons via learn.sh (already wired)

## Cost Model (4B, CPU)

- Summarize 20 turns: ~43s
- Retrieve from ChromaDB: ~100ms
- Key constraint: trigger summarization infrequently (every 15-20 turns)

## Implementation Plan

1. bandits/memory.py - MemoryBuffer class
2. app.py - check buffer before /ask, summarize if over threshold
3. ChromaDB sessions collection - write on session end
4. Session start - retrieve top-3 past sessions
5. bandits/test_memory.py - 30-turn test

## Test Questions

16. How does rolling summary differ from sliding window?
17. What triggers summarization? (70% token threshold)
18. What is stored in ChromaDB for cross-session memory?

## Key Insight

Memory is not the context window. A rolling summary compresses the past
into a form that fits the present.

## Links

- [[LLM_Agents]]
- [[z3po-api]]
- [[z3po-api-session]]
