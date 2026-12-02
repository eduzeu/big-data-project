import unittest
from prepare_grounded_rag import select_pages,validate_response
class GroundedPreparationTests(unittest.TestCase):
 def test_page_definitions_not_silently_truncated(self):
  selected,excluded=select_pages(['one row '+('word '*20),'gnd Gender'],['gnd'],5)
  self.assertEqual([p['page'] for p in selected],[2]);self.assertEqual(excluded[0]['page'],1)
 def test_field_pages_preferred(self):
  selected,_=select_pages(['unrelated page','gnd Gender'],['gnd'],2)
  self.assertEqual(selected[0]['page'],2)
 def test_unknown_citation_rejected(self):
  b={'columns':['gnd'],'evidence':[{'evidence_id':'D001'}]}
  r={'facts':[{'text':'Gender','columns':['gnd'],'evidence_ids':['D999']}],'description':'Gender [D999]','unresolved':[]}
  with self.assertRaises(ValueError):validate_response(r,b)
 def test_unknown_column_rejected(self):
  b={'columns':['gnd'],'evidence':[{'evidence_id':'D001'}]}
  r={'facts':[{'text':'Identifier','columns':['id'],'evidence_ids':['D001']}],'description':'Identifier [D001]','unresolved':[]}
  with self.assertRaises(ValueError):validate_response(r,b)
 def test_citations_do_not_prove_truth(self):
  b={'columns':['gnd'],'evidence':[{'evidence_id':'D001'}]}
  r={'facts':[{'text':'A false interpretation','columns':['gnd'],'evidence_ids':['D001']}],'description':'False interpretation [D001]','unresolved':[]}
  self.assertFalse(validate_response(r,b)['semantic_entailment_verified'])
if __name__=='__main__':unittest.main()
