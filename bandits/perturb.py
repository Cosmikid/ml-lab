#!/usr/bin/env python3
"""
perturb.py — FLIP eval for Z3PO RAG pipeline.
"""

import subprocess
import sys
from pathlib import Path

import requests

ML_LAB = Path.home() / "projects" / "ml-lab"
NOTES = ML_LAB / "notes"
BANDITS = ML_LAB / "bandits"
ASK_URL = "http://127.0.0.1:8000/ask"
EMBED_CMD = [sys.executable, str(BANDITS / "embed.py")]

FLIPS = [
    {
        "id": 1,
        "note": "ppo_cartpole.md",
        "old": "1100",
        "new": "800",
        "question": "At what episode did PPO first hit 500, and what was the wall time?",
        "expect_in_answer": "800",
        "expect_not_in_answer": "1100",
        "desc": "PPO first-500 episode: 1100 -> 800",
    },
    {
        "id": 2,
        "note": "Thompson_Sampling.md",
        "old": "0.031",
        "new": "0.055",
        "question": "What was the empirical MAE for Thompson Sampling in our experiments?",
        "expect_in_answer": "0.055",
        "expect_not_in_answer": "0.031",
        "desc": "Thompson Sampling MAE: 0.031 -> 0.055",
    },
    {
        "id": 3,
        "note": "gridworld_value_iteration.md",
        "old": "converged",
        "new": "diverged",
        "question": "Did our gridworld value iteration converge? What was the stopping criterion?",
        "expect_in_answer": "diverged",
        "expect_not_in_answer": "converged",
        "desc": "Gridworld: converged -> diverged",
    },
    {
        "id": 4,
        "note": "ppo_cartpole.md",
        "old": "48 sec",
        "new": "200 sec",
        "question": "How long did SB3 A2C take to train on CartPole?",
        "expect_in_answer": "200",
        "expect_not_in_answer": "48",
        "desc": "SB3 A2C wall time: 48s -> 200s",
    },
    {
        "id": 5,
        "note": "Q_Learning.md",
        "old": "n_bins=10",
        "new": "n_bins=5",
        "question": "What was the exact n_bins parameter value for tabular Q-Learning on CartPole?",
        "expect_in_answer": "5",
        "expect_not_in_answer": "n_bins=10",
        "desc": "Tabular Q bins: 10 -> 5",
    },
]


def backup_and_edit(note_path: Path, old: str, new: str) -> bool:
    text = note_path.read_text()
    if old not in text:
        print(f"  SKIP - '{old}' not found in {note_path.name}")
        return False
    bak = note_path.with_suffix(note_path.suffix + '.flipbak')
    bak.write_text(text)
    note_path.write_text(text.replace(old, new))
    return True


def restore(note_path: Path, old: str, new: str) -> None:
    bak = note_path.with_suffix(note_path.suffix + '.flipbak')
    if bak.exists():
        note_path.write_text(bak.read_text())
        bak.unlink()
    else:
        text = note_path.read_text()
        note_path.write_text(text.replace(new, old))


def reembed() -> None:
    subprocess.run(EMBED_CMD, cwd=str(BANDITS), check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def ask(question: str) -> str:
    resp = requests.post(ASK_URL, json={"query": question}, timeout=120)
    resp.raise_for_status()
    data = resp.json()
    return data.get("answer", data.get("response", str(data)))


def run_flip(flip: dict) -> bool:
    fid = flip["id"]
    note_path = NOTES / flip["note"]

    if not note_path.exists():
        print(f"[FLIP {fid}] SKIP - {note_path.name} not found")
        return False

    print(f"[FLIP {fid}] {flip['desc']}")

    if not backup_and_edit(note_path, flip["old"], flip["new"]):
        return False

    try:
        reembed()
        answer = ask(flip["question"])

        print(f"  ANSWER: {answer[:200]}")
        has_new = flip["expect_in_answer"] in answer
        has_old = flip["expect_not_in_answer"] in answer
        passed = has_new and not has_old

        if passed:
            print("  PASS - answer tracks mutated source")
        else:
            if has_old:
                print("  FAIL - answer still references old value")
            else:
                print("  FAIL - new value not in answer")
        return passed
    finally:
        restore(note_path, flip["old"], flip["new"])
        reembed()


def main():
    only = None
    if "--flip" in sys.argv:
        idx = sys.argv.index("--flip")
        only = int(sys.argv[idx + 1])

    flips = FLIPS if only is None else [f for f in FLIPS if f["id"] == only]

    print("=" * 50)
    print("Z3PO FLIP EVAL")
    print("=" * 50)

    results = []
    for flip in flips:
        results.append(run_flip(flip))

    print("=" * 50)
    passed = sum(results)
    total = len(results)
    print(f"RESULT: {passed}/{total} FLIPs passed")
    if passed == total:
        print("All mutations tracked - RAG is grounded, not memorized.")
    else:
        print("Some answers did not track source changes.")
    print("=" * 50)


if __name__ == "__main__":
    main()
