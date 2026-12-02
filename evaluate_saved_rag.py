"""Offline evaluation of saved matched AutoDDG/RAG generations. Never generates."""
import argparse,hashlib,importlib.metadata,json,os,statistics
from pathlib import Path
from unittest.mock import patch
from description_search import evaluate,clean_description
from evaluate_similarity import reference_body
from paper_retrieval import context_text
from local_codebook import sha

ROOT=Path(__file__).parent


def load_primary():
    runs=[]
    for repeat in [1,2,3]:
        file=ROOT/f'evaluation/matched_comparison_repeat_{repeat}.json'
        data=json.loads(file.read_text())
        if data['condition_order']!=['csv','paper']:raise ValueError('Unexpected conditions')
        for d in data['datasets']:
            a,b=d['conditions']['csv'],d['conditions']['paper']
            if a['csv_sha256']!=b['csv_sha256']:raise ValueError('Mismatched CSV')
            for condition in ['csv','paper']:
                saved=d['conditions'][condition]
                if saved['status']!='generated' or hashlib.sha256(saved['description'].encode()).hexdigest()!=saved['description_sha256']:
                    raise ValueError('Saved generation identity mismatch')
        runs.append(data)
    return runs


def verify_raw(raw,runs):
    plan=json.loads((raw/'experiment.json').read_text())
    if plan['status']!='generated' or plan['repeats']!=3:raise ValueError('Incomplete saved experiment')
    manifest={d['dataset_id']:d for d in json.loads((ROOT/'papers/manifest.json').read_text())['datasets']}
    checks=[];usage=[]
    for repeat,comparison in enumerate(runs,1):
        for d in comparison['datasets']:
            id=d['dataset_id'];payload_path=raw/id/'input.json';payload=json.loads(payload_path.read_text())
            if sha(payload_path)!=plan['input_sha256'][id]:raise ValueError('Saved input changed')
            questions=json.loads((raw/id/'questions.json').read_text())
            if len(questions)!=8 or any(not set(q['columns'])<=set(payload['columns'])for q in questions):raise ValueError('Invalid saved questions')
            hits=json.loads((raw/id/'retrieved_passages.json').read_text())
            if any(h['paper_id']!=manifest[id]['paper_id']for h in hits):raise ValueError('Wrong paper binding')
            evidence=context_text(hits);requests={}
            for condition in ['csv','paper']:
                folder=raw/id/condition/f'repeat_{repeat}';desc=(folder/'description.md').read_text();info=json.loads((folder/'generation.json').read_text())
                if desc!=d['conditions'][condition]['description']:raise ValueError('Public/raw description mismatch')
                if info['csv_sha256']!=d['conditions'][condition]['csv_sha256']:raise ValueError('Input hash mismatch')
                if info['used_readme_context']or info['used_stata_context']or info['used_paper_context']!=(condition=='paper'):raise ValueError('Condition contamination')
                req=json.loads((folder/'call_01.request.json').read_text());requests[condition]=req
                if req['model']!=plan['model']or req['temperature']!=plan['temperature']:raise ValueError('Generation settings differ')
                prompt=req['messages'][-1]['content']
                for key in ['csv_sample','content_profile','semantic_profile']:
                    if payload[key]not in prompt:raise ValueError('Profile/sample missing from actual request')
                if 'Target length: approximately 100 words.'not in prompt:raise ValueError('Length target differs')
                for call in info['calls']:
                    usage.append(dict(dataset_id=id,condition=condition,repeat=repeat,model=call['model'],seconds=call['seconds'],
                        prompt_tokens=call['usage']['prompt_tokens'],completion_tokens=call['usage']['completion_tokens']))
            c,p=requests['csv'],requests['paper']
            if c['messages'][0]!=p['messages'][0]:raise ValueError('System prompt differs')
            cp=c['messages'][-1]['content'];pp=p['messages'][-1]['content']
            if cp.count('(No external context supplied.)')!=1 or cp.replace('(No external context supplied.)',evidence)!=pp:
                raise ValueError('Prompts differ beyond external-context substitution')
            checks.append(dict(dataset_id=id,repeat=repeat,identical_except_paper_context=True,questions=8,retrieved_passages=len(hits),
                input_sha256=sha(payload_path),description_sha256={k:d['conditions'][k]['description_sha256']for k in ['csv','paper']}))
    return dict(pairs=checks,provider_usage_for_primary_generations=usage,raw_experiment_sha256=sha(raw/'experiment.json'),
                note='Old generation requests/responses were read only. No generation or judge API imported/called.')


