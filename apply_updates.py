#!/usr/bin/env python3
"""Apply Dec 16 doc sync. Run once, then delete."""
import pathlib

ROOT = pathlib.Path(__file__).parent

def patch(fname, old, new):
    p = ROOT / fname
    text = p.read_text()
    if old not in text:
        print(f"  SKIP (not found): {fname}")
        return
    text = text.replace(old, new, 1)
    p.write_text(text)
    print(f"  OK: {fname}")

# --- DISSERTATION.md ---
print("DISSERTATION.md")

patch("DISSERTATION.md",
    """| 10 | Decision Logging | Detects constraints → logs to Decisions.md → re-embeds. Decisions survive summarization. | ✅ |""",
    """| 10 | Decision Logging | Detects constraints → logs to Decisions.md → re-embeds. Decisions survive summarization. | ✅ |
| 10b | Pinned Facts | detect_pin() + auto_log_pin() + Pinned.md. Always-injected constraints, structurally immune to summarization. | ✅ |""")

patch("DISSERTATION.md",
    "| ChromaDB chunks | 330 |",
    "| ChromaDB chunks | 536 |")

patch("DISSERTATION.md",
    """### 6. The Verify Tool Is the Safety Net (Dec 14)""",
    """### 7. The System Prompt Is the Only Permanent Context (Dec 15)

The rolling summary compresses, the context window evicts, the session store
retrieves on demand. The system prompt is the one part of the context that is
never summarized, compressed, or evicted. Pinned facts (Module 10b) exploit
that structural guarantee: identity, unit preferences, "never do X" rules live
in the system prompt, not in retrieval. They are present on every turn at a
fixed cost of ~50–100 tokens. No retrieval needed. No summarization risk.

### 6. The Verify Tool Is the Safety Net (Dec 14)""")

patch("DISSERTATION.md",
    """| **Vulkan GPU unlocked (Dec 13)** | **0.7 → 8.5 tok/s. The 10× unlock changes everything downstream** |
| **Module 10 built (Dec 15)** | **Decisions survive summarization. The memory gap is closed** |""",
    """| **Vulkan GPU unlocked (Dec 13)** | **0.7 → 8.5 tok/s. The 10× unlock changes everything downstream** |
| **Module 10 built (Dec 15)** | **Decisions survive summarization. The memory gap is closed** |
| **Module 10b built (Dec 15)** | **The system prompt is the only permanent context. Pinned facts exploit that guarantee.** |""")

patch("DISSERTATION.md",
    """| Pinned facts layer | User identity, hard constraints that never get summarized. Needs design. |
| Perturbation eval (FLIP/HOLD/TRANSFER) | Wait for 14B to be the default on /ask. |""",
    """| Perturbation eval (FLIP/HOLD/TRANSFER) | Wait for 14B to be the default on /ask. |""")

# --- README.md ---
print("README.md")

patch("README.md",
    "notes/*.md (44 files, flat)",
    "notes/*.md (49 files, flat)")

patch("README.md",
    "Measured on AMD Ryzen 7 6800U, 8 threads, CPU-only (GPU not supported by Ollama).",
    "Measured on AMD Ryzen 7 6800U, 8 threads. 4B on Vulkan (100% GPU, Dec 13).")

patch("README.md",
    "**Knows your stuff** (47 notes, 536 chunks, RAG retrieval)",
    "**Knows your stuff** (49 notes, 536 chunks, RAG retrieval)")

patch("README.md",
    "**Knows your stuff** (44 notes, 536 chunks, RAG retrieval)",
    "**Knows your stuff** (49 notes, 536 chunks, RAG retrieval)")

patch("README.md",
    "| #8 Memory | Rolling summary buffer, session store in ChromaDB, cross-session retrieval | `memory.py` | ✅ Built (test pending) |",
    "| #8 Memory | Rolling summary buffer, session store in ChromaDB, cross-session retrieval | `memory.py` | ✅ Validated |")

# --- LLM_Agents.md (append) ---
print("LLM_Agents.md")

p = ROOT / "notes/LLM_Agents.md"
text = p.read_text()
appendix = """
## Validation (Dec 7)

### ReAct (react_agent.py)
- 4B, 5 steps, ~84s (CPU) → ~15s (GPU)
- Correct answer on test question #15
- Model fumbles tool calls ~30% of the time (model-size limitation)

### PocketFlow (agent_graph.py)
- 4B, graph with 4 nodes + 1 conditional edge (verify → retry)
- Architecture works correctly (edges fire, store persists)
- **4B cannot self-verify.** The conditional edge fires but the model's
  "verification" is a restatement, not a check. Same ceiling as ReAct.
- **Conclusion:** Architecture is sound. Model is the bottleneck.
  Would flip to PocketFlow at 14B+ where self-verification is reliable.

### Design Decision
Chose ReAct for 4B (simpler, fewer failure modes). PocketFlow validated
as the path forward when the model supports multi-step self-checking.
"""
if "## Validation (Dec 7)" not in text:
    p.write_text(text + appendix)
    print("  OK: notes/LLM_Agents.md (appended)")
else:
    print("  SKIP: notes/LLM_Agents.md (already has Validation section)")

# --- stuff2do.mg ---
print("stuff2do.mg")

patch("stuff2do.mg",
    "- [ ] Update README performance table: 14B = 60s CPU (not 3 tok/s GPU)",
    "- [x] Update README performance table: 14B = 60s CPU (not 3 tok/s GPU) — DONE Dec 16")

patch("stuff2do.mg",
    "- [ ] Document agent_graph.py result in LLM_Agents.md",
    "- [x] Document agent_graph.py result in LLM_Agents.md — DONE Dec 16")

print("\nDone. Review with: git diff")   
