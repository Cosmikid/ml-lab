# LinUCB — Contextual Bandit

> TL;DR: Contextual bandit via ridge regression. Each arm has a hidden linear function of context. Confidence width shrinks as the arm is pulled in similar contexts. Regret Õ(d√T). The router is a contextual bandit — ridge regression is the linear case, random forest is the non-linear case.

## Config
- n_arms=3, d=5 (context dim), n_rounds=2000, alpha=0.5/1.0/2.0

## Results

| alpha | Regret | Counts |
|-------|--------|--------|
| 0.5 | 5.60 | [688, 608, 704] |
| 1.0 | 6.16 | [686, 611, 703] |
| 2.0 | 7.91 | [685, 612, 703] |

Sublinear regret. Arm 2 dominates (highest expected reward across random contexts).

## Key Insight

The router is a contextual bandit. Context = query features (word count, vault keywords, reasoning words). Arms = routing paths (general/lookup/vault/reasoning). Reward = answer quality. Ridge regression is the linear case. The random forest is the non-linear case. Same problem, different function class.

## Connection to Z3PO

| LinUCB concept | Z3PO equivalent |
|---|---|
| Context x | Query features (10-dim) |
| Arm a | Routing path (4 paths) |
| θ_a (ridge) | Router decision boundary |
| Confidence width | Router uncertainty (not currently modeled) |
| Regret | Misroute rate (guard flags / total) |

[[Thompson_Sampling]] [[Markov Decision Process]]
