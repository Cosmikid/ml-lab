#!/bin/bash
ML=~/projects/ml-lab
R=$ML/README_FULL.md

PASS=0
FAIL=0

fix() {
    local file="$1" pattern="$2" replacement="$3" label="$4"
    if grep -q "$pattern" "$file" 2>/dev/null; then
        sed -i "s/$pattern/$replacement/g" "$file"
        echo "  ✓ $label"
        PASS=$((PASS+1))
    else
        echo "  ✗ $label (not found: '$pattern')"
        FAIL=$((FAIL+1))
    fi
}

echo "=== Stale numbers ==="
fix $R "Last updated: 2026-12-17" "Last updated: 2026-12-20" "header date"
fix $R "18/18 test questions" "17/18 test questions" "header test count"
fix $R "Nov 11 → Dec 17" "Nov 11 → Dec 20" "story date"
fix $R "53 .md files, flat" "58 .md files, flat" "arch diagram notes count"
fix $R "53 files, flat" "58 files, flat" "RAG pipeline notes count"
fix $R "53 notes of project-specific" "58 notes of project-specific" "why RAG"
fix $R "53-note vault" "58-note vault" "confidence guard"
fix $R "53 notes, 351 chunks" "58 notes, 351 chunks" "session section"
fix $R "53 .md files" "58 .md files" "file structure"
fix $R "18/18 passing as of 2026-12-17" "17/18 passing as of 2026-12-20" "test questions footer"
fix $R "20 .py experiment scripts" "23 .py experiment scripts" "bandits count"
fix $R "ReAct + 3 tools" "ReAct + 4 tools" "tools count"

echo ""
echo "=== Missing notes in File Structure ==="
if ! grep -q "Confidence_Guard.md" $R; then
    sed -i '/│   ├── GPU-Issue.md/a\
│   ├── Confidence_Guard.md\
│   ├── Embed_Config.md\
│   ├── Perturbation_Eval.md\
│   ├── 9B_vs_4B_Benchmark.md\
│   ├── Pinned.md\
│   ├── Decisions.md\
│   └── Corrections.md' $R
    echo "  ✓ notes added to file structure"
    PASS=$((PASS+1))
else
    echo "  ✓ notes already present"
    PASS=$((PASS+1))
fi

echo ""
echo "=== Missing scripts in bandits/ ==="
if ! grep -q "rerank.py" $R; then
    sed -i '/│   └── agent_graph.py/a\
│   ├── rerank.py                 # Module 10c: cross-encoder reranker\
│   ├── perturb.py                # FLIP eval\
│   └── test_quality.py           # Quality test (already listed above, dedup)' $R
    echo "  ✓ rerank.py + perturb.py added"
    PASS=$((PASS+1))
else
    echo "  ✓ rerank.py already present"
    PASS=$((PASS+1))
fi

echo ""
echo "=== Through-Line: add Dec 19-20 ==="
if ! grep -q "Reranker live" $R; then
    sed -i '/| Vulkan GPU unlocked (Dec 13)/a\
| Reranker live (Dec 19) | 16-point separation gap. 62ms CPU. Ranking problem solved. |\
| Perturbation eval (Dec 19-20) | 24/30 + 4/5. RAG is grounded, not memorized. One documented failure mode. |' $R
    echo "  ✓ through-line updated"
    PASS=$((PASS+1))
else
    echo "  ✓ through-line already updated"
    PASS=$((PASS+1))
fi

echo ""
echo "=== Original Contributions: add 9B + FLIP ==="
if ! grep -q "9B = 14/18" $R; then
    sed -i '/| "A pipeline + one conditional edge = an agent" | Articulation |/a\
| 9B = 14/18, 3 points below 4B (17/18), at 2.3x latency. Model size is not the fix. | Empirical discovery | Not in any published RAG benchmark. The obvious assumption (bigger model = better RAG) is wrong for retrieval-grounded systems. |\
| FLIP eval: 4B extracts values from narrative but fails on bare config numerics | Empirical discovery | Identifies the exact boundary of what 4B can ground. Same failure mode as scientific notation, different surface. |' $R
    echo "  ✓ contributions added"
    PASS=$((PASS+1))
else
    echo "  ✓ contributions already present"
    PASS=$((PASS+1))
fi

echo ""
echo "=== Git ==="
cd $ML
git add -A
git diff --cached --stat
git commit -m "README_FULL: fix all stale numbers (58 notes, 17/18, Dec 20), add missing notes/scripts, through-line, contributions"
git push

echo ""
echo "=== DONE: $PASS fixed, $FAIL failed ==="
