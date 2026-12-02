"""Validate frozen experiments and count explicit, source-reviewed judgments.

This does not judge semantic accuracy automatically.
"""
from collections import Counter
import json
from pathlib import Path
from local_codebook import sha


def check_experiment(folder,results_name,methods):
    root=Path(__file__).parent
    freeze=json.loads((folder/'freeze.json').read_text())
    for name,expected in freeze['modules'].items():
        if sha(root/name)!=expected:raise ValueError('Frozen module changed: '+name)
    evaluation=json.loads((folder/'evaluation_freeze.json').read_text())
    for name,key in [('test_sources.json','sources_sha256'),('test_checks.json','checks_sha256')]:
        if sha(folder/name)!=evaluation[key]:raise ValueError('Pre-generation artifact changed: '+name)
    checks=json.loads((folder/'test_checks.json').read_text())['checks']
    expected={(c['dataset_id'],c['id']) for c in checks}
    review=json.loads((folder/'review.json').read_text());seen=set();counts={m:Counter() for m in methods}
    for c in review['checks']:
        key=(c['dataset_id'],c['id'])
        if key in seen:raise ValueError('Duplicate review')
        seen.add(key)
        for method in methods:
            label=c['labels'][method]
            if label not in {'supported','partial','omitted','contradicted','ambiguous'}:raise ValueError('Invalid label')
            counts[method][label]+=1
    if seen!=expected:raise ValueError('Review/check coverage mismatch')
    receipt=json.loads((folder/results_name/'execution.json').read_text())
    if receipt['modules']!=freeze['modules']:raise ValueError('Execution module mismatch')
    if receipt['manifest_sha256']!=evaluation['sources_sha256']:raise ValueError('Execution source mismatch')
    for entry in receipt['results']:
        if entry['socket_attempts'] or entry['model_calls'] or entry['paid_api_calls']:raise ValueError('Unexpected generation activity')
        for method in methods:
            r=json.loads((folder/results_name/entry['dataset_id']/method/'description.json').read_text())
            if len(r['description'].split())>120:raise ValueError('Word budget exceeded')
            records={f['evidence_id']:f for f in r['records']}
            selected=set(r['selected_evidence'])
            if not selected<=set(records):raise ValueError('Unknown evidence ID')
            for id in selected:
                dependency=records[id].get('requires_evidence')
                if dependency and dependency not in selected:raise ValueError('Missing evidence dependency')
    return dict(checks=len(expected),counts={m:dict(v) for m,v in counts.items()},
                model_calls=0,paid_api_calls=0,generation_socket_attempts=0)


def main():
    root=Path(__file__).parent/'local_prototype'
    first=check_experiment(root/'evidence_v5','unseen_results',['v4','extraction_only','selection_only','v5'])
    latest=check_experiment(root/'evidence_v6','unused_table_results',['v4','v5','v6'])
    first['interpretation']='Failed unseen-study test; subsequently moved into development.'
    latest['interpretation']='Unused tables/codebooks in known study families; modest targeted gain, not broad new-study generalization or independently rated accuracy.'
    (root/'evidence_v5/summary.json').write_text(json.dumps(first,indent=2)+'\n')
    (root/'evidence_v6/summary.json').write_text(json.dumps(latest,indent=2)+'\n')
    print(json.dumps(dict(v5_unseen=first,v6_unused_tables=latest),indent=2))


if __name__=='__main__':main()
