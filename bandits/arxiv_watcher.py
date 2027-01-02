#!/usr/bin/env python3
"""Nightly arXiv watcher — checks 3 topics, adds new papers as TL;DR notes to vault."""
import subprocess, pathlib, datetime, json, hashlib, re, time, urllib.parse
import json

PROJECT = pathlib.Path("~/projects/ml-lab").expanduser()
NOTES   = PROJECT / "notes"
SEEN    = PROJECT / "bandits" / "arxiv_seen.json"
LOG     = pathlib.Path("/tmp/arxiv_watcher.log")

TOPICS = [
    "reinforcement learning local LLM",
    "iGPU inference Vulkan",
    "small language model RAG",
]

def log(msg):
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    with open(LOG, "a") as f:
        f.write(line + "\n")

def load_seen():
    if not SEEN.exists():
        return set()
    try:
        return set(json.loads(SEEN.read_text()))
    except:
        return set()

def save_seen(seen):
    SEEN.write_text(json.dumps(sorted(seen)))

def fetch_arxiv(query, max_results=3):
    """Fetch papers from arXiv API."""
    import urllib.request, xml.etree.ElementTree as ET
    url = f"http://export.arxiv.org/api/query?search_query=all:{urllib.parse.quote_plus(query)}&max_results={max_results}"
    try:
        resp = urllib.request.urlopen(url, timeout=30)
        tree = ET.parse(resp)
        ns = {"atom": "http://www.w3.org/2005/Atom"}
        entries = []
        for e in tree.findall("atom:entry", ns):
            arxiv_id = e.find("atom:id", ns).text.split("/abs/")[-1]
            title = e.find("atom:title", ns).text.strip().replace("\n", " ")
            summary = e.find("atom:summary", ns).text.strip().replace("\n", " ")[:300]
            published = e.find("atom:published", ns).text[:10]
            entries.append({"id": arxiv_id, "title": title, "summary": summary, "date": published})
        return entries
    except Exception as ex:
        log(f"arXiv fetch failed for '{query}': {ex}")
        return []

def make_note(paper, topic):
    """Create a TL;DR note for a paper."""
    slug = re.sub(r'[^\w]', '_', paper["title"][:50]).strip("_").replace("_", " ")
    slug = "".join(w.capitalize() for w in slug.split())[:40]
    note_path = NOTES / f"{slug}.md"
    if note_path.exists():
        return None
    ts = datetime.datetime.now().strftime("%Y-%m-%d")
    content = f"""# {paper["title"]}

_TL;DR — auto-added by arXiv watcher ({ts})._

**arXiv:** {paper["id"]}
**Published:** {paper["date"]}
**Topic:** {topic}

## Summary

{paper["summary"]}

## Notes

- Auto-extended by `arxiv_watcher.py`. Review and expand manually.

---
*Created: {ts}*
"""
    note_path.write_text(content)

    # Auto-classify topic (#66)
    from retrieve import classify_topic
    topic = classify_topic(content[:200]) or "misc"
    topics_path = pathlib.Path(__file__).parent.parent / "notes" / "topics.json"
    topics = json.load(open(topics_path)) if topics_path.exists() else {}
    note_name = note_path.stem
    topics[note_name] = topic
    json.dump(topics, open(topics_path, "w"), indent=2)

    return note_path.name

def main():
    log("arXiv watcher started")
    seen = load_seen()
    added = 0

    for topic in TOPICS:
        papers = fetch_arxiv(topic, max_results=3)
        time.sleep(4)
        for p in papers:
            if p["id"] in seen:
                continue
            seen.add(p["id"])
            name = make_note(p, topic)
            if name:
                added += 1
                log(f"Added: {name} (arXiv:{p['id']})")
            else:
                log(f"Skipped (note exists): {p['title'][:40]}")

    save_seen(seen)
    log(f"Complete. {added} new note(s) added. {len(seen)} total seen.")

if __name__ == "__main__":
    main()
