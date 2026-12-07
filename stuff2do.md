# Stuff to Do

## Done (Dec 7)

- [x] Test react_agent.py and agent_graph.py
  - Fixed PYEOF bug, removed module filter, forced answer on last step (tools=None at MAX_STEPS)
  - Result: 5 steps, ~84s, correct headline + minor detail drift. 4B ceiling documented in LLM_Agents.md
- [x] Wire tool calling into OpenWebUI
  - app.py /ask now calls run_react() instead of fixed generate()
  - Fixed HTML escape in browser UI (line 70)
- [x] Add test question #15
  - "Explain the difference between ReAct and PocketFlow. What is a conditional edge?" — ✅
- [x] Check Ollama for gfx1035 support
  - Confirmed still CPU-only (Ollama 0.40.16, no ROCm/Vulkan support)
- [x] Fix book alias (push was skipped when commit had nothing to stage)
- [x] Add Agents_Schema.md note + README cross-reference (Fivetran parallel)
- [x] .vscode/settings.json: added bandits to extraPaths

## Next (Dec 8+)

### 1. Upgrade list_notes() to return index.md content (15 min)
- Currently returns flat filenames (os.listdir)
- Should return index.md table (topic + links per note)
- Gives 4B model semantic info before it searches → fewer wasted rag_search calls
- Inspired by Fivetran Agents Schema AGENTS.ROOT pattern

### 2. Module 8: Memory & Context Management (next big build)
- How much to remember across conversations
- Sliding windows, summarization, memory consolidation
- Where Z3PO stops being stateless between chats
- Consider: ChromaDB session store vs. rolling summary in system prompt

### 3. Re-check Ollama gfx1035 (weekly)
- `ollama --version` + check GitHub releases/changelog
- Target: Vulkan backend or native ROCm gfx1035 support
- If it lands: 0.7 → 5+ tok/s, everything gets 10x more usable

### 4. agent_graph.py full validation
- Ran today but didn't confirm final output
- Re-run and document result in LLM_Agents.md alongside ReAct results

## Parking Lot (later)
- Reranking: cross-encoder or Z3PO-scored relevance on top-5 chunks
- Research.py in tools/ (Brave Search → raw/*.md) — parked, not urgent
- Speed test after any model/GPU change
- One-line TL;DR at top of each note (optimized for retrieval, not human reading)
EOF   
