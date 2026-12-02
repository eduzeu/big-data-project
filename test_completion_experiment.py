import hashlib,json,unittest
from pathlib import Path
from collect_replication_audit import block
from prepare_grounded_rag import unique
import tempfile
ROOT=Path(__file__).resolve().parent
class EvidenceIntegrityTests(unittest.TestCase):
 def test_duplicate_source_names_fail_closed(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);(root/'a').mkdir();(root/'b').mkdir()
   for d in ['a','b']:(root/d/'table.csv').write_text('x\n1\n')
   with self.assertRaises(ValueError):unique(root,'table.csv')
 def test_source_span_preserves_line_numbers(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);(root/'x.do').write_text('* header\ngen x = a/b\nsave x\n')
   b=block(root,'x.do',2,3,'https://example.invalid/source','construction')
   self.assertEqual(b['source_text'],'gen x = a/b\nsave x');self.assertFalse(b['executed'])
   with self.assertRaises(ValueError):block(root,'x.do',0,1,'url','role')
 def test_college_raw_release_number_difference_explicit(self):
  a=json.loads((ROOT/'completion_experiment/replication/audit.json').read_text())
  x=a['datasets']['inventors_college'];text='\n'.join(e['source_text'] for e in x['excerpts'])
  self.assertIn('/raw/table_4.dta',text);self.assertIn('/table_3.csv',text)
 def test_generation_context_only_changes_in_primary_comparison(self):
  root=ROOT/'completion_experiment/local_v3'
  for d in json.loads((ROOT/'experiments/data_validation.json').read_text()):
   users={}
   for c in ['csv','paper','codebook']:
    r=json.loads((root/d['dataset_id']/c/'request.json').read_text());raw=r['messages'][1]['content'];users[c]=json.JSONDecoder().raw_decode(raw)[0]
    self.assertEqual(r['max_new_tokens'],512)
   for c in ['paper','codebook']:
    for key in ['columns','csv_sample','content_profile','unverified_semantic_guesses']:
     self.assertEqual(users[c][key],users['csv'][key])
   self.assertEqual(users['csv']['evidence'],[])
   self.assertTrue(all(e['source_type']=='paper' for e in users['paper']['evidence']))
 def test_no_annotation_in_generation_inputs(self):
  for p in (ROOT/'completion_experiment/local_v3').glob('*/*/request.json'):
   text=p.read_text()
   for forbidden in ['source_targets.json','target_id','rubric.json','assistant_source_reviewed']:
    self.assertNotIn(forbidden,text)

class LocalAblationControlTests(unittest.TestCase):
 def test_source_access_and_semantic_removal_controls(self):
  root=ROOT/'completion_experiment/local_v3';freeze=json.loads((root/'freeze.json').read_text())
  systems=set()
  for d in {j['dataset_id'] for j in freeze['jobs']}:
   users={}
   for c in ['csv','paper','codebook','codebook_nosem','codebook_code']:
    p=root/d/c/'request.json'
    if not p.exists():continue
    r=json.loads(p.read_text());systems.add(r['messages'][0]['content']);users[c]=json.JSONDecoder().raw_decode(r['messages'][1]['content'])[0]
   self.assertEqual(users['paper']['evidence'],[e for e in users['codebook']['evidence'] if e['source_type']=='paper'])
   self.assertEqual(users['codebook']['evidence'],users['codebook_nosem']['evidence'])
   for k in ['columns','csv_sample','content_profile']:
    self.assertEqual(users['codebook'][k],users['codebook_nosem'][k])
   self.assertEqual(users['codebook_nosem']['unverified_semantic_guesses'],'(excluded)')
   if 'codebook_code' in users:
    a,b=users['codebook_nosem'],users['codebook_code']
    self.assertEqual(a['evidence'],[e for e in b['evidence'] if e['source_type']!='static_replication_code'])
    self.assertTrue(any(e['source_type']=='static_replication_code' for e in b['evidence']))
  self.assertEqual(len(systems),1)

if __name__=='__main__':unittest.main()
