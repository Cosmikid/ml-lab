#!/usr/bin/env python3
import pathlib

def patch(path, old, new):
    text = path.read_text()
    if old in text:
        path.write_text(text.replace(old, new, 1))
        print(f"  ✓ {path.name}: replaced")
    else:
        print(f"  – {path.name}: not found (already fixed or changed)")

def insert_after(path, anchor, insertion):
    text = path.read_text()
    if anchor in text and insertion not in text:
        path.write_text(text.replace(anchor, anchor + "\n" + insertion, 1))
        print(f"  ✓ {path.name}: inserted")
    elif insertion in text:
        print(f"  – {path.name}: already present")
    else:
        print(f"  ! {path.name}: anchor not found")

root = pathlib.Path("~/projects/ml-lab").expanduser()
readme = root / "README.md"
diss   = root / "DISSERTATION.md"
full   = root / "README_FULL.md"
todo   = root / "stuff2do.md"

print("=== README.md ===")
patch(readme, "Perturbation 26/30 (±4 variance)", "Perturbation 28/30 (±1 variance)")
patch(readme, "Nov 11 to Dec 20", "Nov 11 to Dec 27")

print("=== DISSERTATION.md ===")
insert_after(diss,
    "| **Chunk size experiment (Dec 26)** | **400=25, 600=26, 800=26, 1000=25. 600 is the sweet spot. Item 8 closed.** |",
    "| **V1.1 lock-in (Dec 27)** | **28/30 (±1 variance), 0 guard flags (470 samples), 4-path router, add_to_vault (5th tool), test_correction 2/2.** |")

patch(diss,
    "| search_papers (arXiv API) | **Done (Dec 27).** 4th tool. Peer-reviewed citations. |",
    "")

patch(diss,
    "### 9. The Verify Tool Is the Safety Net (Dec 14)\n\n\n### 10.",
    "### 9. The Verify Tool Is the Safety Net (Dec 14)\n\n`verify.py` checks the model's math claims symbolically (sympy) and its vault facts against a known-correct dict. If the model says \"Bellman delta = 1.76e-07\" but the vault says \"converged,\" the verify tool flags the mismatch before the answer reaches the user. It is the first line of defense; the confidence guard (Key Discovery 12) is the second.\n\n### 10.")

patch(diss,
    "## V1.0 Test Lock-in (Dec 21)\n\n| Test | V1.0 Score |\n|------|------------|",
    "## V1.0 Test Lock-in (Dec 21)\n\n| Test | V1.0 Score |\n|------|------------|\n| FLIP | 3-4/5 |\n| Perturbation | 26/30 (±4 variance) |\n| Quality | 17/18 |\n| Memory | PASS (3-4/4 facts, cross-session) |\n\n## V1.1 Test Lock-in (Dec 27)\n\n| Test | V1.0 (Dec 21) | V1.1 (Dec 27) |\n|------|---------------|---------------|\n| FLIP | 3-4/5 | 3-4/5 |\n| Perturbation | 26/30 (±4 variance) | **28/30 (±1 variance)** |\n| Quality | 17/18 | 17/18 |\n| Memory | PASS | PASS |\n| Guard flags | Regular | **0 / 470 samples** |")

print("=== README_FULL.md ===")
patch(full, "26/30 (±4 variance) + 3-4/5 FLIP", "28/30 (±1 variance) + 3-4/5 FLIP")

print("=== stuff2do.md ===")
dup_block = """- [x] Latency breakdown (time.time() in run_react) → revealed 16.4s step-1 waste
- [x] 4-path router: general/lookup/vault/reasoning (lookup = 6.5s direct synthesis)
- [x] is_paper_question routing (paper questions skip lookup → ReAct)
- [x] Lookup fallback: "not in context" → run_react (has search_papers)
- [x] add_to_vault tool (5th tool, arXiv ID → note → index → embed)
- [x] Proactive save prompt: "Save to vault? [y/n]" after search_papers
- [x] y/yes handler in app.py (buf.turns → arXiv ID → add_to_vault)
- [x] Attention_Is_All_You_Need.md (first paper added via add_to_vault)
- [x] PPO + GAE citations in ppo_cartpole.md TL;DR
- [x] test_correction.py: 2/2 PASS (Module 9 proven end-to-end)"""

text = todo.read_text()
count = text.count(dup_block)
if count > 1:
    first_end = text.index(dup_block) + len(dup_block)
    remaining = text[first_end:]
    cleaned = remaining.replace("\n" + dup_block, "").replace(dup_block + "\n", "").replace(dup_block, "")
    todo.write_text(text[:first_end] + "\n" + cleaned.lstrip("\n"))
    print(f"  ✓ removed {count-1} duplicate block(s)")
elif count == 1:
    print(f"  – only 1 occurrence (no dupes)")
else:
    print(f"  ! block not found")

patch(todo,
    """## Next

| # | What | Effort | Impact | Status |
|---|------|--------|--------|--------|
| 28 | Latency breakdown per query | 30 min | Revealed 16.4s step-1 waste → lookup path | ✅ Done |
| 29 | add_to_vault tool (5th tool) | 45 min | Vault self-expansion, loop proven | ✅ Done |
| 30 | Multi-turn correction eval | 60 min | 2/2 PASS. Module 9 proven. | ✅ Done |""",
    "## Next\n\n_Nothing pending. All items through #30 complete. See Parked for long-term._")

print("\n=== Done ===")
