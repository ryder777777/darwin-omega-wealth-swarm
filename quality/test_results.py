import unittest
from quality.check_results import compare


class CheckResults(unittest.TestCase):
    def test_equivalent(self):
        self.assertEqual(compare('[{"expected":{"n":1},"actual":{"n":1.0}}]')["failed_rows"],[])

    def test_strict(self):
        value=compare('[{"expected":[1],"actual":[true]},{"expected":null,"actual":null}]')
        self.assertEqual(value,{"checked":2,"failed_rows":[1]})

    def test_invalid(self):
        for value in ['[]','[{}]','[{"actual":0,"expected":1,"actual":1}]','[{"actual":NaN,"expected":1}]']:
            with self.assertRaises(ValueError):
                compare(value)
