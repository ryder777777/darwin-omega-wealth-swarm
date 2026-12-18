"""Offline DARWIN evidence summary. No uploads or network requests."""
import argparse
import json
import math
from datetime import datetime, timedelta, timezone
from pathlib import Path


def timestamp(value):
    t = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if t.tzinfo is None:
        raise ValueError("UTC offset required")
    return t.astimezone(timezone.utc)


def rate(values):
    n = len(values)
    if not n:
        return None
    k = sum(values)
    z = 1.96
    p = k / n
    lower = (p + z*z/(2*n) - z*math.sqrt((p*(1-p)+z*z/(4*n))/n))/(1+z*z/n)
    return dict(passed=k, samples=n, percent=round(100*p, 3),
                wilson_lower_95_pct=round(max(0, 100*lower), 3))


def summarize(rows, end, days=30):
    if not 1 <= days <= 365 or end.tzinfo is None:
        raise ValueError("Expected 1–365 days and a timezone")
    start = end - timedelta(days=days)
    seen = {}
    groups = {k: [] for k in ('probe', 'review', 'payment', 'refund', 'cost')}
    duplicates = 0
    for row in rows:
        kind, uid = row['kind'], row['id']
        if kind not in groups or not isinstance(uid, str) or not uid.strip():
            raise ValueError("Bad event type or ID")
        at = timestamp(row['at'])
        key = kind, uid
        if key in seen:
            if seen[key] != row:
                raise ValueError("Conflicting duplicate event")
            duplicates += 1
            continue
        seen[key] = row
        if not start <= at < end:
            continue
        if kind in ('probe', 'review'):
            if type(row['ok']) is not bool:
                raise ValueError("Expected boolean outcome")
            groups[kind].append(row['ok'])
        else:
            if type(row['micro_usdc']) is not int or row['micro_usdc'] < 0:
                raise ValueError("Expected non-negative integer micro-USDC")
            if type(row['settled']) is not bool:
                raise ValueError("Expected boolean settlement")
            if row['settled']:
                groups[kind].append(row['micro_usdc'])
    totals = {k: sum(groups[k]) if groups[k] else None for k in ('payment','refund','cost')}
    net = None
    if None not in totals.values():
        net = totals['payment'] - totals['refund'] - totals['cost']
    return dict(start_inclusive=start.isoformat(), end_exclusive=end.isoformat(),
                observed_probe_success=rate(groups['probe']),
                reviewed_task_pass=rate(groups['review']),
                reported_micro_usdc=totals, reported_net_micro_usdc=net,
                settled_payment_count=len(groups['payment']), duplicate_rows=duplicates,
                evidence='operator supplied, not independently verified')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', type=Path)
    parser.add_argument('--days', type=int, default=30)
    parser.add_argument('--end', type=timestamp)
    args = parser.parse_args()
    with args.file.open(encoding='utf8') as source:
        rows = (json.loads(line) for line in source if line.strip())
        print(json.dumps(summarize(rows, args.end or datetime.now(timezone.utc), args.days), indent=2))
