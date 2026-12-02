"""Offline lexical evidence-availability diagnostic, not a factuality score."""
import json,re
from pathlib import Path
r=Path(__file__).resolve().parent; norm=lambda s:re.sub('[^a-z0-9]','',s.lower()); sources=json.load(open('rag_evaluation/source_targets.json')); rows=[]
for d,v in sources.items():
 b=json.load(open(f'grounded_rag_v1/prepared/{d}/evidence.json'))
 old=' '.join(e['text'] for e in b['evidence'] if e['source_type']=='paper'); new=' '.join(e['text'] for e in b['evidence'])
 rows.append({'dataset_id':d,'all_documentation_pages_retained':b['all_documentation_pages_retained'],'documentation_words':b['documentation_words'],'paper_exact_quote_matches':sum(norm(e['quote']) in norm(old) for t in v['targets'] for e in t['evidence']),'augmented_exact_quote_matches':sum(norm(e['quote']) in norm(new) for t in v['targets'] for e in t['evidence']),'quotes':sum(len(t['evidence']) for t in v['targets'])})
report={'scope':'Lexical availability of the 82 known source quotations in evidence packs, NOT semantic retrieval recall, generated accuracy, independent evaluation or unseen validation. Quotations were not read by the preparation code. Adding codebooks changes source access; this is not a fair paper-only method comparison.','datasets':rows,'totals':{key:sum(x[key] for x in rows) for key in ['paper_exact_quote_matches','augmented_exact_quote_matches','quotes']},'generated_descriptions':0,'paid_calls':0}
Path('grounded_rag_v1/evidence_check.json').write_text(json.dumps(report,indent=2)+'\n'); print(json.dumps(report,indent=2))
