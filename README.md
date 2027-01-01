# Z3PO — Local-First AI Agent

_A private, self-improving AI agent. 10 modules. 4B on an AMD iGPU. No cloud._

> I built a private AI agent on a $300 mini PC. It runs a 4B model on an integrated GPU at 11 tok/s, reads 72 notes I've written over 6 weeks, corrects itself when I say "no, that's wrong," and grows its own knowledge base overnight from arXiv. No cloud. No subscription. One box. The architecture took 6 weeks. The model is the only thing I didn't build.


**Read the [PORTFOLIO](PORTFOLIO.md) for the full version.**

**Read the [DISSERTATION](DISSERTATION.md) for the full story (Nov 11 to Dec 28).**

**Full project record (experiments, debugging logs, all numbers): [README_FULL.md](README_FULL.md).**

[**Project Tracker**](stuff2do.md) — every task, every date, every commit.

---

## Quick Start

    z3po      # Boot
    z3poff    # Shutdown

| 4B (qwen3.5:4b) | ~11.4 tok/s (Vulkan, 100% GPU) |
| R1 8B (deepseek-r1:8b) | ~9 tok/s (~76s, direct synthesis only, no tool calling) |

## Stack

Python 3.14, Ollama (Vulkan), ChromaDB, FastAPI, PyTorch, DuckDB

## Tests

FLIP 11/12, Perturbation 29/30 (±1 variance), Quality 17/18, Memory PASS (3-4/4, cross-session)

---

_One box. One agent. No cloud. No subscription. Just code and silicon._
