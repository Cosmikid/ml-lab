#!/usr/bin/env python3
import pathlib

ROOT = pathlib.Path(__file__).parent

def patch(fname, old, new):
    p = ROOT / fname
    if not p.exists():
        print(f"  SKIP (no file): {fname}")
        return
    text = p.read_text()
    if old in text:
        text = text.replace(old, new, 1)
        p.write_text(text)
        print(f"  OK: {fname}")
    else:
        print(f"  SKIP (not found): {fname}")

def append(fname, content):
    p = ROOT / fname
    if not p.exists():
        print(f"  SKIP (no file): {fname}")
        return
    text = p.read_text()
    first_line = content.strip().split('\n')[0]
    if first_line in text:
        print(f"  SKIP (already there): {fname}")
        return
    p.write_text(text.rstrip() + "\n" + content)
    print(f"  OK: {fname} (appended)")

print("log.md")
append("notes/log.md", """
## Dec 16 — Doc Sync + Path Import Fix

- Synced DISSERTATION.md, README.md, LLM_Agents.md to current state
- Fixed NameError: Path not defined in bandits/react_agent.py
- /ask endpoint restored, all 3 endpoints healthy
- 2 orphan notes identified: 20turn_recall.md, 20turn_test.md
""")

print("DISSERTATION.md")
patch("DISSERTATION.md", "| Notes in vault | 49 |", "| Notes in vault | 53 |")
patch("DISSERTATION.md", "| ChromaDB chunks | 536 |", "| ChromaDB chunks | 565 |")

print("stuff2do.md")
append("stuff2do.md", """
## Done (Dec 16)

- [x] Doc sync: DISSERTATION.md, README.md, LLM_Agents.md
- [x] Fix Path import in react_agent.py (module-level)
- [x] /ask endpoint restored, all 3 endpoints healthy
""")

print("README.md")
patch("README.md", "notes/*.md (49 files, flat)", "notes/*.md (53 files, flat)")
patch("README.md", "536 chunks", "565 chunks")

print("\nDone. Review with: git diff")   

