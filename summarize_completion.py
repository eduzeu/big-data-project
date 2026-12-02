"""Validate frozen local outputs and summarize fixed assistant source ratings."""
import collections,hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parent
LABELS=dict(S='supported',P='partial',O='omitted',I='incorrect',A='ambiguous')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def summarize():
 out=ROOT/'completion_experiment';run=out/'local_v3';freeze=json.loads((run/'freeze.json').read_text());ratings=json.loads((out/'ratings.json').read_text());sources=json.loads((ROOT/'rag_evaluation/source_targets.json').read_text());entries=[]
 assert len(freeze['jobs'])==46
 expected={(j['dataset_id'],j['condition']) for j in freeze['jobs']};observed={(d,c) for d,cs in ratings['ratings'].items() for c in cs};assert observed==expected,(expected-observed,observed-expected)
 counts=collections.defaultdict(collections.Counter);per=[]
 for job in freeze['jobs']:
  d,c=job['dataset_id'],job['condition'];p=run/d/c;g=json.loads((p/'generation.json').read_text());text=(p/'description.md').read_text().strip();request=json.loads((p/'request.json').read_text());user=json.JSONDecoder().raw_decode(request['messages'][1]['content'])[0]
  assert sha(p/'request.json')==job['request_sha256']==g['request_sha256'];assert hashlib.sha256(text.encode()).hexdigest()==g['description_sha256'];assert g['model']=='Qwen/Qwen2.5-3B-Instruct' and g['revision']=='aa8e72537993ba99e69dfaafa59ed015b17504d1';assert not g['new_paid_calls'] and not g['network_allowed'] and not g['do_sample'] and g['max_new_tokens']==512
  rating=ratings['ratings'][d][c];assert len(rating['labels'])==4 and len(rating['notes'])==4;judgments=[]
  for i,label in enumerate(rating['labels']):
   assert label in LABELS
   reason=rating['notes'][i] or ('The target meaning is absent from this candidate.' if label=='O' else '')
   assert reason
   judgments.append({'target_id':f'{d}:{i+1}','target':sources[d]['targets'][i]['target'],'label':LABELS[label],'rationale':reason})
  counts[c].update(j['label'] for j in judgments);valid={e['evidence_id'] for e in user['evidence']};cites=re.findall(r'\[([DPS]\d{3})\]',text)
  entries.append(dict(dataset_id=d,condition=c,description=text,description_sha256=g['description_sha256'],judgments=judgments,words=g['words'],hit_token_limit=g['hit_token_limit'],input_tokens=g['input_tokens'],output_tokens=g['output_tokens'],seconds=g['seconds'],valid_citation_present=any(x in valid for x in cites),unknown_citations=sorted(set(cites)-valid)))
 transitions={};pairs={}
 for left,right in [('csv','paper'),('paper','codebook'),('codebook','codebook_nosem'),('codebook_nosem','codebook_code')]:
  both=[d for d in sources if (d,left) in expected and (d,right) in expected];ct=collections.Counter();paired=collections.Counter()
  for d in both:
   a=next(x for x in entries if x['dataset_id']==d and x['condition']==left);b=next(x for x in entries if x['dataset_id']==d and x['condition']==right)
   sa=sum(j['label']=='supported' for j in a['judgments']);sb=sum(j['label']=='supported' for j in b['judgments']);ia=sum(j['label']=='incorrect' for j in a['judgments']);ib=sum(j['label']=='incorrect' for j in b['judgments'])
   paired['coverage_gain' if sb>sa else 'coverage_loss' if sb<sa else 'coverage_tie']+=1;paired['fewer_incorrect' if ib<ia else 'more_incorrect' if ib>ia else 'incorrect_tie']+=1
   for x,y in zip(a['judgments'],b['judgments']):ct[x['label']+' -> '+y['label']]+=1
  key=left+' -> '+right;transitions[key]=dict(ct);pairs[key]={'datasets':both,'paired_changes':dict(paired),'counts':{c:dict(collections.Counter(j['label'] for x in entries if x['dataset_id'] in both and x['condition']==c for j in x['judgments'])) for c in [left,right]}}
 for d in sources:
  per.append({'dataset_id':d,'conditions':{x['condition']:dict(collections.Counter(j['label'] for j in x['judgments'])) for x in entries if x['dataset_id']==d}})
 sizes={}
 for c in counts:
  xs=[x for x in entries if x['condition']==c];sizes[c]={'descriptions':len(xs),'target_opportunities':len(xs)*4,'mean_words':sum(x['words'] for x in xs)/len(xs),'min_words':min(x['words'] for x in xs),'max_words':max(x['words'] for x in xs),'token_limit_stops':sum(x['hit_token_limit'] for x in xs),'within_100_120_words':sum(100<=x['words']<=120 for x in xs),'with_valid_citation':sum(x['valid_citation_present'] for x in xs),'generation_seconds':sum(x['seconds'] for x in xs)}
 summary={'scope':ratings['scope'],'rater':ratings['rater'],'counts':{c:dict(n) for c,n in counts.items()},'sizes':sizes,'paired_comparisons':pairs,'target_transitions':transitions,'per_dataset':per,'new_paid_calls':0,'input_hashes':{'ratings.json':sha(out/'ratings.json'),'freeze.json':sha(run/'freeze.json'),'source_targets.json':sha(ROOT/'rag_evaluation/source_targets.json')}}
 (out/'annotations.json').write_text(json.dumps({'rater':ratings['rater'],'scope':ratings['scope'],'annotations':entries},indent=2)+'\n');(out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
 lines=['# Final local output source review','','Same-assistant, unblinded assessment on known development cases. These are fixed source judgments, not independent human ratings. Every candidate is included. Correct target meanings and PDF quotations are in ../rag_evaluation/source_targets.json.','']
 for x in entries:
  lines += [f"## {x['dataset_id']} — {x['condition']}",'',x['description'],'','| Target | Label | Rationale |','|---|---|---|']
  for j in x['judgments']:lines.append(f"| {j['target_id']} | {j['label']} | {j['rationale'].replace('|','/')} |")
  lines+=['']
 (out/'SOURCE_REVIEW.md').write_text('\n'.join(lines)+'\n');print(json.dumps({'counts':summary['counts'],'sizes':sizes,'code_ablation':pairs['codebook_nosem -> codebook_code']},indent=2))
if __name__=='__main__':summarize()
