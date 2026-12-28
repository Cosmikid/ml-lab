#!/usr/bin/env python3
"""Vault linter: check for scientific notation, missing TL;DR, orphans, broken wikilinks."""
import re
import sys
from pathlib import Path

NOTES = Path(__file__).parent.parent / "notes"
INDEX = NOTES / "index.md"

def lint():
    issues = []
    md_files = sorted(NOTES.glob("*.md"))

    index_text = INDEX.read_text() if INDEX.exists() else ""

    for f in md_files:
        name = f.stem
        if name in ("index", "log", "NOTES", "CHANGELOG"):
            continue
        text = f.read_text()

        # 1. Scientific notation
        sci = re.findall(r'\d+\.?\d*e[+-]?\d+', text)
        if sci:
            issues.append(f"  WARNING  {f.name}: scientific notation {sci[:3]}")

        # 2. Missing TL;DR
        if "TL;DR" not in text[:300]:
            issues.append(f"  WARNING  {f.name}: no TL;DR line")

        # 3. Orphan (not in index.md)
        if name not in index_text:
            issues.append(f"  WARNING  {f.name}: not in index.md")

        # 4. Broken wikilinks
        links = re.findall(r'\[\[([^\]]+)\]\]', text)
        for link in links:
            if not (NOTES / f"{link}.md").exists():
                issues.append(f"  WARNING  {f.name}: broken wikilink [[{link}]]")

    if issues:
        print(f"Vault lint: {len(issues)} issue(s)")
        for i in issues:
            print(i)
        return 1
    print("Vault lint: clean")
    return 0

if __name__ == "__main__":
    sys.exit(lint())
