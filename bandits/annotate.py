#!/usr/bin/env python3
"""
Self-annotation: after a correction, ask Z3PO to propose new concept nodes/edges.
Appends to ontology.json and flags chunks for re-embedding.
"""

import json
import sys
import urllib.request
from pathlib import Path

ONTOLOGY_PATH = Path(__file__).parent.parent / "ontology.json"
OLLAMA_URL = "http://localhost:11434"
MODEL = "qwen3.5:4b"


def ask_z3po(prompt: str) -> str:
    payload = json.dumps({"model": MODEL, "prompt": prompt, "stream": False})
    req = urllib.request.Request(
        f"{OLLAMA_URL}/api/generate",
        data=payload.encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())["response"].strip()


def propose_concept(correction: str, context: str) -> dict | None:
    ontology = json.loads(ONTOLOGY_PATH.read_text())
    existing = list(ontology["concepts"].keys())

    prompt = f"""You are maintaining a knowledge ontology for an RL curriculum.

Existing concepts: {existing}

A new correction was logged:
{correction}

Context: {context}

If this introduces a NEW concept not already in the ontology, respond with JSON:
{{"name": "snake_case_name", "module": <int>, "relates_to": ["existing_concept_1", ...]}}

If it fits an existing concept, respond: {{"exists": true, "name": "existing_name"}}

If it's not a distinct concept, respond: {{"skip": true}}

Respond with ONLY the JSON object, no other text."""

    raw = ask_z3po(prompt)
    try:
        start = raw.index("{")
        end = raw.rindex("}") + 1
        return json.loads(raw[start:end])
    except (ValueError, json.JSONDecodeError):
        print(f"  Could not parse Z3PO response: {raw[:100]}")
        return None


def apply_concept(concept: dict) -> bool:
    ontology = json.loads(ONTOLOGY_PATH.read_text())
    name = concept.get("name")

    if not name or name in ontology["concepts"]:
        return False

    ontology["concepts"][name] = {
        "module": concept.get("module", 0),
        "relates_to": concept.get("relates_to", []),
    }
    ONTOLOGY_PATH.write_text(json.dumps(ontology, indent=2))
    print(f"  ✓ Added concept: {name} (module {concept.get('module')})")
    return True


def main():
    if len(sys.argv) < 3:
        print("Usage: python annotate.py \"correction text\" \"context\"")
        return

    correction = sys.argv[1]
    context = sys.argv[2]

    print(f"Annotating correction: {correction[:60]}...")
    result = propose_concept(correction, context)

    if result is None:
        print("  Skipped (no parseable response)")
        return

    if result.get("skip"):
        print("  Not a distinct concept — skipping")
        return

    if result.get("exists"):
        print(f"  Already exists: {result['name']}")
        return

    if apply_concept(result):
        print("  Re-embed recommended: python bandits/embed.py")


if __name__ == "__main__":
    main()
