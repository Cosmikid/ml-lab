# Haskell

Purely functional, lazily evaluated, strongly statically typed language.
First released 1990. Used in Cardano's smart contract toolchain (Plutarch, Plutus Tx/Plinth).

## Why Cardano Chose Haskell

Property: **Referential transparency**
Why it matters for smart contracts: Same input → same output, always. No hidden state. Makes formal verification tractable.
Property: **Strong type system**
Why it matters for smart contracts: Catches entire classes of bugs at compile time. A type-correct Plutus program cannot segfault, divide by zero, or access undefined variables.
Property: **No side effects (in the pure core)**
Why it matters for smart contracts: The only way to interact with the outside world is through explicitly typed interfaces. The validator logic is pure — easy to prove properties about.
Property: **Lazy evaluation**
Why it matters for smart contracts: Expresses infinite data structures and composes computations without forcing intermediate results. Useful for stream processing in contract logic.
Property: **Pattern matching + algebraic data types**
Why it matters for smart contracts: Model ledger states, transaction shapes, and protocol messages as types. The compiler exhaustively checks all cases.

## Key Concepts

### Algebraic Data Types (ADTs)

A transaction is a *type*, not a struct. The compiler knows every field, every variant. No "undefined" field access.

### Monads

Not "objects" or "containers" — a monad is a **structure for sequencing computations with context**.

Monad: `Maybe`
Context it threads: "this might fail"
Monad: `IO`
Context it threads: "this touches the outside world"
Monad: `Reader r`
Context it threads: "this reads from a shared config"
Monad: `State s`
Context it threads: "this threads a mutable state"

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

Haskell: Paradigm
Rust: Pure functional
Python: Ownership + functional
col3: Imperative + OOP
Haskell: Type system
Rust: Strong, parametric
Python: Strong, ownership-based
col3: Dynamic
Haskell: Side effects
Rust: Explicit (monads)
Python: Explicit (unsafe)
col3: Anywhere
Haskell: Verification
Rust: Tractable (pure core)
Python: Harder (ownership)
col3: Nearly impossible
Haskell: Learning curve
Rust: Steep
Python: Moderate
col3: Low
Haskell: Use in Cardano
Rust: **Primary** (Plutarch)
Python: Not used
col3: Not used

## Maturity

Factor: Language
Status: Stable (Haskell 2023 report)
Factor: Compiler (GHC)
Status: Mature, 30+ years
Factor: Ecosystem
Status: Large (Hackage, 10,000+ packages)
Factor: In Cardano
Status: Production (Plutus V1–V3)
Factor: Alternative
Status: Aiken (purpose-built, compiles to same UPLC)

## See Also

- [[Cardano]] (Plutus, Plutarch, UTxO)
- [[Midnight]] (Compact uses TypeScript instead — different tradeoff)
- [[Silverfire]] (MoonBit — another "safe by construction" language)
- [[PyTorch]] (same pattern: type-safe frontend, optimized backend)
EOF   
