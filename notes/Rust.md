# Rust

Memory-safe, statically typed, compiled language. No garbage collector.
First stable release 2015. Dominant in Solana, Polkadot/Substrate, and systems programming.

## The Core Idea: Ownership

Every value has exactly **one owner**. When the owner goes out of scope, the value is freed. No GC, no manual free, no double-free, no use-after-free. The compiler enforces this at compile time.

Concept: **Ownership**
What it means: Each value has one owner. Owner drops, value freed.
Concept: **Borrowing**
What it means: Borrow a reference (read-only or read-write). Cannot have a mutable borrow and any other borrow at the same time.
Concept: **Lifetimes**
What it means: Compiler tracks how long references are valid. If a reference outlives its owner, compile error.
Concept: **No null**
What it means: Use Option (Some/None) instead. Compiler forces you to handle the None case.
Concept: **No GC**
What it means: No stop-the-world pauses. Deterministic cleanup.

## Why It Matters for Crypto/Blockchain

Property: **Memory safety without GC**
Why it matters: No GC pauses in a validator node. No segfaults in a consensus engine.
Property: **Deterministic performance**
Why it matters: No hidden allocations, no GC sweeps. Predictable latency.
Property: **Fearless concurrency**
Why it matters: Borrow checker prevents data races at compile time.
Property: **Zero-cost abstractions**
Why it matters: Iterators, pattern matching, generics compile to the same machine code as hand-written C.

## In the Blockchain World

Project: **Solana**
Language: Rust (SVM)
Why: Smart contracts in Rust. GC pauses would break slot deadlines.
Project: **Polkadot / Substrate**
Language: Rust (FRAME)
Why: Node + runtime in Rust. WASM-compiled runtime.
Project: **Near Protocol**
Language: Rust
Why: Contracts in Rust.
Project: **Cardano**
Language: Haskell (Plutus)
Why: Chose purity + verification over performance.
Project: **Silverfire**
Language: MoonBit + Jasmin
Why: Not Rust, but same "safe by construction" philosophy.

## Key Concepts

### Traits (like Haskell type classes)

Anything that can Verify can be used where a Verify is expected. Similar to Haskell type classes, but Rust traits can have inherent methods.

### Enums + Pattern Matching (like Haskell ADTs)

The compiler exhaustively checks all variants. No "what if I forgot a case?" bugs.

### No Unsafe by Default

The unsafe keyword is explicit and rare. 99% of Rust code is memory-safe by construction.

## Rust vs Haskell

Rust: **Safety mechanism**
Haskell: Ownership + borrow checker
col2: Type system + purity
Rust: **Side effects**
Haskell: Explicit (unsafe, mut)
col2: Explicit (monads)
Rust: **Verification**
Haskell: Harder (ownership is local)
col2: Easier (pure core is global)
Rust: **Performance**
Haskell: Excellent (zero-cost)
col2: Good (lazy eval overhead)
Rust: **Learning curve**
Haskell: Steep (fight the borrow checker)
col2: Steeper (category theory)
Rust: **In blockchain**
Haskell: Solana, Polkadot, Near
col2: Cardano (Plutus)
Rust: **Formal verification**
Haskell: Young (Kani, Verus)
col2: Mature (Agda, Lean 4, Coq)

The tradeoff: Rust gives you memory safety + performance. Haskell gives you purity + verifiability. Cardano chose verifiability. Solana chose performance. Both correct for their use case.

## Why Not Rust for Plutus

- Plutus needs global purity for formal verification. Rust ownership is a local invariant.
- Plutus Core is a small, total language. Haskell maps to it naturally. Rust unsafe and mut have no Plutus Core equivalent.
- The cost model is on Plutus Core terms, not on Rust ownership.

## Maturity

Factor: Language
Status: Stable (Rust 2024 edition)
Factor: Compiler
Status: Mature, 10+ years
Factor: Ecosystem
Status: Huge (crates.io)
Factor: In blockchain
Status: Production (Solana, Polkadot, Near)
Factor: Formal verification
Status: Young (Kani, Verus)

## See Also

- [[Haskell]] (purity + verification, the Cardano choice)
- [[Silverfire]] (MoonBit, another safe-by-construction language)
- [[Cardano]] (why Haskell over Rust for Plutus)
- [[Jasmin]] (constant-time guarantee Rust cannot provide)
