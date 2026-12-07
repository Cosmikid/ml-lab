# Stuff to Do

## Done (Dec 7)

- [x] Test react_agent.py and agent_graph.py
  - Fixed PYEOF bug, removed module filter, forced answer on last step
  - Result: 5 steps, ~84s, correct headline + minor detail drift
- [x] Wire tool calling into OpenWebUI
  - app.py /ask now calls run_react() instead of fixed generate()
  - Fixed HTML escape in browser UI (line 70)
- [x] Add test question #15 (ReAct vs PocketFlow)
- [x] Check Ollama for gfx1035 support (still CPU-only, 0.40.16)
- [x] Fix book alias
- [x] Add Agents_Schema.md note + README cross-reference
- [x] .vscode/settings.json: added bandits to extraPaths
- [x] Design Module 8: Memory & Context Management
  - Saved as notes/Memory_Management.md
- [x] Build Module 8: memory.py (MemoryBuffer + save_session + load_sessions)
  - Wired into app.py /ask
  - ChromaDB sessions collection (768-dim nomic-embed-text)
  - Cross-session retrieval round-trip working
- [x] Upgrade list_notes() to return index.md content (3941 chars, ~1000 tokens)
- [x] agent_graph.py full validation
  - plan-retrieve-synthesize-verify (2 retries), ~100s
  - Result: 4B could not verify, returned I need more information. Same ceiling as ReAct.
  - PYEOF bug removed
- [x] README audit: fix stale counts (44 notes, 252 chunks, 21 scripts), Module 8 built, Obsidian->notes vault
- [x] Fivetran credit note (notes/Fivetran_Credit.md)
- [x] Build Module 9: Self-Correction
  - detect_correction() + auto_log_correction() in app.py
  - Regex pattern match (no, wrong, actually, correct me)
  - Auto-logs to Corrections.md + re-embeds
  - 5/5 detection tests passing
  - Design saved as notes/Self_Correction.md
- [x] Remove stray Memory_Management.mdx

## Next (Dec 8+)

### 1. test_memory.py - 30-turn integration test
- [ ] bandits/test_memory.py: simulate 30-turn conversation
- [ ] Verify summary preserves key facts after summarization triggers
- [ ] Verify cross-session retrieval pulls correct past session

### 2. Use memory in real OpenWebUI session
- [ ] Boot z3po, have a 20+ turn conversation
- [ ] Observe when summarization triggers
- [ ] Check quality of summary (does it preserve decisions, file paths, constraints?)
- [ ] Iterate on summarization prompt if needed

### 3. Document agent_graph.py result in LLM_Agents.md
- [ ] Append validation results alongside ReAct results
- [ ] Note: 4B cannot self-verify. Architecture works, model is the bottleneck.

### 4. Test questions #19-21 (Module 9)
- [ ] Run through Z3PO /ask and verify RAG retrieval

### 5. Re-check Ollama gfx1035 (weekly)
- ollama --version + check GitHub releases/changelog
- Target: Vulkan backend or native ROCm gfx1035 support
- If it lands: 0.7 to 5+ tok/s, everything gets 10x more usable

## Parking Lot (later)
- Reranking: cross-encoder or Z3PO-scored relevance on top-5 chunks
- Research.py in tools/ (Brave Search to raw/*.md) - parked, not urgent
- Speed test after any model/GPU change
- One-line TL;DR at top of each note (optimized for retrieval, not human reading)
- Pinned facts layer (user identity, hard constraints that never get summarized)
- Tweet/LinkedIn tagging @Fivetran (optional outreach)
