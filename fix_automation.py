#!/usr/bin/env python3
import pathlib

todo = pathlib.Path("~/projects/ml-lab/stuff2do.md").expanduser()
text = todo.read_text()

start_marker = "### Automation (Parked)"
end_marker = "| 44 | **Performance regression alert**"

start = text.index(start_marker)
end_line_start = text.index(end_marker, start)
end_line_end = text.index("\n", end_line_start) + 1

corrected = """### Automation (Parked)

| # | What | Effort | Why it's cool | When |
|---|------|--------|---------------|------|
| 37 | **Nightly arXiv watcher** — cron job checks 3 topics (RL, local LLMs, iGPU inference), adds new papers as TL;DR notes to vault | 45 min | Vault grows overnight while you sleep. Wake up to 2-3 new notes. | After search_papers has 10+ calls logged |
| 38 | **Auto-retrain router** — when routing_log.csv hits 750/1000 samples, retrain + swap router.pkl automatically | 20 min | The router gets smarter with every query. No manual retrain. | 470 now → 750 (~2 weeks at 20 q/day) |
| 39 | **Weekly digest** — Sunday night: new notes, corrections, decisions, routing stats, eval score. Prints to terminal + writes to notes/Weekly.md | 30 min | "Here's what Z3PO learned this week." The vault is a living document. | After 37 |
| 40 | **Thermal watchdog** — if GPU > 85°C, log warning + auto-reduce Ollama concurrency. If > 90°C, pause inference. Log duration above threshold. | 15 min | Protects the hardware. No more "why did the eval take 2x as long?" | QoL |
| 41 | **Auto-embed on vault edit** — debounced: if a .md file in notes/ changes, wait 30s, then embed + commit. No manual `book` command needed. | 20 min | The vault stays fresh without ritual. | QoL |
| 42 | **Session resumption prompt** — on `z3po` boot, reads last session summary + Decisions.md + last 3 Corrections.md. Prints: "Here's where we left off." | 15 min | Z3PO feels like a continuing assistant, not a stateless API. | QoL |
| 43 | **Auto-extend vault from repeated search_papers** — if the model calls search_papers 3+ times on the same topic across sessions, auto-add a TL;DR note | 30 min | The vault learns what you keep asking about. Self-curating. | After 37 |
| 44 | **Performance regression alert** — weekly (Sunday, alongside #39) speed_test.py. If tok/s drops >10% from baseline, log warning + check driver version. | 20 min | Catches Mesa/RADV regressions before you notice. Same pattern as the Dec 25 driver upgrade. | After 40 |"""

new_text = text[:start] + corrected + text[end_line_end:]
todo.write_text(new_text)
print("✓ stuff2do.md: Automation table corrected (8 rows, all intact)")