def compute(runs,output,raw=None,bertscore=False):
    if output.exists():raise ValueError('Choose a new output folder')
    output.mkdir(parents=True);manifest=json.loads((ROOT/'papers/manifest.json').read_text())
    names={d['dataset_id']:d['name']for d in manifest['datasets']};queries=json.loads((ROOT/'evaluation/search_queries.json').read_text())
    from rouge_score.rouge_scorer import RougeScorer
    scorer=RougeScorer(['rouge1','rouge2','rougeL'],use_stemmer=True)
    searches=[];similarities=[];source_rows=[]
    if raw:(output/'matched_request_verification.json').write_text(json.dumps(verify_raw(raw,runs),indent=2)+'\n')
    for repeat,data in enumerate(runs,1):
        search=evaluate(data,queries['queries'],names);search['repeat']=repeat;searches.append(search)
        (output/f'search_repeat_{repeat}.json').write_text(json.dumps(search,indent=2)+'\n')
        rows=[]
        for d in data['datasets']:
            refpath=ROOT/'papers/reviewed_descriptions'/f"{d['dataset_id']}.md";ref=reference_body(refpath)
            for c in ['csv','paper']:
                text=clean_description(d['conditions'][c]['description']);scores=scorer.score(ref,text)
                row=dict(dataset_id=d['dataset_id'],condition=c,repeat=repeat,candidate=text,reference=ref,
                    candidate_words=len(text.split()),candidate_characters=len(text),reference_sha256=sha(refpath),
                    **{k+'_f1':v.fmeasure for k,v in scores.items()})
                rows.append(row);source_rows.append(row)
        similarities.append(rows)
    bert_status='not_requested'
    if bertscore:
        os.environ['HF_HUB_OFFLINE']='1';os.environ['TRANSFORMERS_OFFLINE']='1'
        from huggingface_hub import snapshot_download
        from bert_score import BERTScorer
        model='google-bert/bert-base-uncased';revision='86b5e0934494bd15c9632b12f734a8a67f723594'
        modelpath=snapshot_download(model,revision=revision,local_files_only=True)
        bert=BERTScorer(model_type=modelpath,num_layers=9,batch_size=4,device='cpu',idf=False,rescale_with_baseline=False)
        for row in source_rows:
            if any(len(bert._tokenizer.encode(row[key]))>512 for key in ['candidate','reference']):raise ValueError('BERT truncation risk')
        precision,recall,f1=bert.score([r['candidate']for r in source_rows],[r['reference']for r in source_rows])
        for row,p,r,f in zip(source_rows,precision.tolist(),recall.tolist(),f1.tolist()):
            row.update(bertscore_precision=p,bertscore_recall=r,bertscore_f1=f)
        bert_status=dict(status='recomputed_offline',model=model,revision=revision,num_layers=9,device='cpu',idf=False,rescale_with_baseline=False)
    for repeat,rows in enumerate(similarities,1):
        (output/f'similarity_repeat_{repeat}.json').write_text(json.dumps(dict(repeat=repeat,per_dataset=rows),indent=2)+'\n')
    metrics={}
    for mode in ['description_only','title_and_description']:
        for condition in ['csv','paper']:
            key=mode+':'+condition
            metrics[key]={}
            for metric in ['hit_at_1','hit_at_3','mrr','ndcg_at_3']:
                values=[next(r for r in s['summary']if r['mode']==mode and r['condition']==condition)[metric]for s in searches]
                metrics[key][metric]=dict(mean=statistics.mean(values),repeat_sample_std=statistics.stdev(values),per_repeat=values)
    similarity={}
    for condition in ['csv','paper']:
        selected=[r for r in source_rows if r['condition']==condition]
        similarity[condition]={m:statistics.mean(r[m]for r in selected)for m in ['candidate_words','candidate_characters','rouge1_f1','rouge2_f1','rougeL_f1']+(['bertscore_f1']if bertscore else[])}
    paired=[]
    for mode in ['description_only','title_and_description']:
        for id in names:
            ids={q['query_id']for q in queries['queries']if q['relevant_dataset']==id}
            values={c:[row['hit_at_1']for search in searches for row in search['per_query']if row['mode']==mode and row['condition']==c and row['query_id']in ids]for c in ['csv','paper']}
            paired.append(dict(mode=mode,dataset_id=id,csv=statistics.mean(values['csv']),paper=statistics.mean(values['paper']),delta=statistics.mean(values['paper'])-statistics.mean(values['csv'])))
    result=dict(primary_descriptions=60,matched_pairs=30,datasets=10,repeats=3,queries=40,search=metrics,similarity=similarity,
        bertscore=bert_status,paired_dataset_hit_at_1=paired,
        inputs={f'evaluation/matched_comparison_repeat_{r}.json':sha(ROOT/f'evaluation/matched_comparison_repeat_{r}.json')for r in [1,2,3]},
        query_sha256=sha(ROOT/'evaluation/search_queries.json'),versions={n:importlib.metadata.version(n)for n in ['rouge-score']+(['bert-score','torch','transformers']if bertscore else[])},
        limitation='Matched automatic generations only. Ten known datasets/five papers; authored development queries and references; provider repeats are not independent datasets. Similarity/search are not factual accuracy.')
    (output/'metric_summary.json').write_text(json.dumps(result,indent=2)+'\n')
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--raw-root',type=Path);p.add_argument('--output',type=Path,required=True);p.add_argument('--bertscore',action='store_true')
    a=p.parse_args()
    with patch('socket.socket',side_effect=RuntimeError('Network prohibited during saved-result evaluation'))as socket:
        result=compute(load_primary(),a.output,a.raw_root,a.bertscore)
    (a.output/'offline_receipt.json').write_text(json.dumps(dict(socket_attempts=socket.call_count,new_model_generation_calls=0,new_paid_calls=0),indent=2)+'\n')
    print(json.dumps(dict(search=result['search'],similarity=result['similarity'],bertscore=result['bertscore']),indent=2))
