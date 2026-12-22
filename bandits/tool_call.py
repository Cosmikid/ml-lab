#!/usr/bin/env python3
"""
Experiment 7.1: Single Tool Call
Z3PO has one tool (RAG retrieval). It decides whether to call it.
"""

import json
import time
import urllib.request

OLLAMA_URL = "http://localhost:11434"
MODEL = "qwen3.5:4b"
RAG_URL = "http://localhost:8000/retrieve"

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "rag_search",
            "description": "Search the knowledge base for relevant context on a topic. Returns top-3 chunks.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query"
                    },
                    "module": {
                        "type": "integer",
                        "description": "Optional: restrict to a specific curriculum module (1-6)"
                    }
                },
                "required": ["query"]
            }
        }
    }
]


def rag_search(query: str, module: int | None = None) -> str:
    payload = {"query": query, "n_results": 3}
    if module:
        payload["module"] = module
    req = urllib.request.Request(
        f"{RAG_URL}",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req) as resp:
            results = json.loads(resp.read())
        if isinstance(results, list):
            return "\n\n".join(f"[{r.get('source_file','?')}]: {r.get('text','')[:200]}" for r in results[:3])
        return json.dumps(results, indent=2)[:500]
    except Exception as e:
        return f"Error: {e}"


def call_ollama(messages, tools=None):
    payload = {"model": MODEL, "messages": messages, "stream": False}
    if tools:
        payload["tools"] = tools
    req = urllib.request.Request(
        f"{OLLAMA_URL}/api/chat",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())


def main():
    user_query = "What is the bias-variance tradeoff between Monte Carlo and TD learning?"

    print(f"Query: {user_query}\n")
    print("=" * 60)

    messages = [
        {"role": "system", "content": "You are Z3PO. Use the tool when you need specific knowledge. Answer directly if you already know."},
        {"role": "user", "content": user_query},
    ]

    print("\n[Step 1] Calling Z3PO with tool available...")
    t0 = time.time()
    resp = call_ollama(messages, tools=TOOLS)
    msg = resp["message"]
    print(f"  ({time.time()-t0:.1f}s)")

    if msg.get("tool_calls"):
        print(f"\n[Step 2] Z3PO wants to call: {msg['tool_calls'][0]['function']['name']}")
        print(f"  Args: {json.dumps(msg['tool_calls'][0]['function']['arguments'])}")

        args = msg["tool_calls"][0]["function"]["arguments"]
        if isinstance(args, str):
            args = json.loads(args)
        result = rag_search(**args)

        print(f"\n[Step 3] Tool returned {len(result)} chars:")
        print(f"\n{result}")
    else:
        print("\n  No tool call. Z3PO answered directly:")
        print(f"\n{'=' * 60}")
        print(f"ANSWER:\n{msg['content']}")


if __name__ == "__main__":
    main()
