"""Reference similarity for saved descriptions; these scores are not accuracy."""
import argparse
import hashlib
import importlib.metadata
import json
from pathlib import Path
import re
from description_search import clean_description, CONDITIONS, ROOT


def reference_body(path):
    text = path.read_text().split('\n\n', 1)[1]
    return text.split('\n\nSource:', 1)[0].strip()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--comparison', type=Path, default=ROOT/'evaluation/comparison.json')
    p.add_argument('--output', type=Path, default=ROOT/'evaluation/similarity_results.json')
    p.add_argument('--bertscore', action='store_true')
    p.add_argument('--model', default='google-bert/bert-base-uncased')
    p.add_argument('--revision', default='86b5e0934494bd15c9632b12f734a8a67f723594')
    a = p.parse_args()
    from rouge_score.rouge_scorer import RougeScorer
    scorer = RougeScorer(['rouge1', 'rouge2', 'rougeL'], use_stemmer=True)
    rows = []
    comparison = json.loads(a.comparison.read_text())
    conditions = comparison.get('condition_order', CONDITIONS)
    for d in comparison['datasets']:
        ref_path = ROOT/'papers/reviewed_descriptions'/f"{d['dataset_id']}.md"
        ref = reference_body(ref_path)
        for condition in conditions:
            saved = d['conditions'][condition]
            text = '' if saved['status'] == 'abstained' else clean_description(saved['description'])
            rouge = scorer.score(ref, text)
            rows.append(dict(dataset_id=d['dataset_id'], condition=condition, candidate=text,
                reference=ref, abstained=saved['status'] == 'abstained',
                candidate_words=len(text.split()), reference_words=len(ref.split()),
                reference_sha256=hashlib.sha256(ref_path.read_bytes()).hexdigest(),
                **{k+'_f1': v.fmeasure for k,v in rouge.items()}))
    settings = None
    if a.bertscore:
        from huggingface_hub import snapshot_download
        from bert_score import BERTScorer
        model_path = snapshot_download(a.model, revision=a.revision,
            allow_patterns=['config.json','model.safetensors','tokenizer.json','tokenizer_config.json','vocab.txt'])
        bert = BERTScorer(model_type=model_path, num_layers=9, batch_size=4,
                          device='cpu', idf=False, rescale_with_baseline=False)
        selected = [r for r in rows if r['candidate']]
        # The references are short; fail rather than silently truncate to 512 tokens.
        for r in selected:
            for field in ['candidate', 'reference']:
                if len(bert._tokenizer.encode(r[field])) > 512:
                    raise ValueError('BERTScore input exceeds 512 tokens')
        precision, recall, f1 = bert.score([r['candidate'] for r in selected], [r['reference'] for r in selected])
        for r,pr,rc,f in zip(selected,precision.tolist(),recall.tolist(),f1.tolist()):
            r.update(bertscore_precision=pr, bertscore_recall=rc, bertscore_f1=f)
        for r in rows:
            if not r['candidate']:
                r.update(bertscore_precision=0., bertscore_recall=0., bertscore_f1=0.)
        settings=dict(model=a.model, revision=a.revision, layers=9, idf=False,
                      rescale_with_baseline=False, device='cpu', empty_candidate_policy='all three scores zero')
    metrics = ['rouge1_f1','rouge2_f1','rougeL_f1'] + (['bertscore_f1'] if a.bertscore else [])
    summary = []
    for condition in conditions:
        selected = [r for r in rows if r['condition'] == condition]
        summary.append(dict(condition=condition, datasets=len(selected),
            mean_words=sum(r['candidate_words'] for r in selected)/len(selected),
            **{m:sum(r[m] for r in selected)/len(selected) for m in metrics}))
    result=dict(summary=summary, per_dataset=rows, bertscore_settings=settings,
        comparison_sha256=hashlib.sha256(a.comparison.read_bytes()).hexdigest(),
        versions={m:importlib.metadata.version(m) for m in ['rouge-score']+(['bert-score','torch','transformers'] if a.bertscore else [])},
        preprocessing='Remove bracket citations and deterministic dimension prefix; exclude source/status footers from reference text; empty text for abstentions.',
        limitations=['References are assistant-reviewed corrections derived from table documentation, not independent human labels.',
                     'Documentation-assisted generation receives that documentation; its similarity is source consistency, not held-out quality.',
                     'Different lengths and generation methods confound this descriptive comparison.',
                     'Overlap and contextual token similarity do not establish factual correctness.'])
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(summary,indent=2))


if __name__ == '__main__':
    main()
