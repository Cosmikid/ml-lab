# LLM Agents & Tool Use

## Core Abstraction

An agent is a **loop** (ReAct) or a **graph** (PocketFlow):
- **ReAct:** Thought → Action → Observation → repeat until done
- **PocketFlow:** Nodes + Edges + Shared Store (explicit graph, no loop)

Both are the same thing. A while loop IS a graph with a self-edge.

## Tool Calling

Tools are JSON schemas. The model sees them and decides whether to call.
Ollama's /api/chat supports tools natively for qwen3.5.

## The Agent Loop (ReAct)

for step in range(MAX_STEPS):
    response = llm(messages, tools)
    if response.has_tool_call:
        result = execute_tool(response.tool_call)
        messages.append(tool_result)
    else:
        return response.content  # done

## PocketFlow Pattern

@dataclass
class Store:
    data: dict

class Node:
    def run(self, store) -> Store: ...

class Edge:
    def route(self, store) -> str: ...

class Graph:
    def run(self, initial) -> Store:
        current = self.entry
        while current:
            store = self.nodes[current].run(store)
            current = route(store)
        return store

## Key Insight

> Your RAG pipeline was already an agent. retrieve → generate → respond is a 3-node graph. Module 7 makes the pattern explicit and adds the **loop** (the model decides when to stop). The difference between a pipeline and an agent is one conditional edge.

## RL Connection

| Agent Concept | RL Equivalent |
|---|---|
| Tool call | Action |
| Tool result | Observation / next state |
| Done signal | Terminal state |
| Multi-step task | Episode |
| Choosing which tool | Policy (pi) |
| MAX_STEPS | Episode horizon |

The agent loop IS an MDP. Each step is (state, action, reward=0, next_state).

## Experiments

| # | Script | Pattern | LLM Calls |
|---|--------|---------|-----------|
| 7.1 | tool_call.py | Single tool call | 1-2 |
| 7.2 | react_agent.py | ReAct loop (max 4 steps) | 2-5 |
| 7.3 | agent_graph.py | PocketFlow graph | 2-3 |
NOTE   
