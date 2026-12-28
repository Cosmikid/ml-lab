# ICP (Internet Computer Protocol)

> TL;DR: Internet Computer Protocol (ICP). Decentralized blockchain for smart contracts and canisters.

Built by DFINITY Foundation (Dominik Schiavi, 2016).
"Serverless cloud on a blockchain." Canisters (smart contracts) hold state,
serve HTTP, and run for hours per call.

## Architecture: Four Layers (per subnet)

| Layer | What it does |
|-------|-------------|
| **Peer-to-peer** | Best-effort broadcast between replicas in a subnet |
| **Consensus** | Orders messages. One finalized block per round (~1 second). Cryptographic finality (not probabilistic). |
| **Message routing** | Delivers messages to canisters after consensus |
| **Execution** | Wasm runtime. Processes messages, manages canister state |

## Key Concepts

### Subnets

A subnet is a set of 13–40 nodes running the same canisters and reaching
consensus among themselves. The IC is a network of ~50 subnets, each
independent but communicating via cross-subnet messages (XNet).

| Property | Value |
|----------|-------|
| Subnet size | 13–40 nodes |
| Finality | ~1 second (cryptographic, not probabilistic) |
| Storage per subnet | Hundreds of GB (replicated) |
| Cross-subnet auth | Chain-key cryptography |

### Canisters

Not just smart contracts. A canister bundles:
- **Wasm code** (compiled from Rust, Motoko, C++)
- **Persistent state** (key-value store, up to 2 TB per canister)
- **HTTP server** (can serve web pages directly)
- **Timers** (scheduled execution)

A canister can run for hours per call. It can hold tens of GB of state.
This is fundamentally different from Cardano's Plutus (stateless, 14s budget).

### Chain-Key Cryptography

Each subnet has ONE public key. No single node holds the private key.
It's split into shares via **threshold cryptography** (BLS signatures).

| Use | How |
|-----|-----|
| Verify responses | One signature check against the subnet's public key |
| Cross-chain | Canisters sign Bitcoin/Ethereum transactions directly (no bridge) |
| XNet auth | Subnet A certifies messages to Subnet B |

This is different from Cardano's approach (each block producer has their own key, verified individually).

### Network Nervous System (NNS)

On-chain governance. The NNS is itself a set of canisters running on ICP.
It decides: protocol upgrades, subnet creation, node provider approval,
economic parameters (ICP-to-cycles rate).

Stake ICP in **neurons** → get voting power. All operational changes go through voting.

### Cycles (compute resource)

Canisters don't spend ICP directly. They spend **cycles** (compute units).
1 trillion cycles = 1 XDR (IMF Special Drawing Right). NNS adjusts the
ICP-to-cycles rate based on market price.

## ICP vs Cardano (the comparison Z3PO should know)

| | ICP | Cardano |
|---|---|---|
| **Smart contract model** | Canister (stateful, Wasm, hours per call) | Plutus (stateless, UPLC, 14s budget) |
| **State** | On-chain (canister holds data) | Off-chain (UTxO is the only state) |
| **Consensus** | BFT (1s finality, deterministic) | Ouroboros PoS (probabilistic) |
| **Scaling** | Add subnets (horizontal) | Hydra L2 (state channels) |
| **Language** | Rust, Motoko, C++ (Wasm) | Haskell (Plutarch), Aiken |
| **Formal verification** | None public | Agda, Lean 4, Coq |
| **Governance** | NNS (on-chain DAO) | Conway era (on-chain constitutional) |
| **Privacy** | None (public by default) | Midnight (programmable privacy) |
| **Security model** | Threshold crypto (BLS) | VRF + KES + PoS proof |
| **Philosophy** | "Replace the cloud" (apps run on-chain) | "Scientific blockchain" (prove before build) |

## Why DFINITY Chose Wasm

- Language-agnostic: Rust, C++, Motoko all compile to Wasm
- Sandboxed: Wasm has no system calls, no memory access outside its sandbox
- Fast: Near-native execution speed
- Deterministic: Same Wasm + same input = same output on every node

Tradeoff: Wasm is NOT formally verifiable. You can't prove a Wasm program is
correct the way you can prove a Plutus Core term. DFINITY trades verification
for expressiveness.

## Maturity

| Factor | Status |
|--------|--------|
| Mainnet | Live since May 2021 |
| Subnets | ~50 (growing) |
| Canisters | Thousands deployed |
| Independent audit | Partial (protocol, not canisters) |
| Developer adoption | Moderate (Motoko learning curve) |
| Enterprise use | Growing (apps with persistent state) |

## See Also

- [[Cardano]] (the contrast: stateless, verified, Haskell)
- [[Ouroboros]] (Cardano's consensus, different model)
- [[Midnight]] (Cardano's privacy chain, ICP has none)
- [[Haskell]] (Cardano's choice, ICP uses Rust/Motoko)
- [[Rust]] (ICP's primary canister language)
