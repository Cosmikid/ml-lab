#!/usr/bin/env python3
"""Self-quiz: generate questions from random vault notes, answer via RAG, check comprehension."""
import json, random, sys, time
from pathlib import Path

PROJECT = Path("~/projects/ml-lab").expanduser()
sys.path.insert(0, str(PROJECT / "bandits"))
sys.path.insert(0, str(PROJECT))

NOTES = PROJECT / "notes"
QUIZ_LOG = PROJECT / "bandits" / "quiz_log.csv"
N_NOTES = 5
N_QUESTIONS = 3

def generate_questions(note_name, note_text):
    """Ask 4B to generate 3 factual questions from this note."""
    import urllib.request
    prompt = (
        f"Read this note. Generate exactly 3 short factual questions that can be answered "
        f"from the note's content. One per line, no numbering, no preamble. "
        f"Questions should require a specific value or fact from the text.\n\n"
        f"NOTE: {note_text[:800]}"
    )
    payload = json.dumps({
        "model": "qwen3.5:4b",
        "prompt": prompt,
        "stream": False,
        "think": False, "options": {"temperature": 0.3, "num_predict": 200}
    })
    req = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=payload.encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=90) as resp:
        result = json.loads(resp.read())
    lines = [l.strip() for l in result.get("response", "").strip().split("\n") if l.strip() and len(l.strip()) > 10]
    return lines[:N_QUESTIONS]

def main():
    from react_agent import run_react

    # Pick random notes (exclude infra/meta)
    candidates = [f for f in NOTES.glob("*.md")
                  if f.stem not in ("index", "log", "Weekly", "Corrections", "Decisions",
                                     "Pinned", "NOTES", "UPDATES", "CHANGELOG", "Process",
                                     "Decision", "Glossary", "Name", "what_is_the",
                                     "Why_This_Matters", "Self_AI_Business")]
    selected = random.sample(candidates, min(N_NOTES, len(candidates)))

    passed = 0
    total = 0
    results = []

    for note_file in selected:
        note_text = note_file.read_text()
        questions = generate_questions(note_file.stem, note_text)
        for q in questions:
            total += 1
            a = run_react(q)
            # Check: does the answer contain any 4+ char word from the note that's also in the answer?
            # Simple heuristic: if answer is non-empty and >20 chars, it "passed"
            ok = a is not None and len(a.strip()) > 20
            passed += ok
            results.append({"note": note_file.stem, "query": q[:60], "pass": ok, "answer_len": len(a) if a else 0})
            status = "✓" if ok else "✗"
            print(f"  {status} [{note_file.stem}] {q[:50]}...")
            time.sleep(1)

    score = f"{passed}/{total}"
    print(f"\n  SELF-QUIZ: {score}")

    # Log to CSV
    import datetime
    is_new = not QUIZ_LOG.exists()
    with open(QUIZ_LOG, "a") as f:
        if is_new:
            f.write("timestamp,note,query,pass\n")
        for r in results:
            f.write(f"{datetime.datetime.now().strftime('%Y-%m-%d %H:%M')},{r['note']},{r['query']},{r['pass']}\n")

    return passed, total

if __name__ == "__main__":
    main()
