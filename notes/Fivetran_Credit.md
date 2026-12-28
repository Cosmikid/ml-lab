# Fivetran Credit & Outreach

> TL;DR: Fivetran credit / context layer documentation. Reference for the agents schema pattern used in Z3PO.

## What we did

Independently implemented the same pattern as Fivetran AGENTS.ROOT:
- Single self-documenting entry point (index.md)
- Gives agent semantic context before it searches
- No code copied, no repo forked, no library imported


## Comparison

| | Fivetran | Z3PO |
|---|---|---|
| Substrate | Structured schema (JSON/YAML) | Plain markdown table (index.md) |
| Discovery | Agent queries ROOT endpoint | list_notes() returns index.md content |
| Context | Entity/Concept/Edge definitions | Topic + outgoing wikilinks per note |
| Cost | API call to schema service | 0 (local file read, ~1000 tokens) |
| Hardware constraint | N/A (cloud) | 0.7 tok/s CPU, 18 GB RAM |


## Credit

- README Cross-References section links to Fivetran docs
- Agents_Schema.md documents the parallel
- Independent implementation, external parallel noted for reference

## Outreach (optional)

- Tweet/LinkedIn tagging @Fivetran: Built a local-first equivalent of your AGENTS.ROOT pattern on a 4B model at 0.7 tok/s on a Ryzen 6800U. Same idea, no cloud.
- Or just leave the README link. They find you, they see the credit.

## Key line

> Same pattern, different substrate. The fact that it works on a Ryzen 6800U at 0.7 tok/s is the point.

## Links

- [[Agents_Schema]]
- [[z3po-api]]
