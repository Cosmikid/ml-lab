#!/usr/bin/env python3
"""
Experiment 7.3: PocketFlow-Style Agent Graph
Nodes do work. Edges control flow. Shared store passes data.
"""

import json
import time
import urllib.request
from dataclasses import dataclass, field

OLLAMA_URL = "http://localhost:11434"
MODEL = "qwen3.5:4b"
RAG_URL = "http://localhost:8000/retrieve"


@dataclass
class Store:
    data: dict = field(default_factory=dict)


class Node:
    def __init__(self, name: str, func):
        self.name = name
        self.func = func

    def run(self, store: Store) -> Store:
        print(f"  [{self.name}]")
        t0 = time.time()
        store = self.func(store)
        print(f"  [{self.name}] done ({time.time()-t0:.1f}s)")
        return store


class Edge:
    def __init__(self, condition, target: str):
        self.condition = condition
        self.target = target

    def route(self, store: Store) -> str:
        return self.target if self.condition(store) else None


class Graph:
    def __init__(self, entry: str):
        self.nodes: dict[str, Node] = {}
        self.edges: dict[str, list[Edge]] = {}
        self.entry = entry

    def add_node(self, node: Node):
        self.nodes[node.name] = node

    def add_edge(self, source: str, edge: Edge):
        if source not in self.edges:
            self.edges[source] = []
        self.edges[source].append(edge)

    def run(self, initial: dict) -> Store:
        store = Store(data=initial)
        current = self.entry
        steps = 0

        while current and steps < 10:
            steps += 1
            node = self.nodes[current]
            store = node.run(store)

            next_node = None
            for edge in self.edges.get(current, []):
                if edge.condition(store):
                    next_node = edge.route(store)
                    break

            current = next_node

        return store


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


def rag_search(query: str, module: int = None) -> str:
    payload = {"query": query, "n_results": 3}
    if module:
        payload["module"] = module
    req = urllib.request.Request(
        f"{RAG_URL}", data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req) as resp:
            results = json.loads(resp.read())
        if isinstance(results, list):
            return "\n".join(f"[{r.get('source_file','?')}]: {r.get('text','')[:300]}" for r in results[:3])
        return json.dumps(results)[:500]
    except Exception as e:
        return f"Error: {e}"


def plan(store: Store) -> Store:
    store.data["search_query"] = store.data["task"]
    return store


def retrieve(store: Store) -> Store:
    query = store.data["search_query"]
    store.data["context"] = rag_search(query)
    store.data["retrieval_count"] = store.data.get("retrieval_count", 0) + 1
    return store


def synthesize(store: Store) -> Store:
    messages = [
        {"role": "system", "content": "You are Z3PO. Answer using ONLY the provided context. If context is insufficient, say 'I need more information'."},
        {"role": "user", "content": f"Context:\n{store.data['context']}\n\nQuestion: {store.data['task']}"},
    ]
    resp = call_ollama(messages)
    store.data["answer"] = resp["message"]["content"]
    return store


def verify(store: Store) -> Store:
    answer = store.data.get("answer", "")
    store.data["verified"] = "I need more information" not in answer
    return store


def build_graph() -> Graph:
    g = Graph(entry="plan")

    g.add_node(Node("plan", plan))
    g.add_node(Node("retrieve", retrieve))
    g.add_node(Node("synthesize", synthesize))
    g.add_node(Node("verify", verify))

    g.add_edge("plan", Edge(lambda s: True, "retrieve"))
    g.add_edge("retrieve", Edge(lambda s: True, "synthesize"))
    g.add_edge("synthesize", Edge(lambda s: True, "verify"))
    g.add_edge("verify", Edge(lambda s: not s.data.get("verified", False) and s.data.get("retrieval_count", 0) < 2, "retrieve"))

    return g


def main():
    task = "What is the key difference between PPO and A2C in terms of update stability?"

    print(f"Task: {task}\n")
    print("=" * 60)
    print("Graph: plan → retrieve → synthesize → verify")
    print("  (verify → retrieve if insufficient, max 2 retries)\n")

    graph = build_graph()
    store = graph.run({"task": task})

    print(f"\n{'=' * 60}")
    print(f"ANSWER:\n{store.data.get('answer', 'No answer generated')}")
    print(f"\nRetrievals: {store.data.get('retrieval_count', 0)}")
    print(f"Verified: {store.data.get('verified', False)}")


if __name__ == "__main__":
    main()
PYEOF   
