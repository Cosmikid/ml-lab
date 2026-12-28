#!/usr/bin/env python3
"""Thermal watchdog — polls GPU temp, warns/reduces/pauses at thresholds."""
import subprocess, time, pathlib, datetime

GPU_TEMP_FILE = "/sys/class/drm/card0/device/hwmon/hwmon*/temp1_input"
WARN_C = 85
PAUSE_C = 90
POLL_S = 30

def get_gpu_temp_c():
    """Read GPU temp from sysfs (millidegrees C)."""
    import glob
    files = glob.glob(GPU_TEMP_FILE)
    if not files:
        return None
    try:
        raw = int(open(files[0]).read().strip())
        return raw / 1000.0
    except Exception:
        return None

def log(msg):
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{ts}] {msg}", flush=True)
    log_file = pathlib.Path("~/projects/ml-lab/notes/thermal.log").expanduser()
    with open(log_file, "a") as f:
        f.write(f"[{ts}] {msg}\n")

def reduce_ollama():
    """Reduce Ollama concurrency to 1."""
    try:
        subprocess.run(["systemctl", "set-property", "ollama",
                        "Environment=OLLAMA_NUM_PARALLEL=1"],
                       capture_output=True, timeout=5)
        log("Ollama concurrency reduced to 1")
    except Exception as e:
        log(f"Failed to reduce concurrency: {e}")

def pause_inference():
    """Stop Ollama (pauses all inference)."""
    try:
        subprocess.run(["systemctl", "stop", "ollama"],
                       capture_output=True, timeout=5)
        log("Ollama PAUSED (GPU > 90°C)")
    except Exception as e:
        log(f"Failed to pause: {e}")

def resume_inference():
    """Restart Ollama after cooldown."""
    try:
        subprocess.run(["systemctl", "start", "ollama"],
                       capture_output=True, timeout=5)
        log("Ollama resumed")
    except Exception as e:
        log(f"Failed to resume: {e}")

def main():
    log("Thermal watchdog started (poll=30s, warn=85°C, pause=90°C)")
    above_warn_since = None
    paused = False

    while True:
        temp = get_gpu_temp_c()
        if temp is None:
            time.sleep(POLL_S)
            continue

        if temp >= PAUSE_C and not paused:
            pause_inference()
            paused = True
            above_warn_since = None
        elif temp >= WARN_C and not paused:
            if above_warn_since is None:
                above_warn_since = time.time()
                log(f"GPU {temp:.1f}°C — WARNING (≥{WARN_C}°C)")
                reduce_ollama()
            else:
                duration = time.time() - above_warn_since
                log(f"GPU {temp:.1f}°C — still above {WARN_C}°C for {duration:.0f}s")
        else:
            if above_warn_since is not None:
                duration = time.time() - above_warn_since
                log(f"GPU cooled to {temp:.1f}°C after {duration:.0f}s above threshold")
                above_warn_since = None
            if paused and temp < 70:
                resume_inference()
                paused = False

        time.sleep(POLL_S)

if __name__ == "__main__":
    main()
