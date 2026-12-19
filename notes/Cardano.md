# Cardano

Decentralized smart contract platform. Founded by Charles Hoskinson (2015).
Research-first: peer-reviewed papers before implementation.

## Architecture

Layer: Settlement (Layer 1)
What: UTxO ledger, ADA currency, smart contract execution
Layer: Computing (Layer 2)
What: Hydra (state channels), Midnight (privacy partner chain)
Layer: Governance
What: On-chain constitutional governance (Conway era)

## Smart Contracts: Plutus

Plutus is the umbrella name for smart contracts on Cardano.

Component: **Plutus Core**
What: Small functional language. Untyped form (UPLC) is what nodes execute
Component: **Plinth** (formerly Plutus Tx)
What: Haskell-based toolchain that compiles to Plutus Core
Component: **Aiken**
What: Purpose-built alternative language, compiles to same UPLC runtime
Component: **Plutarch**
What: Embedded domain-specific language (EDSL) in Haskell for Plutus Core

All surface languages produce Plutus Core — contracts written in different languages interoperate on-chain.

### Versions

Version: V1
Era: Alonzo (2021)
Key Features: Original smart contracts
Version: V2
Era: Vasil (2023)
Key Features: Plutus V2, improved cost model
Version: V3
Era: Chang (2024)
Key Features: Plutus V3, new builtins
Version: V3+
Era: van Rossem (July 2026)
Key Features: 5 new primitives (CIP-109, 132, 133, 138, 153)

### van Rossem Hard Fork (July 18, 2026)

First Cardano upgrade ratified entirely through on-chain governance. Added:

CIP: CIP-109
What: Modular exponentiation builtin (advanced crypto)
CIP: CIP-132
What: `dropList` builtin (efficient list handling)
CIP: CIP-133
What: Multi-scalar multiplication over BLS12-381 (ZK proofs)
CIP: CIP-138
What: Native Array type
CIP: CIP-153
What: MaryEraValue type (multi-asset operations)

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
