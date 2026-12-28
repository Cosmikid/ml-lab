# Cardano

> TL;DR: Cardano blockchain. Privacy is architecture not feature. Control the transport, control the data. Post-quantum resistant (see PostQuantumCardano).

Decentralized smart contract platform. Founded by Charles Hoskinson (2015).
Research-first: peer-reviewed papers before implementation.

## Architecture

| Layer | What |
|-------|------|
| Settlement (Layer 1) | UTxO ledger, ADA currency, smart contract execution |
| Computing (Layer 2) | Hydra (state channels), Midnight (privacy partner chain) |
| Governance | On-chain constitutional governance (Conway era) |

## Smart Contracts: Plutus

Plutus is the umbrella name for smart contracts on Cardano.

| Component | What |
|-----------|------|
| **Plutus Core** | Small functional language. Untyped form (UPLC) is what nodes execute |
| **Plinth** (formerly Plutus Tx) | Haskell-based toolchain that compiles to Plutus Core |
| **Aiken** | Purpose-built alternative language, compiles to same UPLC runtime |
| **Plutarch** | Embedded domain-specific language (EDSL) in Haskell for Plutus Core |

All surface languages produce Plutus Core — contracts written in different languages interoperate on-chain.

### Versions

| Version | Era | Key Features |
|---------|-----|--------------|
| V1 | Alonzo (2021) | Original smart contracts |
| V2 | Vasil (2023) | Plutus V2, improved cost model |
| V3 | Chang (2024) | Plutus V3, new builtins |
| V3+ | van Rossem (July 2026) | 5 new primitives (CIP-109, 132, 133, 138, 153) |

### van Rossem Hard Fork (July 18, 2026)

First Cardano upgrade ratified entirely through on-chain governance. Added:

| CIP | What |
|-----|------|
| CIP-109 | Modular exponentiation builtin (advanced crypto) |
| CIP-132 | `dropList` builtin (efficient list handling) |
| CIP-133 | Multi-scalar multiplication over BLS12-381 (ZK proofs) |
| CIP-138 | Native Array type |
| CIP-153 | MaryEraValue type (multi-asset operations) |

### Formal Verification

- **PlutusCoreBlaster:** Full formalization of Plutus Core + CEK machine in **Lean 4**.
- **CardanoLedgerAPIBlaster:** Executable formalization of V1/V2/V3 script contexts and ledger rules.
- **Agda:** Plutus metatheory formalized in Agda.
- Demo: formalized `sellNFT` contract → Blaster revealed a **double-satisfaction vulnerability**.

### Ecosystem Stats (2025-2026)

- ~132,000+ Plutus scripts on mainnet
- ~20,000 new smart contracts added in 2025
- Plutus V3 contracts grew 548% in early 2025

## Key Concepts

- **UTxO model:** Every transaction consumes existing outputs and creates new ones. No account balances — just a set of unspent outputs. Smart contracts are validators attached to UTxOs.
- **Cost model:** Every script pays CPU steps + memory. Updated per hard fork.
- **Mithril:** Lightweight finality gadget (recursive SNARKs) for fast node sync.
- **Hydra:** State channel protocol for high-throughput L2.

## See Also

- [[Midnight]] (privacy partner chain)
- [[Silverfire]] (Hoskinson's ECDSA library)
- [[Markov Decision Process]] (governance as repeated game)
EOF   
