#!/usr/bin/env python3
"""Auto-embed — watches notes/ for .md changes, debounces 30s, then embeds + commits."""
import os, time, subprocess, pathlib, datetime

NOTES_DIR = pathlib.Path("~/projects/ml-lab/notes").expanduser()
PROJECT   = pathlib.Path("~/projects/ml-lab").expanduser()
POLL_S    = 10
DEBOUNCE_S = 30
LOG_FILE  = pathlib.Path("/tmp/auto_embed.log")

def log(msg):
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    with open(LOG_FILE, "a") as f:
        f.write(line + "\n")

def get_mtime(path):
    try:
        return path.stat().st_mtime
    except FileNotFoundError:
        return 0

def scan():
    """Return dict of {filename: mtime} for all .md files in notes/."""
    return {f.name: get_mtime(f) for f in NOTES_DIR.glob("*.md") if f.name != "Weekly.md"}

def run_embed():
    log("Running embed.py...")
    try:
        r = subprocess.run(
            ["python", "bandits/embed.py"],
            cwd=str(PROJECT),
            capture_output=True, text=True, timeout=120
        )
        if r.returncode == 0:
            log("Embed complete.")
        else:
            log(f"Embed failed: {r.stderr[:200]}")
    except Exception as e:
        log(f"Embed error: {e}")

def run_git_commit(msg):
    try:
        subprocess.run(["git", "add", "-A"], cwd=str(PROJECT), capture_output=True)
        r = subprocess.run(["git", "commit", "-m", msg], cwd=str(PROJECT), capture_output=True, text=True)
        if r.returncode == 0:
            log(f"Committed: {msg}")
        else:
            log(f"Git commit: nothing to commit or error")
    except Exception as e:
        log(f"Git error: {e}")

def main():
    log("Auto-embed watcher started (poll=10s, debounce=30s)")
    prev = scan()
    pending_since = None

    while True:
        time.sleep(POLL_S)
        curr = scan()

        # Detect changes (new, modified, deleted)
        changed = []
        for name, mt in curr.items():
            if name not in prev or prev[name] != mt:
                changed.append(name)
        for name in prev:
            if name not in curr:
                changed.append(name + " (deleted)")

        if changed:
            if pending_since is None:
                pending_since = time.time()
                pending_files = changed[:]
                log(f"Change detected: {changed} — debouncing {DEBOUNCE_S}s")
            else:
                pending_since = time.time()
                pending_files.extend([f for f in changed if f not in pending_files])
        else:
            if pending_since is not None:
                elapsed = time.time() - pending_since
                if elapsed >= DEBOUNCE_S:
                    log(f"Debounce complete. Embedding {len(pending_files)} file(s): {pending_files}")
                    run_embed()
                    run_git_commit(f"vault: auto-embed {len(pending_files)} changed note(s)")
                    pending_since = None
                    pending_files = []

        prev = curr

if __name__ == "__main__":
    main()
