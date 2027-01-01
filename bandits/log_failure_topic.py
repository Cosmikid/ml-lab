#!/usr/bin/env python3
"""Append a topic to failure_topics.json for the arXiv watcher."""
import json, sys
from pathlib import Path

FT = Path(__file__).parent / "failure_topics.json"
topics = json.loads(FT.read_text()) if FT.exists() else []

topic = sys.argv[1] if len(sys.argv) > 1 else "input"
if topic not in topics:
    topics.append(topic)
    FT.write_text(json.dumps(topics, indent=2))
    print(f"[FAILURE-TOPIC] Added: {topic}")
else:
    print(f"[FAILURE-TOPIC] Already tracked: {topic}")
EOF   
