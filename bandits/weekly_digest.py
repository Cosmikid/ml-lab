#!/usr/bin/env python3
"""Weekly digest — Sunday night: new notes, corrections, decisions, routing stats, eval score."""
import pathlib, datetime, subprocess, csv

PROJECT = pathlib.Path("~/projects/ml-lab").expanduser()
NOTES   = PROJECT / "notes"
LOG     = pathlib.Path("/tmp/weekly_digest.log")

def log(msg):
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    with open(LOG, "a") as f:
        f.write(line + "\n")

def last_week_files():
    """Notes modified in the last 7 days."""
    cutoff = datetime.datetime.now().timestamp() - 7 * 86400
    recent = []
    for f in NOTES.glob("*.md"):
        if f.stat().st_mtime > cutoff:
            recent.append(f.name)
    return sorted(recent)

def count_lines(path, prefix):
    if not path.exists():
        return 0
    return sum(1 for l in path.read_text().splitlines() if l.strip().startswith(prefix))

def routing_stats():
    log_file = PROJECT / "bandits" / "routing_log.csv"
    if not log_file.exists():
        return "no routing data"
    with open(log_file) as f:
        rows = list(csv.reader(f))
    total = len(rows) - 1
    if total == 0:
        return "0 samples"
    # Count by model (assume last column is model)
    from collections import Counter
    models = Counter(row[-1] for row in rows[1:] if row)
    parts = [f"{k}: {v}" for k, v in models.most_common()]
    return f"{total} samples ({', '.join(parts)})"

def eval_score():
    """Read latest eval CSV if it exists."""
    eval_dir = PROJECT / "bandits" / "eval_results"
    if not eval_dir.exists():
        return "no eval runs"
    csvs = sorted(eval_dir.glob("*.csv"))
    if not csvs:
        return "no eval runs"
    return f"latest: {csvs[-1].name}"

def distance_trend():
    """Flag any topic bucket whose avg top-1 distance drifted >0.05 from 2-week baseline."""
    import csv as _csv
    from collections import defaultdict
    from datetime import timedelta
    log_file = PROJECT / "bandits" / "distance_log.csv"
    if not log_file.exists():
        return "no distance data yet"
    with open(log_file) as f:
        rows = list(_csv.DictReader(f))
    if not rows:
        return "no distance data yet"
    now = datetime.datetime.now()
    recent, baseline = defaultdict(list), defaultdict(list)
    for r in rows:
        try:
            ts = datetime.datetime.strptime(r["timestamp"], "%Y-%m-%d %H:%M")
            d = float(r["distance"])
            t = r["topic"]
            if (now - ts).days <= 7:
                recent[t].append(d)
            elif (now - ts).days <= 14:
                baseline[t].append(d)
        except (ValueError, KeyError):
            pass
    alerts = []
    for topic in sorted(set(list(recent.keys()) + list(baseline.keys()))):
        r_avg = sum(recent[topic]) / len(recent[topic]) if recent[topic] else None
        b_avg = sum(baseline[topic]) / len(baseline[topic]) if baseline[topic] else None
        if r_avg and b_avg and (r_avg - b_avg) > 0.05:
            alerts.append(f"{topic}: {b_avg:.3f} -> {r_avg:.3f} (+{r_avg-b_avg:.3f})")
    if alerts:
        return "DRIFT: " + "; ".join(alerts)
    return "stable (no drift >0.05)"


def main():
    print()
    print("╔══════════════════════════════════════════════════╗")
    print("║           Z3PO WEEKLY DIGEST                     ║")
    print("╚══════════════════════════════════════════════════╝")

    week = last_week_files()
    print(f"\n  New/updated notes ({len(week)}):")
    for w in week[:10]:
        print(f"    • {w}")
    if len(week) > 10:
        print(f"    … and {len(week)-10} more")

    corrections = count_lines(NOTES / "Corrections.md", "-")
    decisions   = count_lines(NOTES / "Decisions.md", "-")
    pins        = count_lines(NOTES / "Pinned.md", "-")
    print(f"\n  Vault state:")
    print(f"    Corrections: {corrections} logged")
    print(f"    Decisions:   {decisions} logged")
    print(f"    Pinned:      {pins} active")

    print(f"\n  Router:  {routing_stats()}")
    print(f"  Dist:    {distance_trend()}")
    # Correction test count (#70)
    import json as _json
    _ct_file = PROJECT / "bandits" / "correction_tests.json"
    _ct_count = len(_json.loads(_ct_file.read_text())) if _ct_file.exists() else 0
    print(f"  Tests:   {30 + _ct_count} total ({_ct_count} from corrections)")
    # Failure diagnosis summary (#71)
    import csv as _csv2
    _fd_file = PROJECT / "bandits" / "failure_diagnosis.csv"
    if _fd_file.exists():
        with open(_fd_file) as _f:
            _fd_rows = list(_csv2.DictReader(_f))
        _recent = [r for r in _fd_rows if r["timestamp"][:7] == datetime.datetime.now().strftime("%Y-%m")]
        if _recent:
            from collections import Counter as _C2
            _causes = _C2(r["diagnosis"].split(" (")[0] for r in _recent)
            _fd_str = ", ".join(f"{v}x {k}" for k, v in _causes.most_common())
            print(f"  Diag:    {_fd_str}")
        else:
            print(f"  Diag:    no failures this month")
    else:
        print(f"  Diag:    no failures logged")
    print(f"  Eval:    {eval_score()}")

    # Write to notes/Weekly.md
    digest_path = NOTES / "Weekly.md"
    ts = datetime.datetime.now().strftime("%Y-%m-%d")
    entry = f"\n## {ts}\n\n- Notes updated: {len(week)}\n- Corrections: {corrections}\n- Decisions: {decisions}\n- Pinned: {pins}\n- Router: {routing_stats()}
- Distance: {distance_trend()}\n- Eval: {eval_score()}\n"
    with open(digest_path, "a") as f:
        f.write(entry)
    print(f"\n  Written to notes/Weekly.md")
    print()
    print("╚══════════════════════════════════════════════════╝")
    print()
    log(f"Digest complete. {len(week)} notes, {corrections} corrections, {decisions} decisions.")

if __name__ == "__main__":
    main()
