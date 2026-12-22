# DARWIN-Ω — pay-per-call intelligence for AI agents

A deterministic agent swarm plus an **x402 pay-per-call API**: AI agents buy
EVM risk intel, drainer signatures, scam screening and daily briefs in
**USDC on Base** — per call, no API keys, no accounts. HTTP 402 does the
billing; the wallet in the request does the paying.

[![Listed on PaidMCP](https://paidmcp.dev/badge/darwin-income.svg)](https://paidmcp.dev/mcp/darwin-income)
[![Glama](https://glama.ai/mcp/servers/io.github.ryder777777/darwin-income-mcp/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.ryder777777/darwin-income-mcp) — listed on [Glama](https://glama.ai/mcp/connectors/io.github.ryder777777/darwin-income-mcp): browse tools, check the quality score, or test the server online in the [MCP Inspector](https://glama.ai/mcp/inspector).

## Quickstart (MCP client)

DARWIN Income is a remote **streamable-HTTP** MCP server — no local install,
no API key and no DARWIN account:

- Endpoint: `https://darwin-omega-wealth-swarm-jfzg.onrender.com/income/mcp`
- Registry name: `io.github.ryder777777/darwin-income-mcp` (see `server.json`, v1.0.2)
- Billing: pay-per-call in **USDC on Base** via x402. The exact amount, asset
  and payee wallet are returned in each payment challenge — always check them
  before signing.

### 1. Configure a supported MCP client

Add this remote server to your client's MCP configuration (option names vary
slightly by client; the URL is canonical):

```json
{
  "mcpServers": {
    "darwin-income": {
      "type": "http",
      "url": "https://darwin-omega-wealth-swarm-jfzg.onrender.com/income/mcp"
    }
  }
}
```

### 2. Discover tools and prices (free)

`initialize` and `tools/list` are free:

```sh
curl -s https://darwin-omega-wealth-swarm-jfzg.onrender.com/income/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}'
```

The live `tools/list` currently returns **17 tools** (for example
`risk-digest`, `scamcheck-text`, `pack-head`, `full-pack`, `scope-intel`).
Each tool description states its price. The free HTTP catalog at
`GET /income/services` also lists prices and the payee wallet.

### 3. Make a first call

Discovery is free. A priced tool is charged only after payment succeeds.
Calling it without payment first returns the x402 terms — no tool runs and
nothing is charged:

```sh
curl -s https://darwin-omega-wealth-swarm-jfzg.onrender.com/income/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"scamcheck-text","arguments":{"text":"Connect your wallet now to claim your airdrop"}}}'
```

Sample response (abridged):

```json
{"jsonrpc":"2.0","id":2,"result":{"content":[{"type":"text","text":"{\"x402Version\": 1, \"error\": \"payment required\", \"accepts\": [{\"scheme\": \"exact\", \"network\": \"base\", \"resource\": \"mcp://darwin-income/scamcheck-text\", \"maxAmountRequired\": \"100000\", \"asset\": \"0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913\", \"payTo\": \"0xdf84a9763146e6d6f61f5E34F53baDD8c9392537\", \"maxTimeoutSeconds\": 300}]}`}"}]}}
```

`100000` is the amount in USDC's smallest unit at 6 decimals, i.e. **0.10 USDC**
for `scamcheck-text`. To complete the call, an x402-aware client signs the
EIP-3009 payment for exactly that amount/payee and repeats the same
`tools/call`; the server verifies settlement before returning the result.

### Wallet requirements and charging

- You need a **Base wallet holding USDC** for the exact challenged amount.
  Payment is a signed EIP-3009 authorization — **never send wallet secrets
  or private keys** to this server or any client claiming to represent it.
- **Charged only on a successful paid call.** `initialize`, `tools/list`
  and the catalog are free; an unpaid priced call executes nothing.
- The payment challenge is authoritative: verify `network`, `asset`,
  `payTo` and `maxAmountRequired` before approving. Keep the payment
  receipt returned with a successful call.
- Remove personal data from any text before sending it to screening tools.

## Start with a free quote

[Browse products](https://darwin-omega-wealth-swarm-jfzg.onrender.com/income/landing) · [Read the free catalog](https://darwin-omega-wealth-swarm-jfzg.onrender.com/income/services) · [MCP connection settings](server.json)

| Goal | First step | What to expect |
|---|---|---|
| Check a suspicious message | Look for `scamcheck-text` | Pattern matches for one message. Remove personal data before submitting. |
| Evaluate a weekly dataset | Look for `pack-head` | The pack date, sources and category counts. Full records are separate. |
| Integrate an agent | Read the JSON catalog, then use MCP `tools/list` | Discover current options before budgeting for requests. |

The links use the host advertised in server.json. Availability can change. Check the current catalog and payment challenge before approving any purchase. Never send wallet secrets.

## Service evidence

The capabilities and prices below describe the intended service. Current availability, completed payments and task quality require separate measurements. A configured provider or a scheduled job alone does not establish any of these.

Use the [offline operator report](MEASUREMENT.md) to summarize dated observations, independently reconciled payments, costs, refunds and reviewed tasks. It runs locally with Python 3.11+. Keep customer data outside this public repository.

## What the service does

| Piece | What it does |
|---|---|
| **x402 income API** | Catalog-listed routes behind HTTP 402 (EIP-3009, gasless USDC on Base): a free catalog, per-call priced routes and prepaid asset packs |
| **MCP server** | The same priced tools over Model Context Protocol |
| **Contract hunter** | 16 deterministic lenses (no LLM, no network) that find the bug classes that actually ship: arithmetic collapse, rounding direction, dead switches |
| **Oracle + proof mode** | Symbolically walks parameter → payout ratios against the contract's own getter; three-valued verdicts (`PROVED` / `REFUTED` / `UNDECIDED`) where `UNDECIDED` is never a pass |
| **Agent swarm** | Reads public GitHub issues, drafts patches, self-reviews, and parks everything in a **human approval gate** — nothing is written to GitHub without a human clicking approve |
| **Honest metrics** | Every dashboard number is either measured or explicitly labelled unverified |

## Pricing

The free catalog shows prices per request. For example, if a service quotes 0.05 USDC, 100 identical calls would cost 5 USDC before any fees. This example is not a current quote. A 402 response requests authorization. It does not confirm payment or delivery.

## Check batch results offline

Compare redacted examples before delivery. With Python 3.10+ from the repository root, run

```sh
echo '[{"expected":{"count":2},"actual":{"count":2.0}}]' | python quality/check_results.py
python -m unittest discover -s quality -p test_results.py
```

Pass an array of 1–1,000 pairs with exactly the keys `expected` and `actual` (1 MB maximum). The report contains only the count and one-based failing row numbers. Exit codes are 0 for match, 1 for mismatch and 2 for invalid input. Object order is ignored. Array order matters. Numeric comparison uses Python numeric equality, so 2 and 2.0 match but true and 1 differ. Use strings for exact monetary decimals. The tool makes no network calls and never initiates checkout.

## This repository

This is the **public storefront** for the DARWIN service: product
documentation, client metadata and the automation that operates the
service. The backend implementation is maintained privately and is not
published here. Use the catalog for current product details.

## License

[All rights reserved](LICENSE) © ryder777777 — source and service materials
may not be copied, redistributed or resold.
