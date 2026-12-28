#!/usr/bin/env python3
"""Performance regression alert — weekly speed_test.py, flags >10% tok/s drop."""
import subprocess, pathlib, datetime, re, json

PROJECT  = pathlib.Path("~/projects/ml-lab").expanduser()
BASELINE = PROJECT / "bandits" / "perf_baseline.json"
LOG      = pathlib.Path("/tmp/perf_alert.log")

def log(msg):
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    with open(LOG, "a") as f:
        f.write(line + "\n")

def model_loaded():
    try:
        r = subprocess.run(['ollama', 'ps'], capture_output=True, text=True, timeout=5)
        return 'qwen' in r.stdout or '4b' in r.stdout
    except:
        return False

def run_speed_test():
    if not model_loaded():
        log('Model not loaded — skipping (will run next boot after model is warm)')
        return None

    """Run speed_test.py and parse tok/s from output."""
    try:
        r = subprocess.run(
            ["python", "bandits/speed_test.py"],
            cwd=str(PROJECT),
            capture_output=True, text=True, timeout=300
        )
        output = r.stdout + r.stderr
        # Look for tok/s pattern (e.g., "11.4 tok/s" or "~11.4 tok/s")
        match = re.search(r'([\d.]+)\s*tok/s', output)
        if match:
            return float(match.group(1))
        log(f"Could not parse tok/s from speed_test output:\n{output[:300]}")
        return None
    except Exception as e:
        log(f"speed_test error: {e}")
        return None

def main():
    print()
    print("╔══════════════════════════════════════════════════╗")
    print("║         PERFORMANCE REGRESSION CHECK           ║")
    print("╚══════════════════════════════════════════════════╝")

    tok_s = run_speed_test()
    if tok_s is None:
        print("  Skipped (no tok/s parsed)")
        print()
        return

    print(f"  Current: {tok_s} tok/s")

    # Load or set baseline
    if BASELINE.exists():
        baseline = json.loads(BASELINE.read_text())
        base_toks = baseline.get("tok_s", tok_s)
    else:
        base_toks = tok_s
        BASELINE.write_text(json.dumps({"tok_s": tok_s, "date": datetime.datetime.now().isoformat()}))
        print(f"  Baseline set: {base_toks} tok/s (first run)")
        print()
        return

    # Compare
    drop = (base_toks - tok_s) / base_toks * 100
    print(f"  Baseline: {base_toks} tok/s")

    if drop > 10:
        print(f"  ⚠ REGRESSION: {drop:.1f}% drop from baseline")
        log(f"REGRESSION: {tok_s} tok/s vs baseline {base_toks} ({drop:.1f}% drop)")
        # Check driver version
        try:
            ver = subprocess.run(["vulkaninfo", "--summary"], capture_output=True, text=True, timeout=10)
            driver_line = [l for l in ver.stdout.splitlines() if "driver" in l.lower() or "version" in l.lower()]
            if driver_line:
                log(f"Driver: {driver_line[0].strip()}")
                print(f"  Driver: {driver_line[0].strip()}")
        except Exception:
            pass
        print("  → Check Mesa/RADV version. Same pattern as Dec 25 upgrade.")
    elif drop < -10:
        print(f"  ↑ IMPROVEMENT: {abs(drop):.1f}% above baseline")
        log(f"IMPROVEMENT: {tok_s} tok/s vs baseline {base_toks} (+{abs(drop):.1f}%)")
        # Update baseline
        BASELINE.write_text(json.dumps({"tok_s": tok_s, "date": datetime.datetime.now().isoformat()}))
        print(f"  Baseline updated to {tok_s} tok/s")
    else:
        print(f"  ✓ Stable ({drop:+.1f}%)")
        log(f"Stable: {tok_s} tok/s ({drop:+.1f}%)")

    print()
    print("╚══════════════════════════════════════════════════╝")
    print()

if __name__ == "__main__":
    main()
