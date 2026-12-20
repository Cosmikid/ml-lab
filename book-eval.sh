#!/bin/bash
set -e
ML_LAB=~/projects/ml-lab
NOTES=$ML_LAB/notes

echo "=== Updating docs ==="

# 1. Perturbation_Eval.md — add Dec 20 confirmation
sed -i 's/_2026-12-19\./_2026-12-19 (30-pair eval). 2026-12-20 (5-FLIP confirmation: 4\/5, same failure mode)./' $NOTES/Perturbation_Eval.md

# 2. log.md — prepend new entry (newest first)
cat > /tmp/log_entry.md << 'LOG'
## 2026-12-20

- FLIP eval confirmed: 4/5 (PPO ep, Thompson MAE, Gridworld converged, Q bins). 1 FAIL (A2C wall time — cross-note retrieval, documented limitation).
- Created Confidence_Guard.md (0.50 threshold, 3-layer design, test results).
- Created Embed_Config.md (800-char chunks, nomic-embed-text 768-dim, ChromaDB wiki collection).
- Added TL;DR lines to GPU-Issue.md (8.5 tok/s) and 9B_vs_4B_Benchmark.md (39s, 14/18).
- Perturbation_Eval.md updated with Dec 20 confirmation.
LOG
cat /tmp/log_entry.md $NOTES/log.md > /tmp/log_new.md && mv /tmp/log_new.md $NOTES/log.md
rm /tmp/log_entry.md

# 3. index.md — add entries for new notes (append before EOF)
grep -q "Confidence_Guard" $NOTES/index.md || sed -i '$ a\
\
- [[Confidence_Guard]] — 0.50 threshold, 3-layer design (skip / gray zone / inject). Dec 20.\
- [[Embed_Config]] — 800-char paragraph-aware chunks, nomic-embed-text 768-dim, ChromaDB. Dec 20.' $NOTES/index.md

# 4. README.md — update notes/chunks count + mark perturbation done
sed -i 's/| Notes in vault | 55 |/| Notes in vault | 58 |/' $ML_LAB/README.md
sed -i 's/| ChromaDB chunks | 345 |/| ChromaDB chunks | 353 |/' $ML_LAB/README.md
sed -i 's/| Perturbation eval (FLIP\/HOLD\/TRANSFER) | Wait for 14B to be the default on \/ask. |/| ~~Perturbation eval (FLIP\/HOLD\/TRANSFER)~~ | **Done (Dec 19-20).** 24\/30 (30-pair) + 4\/5 (5-FLIP confirmation). |/' $ML_LAB/README.md

# 5. DISSERTATION.md — mark perturbation eval done
sed -i 's/| Perturbation eval (FLIP\/HOLD\/TRANSFER) | Wait for 14B to be the default on \/ask. |/| ~~Perturbation eval (FLIP\/HOLD\/TRANSFER)~~ | **Done (Dec 19-20).** 24\/30 + 4\/5 confirmation. FLIP failure mode: bare numerics in config context. |/' $ML_LAB/DISSERTATION.md

echo "=== Re-embedding ==="
cd $ML_LAB/bandits
python embed.py

echo "=== Git ==="
cd $ML_LAB
git add -A
git commit -m "Dec 20: FLIP confirmation 4/5, Confidence_Guard + Embed_Config notes, TL;DR lines, docs updated"
git push

echo "=== Done ==="
