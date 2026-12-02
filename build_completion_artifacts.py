"""Make reproducible tables, figures and secondary local metrics from saved outputs."""
import csv,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def main():
 out=ROOT/'completion_experiment';summary=json.loads((out/'summary.json').read_text());annotations=json.loads((out/'annotations.json').read_text())['annotations'];conditions=['csv','paper','codebook','codebook_nosem'];tables=out/'tables';tables.mkdir(exist_ok=True)
 rows=[]
 for c in conditions:
  n=summary['counts'][c];size=summary['sizes'][c];rows.append({'condition':c,'targets':size['target_opportunities'],**{k:n.get(k,0) for k in ['supported','partial','omitted','incorrect','ambiguous']},'mean_words':size['mean_words'],'seconds':size['generation_seconds']})
 for name,data in [('condition_metrics',rows),('dataset_metrics',[{'dataset_id':d['dataset_id'],'condition':c,**{k:n.get(k,0) for k in ['supported','partial','omitted','incorrect','ambiguous']}} for d in summary['per_dataset'] for c,n in d['conditions'].items()])]:
  with (tables/f'{name}.csv').open('w',newline='') as f:
   w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
 manifest=json.loads((ROOT/'papers/manifest.json').read_text());names={d['dataset_id']:d['name'] for d in manifest['datasets']}
 comparison={'condition_order':conditions,'datasets':[{'dataset_id':d,'conditions':{x['condition']:{'status':'generated','description':x['description'],'description_sha256':x['description_sha256']} for x in annotations if x['dataset_id']==d and x['condition'] in conditions}} for d in names]}
 (out/'comparison.json').write_text(json.dumps(comparison,indent=2)+'\n')
 from description_search import evaluate,clean_description
 from evaluate_similarity import reference_body
 from rouge_score.rouge_scorer import RougeScorer
 queries=json.loads((ROOT/'evaluation/search_queries.json').read_text());search=evaluate(comparison,queries['queries'],names);search['limitations']=['Same assistant-authored development queries; ten known candidates. Not independent or held-out.','Only named prompt/source differences vary; actual lengths differ.','Search utility is secondary and does not measure factual accuracy.'];(out/'search.json').write_text(json.dumps(search,indent=2)+'\n')
 scorer=RougeScorer(['rouge1','rouge2','rougeL'],use_stemmer=True);scores=[]
 for d in comparison['datasets']:
  ref=reference_body(ROOT/f"papers/reviewed_descriptions/{d['dataset_id']}.md")
  for c,x in d['conditions'].items():scores.append({'dataset_id':d['dataset_id'],'condition':c,**{k+'_f1':v.fmeasure for k,v in scorer.score(ref,clean_description(x['description'])).items()}})
 (out/'rouge.json').write_text(json.dumps({'scope':'Similarity to assistant-reviewed source-derived prose; not factuality or an independent gold reference. Documentation-assisted conditions see sources that informed these references.','per_dataset':scores,'summary':{c:{k:sum(x[k] for x in scores if x['condition']==c)/10 for k in ['rouge1_f1','rouge2_f1','rougeL_f1']} for c in conditions}},indent=2)+'\n')
 import os
 os.environ.setdefault('MPLCONFIGDIR','/tmp/big-data-mpl')
 import matplotlib
 matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 plt.rcParams.update({'font.family':'serif','font.size':10,'text.color':'black','axes.labelcolor':'black'})
 figures=out/'figures';figures.mkdir(exist_ok=True);labels=['CSV','Paper','Codebook','No guesses']
 fig,axes=plt.subplots(1,2,figsize=(8.4,3.2))
 for ax,key,title in zip(axes,['supported','incorrect'],['Fully supported targets','Explicit target contradictions']):
  vals=[summary['counts'][c].get(key,0) for c in conditions];ax.bar(labels,vals,color='0.35' if key=='supported' else 'white',edgecolor='black',hatch=None if key=='supported' else '///');ax.set_ylim(0,40);ax.set_ylabel('Judgments out of 40');ax.set_title(title);ax.spines[['top','right']].set_visible(False)
  for i,v in enumerate(vals):ax.text(i,v+.7,str(v),ha='center')
 fig.tight_layout()
 for ext in ['png','svg']:fig.savefig(figures/f'local_targets.{ext}',dpi=300,bbox_inches='tight')
 plt.close(fig)
 code=summary['paired_comparisons']['codebook_nosem -> codebook_code']['counts'];fig,ax=plt.subplots(figsize=(5.5,3.2));xs=[0,1]
 for offset,key,color,hatch in [(-.18,'supported','0.35',None),(.18,'incorrect','white','///')]:
  vals=[code[c].get(key,0) for c in ['codebook_nosem','codebook_code']];ax.bar([x+offset for x in xs],vals,width=.36,label=key.title(),color=color,edgecolor='black',hatch=hatch)
  for x,v in zip(xs,vals):ax.text(x+offset,v+.5,str(v),ha='center')
 ax.set_xticks(xs,['Codebook, no guesses','Same + static code']);ax.set_ylim(0,24);ax.set_ylabel('Judgments out of 24');ax.set_title('Code ablation: same six tables');ax.legend(frameon=False);ax.spines[['top','right']].set_visible(False);fig.tight_layout()
 for ext in ['png','svg']:fig.savefig(figures/f'code_ablation.{ext}',dpi=300,bbox_inches='tight')
 plt.close(fig)
 print('Saved tables, figures, ROUGE and secondary search metrics; no paid calls.')
if __name__=='__main__':main()
