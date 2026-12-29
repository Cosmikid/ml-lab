#!/bin/bash
set -e
cd ~/projects/ml-lab
F=README_FULL.md

# === 1. Line 12: fix date range ===
sed -i 's/Nov 11 → Dec 20/Nov 11 → Dec 28/' "$F"

# === 2. Through-Line: replace lines 968-975 with expanded block ===
# Delete old lines 968-975, insert new block after line 967
sed -i '968,975d' "$F"
cat > /tmp/throughline_new.txt << 'EOF'
| V1.0 public (Dec 21) | MIT licensed, tagged, pushed. The architecture is done and the door is open. |
| V1.1 (Dec 22) | 3 stable failures fixed. Cost-aware router: 23.6s expected latency. The system gets faster without getting dumber. |
| Mesa/RADV driver upgrade (Dec 25) | 8.5 → 11.4 tok/s (+34%). Same pattern as Vulkan unlock: silicon was there, software hadn't caught up. |
| R1 tool calling broken (Dec 25) | deepseek-r1:8b has no tool-call tokens in its chat template. Ollama 0.40.26 exposed it. Fix: direct-synthesis path (pre-retrieved context, no ReAct, think=False). 169s → 76s. |
| Chunk size experiment (Dec 26) | 400=25, 600=26, 800=26, 1000=25. 600 is the sweet spot. Item 8 closed. |
| V1.1 lock-in (Dec 27) | 29/30 (±1 variance), 0 guard flags (540 samples), 4-path router, add_to_vault (5th tool), test_correction 2/2. |
| Lookup path (Dec 27) | 76% of a simple vault lookup was the model "deciding" to call rag_search. 4th routing path skips ReAct for short queries. 21.6s → 6.5s (3.3× speedup). |
| Temperature=0 + Guard Fixer (Dec 27) | Perturbation variance ±4 → ±1. Guard returns correction_hint naming the specific ungrounded number. 0 flags across 540 samples. |
| Automation suite (Dec 28) | 8/8 parked items built and live. The vault now grows, embeds, commits, and reports itself. One box, zero maintenance. |
| Guard as router reward (Dec 28) | Guard-flagged rows get 3× sample_weight in rf.fit(). The router learns from confirmed errors at 3× the rate. The loop is closed. |
| Module 8 live test (Dec 10) | 20-turn session: rolling summary did NOT preserve planted decisions. Fix: auto-log decisions to vault (Option C). |
| Open Book Experiment complete (Dec 10) | 5/5 correct + ball & bat with thinking mode = $0.05. 4B math is sound with thinking budget. |
| Self AI business plan (Dec 10) | Five defensible "self" claims. Distribution: GitHub → AMI → hardware bundle. GPU unlock is the gate. |
> One box. One agent. No cloud. No subscription. Just code and silicon.
EOF
sed -i '967r /tmp/throughline_new.txt' "$F"

# === 3. V1.0 Test Lock-in: add V1.3 table after line 1073 (now shifted) ===
# Find the line with "Bugs fixed this session" and insert after it
grep -n "Bugs fixed this session" "$F" | head -1 | cut -d: -f1 > /tmp/lockin_line.txt
L=$(cat /tmp/lockin_line.txt)
cat > /tmp/v13_lockin.txt << 'EOF'

## V1.3 Test Lock-in (Dec 28)

| Test | V1.0 | V1.3 |
|------|------|------|
| Perturbation | 26/30 (±4) | **29/30 (±1)** |
| Guard | Regular flags | **0 / 540 samples** |
| FLIP | 3-4/5 | 3-4/5 |
| Quality | 17/18 | 17/18 |
| Memory | PASS | PASS |
| Correction (integration) | — | **2/2** |
| Tools | 3 | **6** |
| Router paths | 2 | **4** |
EOF
sed -i "${L}r /tmp/v13_lockin.txt" "$F"

# === 4. Original Contributions: add 4 rows after the R1 8B row ===
grep -n "R1 8B has no tool calling" "$F" | head -1 | cut -d: -f1 > /tmp/oc_line.txt
L=$(cat /tmp/oc_line.txt)
cat > /tmp/oc_new.txt << 'EOF'
| Lookup path: 76% of a vault lookup was the model deciding to call rag_search. 4th routing path skips ReAct for ≤10-word queries. 21.6s → 6.5s. | Empirical discovery + mechanism | Latency breakdown revealed the tax. The fix is routing, not model speed. |
| Temperature=0 on final synthesis: perturbation variance ±4 → ±1. Zero cost. The vault is the source of truth — no benefit to sampling diversity on a retrieval-grounded answer. | Empirical discovery | Combined with TL;DR anchor lines, stable failures became unstable instead of permanent. |
| Guard as router reward function: guard-flagged rows get 3× sample_weight in rf.fit(). The router learns from confirmed errors at 3× the rate. One line in retrain_router.py. | Mechanism | The loop is closed: query → route → answer → guard → FLAG → weighted retrain → sharper router. No new architecture. |
| Automation suite: 8 modules (session resumption, thermal watchdog, auto-embed, auto-retrain, weekly digest, performance alert, auto-extend vault, nightly arXiv watcher). The vault is self-maintaining. | Mechanism | Built and tested in one morning. Zero maintenance. You show up, it's already grown. |
EOF
sed -i "${L}r /tmp/oc_new.txt" "$F"

