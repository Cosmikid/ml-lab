#!/usr/bin/env python3
"""Z3PO RAG Web UI."""

import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "bandits"))

from bandits.guard import check as guard_check
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from memory import MemoryBuffer, save_session
from pydantic import BaseModel

buf = MemoryBuffer(max_tokens=3000)

import re

CORRECTION_PATTERNS = re.compile(r"\b(no|wrong|actually|correct me|the correct answer is|it is really|it should be)\b", re.IGNORECASE)

def detect_correction(msg):
    return bool(CORRECTION_PATTERNS.search(msg))

def auto_log_correction(query, answer):
    import subprocess
    import time
    ts = time.strftime("%Y-%m-%d %H:%M")
    entry = f"- [{ts}] Q: {query} | A: {answer[:100]}\n"
    with open("notes/Corrections.md", "a") as f:
        f.write(entry)
    subprocess.run(["python3", "bandits/embed.py"], check=False, capture_output=True)
    return "Logged. I will use that correction next time."

from react_agent import call_ollama, run_react, MODEL_R1
from retrieve import retrieve, format_context

app = FastAPI(title="Z3PO RAG")


class Question(BaseModel):
    query: str


def pre_route(query: str) -> str:
    """Four-path routing: general | lookup | vault | reasoning."""
    q = query.lower()
    has_vault = any(re.search(r"\b" + re.escape(kw) + r"\b", q) for kw in [
        'ppo', 'a2c', 'bellman', 'react', 'agent', 'policy', 'gradient',
        'thompson', 'sampling', 'mae', 'epsilon', 'ucb', 'cartpole',
        'pendulum', 'dqn', 'sac', 'q-learning', 'monte carlo',
        'value iteration', 'gridworld', 'z3po', 'module', 'vault',
        'endpoint', 'api', 'chunk', 'retrieval', 'chromadb', 'reinforce',
        'reward', 'episode', 'inference', 'tok/s', 'vulkan', 'gpu',
        'memory', 'session', 'rolling summary', 'pinned',
        'transformer', 'attention', 'wall time', 'episode',
    ])
    has_reasoning = any(re.search(r"\b" + re.escape(w) + r"\b", q) for w in ['why', 'explain', 'prove', 'derive', 'compare', 'difference', 'vs'])

    if not has_vault:
        return 'general'
    if has_reasoning and not has_vault:
        return 'reasoning'
    # Simple lookup: short query, no reasoning words → direct synthesis
    is_paper_question = any(w in q for w in ['paper', 'original', 'published', 'author', 'arxiv'])
    word_count = len(query.split())
    if word_count <= 10 and not is_paper_question:
        return 'lookup'
    # Complex vault query → full ReAct
    try:
        results = retrieve(query, n_results=1)
        if results and results[0]["distance"] > 0.50:
            return 'general'
    except Exception:
        pass
    return 'vault'


import re as _re

DECISION_PATTERNS = [
    r'for the (pi|raspberry)',
    r'(constraint|requirement)[:\s]',
    r'I (want|decided|decide) to (use|change|set|keep|format)',
    r'(top-\d|no thinking|think (false|true)|\d+ GB|ext4|FAT32)',
    r'(keep the name|do not rename|add a comment)',
    r'(we need|under \d+ seconds|responses under)',
]

def detect_decision(query: str) -> bool:
    q = query.lower()
    return any(_re.search(p, q) for p in DECISION_PATTERNS)

def auto_log_decision(query: str):
    path = 'notes/Decisions.md'
    import os
    if not os.path.exists(path):
        with open(path, 'w') as f:
            f.write('# Decisions\n\nAuto-logged constraints. Newest first.\n\n')
    with open(path, 'a') as f:
        f.write(f'- {query}\n')
    try:
        import sys
        sys.path.insert(0, 'bandits')
        from embed import main
        main()
    except Exception as e:
        print(f'[auto_log_decision] re-embed failed: {e}')

