# Feynman

> TL;DR: Open-source AI research agent by Companion (MIT, ~10k stars, TypeScript). 4 sub-agents (Researcher/Verifier/Reviewer/Writer) for source-grounded academic research. Parked: different domain (papers vs. personal knowledge), but the Verifier pattern and provenance file idea are relevant.

## What It Is

- Terminal research agent, slash commands: /deepresearch, /lit, /audit, /replicate, /compare
- 4 specialized sub-agents: Researcher (search), Verifier (check citations), Reviewer (critique), Writer (synthesize)
- Searches arXiv, Semantic Scholar, OpenAlex, PubMed, Hugging Face, web
- Every claim gets a verified citation URL
- Built on Pi (Companion's agent runtime)
- Supports Ollama as local backend

## What's Relevant to Z3PO

| Feynman pattern | Z3PO equivalent |
|---|---|
| Verifier agent (checks citation URLs) | guard.py (checks numbers against context) |
| Provenance files (sources + verification status) | routing_log.csv + eval_log.csv |
| Researcher agent (multi-step web nav) | search_papers (single API call, no nav needed) |
| 4 sub-agents | 1 agent + 4 tools |

## Why It's Parked

- Different domain: Feynman = academic research, Z3PO = personal knowledge
- Multi-agent orchestration assumes a capable planning model; 4B can't do it
- search_papers already covers the "need a citation" use case (one API call, no sub-agent needed)
- The Verifier pattern is already implemented as guard.py (30 lines vs. a whole agent role)

## When It Becomes Relevant

- If Z3PO needs multi-step literature review (not just single-paper lookup)
- If a 14B+ model becomes interactive on gfx1035 (could handle the planning layer)
- If provenance tracking per-answer becomes a requirement

## Reference

- Repo: github.com/Companion/feynman
- License: MIT
- Released: March 2026
