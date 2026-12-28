# Pyth

> TL;DR: Pyth Network. Oracle protocol for real-time market data on-chain.

Decentralized oracle network. First oracle selected by the US Department of
Commerce to publish official federal data (GDP, CPI, PPI) on-chain.
Integrated into Cardano as a "Critical Integration" (Pentad, Dec 2025).

## What It Does

Pyth provides real-time market data (prices, volumes, macro data) to
blockchain smart contracts. Data comes from 100+ institutional publishers
(exchanges, market makers, trading firms) who sign updates on Pythnet.

| Property | Value |
|----------|-------|
| Update frequency | ~400ms (Pyth Lazer) |
| End-to-end latency | Sub-100ms |
| Publishers | 100+ institutional |
| Blockchains supported | 100+ |
| Model | Pull (contract fetches, not push) |

## US Government Connection

| Date | Event |
|------|-------|
| Sept 2025 | US Dept of Commerce began publishing GDP data via Pyth (first federal agency + oracle collaboration) |
| Jul 2026 | Commerce confirmed GDP publication across 9 blockchains. PYTH token surged 70%. |

Pyth and Chainlink are the exclusive oracles selected to verify and
distribute official US macroeconomic data on-chain. This is a data
distribution partnership, not a government project.

## Cardano Integration

| Date | Event |
|------|-------|
| Dec 11, 2025 | Hoskinson announced Pyth Lazer as Cardano's first Critical Integration (Pentad) |
| Dec 30, 2025 | Governance ratified (85% DRep support) |
| Mar 31, 2026 | Code-complete, targeting Q2 launch |
| Jun 17, 2026 | **Pyth Pro live on Cardano.** Free 1-year Pro API for all Cardano projects. |

Hoskinson: "Pyth now has access to the United States government's data as well,
and soon, every single person in the Cardano ecosystem."

## How It Works on Cardano (Pull Model)

1. Cardano smart contract needs a price
2. Fetches latest signed update from Pyth's off-chain service (Pythnet)
3. Submits it in a transaction with a 0-lovelace withdrawal from the Pyth withdraw script
4. On-chain validator cryptographically verifies the signature
5. Contract uses the verified price

The contract PULLS data. Pyth doesn't PUSH to the chain. This means:
- No oracle contract holding funds (no honeypot)
- No trust in the oracle's solvency
- The signature IS the verification. The data is just a payload.

## Pyth Lazer vs Pyth Pro

| | Pyth Lazer | Pyth Pro |
|---|---|---|
| **Latency** | Sub-100ms | ~400ms |
| **Cost** | Pay per update | Free (1-year Cardano promo) |
| **Use case** | HFT, DeFi, trading bots | General smart contracts |
| **On Cardano** | Live (Jun 2026) | Live (Jun 2026) |

## Pentad Context

The Pentad is Cardano's governance structure: IOG + Cardano Foundation +
EMURGO + Midnight Foundation + Intersect. Critical Integrations are
protocol-level features ratified by on-chain governance. Pyth is the first.

## Why It Matters

- **Institutional credibility:** US government data on-chain is a trust signal no other L1 has.
- **No bridge, no wrapped token:** The data is signed at the source, verified on-chain.
- **Connects to your vault:** Signature verification (ECDSA) ties to EllipticCurveMath.md. The pull model ties to Cardano's UTxO design.

## See Also

- [[Cardano]] (Pentad, Critical Integrations, governance)
- [[Ouroboros]] (consensus that validates Pyth signatures)
- [[EllipticCurveMath]] (ECDSA verification of oracle signatures)
- [[Midnight]] (Pentad member, privacy layer for oracle data)
- [[ICP]] (comparison: ICP has no equivalent government data partnership)
