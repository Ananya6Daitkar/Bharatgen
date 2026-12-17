import unittest
import random
from engine import analyse_mesh, cycle_consistency


def basis(i):
    return [1.0 if j == i else 0.0 for j in range(4)]


class VersionMeshTests(unittest.TestCase):
    def test_three_reordered_versions_compose_and_key_lineage_agrees(self):
        versions = [
            {'language':'English','stem':'Which source makes electricity from moving air?','choices':['Solar','Wind','Water','Geothermal'],'key':1},
            {'language':'Hindi','stem':'चलती हवा से कौन बिजली बनाता है?','choices':['हवा','पानी','सूर्य','भू-तापीय'],'key':0},
            {'language':'Bengali','stem':'চলমান বাতাস থেকে কোন উৎস বিদ্যুৎ তৈরি করে?','choices':['বায়ুশক্তি','সৌরশক্তি','জলবিদ্যুৎ','ভূতাপীয়'],'key':0},
        ]
        # Each version's vectors represent the same four option concepts in a
        # different order; stem vectors are identical fixtures.
        order = [[0,1,2,3],[1,2,0,3],[1,0,2,3]]
        vectors = []
        for row in order:
            vectors.extend(basis(i) for i in row)
            vectors.append([0.5,0.5,0.5,0.5])
        result = analyse_mesh(versions, vectors)
        self.assertEqual(result['pair_count'], 3)
        self.assertEqual(result['cycle_issue_count'], 0)
        self.assertTrue(result['key_consistency']['all_agree'])
        self.assertEqual(result['status'], 'No graph inconsistency surfaced; human review still required')

    def test_cycle_disagreement_is_reported_without_claiming_which_edge_is_wrong(self):
        # A→B identity, B→C identity, but A→C swaps A/B.
        pair_maps = {(0,1):[0,1,2,3], (1,2):[0,1,2,3], (0,2):[1,0,2,3]}
        issues = cycle_consistency(pair_maps, ['English','Hindi','Tamil'])
        self.assertEqual(len(issues), 2)
        self.assertTrue(all(x['severity']=='review' for x in issues))
        self.assertEqual(issues[0]['languages'], ['English','Hindi','Tamil','English'])

    def test_full_mesh_surfaces_nontransitive_noisy_pairwise_assignments(self):
        versions = [
            {'language':name,'stem':'fixture stem','choices':['a','b','c','d'],'key':None}
            for name in ('Language A','Language B','Language C')
        ]
        rng = random.Random(0)
        vectors = [[rng.uniform(-1,1) for _ in range(8)] for _ in range(15)]
        result = analyse_mesh(versions, vectors, margin=0, minimum=-1)
        self.assertGreater(result['cycle_issue_count'], 0)
        self.assertEqual(result['status'], 'Review required')
        self.assertIsNone(result['key_consistency'])

    def test_mesh_rejects_two_versions_duplicate_language_and_malformed_vector_count(self):
        versions = [{'language':x,'stem':'stem','choices':['a','b','c','d'],'key':None} for x in ('English','Hindi')]
        with self.assertRaises(ValueError): analyse_mesh(versions, [basis(0)]*10)
        three = versions + [{'language':'English','stem':'stem','choices':['a','b','c','d'],'key':None}]
        with self.assertRaises(ValueError): analyse_mesh(three, [basis(0)]*15)
        three[2]['language']='Tamil'
        with self.assertRaises(ValueError): analyse_mesh(three, [basis(0)]*14)
        three[2]['language']='english'
        with self.assertRaises(ValueError): analyse_mesh(three, [basis(0)]*15)


if __name__ == '__main__':
    unittest.main()
