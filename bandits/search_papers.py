#!/usr/bin/env python3
"""search_papers: query arXiv API for peer-reviewed sources. Free, no auth."""
import json
import urllib.request
import xml.etree.ElementTree as ET

def _log_search(query):
    """Log search_papers call for auto_extend tracking."""
    import json, datetime, pathlib
    log_file = pathlib.Path("~/projects/ml-lab/bandits/search_papers_log.json").expanduser()
    entries = []
    if log_file.exists():
        try:
            entries = json.loads(log_file.read_text())
        except:
            entries = []
    entries.append({"query": query, "ts": datetime.datetime.now().isoformat()})
    log_file.write_text(json.dumps(entries, indent=2))


ARXIV_API = "http://export.arxiv.org/api/query"
NS = {"atom": "http://www.w3.org/2005/Atom"}


def search_papers(query: str, max_results: int = 3) -> str:
    """Search arXiv and return top-N abstracts as formatted text."""
    url = f"{ARXIV_API}?search_query=all:{urllib.parse.quote(query)}&max_results={max_results}&sortBy=relevance"
    req = urllib.request.Request(url, headers={"User-Agent": "Z3PO/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            xml_data = resp.read()
    except Exception as e:
        return f"Error: arXiv API unreachable ({e})"

    root = ET.fromstring(xml_data)
    entries = root.findall("atom:entry", NS)

    if not entries:
        return f"No results for: {query}"

    parts = []
    for i, entry in enumerate(entries, 1):
        title = entry.find("atom:title", NS).text.strip().replace("\n", " ")
        authors = [a.find("atom:name", NS).text for a in entry.findall("atom:author", NS)]
        author_str = ", ".join(authors[:3]) + (" et al." if len(authors) > 3 else "")
        abstract = entry.find("atom:summary", NS).text.strip().replace("\n", " ")
        link = entry.find("atom:id", NS).text.strip()
        published = entry.find("atom:published", NS).text[:10]

        parts.append(f"[{i}] {title}\n    Authors: {author_str}\n    Date: {published}\n    URL: {link}\n    Abstract: {abstract[:600]}")

    return "\n\n".join(parts)


if __name__ == "__main__":
    import sys
    q = " ".join(sys.argv[1:]) or "quantum error correction surface code"
    print(search_papers(q))
