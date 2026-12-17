import unittest
from lab import simulate

class LabTests(unittest.TestCase):
    def test_swap_remedies(self):
        r=simulate(dict(approved=True,mapping=[1,0,2,3],key_a=1,key_b=1))
        self.assertEqual([s['unequal_pairs'] for s in r['scenarios']],[2,0,0,0])
        self.assertEqual(r['proposed_key_b'],0)
        self.assertEqual(sum(x['credit_b'] for x in r['scenarios'][2]['rows']),0)
        self.assertEqual(sum(x['credit_b'] for x in r['scenarios'][3]['rows']),4)
    def test_review_required(self):
        with self.assertRaises(ValueError): simulate(dict(mapping=[0,1,2,3],key_a=0,key_b=0))
    def test_invalid_mapping(self):
        with self.assertRaises(ValueError): simulate(dict(approved=True,mapping=[True,0,2,3],key_a=0,key_b=0))
    def test_consistent_keys(self):
        r=simulate(dict(approved=True,mapping=[1,0,2,3],key_a=1,key_b=0))
        self.assertEqual(r['scenarios'][0]['unequal_pairs'],0)
