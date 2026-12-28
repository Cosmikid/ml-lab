# Rust

> TL;DR: Rust study notes. Memory safety without garbage collection. Ownership model, lifetimes, cargo.

Memory-safe, statically typed, compiled language. No garbage collector.
First stable release 2015. Dominant in Solana, Polkadot/Substrate, and systems programming.

## The Core Idea: Ownership

Every value has exactly **one owner**. When the owner goes out of scope, the value is freed. No GC, no manual free, no double-free, no use-after-free. The compiler enforces this at compile time.

| Concept | What it means |
|---------|---------------|
| **Ownership** | Each value has one owner. Owner drops, value freed. |
| **Borrowing** | Borrow a reference (read-only or read-write). Cannot have a mutable borrow and any other borrow at the same time. |
| **Lifetimes** | Compiler tracks how long references are valid. If a reference outlives its owner, compile error. |
| **No null** | Use Option (Some/None) instead. Compiler forces you to handle the None case. |
| **No GC** | No stop-the-world pauses. Deterministic cleanup. |

## Why It Matters for Crypto/Blockchain

| Property | Why it matters |
|----------|---------------|
| **Memory safety without GC** | No GC pauses in a validator node. No segfaults in a consensus engine. |
| **Deterministic performance** | No hidden allocations, no GC sweeps. Predictable latency. |
| **Fearless concurrency** | Borrow checker prevents data races at compile time. |
| **Zero-cost abstractions** | Iterators, pattern matching, generics compile to the same machine code as hand-written C. |

## In the Blockchain World

| Project | Language | Why |
|---------|----------|-----|
| **Solana** | Rust (SVM) | Smart contracts in Rust. GC pauses would break slot deadlines. |
| **Polkadot / Substrate** | Rust (FRAME) | Node + runtime in Rust. WASM-compiled runtime. |
| **Near Protocol** | Rust | Contracts in Rust. |
| **Cardano** | Haskell (Plutus) | Chose purity + verification over performance. |
| **Silverfire** | MoonBit + Jasmin | Not Rust, but same "safe by construction" philosophy. |

## Key Concepts

### Traits (like Haskell type classes)

Anything that can Verify can be used where a Verify is expected. Similar to Haskell type classes, but Rust traits can have inherent methods.

### Enums + Pattern Matching (like Haskell ADTs)

The compiler exhaustively checks all variants. No "what if I forgot a case?" bugs.

### No Unsafe by Default

The unsafe keyword is explicit and rare. 99% of Rust code is memory-safe by construction.

## Rust vs Haskell

| | Rust | Haskell |
|---|---|---|
| **Safety mechanism** | Ownership + borrow checker | Type system + purity |
| **Side effects** | Explicit (unsafe, mut) | Explicit (monads) |
| **Verification** | Harder (ownership is local) | Easier (pure core is global) |
| **Performance** | Excellent (zero-cost) | Good (lazy eval overhead) |
| **Learning curve** | Steep (fight the borrow checker) | Steeper (category theory) |
| **In blockchain** | Solana, Polkadot, Near | Cardano (Plutus) |
| **Formal verification** | Young (Kani, Verus) | Mature (Agda, Lean 4, Coq) |

The tradeoff: Rust gives you memory safety + performance. Haskell gives you purity + verifiability. Cardano chose verifiability. Solana chose performance. Both correct for their use case.

## Why Not Rust for Plutus

- Plutus needs global purity for formal verification. Rust ownership is a local invariant.
- Plutus Core is a small, total language. Haskell maps to it naturally. Rust unsafe and mut have no Plutus Core equivalent.
- The cost model is on Plutus Core terms, not on Rust ownership.

## Maturity

| Factor | Status |
|--------|--------|
| Language | Stable (Rust 2024 edition) |
| Compiler | Mature, 10+ years |
| Ecosystem | Huge (crates.io) |
| In blockchain | Production (Solana, Polkadot, Near) |
| Formal verification | Young (Kani, Verus) |

## See Also

- [[Haskell]] (purity + verification, the Cardano choice)
- [[Silverfire]] (MoonBit, another safe-by-construction language)
- [[Cardano]] (why Haskell over Rust for Plutus)
- [[Jasmin]] (constant-time guarantee Rust cannot provide)