@app.post("/ask")
def ask(req: Question):
    if detect_decision(req.query):
        auto_log_decision(req.query)
    buf.add_turn("user", req.query)
    if detect_correction(req.query):
        auto_log_correction(req.query, "(correction logged)")
    pin = detect_pin(req.query)
    if pin:
        auto_log_pin(pin)
        return {"answer": f"Pinned: {pin}"}

    # Handle "y" / "yes" for save-to-vault prompt
    if req.query.lower().strip() in ('y', 'yes'):
        import re as _re2
        last_assistant = buf.last_assistant() if hasattr(buf, 'last_assistant') else ''
        # Search memory buffer for arXiv ID
        arxiv_match = None
        for turn in buf.turns:
            if turn[0] == 'assistant':
                m = _re2.search(r'arXiv:(\d{4}\.\d{4,5})', turn[1])
                if m:
                    arxiv_match = m.group(1)
        if arxiv_match:
            from add_to_vault import add_to_vault
            result = add_to_vault(arxiv_match)
            buf.add_turn('assistant', result)
            return {"answer": result}
        return {"answer": "I don't have a paper ID to save. Try asking about a paper first."}
    if buf.needs_summary():
        buf.summarize(call_ollama)

    from router_features import extract_features
    import pickle as _pk
    _rf = _pk.load(open("bandits/router.pkl", "rb"))
    _is_r1 = _rf.predict([extract_features(req.query)])[0] == "R1"
    if _is_r1:
        path = "reasoning"
    else:
        path = pre_route(req.query)
        if path == "reasoning":
            path = "vault"
    if CORRECTION_PATTERNS.search(req.query):
        path = "vault"

    if path == 'general':
        import json
        from pathlib import Path as _P
        _QLOG = _P.home() / "projects/ml-lab/general_queries.json"
        _log = json.loads(_QLOG.read_text()) if _QLOG.exists() else {}
        _topic = " ".join(req.query.lower().split()[:3])
        _log[_topic] = _log.get(_topic, 0) + 1
        _QLOG.write_text(json.dumps(_log, indent=2))
        if _log[_topic] == 3:
            _stub = _topic.replace(" ", "_") + ".md"
            _sp = _P.home() / "projects/ml-lab/notes" / _stub
            if not _sp.exists():
                _sp.write_text(f"# {_topic.title()}\n\n**TL;DR:** Auto-stub from 3+ general queries. Fill in.\n")
                _idx = _P.home() / "projects/ml-lab/notes/index.md"
                _idx.write_text(_idx.read_text() + f"\n- {_stub} \u2014 {_topic} (auto-stub)\n")
                print(f"[AUTO-STUB] Created {_stub}")
        resp = call_ollama([{"role": "user", "content": req.query}], think=False, temperature=0.7)
        answer = resp["message"]["content"]

    elif path == 'lookup':
        # Direct synthesis: retrieve → inject context → single 4B call
        # Multi-hop: 2+ vault keywords -> separate retrieval per keyword
        from router_features import VAULT_KEYWORDS, extract_features
        _kws = [kw for kw in VAULT_KEYWORDS if re.search(r"\b" + re.escape(kw) + r"\b", req.query.lower())]
        if len(_kws) >= 2:
            _all = []
            for _kw in _kws[:3]:
                _c = retrieve(_kw, n_results=3)
                _all.extend(_c)
            _seen = set()
            chunks = [c for c in _all if c["text"] not in _seen and not _seen.add(c["text"])]
        else:
            chunks = retrieve(req.query)
        context = format_context(chunks, req.query) if chunks else ""
        msgs = [
            {"role": "system", "content": f"You are Z3PO. Answer using ONLY the context below. If the answer is not in the context, say 'not in context.'\n\n{context}"},
            {"role": "user", "content": req.query},
        ]
        resp = call_ollama(msgs, tools=None, think=False, model="qwen3.5:4b", temperature=0)
        answer = resp["message"]["content"]
        # Fallback: if not in vault, use full ReAct (has search_papers)
        if answer.lower().strip() == "not in context.":
            answer = run_react(req.query) or answer

    elif path == 'reasoning':
        chunks = retrieve(req.query)
        context = format_context(chunks, req.query) if chunks else ""
        r1_msgs = [
            {"role": "system", "content": f"You are Z3PO. Answer using ONLY the context below. If the answer is not in the context, say 'not in context.'\n\n{context}"},
            {"role": "user", "content": req.query},
        ]
        resp = call_ollama(r1_msgs, tools=None, think=False, model=MODEL_R1, temperature=0)
        answer = resp["message"]["content"]

    else:  # 'vault' (complex, needs ReAct)
        answer = run_react(req.query) or "I could not complete the task. Try rephrasing."

    buf.add_turn("assistant", answer)
    try:
        g = guard_check(answer, context_parts) if context_parts else {"confidence": 1.0}
    except NameError:
        g = {"confidence": 1.0}
    if g.get("confidence", 1.0) < 0.5:
        import subprocess
        subprocess.run(["python3", "bandits/log_failure_topic.py", req.query[:40]], cwd=Path.home() / "projects/ml-lab", capture_output=True)
    return {"answer": answer, "confidence": g.get("confidence", 1.0), "path": path}


@app.get("/")
def index():
    from fastapi.responses import RedirectResponse
    return RedirectResponse(url="/docs")




@app.post("/quick")
def quick(req: Question):
    messages = [{"role":"system","content":"You are a local AI agent. Answer factually and concisely. Give the direct answer."},{"role":"user","content":req.query}]
    resp = call_ollama(messages, think=False)
    content = resp["message"]["content"] if isinstance(resp, dict) and "message" in resp else str(resp)
    thinking = resp["message"].get("thinking", "") if isinstance(resp, dict) and "message" in resp else ""
    return {"answer": content, "thinking": thinking}

@app.post("/session")
def save_current_session():
    record = buf.to_session_record()
    if record["summary"]:
        save_session(record["summary"], {"turns": record["turn_count"], "tokens": record["token_count"]})
    return {"status": "saved"}

@app.post("/retrieve")
async def retrieve_endpoint(request: Request):
    """Return raw chunks only (no generation). For agent tool calls."""
    body = await request.json()
    query = body.get("query", "")
    n_results = body.get("n_results", 5)
    module = body.get("module")
    results = retrieve(query, n_results=n_results, module=module)
    return results

# ── Pinned Facts Layer ──────────────────────────────────────

PIN_PATTERNS = [
    r"(?i)\b(remember that|always|never|my name is|i prefer|i use|constraint:)\b"
]

def detect_pin(text: str) -> str | None:
    for p in PIN_PATTERNS:
        if re.search(p, text):
            return text.strip()
    return None

def auto_log_pin(fact: str):
    path = Path("notes/Pinned.md")
    existing = path.read_text() if path.exists() else "# Pinned Facts\n\n"
    if fact not in existing:
        path.write_text(existing + f"- {fact}\n")

def get_pinned() -> str:
    p = Path("notes/Pinned.md")
    return p.read_text() if p.exists() else ""

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
