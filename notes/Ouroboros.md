# Ouroboros

Cardano's proof-of-stake consensus protocol. First provably secure PoS protocol
with a formal security proof (2016, Kiayias et al., 5 academic institutions).

## The Core Idea

Divide time into **slots** (fixed duration). In each slot, one stake pool is
selected as the slot leader via a **Verifiable Random Function (VRF)**. The
leader produces a block. Other nodes verify and extend.

Concept: **Slot**
What it does: Fixed time unit (~20s). One leader per slot.
Concept: **Epoch**
What it does: Group of slots (~5 min). Stake weights refresh per epoch.
Concept: **VRF**
What it does: Slot leader selection is private and verifiable. No one knows who will lead until the slot starts. Prevents target attacks.
Concept: **KES (Key Evolving Signature)**
What it does: Block producer keys rotate every ~6 hours. Even if compromised, attacker can only sign forward, not rewrite history.
Concept: **Chain selection**
What it does: Longest valid chain wins (heaviest by stake-weighted proof-of-work).

## Variants

Version: Ouroboros Genesis
Era: Byron
Key Feature: Federated, 27 founding nodes
Version: Ouroboros Classic
Era: Shelley
Key Feature: Full decentralization, PoS
Version: Ouroboros Praos
Era: Shelley+
Key Feature: Improved security model (adaptive, async)
Version: Ouroboros Samasika
Era: Future
Key Feature: Lighter weight for L2

## Why Provable Security Matters

Most PoS protocols say "it's secure if 2/3 of stake is honest." Ouroboros goes further:

- **Formal proof** in a cryptographic model (not just a heuristic argument)
- **Quantified security:** "An attacker with stake fraction f can succeed with probability at most X"
- **Modular design:** Each component (VRF, KES, chain selection) is independently provable

This is the same philosophy as Jasmin/Coq: prove the property, don't test it.

## Comparison to Other Consensus

Ouroboros (Cardano): **Finality**
BFT (Tendermint/Algorand): Probabilistic (increases with chain length)
Nakamoto (Bitcoin): Deterministic (1 round)
col3: Probabilistic (6 blocks)
Ouroboros (Cardano): **Leader selection**
BFT (Tendermint/Algorand): VRF (stake-weighted)
Nakamoto (Bitcoin): Random / proposer
col3: Longest chain
Ouroboros (Cardano): **Assumption**
BFT (Tendermint/Algorand): < 1/3 stake adversarial
Nakamoto (Bitcoin): < 1/3 nodes Byzantine
col3: < 50% hash power
Ouroboros (Cardano): **Formal proof**
BFT (Tendermint/Algorand): Yes (2016)
Nakamoto (Bitcoin): Yes (various)
col3: No (heuristic)
Ouroboros (Cardano): **Throughput**
BFT (Tendermint/Algorand): ~100 TPS (L1)
Nakamoto (Bitcoin): ~1000+ TPS
col3: ~7 TPS

## Cardano's Four-Layer Architecture

The white paper's key design decision: **separate the layers**.

Layer: **Ledger**
Responsibility: Rules: valid tx, UTxO, protocol params
Formal spec?: Yes (Agda)
Layer: **Consensus**
Responsibility: Ouroboros: which block is valid
Formal spec?: Yes (proof of security)
Layer: **Networking**
Responsibility: P2P: block/tx propagation
Formal spec?: Typed protocols
Layer: **Scripting**
Responsibility: Plutus: on-chain computation
Formal spec?: Yes (Plutus Core spec)

Each layer is specified **before** implementation. The ledger rules are in mathematical notation (Agda + LaTeX). This means: if the implementation matches the spec, the spec's properties hold. You don't need to trust the code — you trust the spec + the verification that code = spec.

## See Also

- [[Cardano]] (Plutus, UTxO, governance)
- [[Midnight]] (partner chain, different consensus)
- [[EllipticCurveMath]] (BLS12-381 used in CIP-133 for ZK)
- [[Jasmin]] (same philosophy: prove, don't test)
