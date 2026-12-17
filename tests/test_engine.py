import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from engine import align,replay,analyse,validate,regression
class Scoring(unittest.TestCase):
 def setUp(self):
  self.v=[[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]
  self.q={'id':'unit','lang_a':'English','lang_b':'Hindi','stem_a':'Source?','stem_b':'स्रोत?','a':['sun','wind','water','earth'],'b':['हवा','सूर्य','पानी','पृथ्वी'],'key_a':1,'key_b':1,'mode':'shared','stems_confirmed':True}
 def test_hidden_conflict(self):
  r=analyse(self.q,self.v+[self.v[i] for i in [1,0,2,3]])
  self.assertEqual(r['best']['mapping'],[1,0,2,3]);self.assertEqual(sum(x['different'] for x in r['replay']),2)
 def test_valid_separate_shuffle(self):
  self.assertFalse(any(r['different'] for r in replay([1,0,2,3],1,0)))
 def test_distractors_only(self):
  self.assertFalse(any(r['different'] for r in replay([2,1,0,3],1,1)))
 def test_ambiguity(self):
  r=analyse(self.q,[[1,0]]*8);self.assertEqual(len(r['alternatives']),24);self.assertEqual(r['status'],'Priority review')
  self.assertEqual(len(r['alternatives']),24);self.assertTrue(all('credit_differences' in p for p in r['alternatives']))
  self.assertTrue(r['parity_evidence']['mapping_is_key_blind']);self.assertTrue(r['parity_evidence']['conditional_only'])
 def test_missing_vectors(self):
  with self.assertRaises(ValueError):align(self.v,[[0,0]]*4)
 def test_duplicates_abstain(self):
  self.q['b'][1]=self.q['b'][0];r=analyse(self.q,self.v*2);self.assertEqual(r['status'],'Needs bilingual review')
 def test_shared_key_rejects_difference(self):
  self.q['key_b']=0
  with self.assertRaises(ValueError):validate(self.q)
 def test_invalid_manual_mapping(self):
  with self.assertRaises(ValueError):replay([0,0,2,3],1,1)
 def test_revision_regression_diffs_recorded_indicators(self):
  old={'flags':['A','stems differ'],'replay':[{'a':0,'b':1,'different':True}]}
  new={'flags':['A','new warning'],'replay':[{'a':0,'b':1,'different':False},{'a':2,'b':3,'different':True}]}
  d=regression(old,new)
  self.assertEqual(d['resolved_flags'],['stems differ'])
  self.assertEqual(d['persistent_flags'],['A'])
  self.assertEqual(d['new_flags'],['new warning'])
  self.assertEqual(d['resolved_credit_differences'],[{'a':0,'b':1}])
  self.assertEqual(d['new_credit_differences'],[{'a':2,'b':3}])
if __name__=='__main__':unittest.main()
