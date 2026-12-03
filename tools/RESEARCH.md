# research.py — Future Use

## What it does

Queries the Brave Search LLM Context API, saves results to `raw/\*.md`.

## Intended use (future)

Knowledge acquisition pipeline for Z3PO:

```
research.py → raw/topic.md → (review/edit) → notes/ → embed.py → ChromaDB → Z3PO
```

Gives Z3PO access to external knowledge without giving him live web access. Human-in-the-loop: you decide what gets ingested.

## Requirements

- `BRAVE\_API\_KEY` in environment

- `requests` installed in `.venv`

## Status

⏸️ Parked. Not in active use. README tagline "No cloud dependencies" stays true while this is unused.

## Re-enable when

- We want Z3PO to answer questions beyond the current 20-note vault

- We're comfortable with the tagline caveat

