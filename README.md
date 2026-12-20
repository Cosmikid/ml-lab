# Z3PO — Local-First AI Agent

_A private, self-improving AI agent. 10 modules. 4B on an AMD iGPU. No cloud._

**Read the [PORTFOLIO](PORTFOLIO.md) for the 30-second version.**

**Read the [DISSERTATION](DISSERTATION.md) for the full story (Nov 11 to Dec 20).**

**Full project record (experiments, debugging logs, all numbers): [README_FULL.md](README_FULL.md).**

[**Project Tracker**](stuff2do.md) — every task, every date, every commit.

---

## Quick Start

    z3po      # Boot
    z3poff    # Shutdown

| 4B (qwen3.5:4b) | ~8.5 tok/s (Vulkan, 100% GPU) |

## Stack

Python 3.14, Ollama (Vulkan), ChromaDB, FastAPI, PyTorch, DuckDB

## Tests

17/18 retrieval, 5/5 open-book, 20-turn memory (pass), 7/7 guard, 5/5 correction, 24/30 perturbation

---

_One box. One agent. No cloud. No subscription. Just code and silicon._
