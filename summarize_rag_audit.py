"""Validate and summarize fixed assistant source annotations; no models or APIs."""
import argparse, collections, hashlib, json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def norm(s): return re.sub(r'[^a-z0-9]', '', s.lower())
def main():
 p=argparse.ArgumentParser(); p.add_argument('--source-root',type=Path); a=p.parse_args()
 out=ROOT/'rag_evaluation'; doc=json.loads((out/'annotations.json').read_text()); entries=doc['annotations']; sources=json.loads((out/'source_targets.json').read_text())
 assert len(entries)==60
 seen=set(); counts={c:collections.Counter() for c in ('csv','paper')}; per=[]
 for x in entries:
  key=(x['dataset_id'],x['repeat'],x['condition']); assert key not in seen; seen.add(key)
  run=json.loads((ROOT/f"evaluation/matched_comparison_repeat_{x['repeat']}.json").read_text())
  saved=next(d for d in run['datasets'] if d['dataset_id']==x['dataset_id'])['conditions'][x['condition']]
  assert x['description']==saved['description']; assert hashlib.sha256(x['description'].encode()).hexdigest()==x['description_sha256']==saved['description_sha256']
  assert [j['target_id'] for j in x['judgments']]==[f"{x['dataset_id']}:{i}" for i in range(1,5)]
  assert all(j['label'] in {'supported','partial','omitted','incorrect','ambiguous'} and j['rationale'] for j in x['judgments'])
  counts[x['condition']].update(j['label'] for j in x['judgments'])
 for d in sources:
  row={'dataset_id':d}
  for c in counts:
   subset=[x for x in entries if x['dataset_id']==d and x['condition']==c]
   ct=collections.Counter(j['label'] for x in subset for j in x['judgments']); row[c]=dict(ct)
  per.append(row)
 paired=collections.Counter(); transitions=collections.Counter()
 for d in sources:
  for rep in range(1,4):
   cs={x['condition']:x for x in entries if x['dataset_id']==d and x['repeat']==rep}
   n={c:sum(j['label']=='supported' for j in x['judgments']) for c,x in cs.items()}
   paired['more_fully_supported' if n['paper']>n['csv'] else 'fewer_fully_supported' if n['paper']<n['csv'] else 'same_fully_supported']+=1
   for l,r in zip(cs['csv']['judgments'],cs['paper']['judgments']): transitions[l['label']+' -> '+r['label']]+=1
 checks=[]
 if a.source_root:
  from pypdf import PdfReader
  for d,v in sources.items():
   matches=list(a.source_root.rglob(v['documentation']['filename'])); assert len(matches)==1,(d,matches)
   path=matches[0]; assert sha(path)==v['documentation']['sha256']; reader=PdfReader(path)
   for t in v['targets']:
    for e in t['evidence']:
     assert norm(e['quote']) in norm(reader.pages[e['page']-1].extract_text()),(d,t['target_id'],e)
     checks.append({'target_id':t['target_id'],'page':e['page'],'quote_verified':True})
 summary={'scope':'Four fixed semantic targets per description; 120 target opportunities per condition. Not exhaustive claim precision or independent human evaluation.','rater':doc['rater'],'counts':{c:dict(n) for c,n in counts.items()},'paired_description_coverage':dict(paired),'target_transitions':dict(transitions),'per_dataset':per,'per_repeat':{str(rep):{c:dict(collections.Counter(j['label'] for x in entries if x['repeat']==rep and x['condition']==c for j in x['judgments'])) for c in counts} for rep in range(1,4)},'source_quote_checks':checks,'input_sha256':{str(p.relative_to(ROOT)):sha(p) for p in [out/'annotations.json',out/'source_targets.json']}}
 (out/'accuracy_completeness_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
 print(json.dumps({k:summary[k] for k in ['counts','paired_description_coverage','target_transitions','per_repeat']},indent=2)); print('Verified source quotes:',len(checks))
if __name__=='__main__':main()
