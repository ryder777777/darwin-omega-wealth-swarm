"""Per-product cash flow using the same event format as metrics.py."""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from metrics import summarize, timestamp


def products(rows, end, days=30):
    rows = list(rows)
    overall = summarize(rows, end, days)
    groups = {}
    for event in rows:
        if event['kind'] not in ('payment', 'refund', 'cost'):
            continue
        if not timestamp(overall['start_inclusive']) <= timestamp(event['at']) < end:
            continue
        name = event.get('product', '(unallocated)')
        if not isinstance(name, str) or not name.strip():
            raise ValueError('Invalid product name')
        groups.setdefault(name, []).append(event)
    items = []
    for name, events in groups.items():
        report = summarize(events, end, days)
        totals = report['reported_micro_usdc']
        net = report['reported_net_micro_usdc']
        items.append(dict(product=name, payments=report['settled_payment_count'],
                          micro_usdc=totals, direct_net_micro_usdc=net))
    items.sort(key=lambda item: (item['direct_net_micro_usdc'] is None,
                                 -(item['direct_net_micro_usdc'] or 0), item['product']))
    return dict(overall=overall, products=items)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', type=Path)
    parser.add_argument('--days', type=int, default=30)
    parser.add_argument('--end', type=timestamp)
    args = parser.parse_args()
    with args.file.open(encoding='utf8') as source:
        print(json.dumps(products((json.loads(line) for line in source if line.strip()),
                                  args.end or datetime.now(timezone.utc), args.days), indent=2))
