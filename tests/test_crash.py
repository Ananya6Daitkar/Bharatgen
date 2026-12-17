import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from engine import crash_evidence, unit
class CrashEvidenceTests(unittest.TestCase):
 def test_negation_and_units(self):
  q={'stem_a':'Which is not 5 kg?','stem_b':'कौन सा 5 mg है?','a':['one','two','three','four'],'b':['एक','दो','तीन','चार']}
  self.assertEqual({e['kind'] for e in crash_evidence(q)},{'negation','units'})
 def test_literal_cue_is_review_only(self):
  q={'stem_a':'Wind energy is discussed here','stem_b':'हवा','a':['Wind energy','Solar','Water','Earth'],'b':['एक','दो','तीन','चार']}
  e=crash_evidence(q)[0];self.assertEqual(e['kind'],'literal_overlap');self.assertEqual(e['severity'],'review')
 def test_semantic_scores_not_verdict(self):
  q={'stem_a':'question','stem_b':'प्रश्न','a':['a','b','c','d'],'b':['क','ख','ग','घ']}
  e=crash_evidence(q,[[1,0]]*10)[0];self.assertEqual(e['severity'],'informational');self.assertEqual(len(e['a']),4)
 def test_huge_finite_vectors(self):
  self.assertAlmostEqual(unit([1e300,1e300])[0],2**-.5)
