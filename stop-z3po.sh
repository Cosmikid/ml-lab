#!/usr/bin/env bash

echo "Shutting down Z3PO..."

pkill -f "uvicorn app:app.*port 8000" 2>/dev/null && echo "  ✓ FastAPI stopped" || echo "  - FastAPI not running"
pkill -f "openwebui" 2>/dev/null && echo "  ✓ OpenWebUI stopped" || echo "  - OpenWebUI not running"
pkill -f "ollama serve" 2>/dev/null && echo "  ✓ Ollama stopped" || echo "  - Ollama not running"

echo "  Z3PO is offline. 🤙"
