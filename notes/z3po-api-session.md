1. **Created two new vault notes.**

> TL;DR: Z3PO API session management. /session endpoint saves rolling summary to ChromaDB. Cross-session retrieval at next session start.

   - `notes/z3po-api.md` — endpoint reference (Swagger, curl, Python)

   - `notes/z3po-api-startup.md` — troubleshooting (venv activation, uvicorn startup)

2. **Updated vault metadata.**

   - `index.md` — added two rows to the table

   - `log.md` — prepended a new `\[2026-12-01\]` entry

### Key Takeaways

- Always `source .venv/bin/activate` before running project commands

- Never `sudo apt install` — breaks the local-first venv isolation

- Two terminals needed: one for the server, one for requests

- Vault stays consistent: every new file gets an index row + log entry + wikilinks

