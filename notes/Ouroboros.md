# Ouroboros

> TL;DR: Ouroboros. Personal project / identity anchor. Self-referential system design.

Cardano's proof-of-stake consensus protocol. First provably secure PoS protocol
with a formal security proof (2016, Kiayias et al., 5 academic institutions).

## The Core Idea

Divide time into **slots** (fixed duration). In each slot, one stake pool is
selected as the slot leader via a **Verifiable Random Function (VRF)**. The
leader produces a block. Other nodes verify and extend.

| Concept | What it does |
|---------|-------------|
| **Slot** | Fixed time unit (~20s). One leader per slot. |
| **Epoch** | Group of slots (~5 min). Stake weights refresh per epoch. |
| **VRF** | Slot leader selection is private and verifiable. No one knows who will lead until the slot starts. Prevents target attacks. |
| **KES (Key Evolving Signature)** | Block producer keys rotate every ~6 hours. Even if compromised, attacker can only sign forward, not rewrite history. |
| **Chain selection** | Longest valid chain wins (heaviest by stake-weighted proof-of-work). |

## Variants

| Version | Era | Key Feature |
|---------|-----|-------------|
| Ouroboros Genesis | Byron | Federated, 27 founding nodes |
| Ouroboros Classic | Shelley | Full decentralization, PoS |
| Ouroboros Praos | Shelley+ | Improved security model (adaptive, async) |
| Ouroboros Samasika | Future | Lighter weight for L2 |

## Why Provable Security Matters

Most PoS protocols say "it's secure if 2/3 of stake is honest." Ouroboros goes further:

- **Formal proof** in a cryptographic model (not just a heuristic argument)
- **Quantified security:** "An attacker with stake fraction f can succeed with probability at most X"
- **Modular design:** Each component (VRF, KES, chain selection) is independently provable

This is the same philosophy as Jasmin/Coq: prove the property, don't test it.

## Comparison to Other Consensus

| | Ouroboros (Cardano) | BFT (Tendermint/Algorand) | Nakamoto (Bitcoin) |
|---|---|---|---|
| **Finality** | Probabilistic (increases with chain length) | Deterministic (1 round) | Probabilistic (6 blocks) |
| **Leader selection** | VRF (stake-weighted) | Random / proposer | Longest chain |
| **Assumption** | < 1/3 stake adversarial | < 1/3 nodes Byzantine | < 50% hash power |
| **Formal proof** | Yes (2016) | Yes (various) | No (heuristic) |
| **Throughput** | ~100 TPS (L1) | ~1000+ TPS | ~7 TPS |

## Cardano's Four-Layer Architecture

The white paper's key design decision: **separate the layers**.

| Layer | Responsibility | Formal spec? |
|-------|---------------|-------------|
| **Ledger** | Rules: valid tx, UTxO, protocol params | Yes (Agda) |
| **Consensus** | Ouroboros: which block is valid | Yes (proof of security) |
| **Networking** | P2P: block/tx propagation | Typed protocols |
| **Scripting** | Plutus: on-chain computation | Yes (Plutus Core spec) |

Each layer is specified **before** implementation. The ledger rules are in mathematical notation (Agda + LaTeX). This means: if the implementation matches the spec, the spec's properties hold. You don't need to trust the code — you trust the spec + the verification that code = spec.

## See Also

- [[Cardano]] (Plutus, UTxO, governance)
- [[Midnight]] (partner chain, different consensus)
- [[EllipticCurveMath]] (BLS12-381 used in CIP-133 for ZK)
- [[Jasmin]] (same philosophy: prove, don't test)
