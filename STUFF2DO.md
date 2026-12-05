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
