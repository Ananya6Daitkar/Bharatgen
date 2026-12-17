import sys
import unittest
import json
import tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'evaluation'))
from run_human_pilot import pair_metrics, validate_gold
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'evaluation' / 'annotation'))
from merge_reviews import merge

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

    def test_accepts_two_matching_blind_reviewers(self):
        labels={
            'case_id':'x','adjudication_status':'agreement','gold_mapping':[1,0,2,3],
            'stem_equivalent':'yes','ambiguous':'no',
            'reviewer1_id':'r1','reviewer2_id':'r2',
            'reviewer1_mapping':[1,0,2,3],'reviewer2_mapping':[1,0,2,3],
            'reviewer1_stem_equivalent':'yes','reviewer2_stem_equivalent':'yes',
            'reviewer1_ambiguous':'no','reviewer2_ambiguous':'no',
            'reviewer1_confidence':'4','reviewer2_confidence':5,
        }
        result=validate_gold([{'case_id':'x'}],[labels])
        self.assertEqual(result['x']['gold_mapping'],[1,0,2,3])

    def test_rejects_disagreement_labeled_as_agreement(self):
        labels={
            'case_id':'x','adjudication_status':'agreement','gold_mapping':[1,0,2,3],
            'stem_equivalent':'yes','ambiguous':'no',
            'reviewer1_id':'r1','reviewer2_id':'r2',
            'reviewer1_mapping':[1,0,2,3],'reviewer2_mapping':[0,1,2,3],
            'reviewer1_stem_equivalent':'yes','reviewer2_stem_equivalent':'yes',
            'reviewer1_ambiguous':'no','reviewer2_ambiguous':'no',
            'reviewer1_confidence':4,'reviewer2_confidence':4,
        }
        with self.assertRaises(ValueError):
            validate_gold([{'case_id':'x'}],[labels])

    def test_merge_keeps_agreement_and_marks_conflict_for_adjudication(self):
        base={'reviewer':{'id':'r1','fluency':'Fluent in both'},'cases':[{'case_id':'x','stem_equivalent':'yes','mapping':['B','A','C','D'],'ambiguous':'no','confidence':'4','notes':''}]}
        other={'reviewer':{'id':'r2','fluency':'Professional bilingual reviewer'},'cases':[{'case_id':'x','stem_equivalent':'yes','mapping':['B','A','C','D'],'ambiguous':'no','confidence':'5','notes':''}]}
        with tempfile.TemporaryDirectory() as folder:
            p1=Path(folder)/'r1.json';p2=Path(folder)/'r2.json'
            p1.write_text(json.dumps(base));p2.write_text(json.dumps(other))
            merged=merge(p1,p2)
        self.assertEqual(merged[0]['gold_mapping'],[1,0,2,3])
        self.assertEqual(merged[0]['adjudication_status'],'agreement')

    def test_merge_never_turns_disagreement_into_gold(self):
        base={'reviewer':{'id':'r1','fluency':'Fluent in both'},'cases':[{'case_id':'x','stem_equivalent':'yes','mapping':['B','A','C','D'],'ambiguous':'no','confidence':'4'}]}
        other={'reviewer':{'id':'r2','fluency':'Fluent in both'},'cases':[{'case_id':'x','stem_equivalent':'yes','mapping':['A','B','C','D'],'ambiguous':'no','confidence':'4'}]}
        with tempfile.TemporaryDirectory() as folder:
            p1=Path(folder)/'r1.json';p2=Path(folder)/'r2.json'
            p1.write_text(json.dumps(base));p2.write_text(json.dumps(other))
            merged=merge(p1,p2)
        self.assertIsNone(merged[0]['gold_mapping'])
        self.assertEqual(merged[0]['adjudication_status'],'needs_adjudication')

if __name__ == '__main__':
    unittest.main()
