"""Validate the frozen experiment and summarize explicit source-review labels.

This script validates artifacts/counts; it does not perform semantic judging.
"""
from collections import Counter
import json
from pathlib import Path
from local_codebook import sha


def main():
    root=Path(__file__).parent
    folder=root/'local_prototype/selection_v4'
    freeze=json.loads((folder/'freeze.json').read_text())
    for name,expected in freeze['modules'].items():
        if sha(root/name)!=expected:raise ValueError('Frozen module changed: '+name)
    evaluation=json.loads((folder/'evaluation_freeze.json').read_text())
    for name,key in [('test_checks.json','checks_sha256'),('test_sources.json','sources_sha256')]:
        if sha(folder/name)!=evaluation[key]:raise ValueError('Pre-generation artifact changed: '+name)
    checks=json.loads((folder/'test_checks.json').read_text())['checks']
    expected={(c['dataset_id'],c['id']) for c in checks}
    review=json.loads((folder/'review.json').read_text())
    found=set();counts={m:Counter() for m in ['v3','v4']};by_dataset=[]
    for dataset in review['reviews']:
        totals={m:Counter() for m in counts}
        for check in dataset['checks']:
            key=(dataset['dataset_id'],check['id'])
            if key in found:raise ValueError('Duplicate review')
            found.add(key)
            for method in counts:
                label=check[method]
                if label not in {'supported','partial','omitted','contradicted','ambiguous'}:
                    raise ValueError('Invalid review label')
                counts[method][label]+=1;totals[method][label]+=1
        for method in counts:
            result=json.loads((folder/'unseen_results'/dataset['dataset_id']/method/'description.json').read_text())
            if len(result['description'].split())>120:raise ValueError('Budget exceeded')
            selected=set(result['selected_evidence'])
            excerpt_review=dataset['selected_excerpt_review'][method]
            if set(excerpt_review['supported'])!=selected or excerpt_review['other']:
                raise ValueError('Selected-excerpt review mismatch')
            if method=='v4' and result['selector_sha256']!=freeze['modules']['fact_selection.py']:
                raise ValueError('Selector was not the frozen version')
            if method=='v4' and result['parser_sha256']!=freeze['modules']['structured_codebook_v3.py']:
                raise ValueError('Parser changed')
        by_dataset.append(dict(dataset_id=dataset['dataset_id'],counts={k:dict(v) for k,v in totals.items()}))
    if found!=expected:raise ValueError('Review/check coverage mismatch')
    receipt=json.loads((folder/'unseen_results/execution.json').read_text())
    for name,expected_hash in freeze['modules'].items():
        if receipt['modules'][name]!=expected_hash:raise ValueError('Execution module hash mismatch')
    for entry in receipt['results']:
        for method in counts:
            if entry['methods'][method]['socket_attempts'] or entry['methods'][method]['model_calls'] or entry['methods'][method]['paid_api_calls']:
                raise ValueError('Unexpected network/model activity')
    summary=dict(checks=len(expected),counts={k:dict(v) for k,v in counts.items()},datasets=by_dataset,
                 code_frozen_before_test_sources=True,checks_frozen_before_generation=True,
                 generation_socket_attempts=0,model_calls=0,paid_api_calls=0,
                 interpretation='Two unseen-study tables; ten targeted, same-assistant source reviews. v4 does not outperform v3 here.')
    (folder/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))


if __name__=='__main__':main()
