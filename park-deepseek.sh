#!/bin/bash
ML=~/projects/ml-lab
PE=$ML/notes/Perturbation_Eval.md
S=$ML/stuff2do.md

echo "=== 1. Fix Perturbation_Eval.md (remove broken DeepSeek section) ==="
# Remove the broken section (empty score)
sed -i '/## DeepSeek R1 8B FLIP Result/,$d' $PE
# Add the correct parked entry
cat >> $PE << 'EOF'

## DeepSeek R1 8B (Parked)

| Model | Size | FLIP | Status |
|-------|------|------|--------|
| deepseek-r1:8b | 5.2 GB | — | **Parked** |

**Reason:** R1 is a reasoning model. It outputs a thinking trace + JSON tool-call format, not `{"answer": "..."}`. The 120s timeout in `perturb.py` is insufficient (needs 300s+). Harness adaptation required: parse thinking trace, handle R1 tool-call format, raise timeout. Not worth doing for one data point. The 4B = 4/5, 14B = 0/5 binary is the finding.

**To test later:**
1. Raise timeout to 300s in `perturb.py`
2. Parse last line of R1 output for final answer
3. Handle R1 tool-call JSON format
EOF
echo "  ✓ Perturbation_Eval.md fixed"

echo ""
echo "=== 2. Fix stuff2do.md (remove broken line, add parked entry) ==="
# Remove the broken line (empty score)
sed -i '/DeepSeek R1 8B FLIP eval: \./d' $S
sed -i '/Reverted to 4B. Architecture unchanged./d' $S
# Add correct entry
cat >> $S << 'EOF'
- [x] Magnitude hardware profile: independent hardware validation (CPU, RAM, GPU topology confirmed)
- [ ] DeepSeek R1 8B FLIP eval: **Parked.** Reasoning model needs harness adaptation (300s timeout, thinking trace parsing, R1 tool-call format). 4B=4/5, 14B=0/5 binary is the finding.
EOF
echo "  ✓ stuff2do.md fixed"

echo ""
echo "=== 3. Verify ==="
echo "  Perturbation_Eval tail:"
tail -5 $PE
echo ""
echo "  stuff2do tail:"
tail -3 $S

echo ""
echo "=== 4. Git ==="
cd $ML
git add -A
git diff --cached --stat
git commit -m "Park DeepSeek R1 8B (reasoning model, needs harness adaptation). Magnitude profile documented."
git push

echo ""
echo "=== DONE ==="
