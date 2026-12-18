# Operator report

Use Python 3.11+ on a trusted machine. Keep all real event files outside the checkout. No network calls, credentials or dependencies are needed.

    python -m unittest test_metrics
    python metrics.py /private/events.jsonl --days 30 --end 2026-01-31T00:00:00Z

Without --end the window ends now. Supply one JSON object per line. These are synthetic examples.

    {"kind":"probe","id":"minute-01","at":"2026-01-05T12:00:00Z","ok":true}
    {"kind":"review","id":"case-001","at":"2026-01-05T12:00:00Z","ok":false}
    {"kind":"payment","id":"tx-demo:0","at":"2026-01-05T12:00:00Z","settled":true,"micro_usdc":50000}
    {"kind":"refund","id":"refund-demo:1","at":"2026-01-06T12:00:00Z","settled":true,"micro_usdc":10000}
    {"kind":"cost","id":"invoice-demo","at":"2026-01-06T12:00:00Z","settled":true,"micro_usdc":5000}

Expected net is 35000 micro-USDC. Null means evidence is missing. Conflicting rows with the same kind and ID stop the report. Keep inputs immutable and export final outcomes.

## How to collect evidence

- Availability. Probe the free catalog at a fixed interval from outside the service. Require HTTP success, valid JSON and the expected product fields. Include timeouts as failures. Report missed probes separately. A sampled success rate cannot establish continuous uptime.
- Quality. Freeze a representative set before changing a model. Include simple requests, missing information, multilingual tasks and abstention cases. Grade each first response blind against a fixed rubric covering factual correctness, task completion and unsupported claims. Set ok only when all three pass. Compare runs on identical cases in separate files. Inspect sample size and the Wilson lower bound, which assumes independent observations.
- Revenue. Reconcile final receipts against the intended network, token and recipient independently before import. Use a canonical transaction hash and event index as ID. Exclude internal transfers, quotes, retries and unpaid requests. Record refunds separately. Include all operating costs in the same unit. Supply an explicit settled zero total only after reconciling an empty category. Net is cash flow for the supplied rows. It cannot prove completeness or profitability.
- Review failures before expanding traffic. Track missing intervals, reviewer disagreement and unmatched receipts outside this aggregate. Never publish raw customer, wallet or request records.

## Which products cover their direct costs?

Add a stable service name as the optional product field on payment, refund and cost rows. Run locally with Python 3.11 or later.

    python products.py /private/events.jsonl --days 30

The report ranks products by reported receipts minus refunds and attributed costs. Products missing any category sort last with null net. Shared expenses without a product appear in the unallocated group and still count in the overall report. Never interpret a positive product result as overall profit without allocating overhead. Do not remove an item just because it has few observations. Check delivery failures and refund reasons first.
