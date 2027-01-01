#!/usr/bin/env python3
"""Vault health score: 0-100. Run at boot or via z3po-status."""
import os, re, subprocess
from pathlib import Path

NOTES_DIR = Path.home() / "projects/ml-lab/notes"

def score():
    score = 100
    issues = []

    notes = list(NOTES_DIR.glob("*.md"))
    note_names = {n.stem for n in notes}

    # 1. Orphans: in notes/ but not in index.md
    index = (NOTES_DIR / "index.md").read_text() if (NOTES_DIR / "index.md").exists() else ""
    orphans = [n.stem for n in notes if n.stem not in index and n.stem not in ("index", "log", "Weekly", "CHANGELOG", "NOTES", "UPDATES", "Name")]
    score -= 5 * len(orphans)
    issues.extend([f"orphan: {o}" for o in orphans])

    # 2. Broken wikilinks
    broken = []
    for n in notes:
        text = n.read_text()
        for link in re.findall(r'\[\[([^\]]+)\]\]', text):
            if link not in note_names and not link.endswith(".md") and link not in ("STORY", "Links"):
                broken.append(f"{n.stem}: [[{link}]]")
    score -= 3 * len(broken)
    issues.extend(broken[:5])  # cap display

    # 3. Missing TL;DR
    no_tldr = []
    for n in notes:
        if n.stem in ("index", "log", "Weekly", "Corrections", "Decisions", "Pinned", "CHANGELOG", "NOTES", "UPDATES", "Name"):
            continue
        if "TL;DR" not in n.read_text():
            no_tldr.append(n.stem)
    score -= 2 * len(no_tldr)
    issues.extend([f"no TL;DR: {t}" for t in no_tldr])

    # 4. Scientific notation
    sci = []
    for n in notes:
        if re.search(r'\d+e[+-]\d+', n.read_text()):
            sci.append(n.stem)
    score -= 2 * len(sci)
    issues.extend([f"sci-notation: {s}" for s in sci])

    # 5. Stale (30+ days)
    import time
    stale = []
    for n in notes:
        try:
            result = subprocess.run(
                ["git", "log", "-1", "--format=%ct", "--", str(n)],
                capture_output=True, text=True, cwd=NOTES_DIR.parent
            )
            last = int(result.stdout.strip()) if result.stdout.strip() else 0
            if time.time() - last > 30 * 86400:
                stale.append(n.stem)
        except:
            pass
    score -= 1 * len(stale)
    issues.extend([f"stale: {s}" for s in stale])

    return max(0, score), issues

if __name__ == "__main__":
    s, issues = score()
    print(f"Vault health: {s}/100")
    if issues:
        print(f"  ({len(issues)} issues)")
        for i in issues[:10]:
            print(f"    - {i}")
