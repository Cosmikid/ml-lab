# ICP (Internet Computer Protocol)

Built by DFINITY Foundation (Dominik Schiavi, 2016).
"Serverless cloud on a blockchain." Canisters (smart contracts) hold state,
serve HTTP, and run for hours per call.

## Architecture: Four Layers (per subnet)

Layer: **Peer-to-peer**
What it does: Best-effort broadcast between replicas in a subnet
Layer: **Consensus**
What it does: Orders messages. One finalized block per round (~1 second). Cryptographic finality (not probabilistic).
Layer: **Message routing**
What it does: Delivers messages to canisters after consensus
Layer: **Execution**
What it does: Wasm runtime. Processes messages, manages canister state

## Key Concepts

### Subnets

A subnet is a set of 13–40 nodes running the same canisters and reaching
consensus among themselves. The IC is a network of ~50 subnets, each
independent but communicating via cross-subnet messages (XNet).

Property: Subnet size
Value: 13–40 nodes
Property: Finality
Value: ~1 second (cryptographic, not probabilistic)
Property: Storage per subnet
Value: Hundreds of GB (replicated)
Property: Cross-subnet auth
Value: Chain-key cryptography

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

Use: Verify responses
How: One signature check against the subnet's public key
Use: Cross-chain
How: Canisters sign Bitcoin/Ethereum transactions directly (no bridge)
Use: XNet auth
How: Subnet A certifies messages to Subnet B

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

ICP: **Smart contract model**
Cardano: Canister (stateful, Wasm, hours per call)
col2: Plutus (stateless, UPLC, 14s budget)
ICP: **State**
Cardano: On-chain (canister holds data)
col2: Off-chain (UTxO is the only state)
ICP: **Consensus**
Cardano: BFT (1s finality, deterministic)
col2: Ouroboros PoS (probabilistic)
ICP: **Scaling**
Cardano: Add subnets (horizontal)
col2: Hydra L2 (state channels)
ICP: **Language**
Cardano: Rust, Motoko, C++ (Wasm)
col2: Haskell (Plutarch), Aiken
ICP: **Formal verification**
Cardano: None public
col2: Agda, Lean 4, Coq
ICP: **Governance**
Cardano: NNS (on-chain DAO)
col2: Conway era (on-chain constitutional)
ICP: **Privacy**
Cardano: None (public by default)
col2: Midnight (programmable privacy)
ICP: **Security model**
Cardano: Threshold crypto (BLS)
col2: VRF + KES + PoS proof
ICP: **Philosophy**
Cardano: "Replace the cloud" (apps run on-chain)
col2: "Scientific blockchain" (prove before build)

## Why DFINITY Chose Wasm

- Language-agnostic: Rust, C++, Motoko all compile to Wasm
- Sandboxed: Wasm has no system calls, no memory access outside its sandbox
- Fast: Near-native execution speed
- Deterministic: Same Wasm + same input = same output on every node

Tradeoff: Wasm is NOT formally verifiable. You can't prove a Wasm program is
correct the way you can prove a Plutus Core term. DFINITY trades verification
for expressiveness.

## Maturity

Factor: Mainnet
Status: Live since May 2021
Factor: Subnets
Status: ~50 (growing)
Factor: Canisters
Status: Thousands deployed
Factor: Independent audit
Status: Partial (protocol, not canisters)
Factor: Developer adoption
Status: Moderate (Motoko learning curve)
Factor: Enterprise use
Status: Growing (apps with persistent state)

## See Also

- [[Cardano]] (the contrast: stateless, verified, Haskell)
- [[Ouroboros]] (Cardano's consensus, different model)
- [[Midnight]] (Cardano's privacy chain, ICP has none)
- [[Haskell]] (Cardano's choice, ICP uses Rust/Motoko)
- [[Rust]] (ICP's primary canister language)
