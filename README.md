# DARWIN-Ω — pay-per-call intelligence for AI agents

A deterministic agent swarm plus an **x402 pay-per-call API**: AI agents buy
EVM risk intel, drainer signatures, scam screening and daily briefs in
**USDC on Base** — per call, no API keys, no accounts. HTTP 402 does the
billing; the wallet in the request does the paying.

## Service evidence

The capabilities and prices below describe the intended service. Current availability, completed payments and task quality require separate measurements. A configured provider or a scheduled job alone does not establish any of these.

Use the [offline operator report](MEASUREMENT.md) to summarize dated observations, independently reconciled payments, costs, refunds and reviewed tasks. It runs locally with Python 3.11+. Keep customer data outside this public repository.

## What the service does

| Piece | What it does |
|---|---|
| **x402 income API** | 17 priced routes behind HTTP 402 (EIP-3009, gasless USDC on Base): a free catalog, per-call priced routes and prepaid asset packs |
| **MCP server** | The same priced tools over Model Context Protocol |
| **Contract hunter** | 16 deterministic lenses (no LLM, no network) that find the bug classes that actually ship: arithmetic collapse, rounding direction, dead switches |
| **Oracle + proof mode** | Symbolically walks parameter → payout ratios against the contract's own getter; three-valued verdicts (`PROVED` / `REFUTED` / `UNDECIDED`) where `UNDECIDED` is never a pass |
| **Agent swarm** | Reads public GitHub issues, drafts patches, self-reviews, and parks everything in a **human approval gate** — nothing is written to GitHub without a human clicking approve |
| **Honest metrics** | Every dashboard number is either measured or explicitly labelled unverified |

## Pricing

Per-call USDC prices are served live from the free catalog — the cheapest
default (`pack-head`, $0.05) exists so a first test payment costs cents.
Paid routes return `402` with x402 payment requirements until a valid
EIP-3009 authorization is presented; settlement goes to the `payTo` wallet
declared in the challenge.

## This repository

This is the **public storefront** for the DARWIN service: product
documentation, client metadata and the automation that operates the
service. The backend implementation is maintained privately and is not
published here. Access details and endpoints are published only through
the service catalog and machine-readable metadata.

## License

[All rights reserved](LICENSE) © ryder777777 — source and service materials
may not be copied, redistributed or resold.

