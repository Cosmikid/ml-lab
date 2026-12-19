# Pyth

Decentralized oracle network. First oracle selected by the US Department of
Commerce to publish official federal data (GDP, CPI, PPI) on-chain.
Integrated into Cardano as a "Critical Integration" (Pentad, Dec 2025).

## What It Does

Pyth provides real-time market data (prices, volumes, macro data) to
blockchain smart contracts. Data comes from 100+ institutional publishers
(exchanges, market makers, trading firms) who sign updates on Pythnet.

Property: Update frequency
Value: ~400ms (Pyth Lazer)
Property: End-to-end latency
Value: Sub-100ms
Property: Publishers
Value: 100+ institutional
Property: Blockchains supported
Value: 100+
Property: Model
Value: Pull (contract fetches, not push)

## US Government Connection

Date: Sept 2025
Event: US Dept of Commerce began publishing GDP data via Pyth (first federal agency + oracle collaboration)
Date: Jul 2026
Event: Commerce confirmed GDP publication across 9 blockchains. PYTH token surged 70%.

Pyth and Chainlink are the exclusive oracles selected to verify and
distribute official US macroeconomic data on-chain. This is a data
distribution partnership, not a government project.

## Cardano Integration

Date: Dec 11, 2025
Event: Hoskinson announced Pyth Lazer as Cardano's first Critical Integration (Pentad)
Date: Dec 30, 2025
Event: Governance ratified (85% DRep support)
Date: Mar 31, 2026
Event: Code-complete, targeting Q2 launch
Date: Jun 17, 2026
Event: **Pyth Pro live on Cardano.** Free 1-year Pro API for all Cardano projects.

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

Pyth Lazer: **Latency**
Pyth Pro: Sub-100ms
col2: ~400ms
Pyth Lazer: **Cost**
Pyth Pro: Pay per update
col2: Free (1-year Cardano promo)
Pyth Lazer: **Use case**
Pyth Pro: HFT, DeFi, trading bots
col2: General smart contracts
Pyth Lazer: **On Cardano**
Pyth Pro: Live (Jun 2026)
col2: Live (Jun 2026)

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
