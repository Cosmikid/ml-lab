#!/usr/bin/env bash
cd ~/projects/ml-lab
set -e

LAB=~/projects/ml-lab
BANDITS=$LAB/bandits
BROWSER=$(which xdg-open 2>/dev/null || which sensible-browser 2>/dev/null || echo "echo")

echo "╔══════════════════════════════════════╗"
echo "║       Z3PO BOOT SEQUENCE             ║"
echo "╚══════════════════════════════════════╝"
echo ""

echo "[0/6] Git sync..."
cd "$LAB"
git pull --quiet 2>/dev/null && echo "      ✓ Up to date" || echo "      ⚠  Pull failed (offline?)"

echo "[1/6] Starting Ollama..."
if pgrep -x "ollama" > /dev/null 2>&1; then
  echo "      ✓ Already running"
else
  sudo systemctl start ollama
  echo "      ✓ Started (systemd)"
fi

echo "      Waiting for Ollama..."
for i in $(seq 1 15); do
  if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo "      ✓ Ollama ready"
    echo "      Model: $(ollama ps --format '{{.NAME}}' 2>/dev/null | head -1 | grep -v '^$' || echo 'none loaded (will load on first request)')"
    break
  fi
  sleep 1
done

echo "[2/6] Starting FastAPI RAG (port 8000)..."
if curl -s http://localhost:8000/docs > /dev/null 2>&1; then
  echo "      ✓ Already running"
else
  cd "$LAB"
  source "$LAB/.venv/bin/activate"
  nohup uvicorn app:app --host 0.0.0.0 --port 8000 > /tmp/rag-api.log 2>&1 &
  echo "      ✓ Started (nohup)"
  for i in $(seq 1 10); do
    if curl -s http://localhost:8000/docs > /dev/null 2>&1; then
      echo "      ✓ FastAPI ready"
      break
    fi
    sleep 1
  done
fi

echo "[3/6] System health..."
LOAD=$(cat /proc/loadavg | awk '{print $1}')
CPU_TEMP=$(sensors 2>/dev/null | grep "Tctl" | head -1 | awk -F'+' '{print $2}' | awk '{print $1}')
echo "      CPU: load=$LOAD  temp=${CPU_TEMP:-n/a}"
MEM=$(free -h | awk '/^Mem:/{print $3"/"$2}')
echo "      RAM: $MEM"
GPU_TEMP=$(sensors 2>/dev/null | grep -A 5 "amdgpu" | grep "edge" | awk -F'+' '{print $2}' | awk '{print $1}')
GPU_PPT=$(sensors 2>/dev/null | grep -A 5 "amdgpu" | grep "PPT" | awk '{print $2, $3}')
echo "      GPU: temp=${GPU_TEMP:-n/a}  power=${GPU_PPT:-n/a}"

echo "[4/6] Vault health..."
"$LAB/vault-status.sh" 2>/dev/null | grep -E "Notes:|chunks:|✓|⚠" | sed 's/^/      /'
    echo -n "      Health score: " && python3 bandits/vault_health.py 2>/dev/null | head -1 | sed "s/Vault health: //"

echo "[5/6] Git status..."
cd "$LAB"
DIRTY=$(git status --porcelain | wc -l)
AHEAD=$(git rev-list --count origin/main..main 2>/dev/null || echo 0)
if [ "$DIRTY" -eq 0 ] && [ "$AHEAD" -eq 0 ]; then
  echo "      ✓ Clean, all pushed"
else
  echo "      ⚠  $DIRTY uncommitted, $AHEAD unpushed"
fi

echo "[6/6] Opening browser..."
$BROWSER http://localhost:8000/docs 2>/dev/null &
echo "      ✓ http://localhost:8000 (Swagger)"

echo ""
echo "╔══════════════════════════════════════╗"
echo "║  Z3PO is online. 🤙                 ║"

source .venv/bin/activate && python bandits/session_resumption.py 2>/dev/null
nohup python bandits/thermal_watchdog.py >> /tmp/thermal_watchdog.log 2>&1 &
nohup python bandits/auto_embed.py >> /tmp/auto_embed.log 2>&1 &
python bandits/auto_retrain.py 2>/dev/null
[ "$(date +%u)" = "7" ] && python bandits/weekly_digest.py 2>/dev/null
    if [ "$(date +%u)" = "7" ]; then
        echo "      Running perturbation eval..."
        PERTURB_SCORE=$(python3 bandits/test_perturbation.py 2>/dev/null | grep -oP "\d+/30" | tail -1)
        echo "      Perturbation: $PERTURB_SCORE"
        if [ "$(echo "$PERTURB_SCORE" | cut -d/ -f1)" -lt 29 ] 2>/dev/null; then
            echo "      ⚠ REGRESSION DETECTED — check vault_health + recent commits"
            _LAST=$(git log -1 --format=%ct -- notes/ 2>/dev/null)
            _NOW=$(date +%s)
            if [ -n "$_LAST" ] && [ $((_NOW - _LAST)) -lt 86400 ]; then
                # #73: Check diagnosis before reverting
                _DIAG=$(python3 -c "
import csv, sys
from pathlib import Path
from datetime import datetime
f = Path('bandits/failure_diagnosis.csv')
if not f.exists():
    print('unknown')
    sys.exit()
rows = list(csv.DictReader(open(f)))
recent = [r for r in rows if r['timestamp'][:10] == datetime.now().strftime('%Y-%m-%d')]
if not recent:
    print('unknown')
else:
    causes = [r['diagnosis'].split(' (')[0] for r in recent]
    if all(c == 'generation_error' for c in causes):
        print('generation_only')
    elif any(c == 'retrieval_miss' for c in causes):
        print('retrieval')
    else:
        print('unknown')
" 2>/dev/null)
                if [ "$_DIAG" = "generation_only" ]; then
                    echo "      ⚠ All failures are generation_error — skipping vault revert."
                    echo "      Check model/temperature, not the vault."
                else
                    echo "      Rolling back last notes/ commit (diagnosis: $_DIAG)..."
                    git revert --no-edit HEAD -- notes/ 2>/dev/null && python3 bandits/embed.py 2>/dev/null && echo "      ✓ Rolled back + re-embedded"
                fi
            fi
            python3 bandits/log_failure_topic.py "rag perturbation regression"
            echo "      Perturbation regression: $PERTURB_SCORE" >> notes/Weekly.md
        fi
    fi
[ "$(date +%u)" = "7" ] && python bandits/perf_alert.py 2>/dev/null
[ "$(date +%u)" = "7" ] && python bandits/self_quiz.py 2>/dev/null

z3po-status
echo "╚══════════════════════════════════════╝"
