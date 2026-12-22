"""Log routing decisions to CSV for RF retraining."""
import csv
import os
from datetime import datetime

LOG_PATH = os.path.join(os.path.dirname(__file__), "routing_log.csv")
FIELDNAMES = ["timestamp", "query", "model", "guard", "steps", "latency_ms", "source"]


def log_routing(query: str, model: str, guard: str = "N/A", steps: int = 0, latency_ms: float = 0.0, source: str = "real"):
    """Append one routing decision to the CSV. Call at the end of /ask."""
    new_file = not os.path.exists(LOG_PATH)
    with open(LOG_PATH, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        if new_file:
            writer.writeheader()
        writer.writerow({
            "timestamp": datetime.now().isoformat(),
            "query": query,
            "model": model,
            "guard": guard,
            "steps": steps,
            "latency_ms": latency_ms,
            "source": source,
        })


def log_count() -> int:
    """How many samples accumulated so far."""
    if not os.path.exists(LOG_PATH):
        return 0
    with open(LOG_PATH) as f:
        return sum(1 for _ in f) - 1


def summary():
    """Quick CLI: how many samples, model split."""
    import collections
    if not os.path.exists(LOG_PATH):
        print("No routing log yet.")
        return
    counts = collections.Counter()
    with open(LOG_PATH) as f:
        for row in csv.DictReader(f):
            counts[row["model"]] += 1
    total = sum(counts.values())
    print(f"Routing log: {total} samples")
    for model, n in counts.most_common():
        print(f"  {model}: {n} ({n/total*100:.0f}%)")
    if total >= 100:
        print("\n>>> 100+ samples. Ready to retrain router.pkl")


if __name__ == "__main__":
    summary()
