# Elliptic Curve Math

> TL;DR: Elliptic curve math foundations. Points on a curve form a group. Basis for post-quantum and classical cryptography.

The math behind secp256k1, P-256, and every ECDSA signature you've ever verified.
Without this, "sign with a private key" is a magic spell. With this, it's arithmetic.

## What an Elliptic Curve Actually Is

An elliptic curve is a set of points (x, y) that satisfy a specific equation, plus one special point called the "point at infinity" (identity element).

| Curve | Equation | Used by |
|-------|----------|---------|
| **secp256k1** | y² = x³ + 7 | Bitcoin, Ethereum, Silverfire |
| **P-256** | y² = x³ - 3x + b | TLS, NIST, government |

Both are 256-bit: x and y are integers in the range [0, p-1] where p is a ~256-bit prime. The curve lives in a finite field (integers mod p), not the real numbers.

## The Group Law (Point Addition)

Given two points P and Q on the curve, you can compute a third point R = P + Q. This makes the curve a group.

For P = (x1, y1) and Q = (x2, y2), P not equal Q:

lambda = (y2 - y1) / (x2 - x1) mod p
x3 = lambda² - x1 - x2 mod p
y3 = lambda(x1 - x3) - y1 mod p

For doubling (P = Q):

lambda = (3x1² + a) / (2y1) mod p

The "/" is modular inverse (multiply by the multiplicative inverse mod p). No actual division.

## Scalar Multiplication (The One-Way Function)

Given a point G (the generator) and an integer k:

k x G = G + G + G + ... + G (k times)

| Direction | Difficulty |
|-----------|-----------|
| Given k and G, compute k x G | Easy. ~256 point doublings. ~microseconds. |
| Given k x G and G, find k | Hard. No known algorithm better than brute force (~2^128 ops). This is the ECDLP. |

That asymmetry is the entire security foundation. Your private key is k. Your public key is k x G. Anyone can compute your public key from your private key. Nobody can reverse it.

## Why ECDSA Works

| Step | Math |
|------|------|
| **Key gen** | Pick random k (private). Compute K = k x G (public). |
| **Sign** | Pick random nonce r. Compute R = r x G. Compute s = r⁻¹(hash + k x R.x) mod n. Signature = (R.x, s). |
| **Verify** | Given message, signature (R.x, s), public key K. Compute u1 = hash x s⁻¹, u2 = R.x x s⁻¹. Compute U = u1 x G + u2 x K. Check U.x = R.x. |

If the signature is valid, U lands on x-coordinate R.x. If forged, U lands somewhere random (probability ~2⁻²⁵⁶ of false positive).

## Why secp256k1 Specifically

| Property | secp256k1 | P-256 |
|----------|-----------|-------|
| Equation | y² = x³ + 7 (a=0, b=7) | y² = x³ - 3x + b |
| Why chosen | a=0 simplifies arithmetic (one less multiply per point op) | Random curve (NIST chose to prevent hidden structure) |
| Used by | Bitcoin, Ethereum, Silverfire | TLS, SSH, government (NSA) |

The a=0 trick: In the doubling formula, lambda = (3x² + a) / (2y). If a=0, that is 3x² / (2y) — one less field addition. Over millions of signatures, that is measurable.

## Constant-Time Connection

Scalar multiplication is where timing attacks live:

| Attack | How |
|--------|-----|
| Naive double-and-add | If you branch on each bit of k, execution time depends on k's bits. Attacker recovers k bit by bit. |
| Constant-time fix | Use double-and-add-always (compute both add and no-add, select the result). Same operations regardless of k. |
| Jasmin's role | The IR has no secret-dependent branches. The compiler guarantees the scalar mult is constant-time. |

This is why "just use Rust" doesn't work for the hot path: Rust's if k.bit(i) compiles to a branch. The compiler cannot know that k is secret. Jasmin's type system does know.

## Key Numbers

| Value | Size |
|-------|------|
| Field prime p | 256 bits |
| Curve order n | 256 bits |
| Private key k | 256 bits (32 bytes) |
| Public key K | 512 bits (64 bytes) or 33 bytes compressed |
| ECDSA signature (r, s) | 512 bits (64 bytes) |
| Security level | ~128 bits (ECDLP via Pollard's rho) |

## See Also

- [[Silverfire]] (dual-curve ECDSA, uses this math)
- [[Jasmin]] (constant-time scalar multiplication)
- [[Cardano]] (BLS12-381 for ZK, different curve family)
- [[Rust]] (memory-safe but not constant-time)
