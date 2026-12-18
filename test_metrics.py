import unittest
from metrics import summarize, timestamp

end = timestamp('2026-01-02T00:00:00Z')
base = dict(id='one', at='2026-01-01T00:00:00Z')
pay = dict(base, kind='payment', settled=True, micro_usdc=50000)


class Metrics(unittest.TestCase):
    def test_unknown(self):
        result = summarize([], end)
        for field in ('reported_net_micro_usdc','observed_probe_success','reviewed_task_pass'):
            self.assertIsNone(result[field])

    def test_cashflow(self):
        rows = [pay, pay, dict(pay,id='two',settled=False),
                dict(pay,kind='cost',micro_usdc=123), dict(pay,kind='refund',micro_usdc=1000)]
        result = summarize(rows, end)
        self.assertEqual(result['reported_net_micro_usdc'],48877)
        self.assertEqual(result['duplicate_rows'],1)

    def test_conflict(self):
        with self.assertRaises(ValueError):
            summarize([pay,dict(pay,micro_usdc=1)],end)

    def test_window(self):
        p = dict(base,kind='probe',ok=True)
        result = summarize([p,dict(p,id='b',ok=False),dict(p,id='c',at=end.isoformat()),
                            dict(p,kind='review')],end,1)
        self.assertEqual(result['observed_probe_success']['percent'],50)
        self.assertLess(result['reviewed_task_pass']['wilson_lower_95_pct'],30)

    def test_invalid(self):
        for row in [dict(pay,micro_usdc=-1),dict(pay,settled='false'),dict(pay,at='2026-01-01')]:
            with self.assertRaises(ValueError):
                summarize([row],end)


class ProductCashflow(unittest.TestCase):
    def test_order_and_missing_costs(self):
        from products import products
        rows = [pay, pay]
        for name, cost in [('a', 51000), ('b', 10000)]:
            for kind, amount in [('payment',50000),('refund',1000),('cost',cost)]:
                rows.append(dict(pay,product=name,id=name,kind=kind,micro_usdc=amount))
        result = products(rows,end)
        self.assertEqual([p['direct_net_micro_usdc'] for p in result['products']],
                         [39000,-2000,None])
        self.assertEqual(result['overall']['settled_payment_count'],3)

    def test_cannot_credit_same_receipt_twice(self):
        from products import products
        with self.assertRaises(ValueError):
            products([dict(pay,product='a'),dict(pay,product='b')],end)
