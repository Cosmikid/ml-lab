# Haskell

> TL;DR: Haskell study notes. Purely functional programming. Immutability and type-driven design.

Purely functional, lazily evaluated, strongly statically typed language.
First released 1990. Used in Cardano's smart contract toolchain (Plutarch, Plutus Tx/Plinth).

## Why Cardano Chose Haskell

| Property | Why it matters for smart contracts |
|----------|-----------------------------------|
| **Referential transparency** | Same input → same output, always. No hidden state. Makes formal verification tractable. |
| **Strong type system** | Catches entire classes of bugs at compile time. A type-correct Plutus program cannot segfault, divide by zero, or access undefined variables. |
| **No side effects (in the pure core)** | The only way to interact with the outside world is through explicitly typed interfaces. The validator logic is pure — easy to prove properties about. |
| **Lazy evaluation** | Expresses infinite data structures and composes computations without forcing intermediate results. Useful for stream processing in contract logic. |
| **Pattern matching + algebraic data types** | Model ledger states, transaction shapes, and protocol messages as types. The compiler exhaustively checks all cases. |

## Key Concepts

### Algebraic Data Types (ADTs)

A transaction is a *type*, not a struct. The compiler knows every field, every variant. No "undefined" field access.

### Monads

Not "objects" or "containers" — a monad is a **structure for sequencing computations with context**.

| Monad | Context it threads |
|-------|-------------------|
| `Maybe` | "this might fail" |
| `IO` | "this touches the outside world" |
| `Reader r` | "this reads from a shared config" |
| `State s` | "this threads a mutable state" |

In Plutus: the validator runs in a `PlutusValue` monad — it can read the transaction, the UTxO set, the chain state, but *cannot* write to anything. The type system enforces the boundary.

### Type Classes

Ad-hoc polymorphism. "Anything that can be `Eq` can be compared." "Anything that can be `Show` can be printed."

In Plutus: `PlutusType` class defines how a Haskell type maps to a Plutus Core type. Add the class instance, and your custom data type becomes on-chain-serializable.

### Lazy Evaluation

Expressions are not evaluated until their value is *needed*. For smart contracts: you can express "all UTxOs matching this predicate" as a lazy filter over the entire ledger, and only the matching ones get forced during validation.

### No Null, No Exceptions (in the pure core)

- No `null` / `undefined`. Use `Maybe a` (explicit "might not exist").
- No `throw` / `try-catch` in pure code. Use `Either Error a` (explicit "might fail").

Every failure mode is in the type signature. The compiler forces you to handle it.

## Haskell → Plutus Pipeline

Haskell (Plutarch) → Plutus Core (UPLC) → Cost model check → On-chain execution (CEK machine)

Plutarch is an **Embedded Domain-Specific Language (EDSL)**: you write Haskell, but the compiler generates Plutus Core, not x86. The "Haskell program" never runs as a program — it's a *description* of a Plutus Core term.

## Comparison to Other Languages

| | Haskell | Rust | Python |
|---|---|---|---|
| Paradigm | Pure functional | Ownership + functional | Imperative + OOP |
| Type system | Strong, parametric | Strong, ownership-based | Dynamic |
| Side effects | Explicit (monads) | Explicit (unsafe) | Anywhere |
| Verification | Tractable (pure core) | Harder (ownership) | Nearly impossible |
| Learning curve | Steep | Moderate | Low |
| Use in Cardano | **Primary** (Plutarch) | Not used | Not used |

## Maturity

| Factor | Status |
|--------|--------|
| Language | Stable (Haskell 2023 report) |
| Compiler (GHC) | Mature, 30+ years |
| Ecosystem | Large (Hackage, 10,000+ packages) |
| In Cardano | Production (Plutus V1–V3) |
| Alternative | Aiken (purpose-built, compiles to same UPLC) |

## See Also

- [[Cardano]] (Plutus, Plutarch, UTxO)
- [[Midnight]] (Compact uses TypeScript instead — different tradeoff)
- [[Silverfire]] (MoonBit — another "safe by construction" language)
- [[PyTorch]] (same pattern: type-safe frontend, optimized backend)
EOF   
