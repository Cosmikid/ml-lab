#!/usr/bin/env bash
set -e

LAB=~/projects/ml-lab
BANDITS=$LAB/bandits
BROWSER=$(which xdg-open 2>/dev/null || which sensible-browser 2>/dev/null || echo "echo")

echo "╔══════════════════════════════════════╗"
echo "║       Z3PO BOOT SEQUENCE             ║"
echo "╚══════════════════════════════════════╝"
echo ""

# --- 0. Git sync ---
echo "[0/7] Git sync..."
cd "$LAB"
git pull --quiet 2>/dev/null && echo "      ✓ Up to date" || echo "      ⚠  Pull failed (offline?)"

# --- 1. Start Ollama ---
echo "[1/7] Starting Ollama..."
if pgrep -x "ollama" > /dev/null 2>&1; then
  echo "      ✓ Already running"
else
  HSA_OVERRIDE_GFX_VERSION=10.3.0 OLLAMA_IGPU_ENABLE=1 OLLAMA_NUM_THREADS=8 \
    nohup ollama serve > /tmp/ollama.log 2>&1 &
  echo "      ✓ Started (PID $!)"
fi

echo "      Waiting for Ollama..."
for i in $(seq 1 15); do
  if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo "      ✓ Ollama ready"
    break
  fi
  sleep 1
done

# --- 2. Start OpenWebUI ---
echo "[2/7] Starting OpenWebUI..."
if curl -s http://localhost:8080 > /dev/null 2>&1; then
  echo "      ✓ Already running"
else
  nohup "$LAB/start-webui.sh" > /tmp/openwebui.log 2>&1 &
  echo "      ✓ Started (PID $!) — waiting..."
  for i in $(seq 1 30); do
    if curl -s http://localhost:8080 > /dev/null 2>&1; then
      echo "      ✓ OpenWebUI ready"
      break
    fi
    sleep 1
  done
fi   

# --- 3. Start FastAPI RAG server ---
echo "[3/7] Starting FastAPI RAG (port 8000)..."
if curl -s http://localhost:8000/docs > /dev/null 2>&1; then
  echo "      ✓ Already running"
else
  cd "$LAB"
  source "$LAB/.venv/bin/activate"
  nohup uvicorn app:app --host 0.0.0.0 --port 8000 > /tmp/rag-api.log 2>&1 &
  echo "      ✓ Started (PID $!)"
fi

# --- 4. System health ---
echo "[4/7] System health..."
LOAD=$(cat /proc/loadavg | awk '{print $1}')
CPU_TEMP=$(sensors 2>/dev/null | grep "Tctl" | head -1 | awk -F'+' '{print $2}' | awk '{print $1}')
echo "      CPU: load=$LOAD  temp=${CPU_TEMP:-n/a}"
MEM=$(free -h | awk '/^Mem:/{print $3"/"$2}')
echo "      RAM: $MEM"
GPU_TEMP=$(sensors 2>/dev/null | grep -A 5 "amdgpu" | grep "edge" | awk -F'+' '{print $2}' | awk '{print $1}')
GPU_PPT=$(sensors 2>/dev/null | grep -A 5 "amdgpu" | grep "PPT" | awk '{print $2, $3}')
echo "      GPU: temp=${GPU_TEMP:-n/a}  power=${GPU_PPT:-n/a}"

# --- 5. Vault health ---
echo "[5/7] Vault health..."
"$LAB/vault-status.sh" 2>/dev/null | grep -E "Notes:|chunks:|✓|⚠" | sed 's/^/      /'

# --- 6. Git status ---
echo "[6/7] Git status..."
cd "$LAB"
DIRTY=$(git status --porcelain | wc -l)
AHEAD=$(git rev-list --count origin/main..main 2>/dev/null || echo 0)
if [ "$DIRTY" -eq 0 ] && [ "$AHEAD" -eq 0 ]; then
  echo "      ✓ Clean, all pushed"
else
  echo "      ⚠  $DIRTY uncommitted, $AHEAD unpushed"
fi

# --- 7. Open browser ---
echo "[7/7] Opening browser..."
$BROWSER http://localhost:8080 2>/dev/null &   
echo "      ✓ http://localhost:8080 (OpenWebUI)"
echo "      ✓ http://localhost:8000 (RAG API)"

echo ""
echo "╔══════════════════════════════════════╗"
echo "║  Z3PO is online. 🤙                 ║"
echo "╚══════════════════════════════════════╝"
