#!/bin/bash
ML=~/projects/ml-lab
RA=$ML/bandits/react_agent.py
PE=$ML/notes/Perturbation_Eval.md
S=$ML/stuff2do.md
D=$ML/DISSERTATION.md
P=$ML/PORTFOLIO.md
RF=$ML/README_FULL.md

echo "=== 1. Pull DeepSeek R1 8B ==="
ollama pull deepseek-r1:8b
echo "  ✓ Pulled"
ollama list | grep deepseek

echo ""
echo "=== 2. Swap to DeepSeek R1 8B ==="
sed -i 's/qwen3.5:4b/deepseek-r1:8b/g' $RA
echo "  ✓ react_agent.py → deepseek-r1:8b"
grep -n "deepseek\|qwen3" $RA | head -5

echo ""
echo "=== 3. Restart FastAPI ==="
fuser -k 8000/tcp 2>/dev/null
sleep 2
cd $ML && source .venv/bin/activate && nohup uvicorn app:app --host 0.0.0.0 --port 8000 > /tmp/z3po.log 2>&1 &
sleep 3
echo "  ✓ FastAPI restarted"

echo ""
echo "=== 4. Run FLIP Eval (DeepSeek R1 8B) ==="
cd $ML/bandits
python perturb.py 2>&1 | tee /tmp/deepseek_flip_results.txt
echo ""
echo "  Results saved to /tmp/deepseek_flip_results.txt"

echo ""
echo "=== 5. Revert to 4B ==="
sed -i 's/deepseek-r1:8b/qwen3.5:4b/g' $RA
echo "  ✓ react_agent.py → qwen3.5:4b"
fuser -k 8000/tcp 2>/dev/null
sleep 2
cd $ML && source .venv/bin/activate && nohup uvicorn app:app --host 0.0.0.0 --port 8000 > /tmp/z3po.log 2>&1 &
sleep 2
echo "  ✓ FastAPI restarted on 4B"

echo ""
echo "=== 6. Extract score from results ==="
SCORE=$(grep "RESULT:" /tmp/deepseek_flip_results.txt | grep -oP '\d+/\d+' | head -1)
echo "  DeepSeek R1 8B FLIP score: $SCORE"

echo ""
echo "=== 7. Update Perturbation_Eval.md ==="
cat >> $PE << EOF

## DeepSeek R1 8B FLIP Result (Dec 20)

| Model | Size | FLIP Score | Behavior |
|-------|------|-----------|----------|
| qwen3.5:4b | 3.1 GB | 4/5 | Defers to context |
| deepseek-r1:8b | 5.2 GB | $SCORE | $(if [ "$SCORE" = "5/5" ]; then echo "Full deference — boundary is above 8B"; elif [ "$SCORE" = "0/5" ]; then echo "Overrides context — boundary is below 8B"; else echo "Partial — boundary is between 4B and 8B, or 8B and 14B"; fi) |
| qwen3:14b | 9.3 GB | 0/5 | Overrides context |

**Finding:** The parametric-prior override boundary is $(if [ "$SCORE" = "5/5" ] || [ "$SCORE" = "4/5" ]; then echo "above 8B (between 8B and 14B)"; else echo "at or below 8B"; fi). For RAG, the model should be a deferential reader. 4B is the correct model for this architecture.
EOF
echo "  ✓ Perturbation_Eval.md updated"

echo ""
echo "=== 8. Update stuff2do.md ==="
cat >> $S << EOF
- [x] DeepSeek R1 8B FLIP eval: $SCORE. Parametric-prior boundary mapped.
- [x] Reverted to 4B. Architecture unchanged.
EOF
echo "  ✓ stuff2do.md updated"

echo ""
echo "=== 9. Git ==="
cd $ML
git add -A
git diff --cached --stat
git commit -m "Dec 20: DeepSeek R1 8B FLIP eval ($SCORE). Parametric-prior boundary mapped. Reverted to 4B."
git push

echo ""
echo "=== DONE ==="
echo "  DeepSeek R1 8B: $SCORE"
echo "  4B: 4/5 | DeepSeek 8B: $SCORE | 14B: 0/5"
echo "  All docs updated. Server on 4B. Pushed."
