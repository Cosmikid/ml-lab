# Post-Quantum Cardano

> TL;DR: Post-quantum cryptography on Cardano. Lattice-based signatures. Resistant to Shors algorithm.

Hoskinson's migration roadmap (Dec 3, 2026). How Cardano moves to
post-quantum signatures while preserving existing transaction history.

## The Problem

Quantum computers (Shor's algorithm) break ECDSA. secp256k1 and P-256
are both vulnerable. Cardano needs to migrate to post-quantum signatures
WITHOUT invalidating the ~132,000 existing Plutus scripts or the entire
blockchain history.

## The Approach: "Verify Old, Sign New"

| Phase | What happens |
|-------|-------------|
| **Current** | All signatures verified with ECDSA (secp256k1) |
| **Transition** | Nodes verify OLD blocks with ECDSA, NEW blocks with post-quantum signatures. Both coexist. |
| **Cutoff** | After a governance-defined date, only post-quantum signatures are accepted for new authorizations. |
| **History** | Old blocks remain verifiable under their original rules. Hashes anchor the chain. |

Key insight: you don't re-sign history. You just stop accepting old-style
signatures for NEW operations. The chain is a log — each entry is verified
under the rules in place when it was created.

## NIST Post-Quantum Standards

| Standard | Type | Used for |
|----------|------|----------|
| **ML-DSA** (FIPS 204) | Lattice-based (Module-LWE) | Digital signatures |
| **SLH-DSA** (FIPS 205) | Hash-based (SPHINCS+) | Digital signatures (larger, more conservative) |
| **ML-KEM** (FIPS 203) | Lattice-based (Module-LWE) | Key encapsulation (encryption) |

Cardano will likely use ML-DSA for speed (smaller signatures, faster verification)
and SLH-DSA as a fallback for maximum conservative security.

## CIP-0206 (Nov 1, 2026)

Submitted by Quantova. Adds two built-in verification functions to Plutus:

| Builtin | Verifies |
|---------|----------|
| `verifyMLDSA` | ML-DSA signatures |
| `verifySLHDSA` | SLH-DSA signatures |

This means Plutus contracts can natively verify post-quantum signatures
on-chain. No FFI, no external oracle. The verification is a Plutus Core builtin
with a defined cost in the cost model.

## Transition Mechanics

| Component | Migration path |
|-----------|---------------|
| **Wallets** | Can switch when ready. During transition, wallet sends both ECDSA + post-quantum signature. |
| **Smart contracts** | Can switch when ready. CIP-0206 lets them verify new-style signatures. |
| **Stake keys** | KES already rotates keys. Post-quantum KES is a drop-in extension. |
| **VRF** | Ouroboros VRF needs a post-quantum replacement (lattice-based VRF). Research in progress. |
| **Node software** | Must support BOTH verification paths during transition. |

## Why This Matters for Z3PO

- Connects to [[EllipticCurveMath]] (ECDLP is what quantum breaks)
- Connects to [[Silverfire]] (ECDSA is what Silverfire implements — post-quantum is the next step)
- Connects to [[Cardano]] (CIP-0206 extends Plutus)
- Connects to [[Jasmin]] (constant-time verification of new signature types)

## NSA Connection

Hoskinson's Dec 3 talk referenced an NSA statement on cryptography.
The NSA has been pushing post-quantum migration for US government systems
since 2023 (NIST finalization). Cardano aligning with NIST FIPS standards
is both a security upgrade and a compliance signal.

## See Also

- [[EllipticCurveMath]] (what quantum breaks: ECDLP)
- [[Silverfire]] (current ECDSA implementation, pre-quantum)
- [[Cardano]] (CIP-0206, Plutus extensions)
- [[Jasmin]] (constant-time for new signature types)
- [[Midnight]] (ZK proofs as an alternative post-quantum path)