# === 5. RL Curriculum table: add 10c, 10d, 10e after the 10b row ===
grep -n "10b.*Pinned Facts" "$F" | head -1 | cut -d: -f1 > /tmp/rl_line.txt
L=$(cat /tmp/rl_line.txt)
cat > /tmp/rl_new.txt << 'EOF'
| **10c** | **Cross-Encoder Reranker** | ms-marco-MiniLM-L6-v2, 62ms CPU, 16-point separation gap | Ranking failure mode solved. Relevant vs irrelevant is now unambiguous. | ✅ Live |
| **10d** | **Confidence Guard** | guard.py: number-grounding check, correction_hint on flag | Catches parametric override post-hoc. 0 flags / 540 samples. | ✅ Live |
| **10e** | **Model Router** | Random forest (router.pkl), 10 features, 4-path routing | 4B / R1 / lookup / general. New model = new row. Cost-aware: 23.6s expected latency. | ✅ Live |
EOF
sed -i "${L}r /tmp/rl_new.txt" "$F"

# === 6. Practical Plan: add 10c, 10d, 10e after the #10 row ===
grep -n "#10 Decision Logging" "$F" | head -1 | cut -d: -f1 > /tmp/pp_line.txt
L=$(cat /tmp/pp_line.txt)
cat > /tmp/pp_new.txt << 'EOF'
| #10c Reranker | Cross-encoder reranker (ms-marco-MiniLM-L6-v2) | `rerank.py` | ✅ Live |
| #10d Confidence Guard | Number-grounding check + correction_hint | `guard.py` | ✅ Live |
| #10e Model Router | Random forest, 4-path routing, cost-aware | `router.pkl` | ✅ Live |
EOF
sed -i "${L}r /tmp/pp_new.txt" "$F"

# === 7. Performance table: fix lookup row, add /quick and reasoning ===
sed -i 's/| Total agent \/ask (4B) | \*\*~10–15s\*\* | ReAct loop, 5–6 steps, GPU |/| Total agent \/ask (4B) | **~15–25s** | ReAct loop, 6–8 steps, GPU |/' "$F"
sed -i 's/| Total lookup (4B, direct synthesis) | \*\*~8-12s\*\* | No ReAct. Pre-retrieved context, single call. |/| Total lookup (4B) | **~6.5s** | No ReAct. Pre-retrieved context, single call, temp=0. |/' "$F"
# Add /quick and reasoning rows after the lookup row
grep -n "Total lookup (4B)" "$F" | head -1 | cut -d: -f1 > /tmp/perf_line.txt
L=$(cat /tmp/perf_line.txt)
cat > /tmp/perf_new.txt << 'EOF'
| Total /quick (4B) | **~8–12s** | One call, no retrieval. |
| Total reasoning (R1 8B) | **~76s** | Direct synthesis, pre-retrieved, think=False. |
EOF
sed -i "${L}r /tmp/perf_new.txt" "$F"

# === 8. Model Selection table: add Path column ===
sed -i 's/| Model | Speed | Use Case |/| Model | Speed | Path | Use Case |/' "$F"
sed -i 's/|-------|-------|----------|/|-------|-------|------|----------|/' "$F"
sed -i 's/| \*\*qwen3.5:4b\*\* | ~11.4 tok\/s | \*\*Default for Z3PO\*\* (interactive) |/| **qwen3.5:4b** | ~11.4 tok\/s | lookup, vault (ReAct), general | **Default. RAG + tool calling.** |/' "$F"
sed -i 's/| qwen3.5:9b | ~39s | 100% GPU. iGPU compute ceiling. Parked. |/| qwen3.5:9b | ~39s | — | 100% GPU. iGPU compute ceiling. Parked. |/' "$F"
sed -i 's/| qwen3:14b (4-bit) | \*\*~60s\*\* | 100% GPU. iGPU compute ceiling. Parked. |/| qwen3:14b (4-bit) | ~60s | — | 100% GPU. iGPU compute ceiling. Parked. |/' "$F"
sed -i 's/| \*\*deepseek-r1:8b\*\* | \*\*~9 tok\/s (~76s)\*\* | \*\*Reasoning model. Direct synthesis only (no tool calling). Routed by random forest.\*\* |/| **deepseek-r1:8b** | ~9 tok\/s | reasoning | **Multi-step reasoning. Direct synthesis only (no tool calling).** |/' "$F"

# === 9. RAG Pipeline note: update to 4-path router ===
sed -i 's/> \*\*Note (Dec 7):\*\* The `\/ask` endpoint uses `route()` to pick: general questions → direct Ollama (~8s), vault questions → ReAct loop (~12-15s). The fixed pipeline still works via `generate.py` directly./> **Note (Dec 27):** The `\/ask` endpoint uses a 4-path router (general\/lookup\/vault\/reasoning). General → direct Ollama (~5s). Lookup → pre-retrieved, single call (~6.5s). Vault → full ReAct (~15-25s). Reasoning → R1 8B direct synthesis (~76s). The fixed pipeline still works via `generate.py` directly./' "$F"

# === 10. File Structure: fix broken lines 915-918 and add test_correction.py ===
# Fix the broken pipe characters
sed -i 's/^|│   │   │   search_papers.py/│   ├── search_papers.py/' "$F"
sed -i 's/^|│   │   │   add_to_vault.py/│   ├── add_to_vault.py/' "$F"
sed -i 's/^|│   │   │   LinUCB.py/│   ├── LinUCB.py/' "$F"
sed -i 's/^|│   │   │   EXP3.py/│   ├── EXP3.py/' "$F"
# Add test_correction.py after test_quality.py
grep -n "test_quality.py" "$F" | head -1 | cut -d: -f1 > /tmp/fs_line.txt
L=$(cat /tmp/fs_line.txt)
echo '│   ├── test_correction.py    # Module 9 integration test (2/2)' | sed -i "${L}r /dev/stdin" "$F"

# === Done ===
echo "✅ README_FULL.md updated. Run: git add -A \&\& git commit -m 'docs: sync README_FULL to V1.3' \&\& git push origin main"
