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

Agent Concept: Tool call
RL Equivalent: Action
Agent Concept: Tool result
RL Equivalent: Observation / next state
Agent Concept: Done signal
RL Equivalent: Terminal state
Agent Concept: Multi-step task
RL Equivalent: Episode
Agent Concept: Choosing which tool
RL Equivalent: Policy (pi)
Agent Concept: MAX_STEPS
RL Equivalent: Episode horizon

The agent loop IS an MDP. Each step is (state, action, reward=0, next_state).

## Experiments

#: 7.1
Script: tool_call.py
Pattern: Single tool call
LLM Calls: 1-2
#: 7.2
Script: react_agent.py
Pattern: ReAct loop (max 4 steps)
LLM Calls: 2-5
#: 7.3
Script: agent_graph.py
Pattern: PocketFlow graph
LLM Calls: 2-3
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

Test: Graph executes (nodes fire in order)
Result: OK
Test: Conditional edge routes correctly
Result: OK
Test: Store persists state between nodes
Result: OK
Test: 4B self-verifies its own output
Result: FAIL (model-size limit)

**Lesson:** The graph is the spine. The model is the brain. A 4B brain can follow a 6-node graph but cannot audit its own work. The Verify Tool (Module 7.4, Dec 14) externalizes that audit step — Python checks, not the model.

**Links:** [[react_agent]], [[verify]], [[z3po-api]]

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
