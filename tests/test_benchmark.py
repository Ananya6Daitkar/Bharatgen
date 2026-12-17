import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'evaluation'))
from benchmark import run
from metrics import metrics
class BenchmarkTests(unittest.TestCase):
    def test_gold_rekey_and_distractor_controls(self):
        # A stub exercises harness arithmetic, never represents model performance.
        def stub(q):
            return {'best':{'mapping':[0,1,2,3]},'replay':[{'different':False}],'status':'stub'}, {'synthetic_test_only':True}
        result=run(stub)
        self.assertEqual(len(result['results']),16)
        self.assertEqual(sum(r['expected_conflict'] for r in result['results']),4)
        self.assertEqual(result['position_exact'],4)
        self.assertTrue(all(not r['expected_conflict'] for r in result['results'] if r['variant']=='rekeyed'))
    def test_metrics_do_not_count_mapping_as_conflict_accuracy(self):
        rows=[dict(variant='stale',exact=False,position_exact=False,expected_conflict=True,proposed_conflict=False),dict(variant='original',exact=True,position_exact=True,expected_conflict=False,proposed_conflict=True)]
        m=metrics(rows)['all']['tasks']
        self.assertEqual(m['exact_mapping']['embedding_assignment'],.5)
        self.assertEqual(m['proposed_conflict']['fp'],1)
        self.assertEqual(m['proposed_conflict']['fn'],1)
        self.assertEqual(m['proposed_conflict']['precision'],0)
if __name__=='__main__': unittest.main()
