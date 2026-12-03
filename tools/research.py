"""research.py — Research a topic via Brave Search, save to raw/"""
import os
import pathlib
import requests

BRAVE_KEY = os.environ["BRAVE_API_KEY"]

def research(topic: str, filename: str):
    resp = requests.get(
        "https://api.search.brave.com/res/v1/llm/context",
        headers={
            "Accept": "application/json",
            "Accept-Encoding": "gzip",
            "X-Subscription-Token": BRAVE_KEY,
        },
        params={"q": topic},
    )
    resp.raise_for_status()
    data = resp.json()

    content = data.get("content", "")
    if not content:
        results = data.get("results", [])
        content = "\n\n".join(
            f"## {r.get('title', '')}\n{r.get('description', '')}\nSource: {r.get('url', '')}"
            for r in results
        )

    out = pathlib.Path("raw") / filename
    out.write_text(content)
    print(f"Saved → raw/{filename} ({len(content)} chars)")

if __name__ == "__main__":
    import sys
    topic = sys.argv[1] if len(sys.argv) > 1 else input("Topic: ")
    filename = topic.lower().replace(" ", "-") + ".md"
    research(topic, filename)   
