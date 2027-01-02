#!/usr/bin/env python3
"""Run eval suite: perturbation. --quiet for CI, --output csv for logging."""
import argparse
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).parent.parent))

def run_perturbation():
    from test_perturbation import tests
    # Merge auto-generated correction tests (#70)
    import json as _json
    from pathlib import Path as _P
    _ct = _P(__file__).parent / "correction_tests.json"
    if _ct.exists():
        _extra = _json.loads(_ct.read_text())
        for _t in _extra:
            tests.append((_t["type"], _t["query"], _t["expected"]))
    from react_agent import run_react
    passed = 0
    results = []
    for i, (ttype, q, expected) in enumerate(tests, 1):
        t0 = time.time()
        a = run_react(q)
        elapsed = time.time() - t0
        if a:
            a_lower = a.lower()
            missing = [e for e in expected if e.lower() not in a_lower]
            ok = len(missing) == 0
        else:
            missing = expected
            ok = False
        passed += ok
        results.append({"type": ttype, "query": q, "pass": ok, "missing": missing, "latency_s": elapsed})
        if not ok:
            print(f"  FAIL [{ttype}] Q{i}: {q[:50]}... missing={missing} ({elapsed:.1f}s)")
    return passed, len(tests), results

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--quiet", action="store_true")
    parser.add_argument("--output", type=str, default=None)
    args = parser.parse_args()

    if not args.quiet:
        print("Running perturbation eval (30 pairs)...")
    passed, total, results = run_perturbation()
    score = f"{passed}/{total}"

    if not args.quiet:
        # Breakdown by type
        from collections import Counter
        type_counts = Counter(r["type"] for r in results)
        type_passes = Counter(r["type"] for r in results if r["pass"])
        for t in ["FLIP", "HOLD", "TRANSFER"]:
            print(f"  {t}: {type_passes.get(t,0)}/{type_counts.get(t,0)}")
        print(f"\nPERTURBATION: {score}")
    else:
        print(score)

    if args.output:
        import csv
        out = Path(args.output)
        new_file = not out.exists()
        with open(out, "a", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["timestamp", "type", "query", "pass", "missing", "latency_s"])
            if new_file:
                w.writeheader()
            for r in results:
                w.writerow({"timestamp": time.strftime("%Y-%m-%d %H:%M:%S"), **r})
        if not args.quiet:
            print(f"  → {args.output}")

if __name__ == "__main__":
    main()
