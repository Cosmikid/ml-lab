# Jasmin

Verified compiler from a high-level IR to **constant-time** assembly (x86-64, ARM).
Used by Silverfire (Hoskinson) and the original Ethereum Foundation secp256k1 implementation.

## The Problem It Solves

Hand-written constant-time assembly is where crypto bugs hide:
- A developer writes `if (secret > 10) { ... }` → timing leak
- A branch predictor optimizes based on secret data → side channel
- A memory access pattern depends on a key byte → cache-timing attack

Reviewing 500 lines of x86 assembly for constant-time safety is nearly impossible for humans. Jasmin eliminates the problem: **the compiler guarantees constant-time output. You write the IR; the proof covers the assembly.**

## How It Works

Jasmin IR (high-level, language-agnostic) → Constant-time transformation pass → Target-specific codegen (x86-64 / ARM) → Coq proof that output is constant-time → Machine code

Layer: IR
What: Simple SSA form with explicit memory layout. No branches on secret data allowed by construction.
Layer: Verification pass
What: Proves: no secret-dependent control flow, no secret-dependent memory access, constant-time scheduling
Layer: Codegen
What: Emits target assembly. The proof carries through to the final output.
Layer: Coq artifact
What: Machine-checkable proof. Anyone can re-verify without trusting the compiler.

## Key Design Choices

- **No secret-dependent branches:** The IR has no if/else on secret values. Selection is done via select instructions (constant-time mux).
- **Explicit memory layout:** Every byte's address is a public expression. The verifier checks that no address depends on secret data.
- **Provable, not testable:** You can't test constant-time by running the code 10,000 times. You prove it. The Coq artifact is the proof.
- **Dual-target:** Same IR compiles to x86-64 and ARM with separate proofs per target.

## Relationship to Silverfire

Component: Silverfire (MoonBit)
Role: High-level API: sign this message with this key
Component: Jasmin IR
Role: Low-level: field arithmetic, scalar multiplication, point operations
Component: Coq
Role: Proves Jasmin output is constant-time + correct
Component: MoonBit frontend
Role: Memory-safe wrapper around the Jasmin-compiled backend

Silverfire doesn't write assembly. It writes Jasmin IR. Jasmin produces the assembly. Coq proves the assembly is safe.

## Relationship to Other Projects

Project: libsecp256k1 (Ethereum/Bitcoin)
Uses Jasmin?: Yes (original)
Why: ECDSA sign/verify
Project: Silverfire (Hoskinson)
Uses Jasmin?: Yes (v2026.09.0)
Why: Dual-curve ECDSA
Project: Zcash (Orchard)
Uses Jasmin?: No (uses own)
Why: Halo2 proving
Project: Midnight (Cardano)
Uses Jasmin?: No (uses Halo2)
Why: ZK circuits, not raw ECDSA

## Concepts Z3PO Should Know

- **Constant-time = same CPU cycles for all inputs.** A constant-time 200-cycle operation beats a non-constant-time 50-cycle one for crypto.
- **Proof vs test:** A test checks one input. A proof checks all inputs. For security, all is the only acceptable bar.
- **IR as trust boundary:** You trust the IR spec (small, auditable). You don't trust the codegen (large, complex) — the proof covers it.
- **Why not just use a safe language?** Rust/Python/MoonBit are memory-safe but NOT constant-time. A Rust if x > 5 where x is a secret is still a timing leak. Jasmin is the only layer that guarantees the timing property.

## Maturity

Factor: Version
Status: v2026.09.0
Factor: Targets
Status: x86-64, ARM
Factor: Verification
Status: Coq (machine-checkable)
Factor: Production use
Status: libsecp256k1, Silverfire
Factor: Independent audit
Status: Yes (Ethereum Foundation)

## See Also

- [[Silverfire]] (Hoskinson's ECDSA, uses Jasmin as backend)
- [[Cardano]] (Plutus uses Lean 4 instead — different verification stack)
- [[Haskell]] (same philosophy: prove properties, don't test)
