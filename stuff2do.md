# Stuff to Do

## Done (Dec 7)

- [x] Test react_agent.py and agent_graph.py
  - Fixed PYEOF bug, removed module filter, forced answer on last step (tools=None at MAX_STEPS)
  - Result: 5 steps, ~84s, correct headline + minor detail drift. 4B ceiling documented in LLM_Agents.md
- [x] Wire tool calling into OpenWebUI
  - app.py /ask now calls run_react() instead of fixed generate()
  - Fixed HTML escape in browser UI (line 70)
- [x] Add test question #15
  - "Explain the difference between ReAct and PocketFlow. What is a conditional edge?" - passed
- [x] Check Ollama for gfx1035 support
  - Confirmed still CPU-only (Ollama 0.40.16, no ROCm/Vulkan support)
- [x] Fix book alias (push was skipped when commit had nothing to stage)
- [x] Add Agents_Schema.md note + README cross-reference (Fivetran parallel)
- [x] .vscode/settings.json: added bandits to extraPaths
- [x] Design Module 8: Memory & Context Management
  - Two-buffer rolling summary (pinned + summary + recent verbatim)
  - ChromaDB session store for cross-session memory
  - 3 test questions defined (#16-18)
  - Saved as notes/Memory_Management.md
  - README updated (curriculum table, practical plan, architecture, test questions, file structure, through-line)

## Next (Dec 8+)

### 1. Upgrade list_notes() to return index.md content (15 min)
- Currently returns flat filenames (os.listdir)
- Should return index.md table (topic + links per note)
- Gives 4B model semantic info before it searches - fewer wasted rag_search calls
- Inspired by Fivetran Agents Schema AGENTS.ROOT pattern

### 2. agent_graph.py full validation
- [x] Re-run Dec 7: plan-retrieve-synthesize-verify (2 retries), ~100s
- [x] Result: 4B could not verify, returned I need more information. Same ceiling as ReAct.
- [x] PYEOF bug removed.
- [ ] Document result in LLM_Agents.md (append alongside ReAct results)

### 3. Build Module 8: Memory & Context Management (big build)
- [ ] Step 1: bandits/memory.py - MemoryBuffer class (tracks turns, token count, summary)
- [ ] Step 2: Wire into app.py - check buffer before each /ask, summarize if over threshold
- [ ] Step 3: ChromaDB sessions collection - write summary on session end
- [ ] Step 4: At session start - retrieve top-3 past sessions, inject as context
- [ ] Step 5: bandits/test_memory.py - 30-turn conversation, verify summary preserves facts
- [ ] Run test questions #16-18

### 4. Re-check Ollama gfx1035 (weekly)
- ollama --version + check GitHub releases/changelog
- Target: Vulkan backend or native ROCm gfx1035 support
- If it lands: 0.7 to 5+ tok/s, everything gets 10x more usable

## Parking Lot (later)
- Reranking: cross-encoder or Z3PO-scored relevance on top-5 chunks
- Research.py in tools/ (Brave Search to raw/*.md) - parked, not urgent
- Speed test after any model/GPU change
- One-line TL;DR at top of each note (optimized for retrieval, not human reading)
- Pinned facts layer (user identity, hard constraints that never get summarized)
