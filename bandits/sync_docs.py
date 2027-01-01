#!/usr/bin/env python3
"""sync_docs.py — run perturbation eval, patch score lines in README + stuff2do."""
import re, subprocess
from pathlib import Path

LAB = Path.home() / "projects/ml-lab"

# Run eval
result = subprocess.run(
    ["python3", "bandits/test_perturbation.py"],
    capture_output=True, text=True, cwd=LAB
)
output = result.stdout

# Parse scores
perturb = re.search(r"PERTURBATION SCORE: (\d+)\/(\d+)", output)
flip = re.search(r"FLIP: (\d+)\/(\d+)", output)
hold = re.search(r"HOLD: (\d+)\/(\d+)", output)
xfer = re.search(r"TRANSFER: (\d+)\/(\d+)", output)

if not perturb:
    print("Could not parse perturbation score. Aborting.")
    exit(1)

p_score = f"{perturb.group(1)}/{perturb.group(2)}"
f_score = f"{flip.group(1)}/{flip.group(2)}" if flip else "n/a"
print(f"Perturbation: {p_score}  FLIP: {f_score}")

# Patch README.md line 32 (the one-liner score line)
readme = LAB / "README.md"
text = readme.read_text()
new_line = f"FLIP {f_score}, Perturbation {p_score} (±1 variance), Quality 17/18, Memory PASS (3-4/4, cross-session)"
text = re.sub(
    r"^FLIP \d+\/\d+, Perturbation.*$",
    new_line,
    text,
    flags=re.MULTILINE
)
readme.write_text(text)
print(f"README.md: patched (line with FLIP/Perturbation scores)")

# Patch stuff2do.md — the V1.3 lock-in table (lines ~137-138)
s2d = LAB / "stuff2do.md"
text = s2d.read_text()
# Update the V1.3 table row for Perturbation
text = re.sub(
    r"(\| Perturbation \| )\d+/\d+[^|]*(\|)",
    rf"\g<1>{p_score} (±1 variance)\2",
    text
)
# Update FLIP row if present in V1.3 table
text = re.sub(
    r"(\| FLIP \| )\d+\/\d+[^|]*(\|)",
    rf"\g<1>{f_score}\2",
    text
)
s2d.write_text(text)
print(f"stuff2do.md: patched (V1.3 lock-in table)")

print("Done. Review with: git diff")
EOF   
