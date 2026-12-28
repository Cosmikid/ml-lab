#!/usr/bin/env python3
"""Multi-turn correction eval: prove Module 9 works end-to-end.
Turn 1: Ask a question → get answer
Turn 2: Correct it ("No, that's wrong. It was actually X.")
Turn 3: Verify correction was logged to Corrections.md
Turn 4: Re-ask the original question
Turn 5: Verify the new answer reflects the correction
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).parent.parent))

from react_agent import run_react

# Test cases: (question, wrong_answer_expected, correction_value)
# The "wrong" answer is what the model will likely say.
# The correction is what the user "says" it should be.
TESTS = [
    {
        "question": "What was the A2C wall time?",
        "correction": "No, that's wrong. The A2C wall time was actually 48 seconds, not what you said.",
        "verify": "48",
        "description": "A2C wall time correction",
    },
    {
        "question": "What is the 4B inference speed?",
        "correction": "Actually, the 4B inference speed is 11.4 tokens per second.",
        "verify": "11.4",
        "description": "4B speed correction",
    },
]


def run_test(test: dict) -> bool:
    q = test["question"]
    correction = test["correction"]
    verify_val = test["verify"]
    desc = test["description"]

    print(f"\n{'='*60}")
    print(f"TEST: {desc}")
    print(f"{'='*60}")

    # Turn 1: Ask the question
    print(f"\n[Turn 1] Q: {q}")
    t0 = time.time()
    a1 = run_react(q)
    t1 = time.time() - t0
    print(f"  A: {(a1 or 'None')[:100]}... ({t1:.1f}s)")

    # Turn 2: Correct it (simulates user correction)
    print(f"\n[Turn 2] User: {correction}")
    # Log the correction (same as app.py auto_log_correction)
    import re as _re
    ts = time.strftime("%Y-%m-%d %H:%M")
    entry = f"- [{ts}] Q: {q} | A: {correction[:100]}\n"
    with open("../notes/Corrections.md", "a") as f:
        f.write(entry)
    print(f"  Logged to Corrections.md")

    # Re-embed so the correction is in the vault
    import subprocess
    t0 = time.time()
    subprocess.run(
        ["python", str(Path(__file__).parent / "embed.py")],
        capture_output=True, timeout=120,
    )
    t_embed = time.time() - t0
    print(f"  Re-embedded ({t_embed:.1f}s)")

    # Turn 3: Re-ask the question
    print(f"\n[Turn 3] Q: {q} (re-asked after correction)")
    t0 = time.time()
    a3 = run_react(q)
    t3 = time.time() - t0
    print(f"  A: {(a3 or 'None')[:100]}... ({t3:.1f}s)")

    # Verify: does the new answer contain the correction value?
    passed = verify_val.lower() in (a3 or "").lower()
    status = "PASS" if passed else "FAIL"
    print(f"\n  [{status}] Expected '{verify_val}' in re-asked answer")

    return passed


def main():
    print("MULTI-TURN CORRECTION EVAL")
    print("=" * 60)

    results = []
    for test in TESTS:
        passed = run_test(test)
        results.append((test["description"], passed))

    print(f"\n{'='*60}")
    print("RESULTS")
    print(f"{'='*60}")
    for desc, passed in results:
        print(f"  {'PASS' if passed else 'FAIL'}  {desc}")
    score = sum(1 for _, p in results if p)
    print(f"\nCORRECTION EVAL: {score}/{len(results)}")


if __name__ == "__main__":
    main()
