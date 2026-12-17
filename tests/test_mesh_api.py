import unittest
from unittest.mock import patch
import server


def basis(i):
    return [1.0 if j == i else 0.0 for j in range(4)]


class VersionMeshRequestTests(unittest.TestCase):
    def setUp(self):
        self.versions = [
            {'language':'English','stem':'wind source?','choices':['sun','wind','water','heat'],'key':1},
            {'language':'Hindi','stem':'हवा स्रोत?','choices':['हवा','पानी','सूर्य','ताप'],'key':0},
            {'language':'Bengali','stem':'বাতাস উৎস?','choices':['বায়ু','সূর্য','জল','তাপ'],'key':0},
        ]
        self.vectors=[]
        for order in ([0,1,2,3],[1,2,0,3],[1,0,2,3]):
            self.vectors.extend(basis(i) for i in order)
            self.vectors.append([0.5,0.5,0.5,0.5])

    def test_mesh_request_embeds_only_stems_and_options_not_answer_keys(self):
        captured=[]
        def fake_embeddings(texts):
            captured.extend(texts)
            return self.vectors, {'model':'param2-embedding','new_texts':15,'cached_texts':0,'deduplicated_texts':0,'total_texts':15}
        with patch('server.embeddings',side_effect=fake_embeddings):
            result=server.run_mesh('  ITEM-7  ',self.versions)
        self.assertEqual(result['item_id'],'ITEM-7')
        self.assertEqual(len(captured),15)
        self.assertEqual(captured[:5],['sun','wind','water','heat','wind source?'])
        self.assertTrue(all(isinstance(text,str) for text in captured))
        self.assertTrue(result['key_consistency']['all_agree'])
        self.assertEqual(result['model_call']['model'],'param2-embedding')

    def test_invalid_mesh_is_rejected_before_embedding_request(self):
        with patch('server.embeddings') as call:
            with self.assertRaises(ValueError):server.run_mesh('ITEM-7',self.versions[:2])
            call.assert_not_called()


if __name__=='__main__':
    unittest.main()
