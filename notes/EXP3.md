# EXP3 — Adversarial Bandit

> TL;DR: Exponential weights for adversarial bandits. No stochasticity assumption. Regret O(√(nT log n)) vs O(log T) for UCB/TS. The stochastic assumption is what makes UCB/TS work — remove it and you need exponential weights instead.

## Config
- n_arms=5, n_rounds=5000, eta=0.05/0.1/0.2

## Results

| Mode | eta | Regret | Counts |
|------|-----|--------|--------|
| Stochastic | 0.05 | 1438 | [1012, 1017, 964, 1013, 994] |
| Stochastic | 0.1 | 1433 | [980, 995, 1003, 1015, 1007] |
| Stochastic | 0.2 | 1457 | [994, 988, 968, 1020, 1030] |
| Adversarial | 0.05 | 1012 | [1031, 972, 1021, 964, 1012] |
| Adversarial | 0.1 | 967 | [1009, 1025, 1025, 974, 967] |
| Adversarial | 0.2 | 968 | [996, 1030, 992, 1014, 968] |

## Key Insight

In the stochastic regime, UCB/TS regret is ~50-100 over 5000 rounds. EXP3 is ~1433. That 20x gap is the cost of not assuming stochasticity. EXP3 over-explores because it can't rule out an adversary. In adversarial mode, UCB/TS confidence bounds are wrong and regret is unbounded. EXP3 still bounds it.

The stochastic assumption is a *design choice*, not a fact about the world. UCB/TS assume it. EXP3 doesn't. The confidence guard in Z3PO assumes it (rewards are i.i.d. from a fixed vault). If the vault changes (new notes, corrections), the assumption breaks temporarily — the guard flag is the signal that it broke.

## Connection to Z3PO

| EXP3 concept | Z3PO equivalent |
|---|---|
| Adversary | Vault changes (new notes invalidate old embeddings) |
| Exponential weights | Router retrain (weights update after each batch) |
| η (learning rate) | Sample weight (3x for guard flags) |
| Regret bound | Guard flag rate (should decrease over time) |

[[Thompson_Sampling]] [[UCB1]]
EOF   
