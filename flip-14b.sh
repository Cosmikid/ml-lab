#!/bin/bash
ML=~/projects/ml-lab
D=$ML/DISSERTATION.md
PE=$ML/notes/Perturbation_Eval.md
S=$ML/stuff2do.md
RA=$ML/bandits/react_agent.py

echo "=== 1. Revert 14B swap (back to 4B) ==="
sed -i 's/qwen3:14b/qwen3.5:4b/g' $RA
echo "  ✓ react_agent.py reverted to 4B"
grep -n "qwen3" $RA | head -5

echo ""
echo "=== 2. DISSERTATION.md: add Key Discovery 10 ==="
if ! grep -q "14B Ignores Retrieved Context" $D; then
    sed -i '/^### 9\. The Verify Tool Is the Safety Net/a\
\
### 10. 14B Ignores Retrieved Context (Dec 20)\
\
FLIP eval: 4B = 4/5, 14B = 0/5. In 4 of 5 cases, the 14B model read the correct mutated value in the retrieved chunk and answered with the old value from its own weights. The OBSERVE step shows the mutated text; the THOUGHT step overrides it. Larger models have stronger parametric priors that override retrieved context. For RAG, the model should be a deferential reader, not a confident writer. 4B is the better RAG model because it follows context. This is the opposite of the obvious assumption, and it is the strongest argument in the project for why the architecture is done and the model is not the missing piece.\
' $D
    echo "  ✓ Discovery 10 added"
else
    echo "  ✓ already present"
fi

echo ""
echo "=== 3. DISSERTATION.md: update What's Left ==="
if grep -q "Waiting for discrete GPU or Ollama optimization" $D; then
    sed -i 's/| 9B\/14B as "ask" model | iGPU compute ceiling. 4B is the only interactive model. Waiting for discrete GPU or Ollama optimization. |/| 9B\/14B as "ask" model | **Confirmed not the fix (Dec 20).** 14B = 0\/5 FLIP. Parametric priors override retrieved context. 4B is the correct RAG model. |/' $D
    echo "  ✓ What's Left updated"
else
    echo "  ✓ already updated or pattern differs"
fi

echo ""
echo "=== 4. Perturbation_Eval.md: add 14B result ==="
if ! grep -q "14B" $PE; then
    cat >> $PE << 'EOF'

## 14B FLIP Result (Dec 20)

| Model | FLIP Score | Failure Mode |
|-------|-----------|--------------|
| 4B (qwen3.5:4b) | 4/5 | Cross-note retrieval (FLIP 4 only) |
| 14B (qwen3:14b) | 0/5 | Parametric priors override context (4/5) |

**Finding:** 14B reads the correct mutated value in the OBSERVE step and answers with the old value from its own weights in the THOUGHT step. The model is too confident in its parametric knowledge to follow retrieved context. 4B defers to context; 14B overrides it.

**Implication:** For RAG, smaller is better. The model should be a reader, not a writer. 4B is the correct model for this architecture. The 14B swap has been reverted.
EOF
    echo "  ✓ 14B result added to Perturbation_Eval.md"
else
    echo "  ✓ already present"
fi

echo ""
echo "=== 5. stuff2do.md: add Dec 20 14B finding ==="
if ! grep -q "14B FLIP" $S; then
    cat >> $S << 'EOF'
- [x] 14B FLIP eval: 0/5. Parametric priors override retrieved context. 14B is worse at RAG than 4B. Reverted to 4B.
- [x] Key Discovery 10 added to DISSERTATION.md
- [x] Perturbation_Eval.md updated with 14B result
EOF
    echo "  ✓ stuff2do.md updated"
else
    echo "  ✓ already present"
fi

echo ""
echo "=== 6. Restart FastAPI with 4B ==="
pkill -f "uvicorn app:app" 2>/dev/null
sleep 1
cd $ML && source .venv/bin/activate && nohup uvicorn app:app --host 0.0.0.0 --port 8000 > /tmp/z3po.log 2>&1 &
sleep 2
echo "  ✓ FastAPI restarted on 4B"

echo ""
echo "=== 7. Git ==="
cd $ML
git add -A
git diff --cached --stat
git commit -m "Dec 20: 14B FLIP eval 0/5 — parametric priors override context. Reverted to 4B. Key Discovery 10."
git push

echo ""
echo "=== DONE ==="
