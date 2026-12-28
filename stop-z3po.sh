#!/usr/bin/env bash

echo "Shutting down Z3PO..."

pkill -f "uvicorn app:app.*port 8000" 2>/dev/null && echo "  ✓ FastAPI stopped" || echo "  - FastAPI not running"
pkill -f "ollama serve" 2>/dev/null && echo "  ✓ Ollama stopped" || echo "  - Ollama not running"

  pkill -f thermal_watchdog.py 2>/dev/null && echo "  ✓ Thermal watchdog stopped"
  pkill -f auto_embed.py 2>/dev/null && echo "  ✓ Auto-embed stopped"
echo "  Z3PO is offline. 🤙"
