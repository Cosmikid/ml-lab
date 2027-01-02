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
            # Self-diagnosis (#71)
            from retrieve import retrieve as _ret, classify_topic as _ct
            _topic = _ct(q)
            _chunks = _ret(q, n_results=3, topic=_topic)
            if not _chunks:
                _diag = "retrieval_miss (no chunks returned)"
            else:
                _top_text = _chunks[0]["text"].lower()
                _top_dist = _chunks[0]["distance"]
                _top_src = _chunks[0]["source_file"]
                _has_answer = all(e.lower() in _top_text for e in expected)
                if _has_answer:
                    _diag = f"generation_error (answer in top chunk: {_top_src}, d={_top_dist:.3f})"
                elif _top_dist > 0.5:
                    _diag = f"retrieval_miss (d={_top_dist:.3f} > 0.5, topic={_topic})"
                else:
                    _diag = f"retrieval_miss (wrong chunk: {_top_src}, d={_top_dist:.3f}, topic={_topic})"
            print(f"         DIAG: {_diag}")
            # Log to CSV
            import datetime as _dt
            _diag_log = Path(__file__).parent / "failure_diagnosis.csv"
            _is_new = not _diag_log.exists()
            with open(_diag_log, "a") as _f:
                if _is_new:
                    _f.write("timestamp,type,query,diagnosis
")
                _f.write(f"{_dt.datetime.now().strftime('%Y-%m-%d %H:%M')},{ttype},{q[:60]},{_diag}
")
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
