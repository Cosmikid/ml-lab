> **TL;DR:** POST /ask takes {"query": "..."}, runs the ReAct agent loop (rag_search, list_notes, verify), returns {"answer": "..."}. GET /quick is direct Ollama, no RAG.

> TL;DR: FastAPI agent server on port 8000. Endpoints: /ask (ReAct), /quick (direct), /retrieve (raw chunks), /session (save), / (chat UI).

```
\#\# Invoking the Z3PO RAG FastAPI App  
  
\*\*File:\*\* \`~/projects/ml-lab/app.py\`  
\*\*FastAPI instance:\*\* \`app\`  
\*\*Endpoint:\*\* \`POST /ask\`  
\*\*Body:\*\* \`\{"query": "your question here"\}\`  
  
---  
  
\#\#\# Three Easy Ways to Invoke It  
  
\#\#\#\# 1. Swagger UI (easiest, no terminal)  
  
Open your browser to:
```

http://127.0.0.1:8000/docs

```
  
You'll see every endpoint listed. Click one, hit "Try it out," fill in the body, click "Execute."  
  
\#\#\#\# 2. curl (terminal)  
  
\`\`\`bash  
\# POST with JSON body  
curl -X POST http://127.0.0.1:8000/ask \\  
  -H "Content-Type: application/json" \\  
  -d '\{"query": "What parameters are in the webui?"\}'
```

#### 3. Python (from another script)

```
import requests  
  
r = requests.post("http://127.0.0.1:8000/ask", json=\{"query": "What parameters are in the webui?"\})  
print(r.json())
```


### Starting the Server

```
cd ~/projects/ml-lab  
source .venv/bin/activate  
uvicorn app:app --host 127.0.0.1 --port 8000
```


### Finding the App (if you ever forget)

```
\# Find running Python listeners  
ss -tlnp | grep python  
  
\# Find the FastAPI file  
find ~/projects ~/ml\_projects ~/openwebui -name "main.py" -o -name "app.py" -o -name "server.py" 2\>/dev/null | xargs grep -l "FastAPI\\|fastapi" 2\>/dev/null  
  
\# See all routes  
grep -n "@app\\.\\|@router\\." ~/projects/ml-lab/app.py

  
Copy-paste that into a file like \`~/projects/ml-lab/notes/api-invoke.md\` and it'll slot right into your vault. Want me to tweak anything?
```

