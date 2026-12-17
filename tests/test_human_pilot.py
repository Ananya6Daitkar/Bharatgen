import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'evaluation'))
from run_human_pilot import pair_metrics, validate_gold

class HumanPilot(unittest.TestCase):
    def test_pair_metrics_perfect_and_incorrect(self):
        self.assertEqual(pair_metrics([([1,0,2,3],[1,0,2,3])])['f1'], 1.0)
        self.assertEqual(pair_metrics([([1,0,2,3],[0,1,2,3])])['f1'], 0.5)

    def test_refuses_unfrozen_or_single_reviewer_gold(self):
        preview=[{'case_id':'x'}]
        label={'case_id':'x','adjudication_status':'agreement','gold_mapping':[0,1,2,3],
               'stem_equivalent':'yes','reviewer1_id':'r1'}
        with self.assertRaises(ValueError):
            validate_gold(preview,[label])

    def test_requires_full_case_coverage(self):
        with self.assertRaises(ValueError):
            validate_gold([{'case_id':'x'}],[])

if __name__ == '__main__':
    unittest.main()
