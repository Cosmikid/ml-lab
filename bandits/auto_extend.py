#!/usr/bin/env python3
"""Auto-extend vault — if search_papers called 3+ times on same topic, auto-add TL;DR note."""
import json, pathlib, datetime, re
from collections import Counter

PROJECT = pathlib.Path("~/projects/ml-lab").expanduser()
NOTES   = PROJECT / "notes"
SEARCH_LOG = PROJECT / "bandits" / "search_papers_log.json"
LOG     = pathlib.Path("/tmp/auto_extend.log")
THRESHOLD = 3

def log(msg):
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    with open(LOG, "a") as f:
        f.write(line + "\n")

def load_log():
    if not SEARCH_LOG.exists():
        return []
    try:
        return json.loads(SEARCH_LOG.read_text())
    except json.JSONDecodeError:
        return []

def normalize_topic(query):
    """Lowercase, strip punctuation, take first 3 words as topic key."""
    q = re.sub(r'[^\w\s]', '', query.lower())
    words = q.split()[:2]
    return " ".join(words)

def main():
    entries = load_log()
    if not entries:
        log(f"No search_papers calls logged yet. Nothing to do.")
        return

    # Count by normalized topic
    topics = Counter(normalize_topic(e.get("query", "")) for e in entries)
    repeated = {t: c for t, c in topics.items() if c >= THRESHOLD}

    if not repeated:
        log(f"{len(entries)} calls logged, no topic hit {THRESHOLD}x yet.")
        return

    # Check which topics already have a note
    existing = {f.stem.lower() for f in NOTES.glob("*.md")}

    for topic, count in repeated.items():
        # Check if a note already covers this topic
        topic_words = topic.split()
        already_covered = any(
            all(w in name for w in topic_words[:2])
            for name in existing
        )
        if already_covered:
            log(f"Topic '{topic}' ({count}x) — note already exists, skipping.")
            continue

        # Create a stub note
        slug = topic.replace(" ", "_")[:40].capitalize()
        note_path = NOTES / f"{slug}.md"
        if not note_path.exists():
            ts = datetime.datetime.now().strftime("%Y-%m-%d")
            content = f"""# {topic.title()}

_TL;DR stub — auto-generated from {count} search_papers calls (Dec {ts})._

## Sources

_No papers added yet. Run `search_papers` on this topic and accept the save prompt._

## Notes

- Auto-extended by `auto_extend.py` (repeated query detection, threshold={THRESHOLD}).

---
*Created: {ts}*
"""
            note_path.write_text(content)
            log(f"Created stub: {note_path.name} (topic: '{topic}', {count} calls)")
        else:
            log(f"Note already exists: {note_path.name}")

    log("Auto-extend complete.")

if __name__ == "__main__":
    main()
