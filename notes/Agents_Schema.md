# Agents Schema (Fivetran) — Local-First Parallel

> TL;DR: Fivetran Agents Schema pattern: self-documenting entry point (index.md) for agent discovery. Local-first equivalent: one notes vault, one vector store, one agent.

## What It Is

Open-source standard for storing data context in a warehouse so AI agents can discover and interpret data. Think of it as a self-documenting knowledge graph that agents query via SQL.

## Mapping to Z3PO

| Fivetran | Z3PO |
|----------|------|
| `AGENTS.ROOT` (entry point) | `index.md` + `list_notes()` |
| Search indexes (semantic) | ChromaDB + nomic-embed-text |
| Concepts / Entities / Edges | `wikilinks` between notes |
| "Query ROOT, then drill down" | ReAct: `list_notes()` → `rag_search()` |

Same architecture, independently arrived at.

## What We Can Adopt

1. **Self-documenting schema** — each provider explains its own tables. Z3PO equivalent: a one-line TL;DR at the top of each note, optimized for retrieval.
2. **Structured `list_notes()`** — return `index.md` content (topic + links) instead of flat filenames. Gives the 4B model semantic info about what each note covers before it searches. Reduces wasted `rag_search` calls on irrelevant topics.

## What's Irrelevant at Our Scale

- Multi-provider unification (dbt + Looker + Omni)
- MCP server (we have direct Ollama)
- GitHub Actions workflows (we have `book`)
- Knowledge graph tables (wikilinks do the same job)

## Action Item

Upgrade `list_notes()` in `react_agent.py` to return `index.md` content instead of `os.listdir()`. Small change, potentially reduces retrieval misses.

---
[[LLM_Agents]] [[PyTorch]]
EOF

## Our Implementation (Dec 7)

Independently implemented the same pattern as Fivetran AGENTS.ROOT: a single self-documenting entry point that gives the agent semantic context (topics + links) before it decides to search.

| | Fivetran | Z3PO |
|---|---|---|
| Substrate | Structured schema (JSON/YAML) | Plain markdown table (index.md) |
| Discovery | Agent queries ROOT endpoint | list_notes() returns index.md content |
| Context | Entity/Concept/Edge definitions | Topic + outgoing wikilinks per note |
| Cost | API call to schema service | 0 (local file read, ~1000 tokens) |
| Hardware constraint | N/A (cloud) | 0.7 tok/s CPU, 18 GB RAM |

> Same pattern, different substrate. The fact that it works on a Ryzen 6800U at 0.7 tok/s is the point.
