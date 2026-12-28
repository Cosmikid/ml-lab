#!/usr/bin/env python3
"""Auto-retrain router — checks routing_log.csv, retrains if sample count crosses threshold."""
import csv, pathlib, subprocess, datetime, os

PROJECT    = pathlib.Path("~/projects/ml-lab").expanduser()
ROUTING_LOG = PROJECT / "bandits" / "routing_log.csv"
ROUTER_PKL  = PROJECT / "bandits" / "router.pkl"
THRESHOLD   = 750
LOG_FILE    = pathlib.Path("/tmp/auto_retrain.log")

def log(msg):
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    with open(LOG_FILE, "a") as f:
        f.write(line + "\n")

def count_samples():
    if not ROUTING_LOG.exists():
        return 0
    with open(ROUTING_LOG) as f:
        return sum(1 for _ in csv.reader(f)) - 1  # minus header

def retrain():
    log(f"Retraining router ({count_samples()} samples)...")
    try:
        r = subprocess.run(
            ["python", "bandits/train_router.py"],
            cwd=str(PROJECT),
            capture_output=True, text=True, timeout=30
        )
        if r.returncode == 0:
            log("Router retrained and swapped.")
        else:
            log(f"Retrain failed: {r.stderr[:200]}")
    except FileNotFoundError:
        log("train_router.py not found — skipping (build it when you add retrain logic)")
    except Exception as e:
        log(f"Retrain error: {e}")

def main():
    n = count_samples()
    log(f"Auto-retrain check: {n}/{THRESHOLD} samples")
    if n >= THRESHOLD:
        retrain()
        # Reset threshold so next retrain is at 1000
        global THRESHOLD
        THRESHOLD = 1000
        log(f"Threshold raised to {THRESHOLD}")
    else:
        log(f"Below threshold. Next check in 24h.")

if __name__ == "__main__":
    main()
