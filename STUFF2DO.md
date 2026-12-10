# Stuff to Do

## Tomorrow (Dec 6)

### 1. Test react_agent.py and agent_graph.py (30 min)
- Run `python bandits/react_agent.py` — will 4B sustain a multi-step loop?
- Run `python bandits/agent_graph.py` — PocketFlow graph with verify→retrieve retry
- If they work: Module 7 fully validated
- If they don't: document the 4B ceiling for agentic behavior in LLM_Agents.md

### 2. Wire tool calling into OpenWebUI (1 hr)
- Right now: OpenWebUI → fixed RAG pipeline (retrieve + generate, no choice)
- Goal: OpenWebUI → agent loop (model decides → calls /retrieve → synthesizes)
- This is the step where Z3PO becomes an agent in the UI, not just in scripts
- Likely approach: modify app.py /ask endpoint to use the ReAct pattern instead of fixed pipeline

### 3. Add test question #15 (5 min)
- "Explain the difference between ReAct and PocketFlow. What is a conditional edge?"
- Add to README test questions table, verify via Z3PO

### 4. Module 8: Memory & Context Management (next big build)
- How much to remember across conversations
- Sliding windows, summarization, memory consolidation
- Where Z3PO stops being stateless between chats

### 5. Check Ollama for gfx1035 support (2 min)
- `ollama --version` + check GitHub releases
- If supported: GPU inference, 0.7 → 5+ tok/s, everything gets 10x more usable

## Parking Lot (later)
- Reranking: cross-encoder or Z3PO-scored relevance on top-5 chunks
- Research.py in tools/ (Brave Search → raw/*.md) — parked, not urgent
- Speed test after any model/GPU change
EOF   

## Done (Dec 10)

- [x] \u03b5-greedy note expanded (decaying \u03b5, exploration quality, edge cases, Z3PO connection)
- [x] TL;DR lines: EpsilonGreedy, gridworld, PPO, A2C
- [x] "The Session" section added to README (What Z3PO Is + gap table + "what are we creating")
- [x] Self_AI_Business.md created (five "self" claims, distribution paths, moat, next steps)
- [x] Open Book Experiment: ball & bat with thinking mode \u2192 $0.05 correct
- [x] Module 8 live memory test (20-turn session 1 + 3-turn cross-session)
  - **Result: FAILED.** Rolling summary did NOT preserve planted decisions (folder rename, 1/\u221at).
  - Model summarized from RAG chunks, not from conversation context.
  - Cross-session retrieval: decisions never written to vault \u2192 nowhere to find them.
  - **Fix (Option C):** Auto-log decisions to vault. Detect "I'm going to..." / "I want to..." \u2192 write to notes/Decisions.md \u2192 re-embed. Same pattern as Module 9, different target.

### 8. Auto-Log Decisions (Option C) \u2014 NEW
- [ ] Detect decision patterns: "I'm going to", "I want to", "I decided", "next week I'll"
- [ ] Write to notes/Decisions.md with timestamp + context
- [ ] Re-embed after write
- [ ] Cross-session retrieval should now find planted decisions in vault
- [ ] Re-run 20-turn memory test to confirm fix
