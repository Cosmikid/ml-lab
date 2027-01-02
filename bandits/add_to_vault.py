#!/usr/bin/env python3
"""add_to_vault: take an arXiv ID, fetch metadata, write a vault note, re-embed."""
import json
import re
import subprocess
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ARXIV_API = "http://export.arxiv.org/api/query"
NS = {"atom": "http://www.w3.org/2005/Atom"}
NOTES = Path(__file__).parent.parent / "notes"
INDEX = NOTES / "index.md"


def fetch_arxiv(arxiv_id: str) -> dict | None:
    """Fetch paper metadata from arXiv by ID (e.g. '1706.03762')."""
    url = f"{ARXIV_API}?id_list={arxiv_id}&max_results=1"
    req = urllib.request.Request(url, headers={"User-Agent": "Z3PO/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            xml_data = resp.read()
    except Exception as e:
        return {"error": str(e)}

    root = ET.fromstring(xml_data)
    entry = root.find("atom:entry", NS)
    if entry is None:
        return None

    title = entry.find("atom:title", NS).text.strip().replace("\n", " ")
    authors = [a.find("atom:name", NS).text for a in entry.findall("atom:author", NS)]
    abstract = entry.find("atom:summary", NS).text.strip().replace("\n", " ")
    link = entry.find("atom:id", NS).text.strip()
    published = entry.find("atom:published", NS).text[:10]

    return {
        "title": title,
        "authors": authors,
        "abstract": abstract,
        "url": link,
        "date": published,
    }


def generate_tldr(title, abstract):
    try:
        payload = json.dumps({
            "model": "qwen3.5:4b",
            "prompt": "Write a single-sentence TL;DR (max 20 words) for this paper. No preamble. Title: " + title + " Abstract: " + abstract[:500],
            "stream": False,
            "options": {"temperature": 0}
        })
        req = urllib.request.Request(
            "http://localhost:11434/api/generate",
            data=payload.encode(),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            result = json.loads(resp.read())
        t = result.get("response", "").strip()
        if t and len(t) > 10:
            return t
    except Exception:
        pass
    return abstract[:200] + "..."


def suggest_wikilinks(title, abstract, max_links=5):
    """Scan existing notes for keyword overlap. Return list of [[NoteName]] links."""
    import re as _re
    from pathlib import Path as _P
    notes_dir = _P(__file__).parent.parent / "notes"
    # Extract keywords from title + first 200 chars of abstract
    text = (title + " " + abstract[:200]).lower()
    words = _re.findall(r"[a-z]{4,}", text)  # words 4+ chars
    links = []
    for f in notes_dir.glob("*.md"):
        if f.name in ("index.md", "topics.json", "Corrections.md", "Weekly.md"):
            continue
        note_text = f.read_text()[:300].lower()  # title + TL;DR
        overlap = sum(1 for w in words if w in note_text)
        if overlap >= 2:
            links.append((overlap, f.stem))
    links.sort(reverse=True)
    return [f"[[{name}]]" for _, name in links[:max_links]]


def add_to_vault(arxiv_id: str) -> str:
    """Fetch paper, write note, add to index, re-embed. Returns confirmation."""
    paper = fetch_arxiv(arxiv_id)
    if not paper:
        return f"Error: no results for arXiv ID '{arxiv_id}'"
    if "error" in paper:
        return f"Error: {paper['error']}"

    title = paper["title"]
    # Sanitize filename
    safe_name = re.sub(r'[^a-zA-Z0-9_\- ]', '', title)[:60].strip().replace(' ', '_')
    note_path = NOTES / f"{safe_name}.md"

    if note_path.exists():
        return f"Already in vault: {note_path.name}"

    # Format the note
    authors_str = ", ".join(paper["authors"][:5])
    if len(paper["authors"]) > 5:
        authors_str += " et al."

    tldr = generate_tldr(title, paper["abstract"])
    note = f"""# {title}

> TL;DR: {tldr}

## Metadata

- **Authors:** {authors_str}
- **Date:** {paper['date']}
- **arXiv:** {paper['url']}

## Abstract

{paper['abstract']}
"""
    note_path.write_text(note)

    # Auto-classify topic
    from retrieve import classify_topic
    topic = classify_topic(note[:200]) or "misc"
    topics_path = NOTES / "topics.json"
    topics = json.load(open(topics_path)) if topics_path.exists() else {}
    topics[safe_name] = topic
    json.dump(topics, open(topics_path, "w"), indent=2)

    # Add to index.md
    index_line = f"| {safe_name} | {title[:50]} | [[LLM_Agents]] |\n"
    with open(INDEX, "a") as f:
        f.write(index_line)

    # Auto-wikilinks (#74)
    related = suggest_wikilinks(title, paper["abstract"])
    if related:
        with open(note_path, "a") as f:
            f.write("\n## Related\n\n" + " ".join(related) + "\n")

    # Re-embed
    try:
        subprocess.run(
            ["python", str(Path(__file__).parent / "embed.py")],
            capture_output=True, timeout=120,
        )
        embed_msg = "Re-embedded."
    except Exception as e:
        embed_msg = f"Note written but re-embed failed: {e}"

    return f"Added to vault: {note_path.name}. {embed_msg} Z3PO can now retrieve this paper."


if __name__ == "__main__":
    import sys
    q = sys.argv[1] if len(sys.argv) > 1 else "1706.03762"
    print(add_to_vault(q))
