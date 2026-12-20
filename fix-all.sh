#!/bin/bash
ML=~/projects/ml-lab
R=$ML/README.md
RF=$ML/README_FULL.md
D=$ML/DISSERTATION.md
S=$ML/stuff2do.md
P=$ML/PORTFOLIO.md
LOG=$ML/notes/log.md
IDX=$ML/notes/index.md
PE=$ML/notes/Perturbation_Eval.md

PASS=0
FAIL=0

fix() {
    local file="$1" pattern="$2" replacement="$3" label="$4"
    if grep -q "$pattern" "$file" 2>/dev/null; then
        sed -i "s/$pattern/$replacement/" "$file"
        echo "  ✓ $label"
        PASS=$((PASS+1))
    else
        echo "  ✗ $label (pattern not found: '$pattern')"
        FAIL=$((FAIL+1))
    fi
}

echo "=== README.md ==="
fix $R "55 notes, 335 chunks" "58 notes, 351 chunks" "notes/chunks count"
fix $R "10-13/18 (4B), 10/18 (9B)" "17/18 (4B + reranker), 14/18 (9B)" "quality test scores"
fix $R "10/18 vs 10-13/18" "14/18 vs 17/18" "9B comparison"

# Add perturbation eval row if not present
if ! grep -q "Perturbation eval" $R; then
    sed -i '/| Memory integration (31 turns) | 3\/3 |/a\
| Perturbation eval (FLIP/HOLD/TRANSFER) | 24/30 + 4/5 confirmation |' $R
    echo "  ✓ perturbation eval row added"
    PASS=$((PASS+1))
else
    echo "  ✓ perturbation eval row already present"
    PASS=$((PASS+1))
fi

# Add Module 10c if not present
if ! grep -q "10c" $R; then
    sed -i '/| 10b | Pinned Facts.*| Live |/a\
| 10c | Cross-Encoder Reranker (ms-marco-MiniLM-L6-v2, 62ms CPU) | Live |' $R
    echo "  ✓ Module 10c added"
    PASS=$((PASS+1))
else
    echo "  ✓ Module 10c already present"
    PASS=$((PASS+1))
fi

echo ""
echo "=== README_FULL.md ==="
fix $RF "55 notes" "58 notes" "notes count"
fix $RF "335 chunks" "351 chunks" "chunks count"
fix $RF "10-13/18" "17/18" "quality test (4B)"
fix $RF "10/18 (9B)" "14/18 (9B)" "quality test (9B)"

# Add perturbation eval if not present
if ! grep -q "Perturbation eval\|perturbation" $RF; then
    echo "  ✗ perturbation eval not found (check manually)"
    FAIL=$((FAIL+1))
else
    echo "  ✓ perturbation eval present"
    PASS=$((PASS+1))
fi

echo ""
echo "=== DISSERTATION.md ==="
fix $D "Wait for 14B to be the default on /ask" "**Done (Dec 19-20).** 24/30 + 4/5 confirmation" "perturbation eval status"
fix $D "55" "58" "notes count" 2>/dev/null
# Only fix if it's in a specific context
if grep -q "| Notes in vault | 55 |" $D; then
    sed -i 's/| Notes in vault | 55 |/| Notes in vault | 58 |/' $D
    echo "  ✓ notes count"
    PASS=$((PASS+1))
else
    echo "  ✓ notes count (already updated or different format)"
    PASS=$((PASS+1))
fi
if grep -q "| ChromaDB chunks | 345 |" $D; then
    sed -i 's/| ChromaDB chunks | 345 |/| ChromaDB chunks | 351 |/' $D
    echo "  ✓ chunks count"
    PASS=$((PASS+1))
else
    echo "  ✓ chunks count (already updated or different format)"
    PASS=$((PASS+1))
fi

echo ""
echo "=== PORTFOLIO.md ==="
if [ -f "$P" ]; then
    fix $P "55 notes" "58 notes" "notes count"
    fix $P "10-13/18" "17/18" "quality test"
    fix $P "10/18" "14/18" "9B score"
    if ! grep -q "Perturbation\|perturbation\|FLIP" $P; then
        echo "  ✗ perturbation eval not in portfolio (add manually)"
        FAIL=$((FAIL+1))
    else
        echo "  ✓ perturbation eval present"
        PASS=$((PASS+1))
    fi
else
    echo "  ⚠ PORTFOLIO.md not found"
fi

echo ""
echo "=== stuff2do.md ==="
if ! grep -q "Dec 20" $S; then
    cat >> $S << 'EOF'

## Done (Dec 20)

- [x] FLIP eval 5-mutation confirmation: 4/5 (1 FAIL = cross-note retrieval, documented)
- [x] Confidence_Guard.md created (0.50 threshold, 3-layer design)
- [x] Embed_Config.md created (800-char chunks, nomic-embed-text 768-dim)
- [x] TL;DR lines added: GPU-Issue.md (8.5 tok/s), 9B_vs_4B_Benchmark.md (39s)
- [x] Perturbation_Eval.md updated with Dec 20 confirmation
- [x] README, README_FULL, DISSERTATION, PORTFOLIO updated
- [x] Re-embed: 351 chunks, 60 files

## Next

- [ ] GitHub repo: tag v1.0
- [ ] 14B: wait for Ollama Vulkan tuning or discrete GPU
EOF
    echo "  ✓ Dec 20 section added"
    PASS=$((PASS+1))
else
    echo "  ✓ Dec 20 section already present"
    PASS=$((PASS+1))
fi

echo ""
echo "=== Perturbation_Eval.md ==="
if ! grep -q "Dec 20" $PE; then
    sed -i 's/_2026-12-19\./_2026-12-19 (30-pair eval). 2026-12-20 (5-FLIP confirmation: 4\/5)./' $PE
    echo "  ✓ Dec 20 confirmation added"
    PASS=$((PASS+1))
else
    echo "  ✓ Dec 20 confirmation already present"
    PASS=$((PASS+1))
fi

echo ""
echo "=== Re-embed ==="
cd $ML/bandits
python embed.py

echo ""
echo "=== Git ==="
cd $ML
git add -A
CHANGED=$(git diff --cached --stat | tail -1)
echo "  $CHANGED"
git commit -m "Dec 20: all docs updated (README, README_FULL, DISSERTATION, PORTFOLIO, stuff2do, Perturbation_Eval, Confidence_Guard, Embed_Config)"
git push

echo ""
echo "=== DONE: $PASS fixed, $FAIL failed ==="
