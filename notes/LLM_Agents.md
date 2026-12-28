# LLM Agents & Tool Use

> TL;DR: Tool calling, ReAct loop (think-act-observe), PocketFlow graph. A pipeline plus one conditional edge equals an agent. ReAct chosen over PocketFlow for 4B.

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

## ReAct Loop Validation (Dec 7, 2026)

**Task:** "Compare PPO and A2C. What makes PPO more stable?"

**Result:** ✅ Final answer produced in 5 steps (~84s total).

**What made it work:**
1. Hard stop rule in system prompt: "After your 2nd rag_search, you MUST give your final answer."
2. MAX_STEPS raised from 4 → 6 (room for retrieval + synthesis)
3. Removed `module` filter from `rag_search` (4B can't reliably know which module a topic belongs to)

**4B ceiling on agentic behavior:**
- Can sustain a ReAct loop when the stop condition is explicit and hard
- Without it: loops on retrieval, never synthesizes
- Minor factual drift: stated clip bounds as "0.2 to 1.0" instead of correct `[0.8, 1.2]`
- Total wall time: ~84s for 5 steps (0.7 tok/s CPU)

**PocketFlow (agent_graph.py) vs ReAct at 4B:**
- Explicit graph structure (plan → retrieve → synthesize → verify) is more robust than free-form ReAct
- Verify → retrieve retry edge catches bad retrievals without the model needing to self-correct
- ReAct requires the model to track its own progress; PocketFlow externalizes that into the graph

**Lesson:** At 4B, the agent's control flow must be externalized (graph, hard rules) rather than expected from the model. The model follows instructions but doesn't *plan* its own stopping.
EOF

## PocketFlow Validation (Dec 7)

 — full PocketFlow graph (Node/Edge/Store pattern) tested on 4B.

**Result:** Architecture works. Model cannot self-verify. Same ceiling as ReAct.

| Test | Result |
|------|--------|
| Graph executes (nodes fire in order) | OK |
| Conditional edge routes correctly | OK |
| Store persists state between nodes | OK |
| 4B self-verifies its own output | FAIL (model-size limit) |

**Lesson:** The graph is the spine. The model is the brain. A 4B brain can follow a 6-node graph but cannot audit its own work. The Verify Tool (Module 7.4, Dec 14) externalizes that audit step — Python checks, not the model.

**Links:** react_agent.py, verify.py, [[z3po-api]]

## Validation (Dec 7)

### ReAct (react_agent.py)
- 4B, 5 steps, ~84s (CPU) → ~15s (GPU)
- Correct answer on test question #15
- Model fumbles tool calls ~30% of the time (model-size limitation)

### PocketFlow (agent_graph.py)
- 4B, graph with 4 nodes + 1 conditional edge (verify → retry)
- Architecture works correctly (edges fire, store persists)
- **4B cannot self-verify.** The conditional edge fires but the model's
  "verification" is a restatement, not a check. Same ceiling as ReAct.
- **Conclusion:** Architecture is sound. Model is the bottleneck.
  Would flip to PocketFlow at 14B+ where self-verification is reliable.

### Design Decision
Chose ReAct for 4B (simpler, fewer failure modes). PocketFlow validated
as the path forward when the model supports multi-step self-checking.
