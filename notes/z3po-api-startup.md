```

> TL;DR: Z3PO API startup sequence. Ollama, OpenWebUI, FastAPI. Systemd for Ollama. Port 8000 for agent, 8080 for WebUI.
\#\# Starting the Z3PO RAG Server — Troubleshooting  
  
\#\#\# The Problem  
  
Running \`uvicorn app:app --host 127.0.0.1 --port 8000\` from \`~/projects/ml-lab/\` returned:
```

Command 'uvicorn' not found, but can be installed with: sudo apt install uvicorn

```
  
\#\#\# The Fix  
  
The venv wasn't activated. Uvicorn lives inside \`.venv\`, not in the system Python.  
  
\`\`\`bash  
cd ~/projects/ml-lab  
source .venv/bin/activate  
uvicorn app:app --host 127.0.0.1 --port 8000
```

If `uvicorn` isn't installed in the venv yet:

```
pip install uvicorn
```

### Success

```
INFO:     Started server process \[442451\]  
INFO:     Waiting for application startup.  
INFO:     Application startup complete.  
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

### Key Takeaway

Always activate the venv before running project commands. `sudo apt install` puts packages in system Python and breaks the local-first setup.


### Full Startup Sequence (copy-paste)

```
cd ~/projects/ml-lab  
source .venv/bin/activate  
uvicorn app:app --host 127.0.0.1 --port 8000
```

Then in a second terminal:

```
curl -X POST http://127.0.0.1:8000/ask \\  
  -H "Content-Type: application/json" \\  
  -d '\{"query": "What parameters are in the webui?"\}'

  
I'd name it \`z3po-api-startup.md\` — pairs nicely with \`z3po-api.md\` (the invocation reference) vs. this one (the "how to get it running" troubleshooting log).
```

