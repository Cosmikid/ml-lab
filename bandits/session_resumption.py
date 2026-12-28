#!/usr/bin/env python3
"""Session resumption prompt — prints "Here's where we left off" at boot."""
import pathlib, re

root = pathlib.Path("~/projects/ml-lab").expanduser()
notes = root / "notes"

def last_entries(path, n=3):
    """Last n non-empty lines from a markdown file."""
    if not path.exists():
        return []
    lines = [l.strip() for l in path.read_text().splitlines() if l.strip()]
    return lines[-n:]

def last_section(path, n=3):
    """Last n bullet/entry items (lines starting with - or |)."""
    if not path.exists():
        return []
    lines = [l.strip() for l in path.read_text().splitlines()
             if l.strip().startswith(("-", "|", "##")) and not l.strip().startswith("|---")]
    return lines[-n:]

print()
print("╔══════════════════════════════════════════════════╗")
print("║           WHERE WE LEFT OFF                      ║")
print("╚══════════════════════════════════════════════════╝")

# Decisions
decisions = last_section(notes / "Decisions.md", 3)
if decisions:
    print("\n  Decisions:")
    for d in decisions:
        print(f"    • {d[:90]}")

# Corrections
corrections = last_section(notes / "Corrections.md", 3)
if corrections:
    print("\n  Recent corrections:")
    for c in corrections:
        print(f"    • {c[:90]}")

# Last session (from ChromaDB if available)
try:
    import chromadb
    db = chromadb.PersistentClient(path=str(root / "checkpoints" / "vector_db"))
    coll = db.get_collection("sessions")
    if coll.count() > 0:
        results = coll.get(include=["documents"], limit=1)
        if results["documents"]:
            summary = results["documents"][0][:300] + "…"
            print(f"\n  Last session summary:")
            print(f"    {summary}")
except Exception:
    pass

print()
print("╚══════════════════════════════════════════════════╝")
print()
