# Fivetran Credit & Outreach

## What we did

Independently implemented the same pattern as Fivetran AGENTS.ROOT:
- Single self-documenting entry point (index.md)
- Gives agent semantic context before it searches
- No code copied, no repo forked, no library imported


## Comparison

Fivetran: Substrate
Z3PO: Structured schema (JSON/YAML)
col2: Plain markdown table (index.md)
Fivetran: Discovery
Z3PO: Agent queries ROOT endpoint
col2: list_notes() returns index.md content
Fivetran: Context
Z3PO: Entity/Concept/Edge definitions
col2: Topic + outgoing wikilinks per note
Fivetran: Cost
Z3PO: API call to schema service
col2: 0 (local file read, ~1000 tokens)
Fivetran: Hardware constraint
Z3PO: N/A (cloud)
col2: 0.7 tok/s CPU, 18 GB RAM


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
