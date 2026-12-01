"""Validate frozen-run identities and count the explicitly manual source review."""
from collections import Counter
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def evaluate():
    root=ROOT/'local_prototype';review=json.loads((root/'review.json').read_text())
    totals={};records=[];combined=['# Local prototype outputs and review','',review['method'],'']
    for item in review['reviews']:
        version=item['version'];ident=item['dataset_id'];suffix='' if version=='v1' else '_v2'
        freeze=json.loads((root/f'freeze{suffix}.json').read_text())
        efreeze=json.loads((root/f'evaluation_freeze{suffix}.json').read_text())
        plan=json.loads((root/f'evaluation_plan{suffix}.json').read_text())
        if digest(root/f'evaluation_plan{suffix}.json')!=efreeze['evaluation_sha256']:raise ValueError('Target plan changed')
        source=ROOT/('local_codebook_v1.py' if version=='v1' else 'local_codebook.py')
        if digest(source)!=freeze['generator_sha256']:raise ValueError('Frozen rules changed')
        folder=root/f'results_{version}'/ident
        output=json.loads((folder/'codebook.json').read_text());baseline=json.loads((folder/'schema_only.json').read_text())
        if output['code_sha256']!=freeze['generator_sha256']:raise ValueError('Output used different rules')
        if output['csv_sha256']!=baseline['csv_sha256']:raise ValueError('Comparator input changed')
        checks=next(d['checks'] for d in plan['datasets'] if d['dataset_id']==ident)
        if {c['check_id'] for c in checks}!={c['check_id'] for c in item['checks']}:raise ValueError('Review does not cover the frozen targets')
        if {e['evidence_id'] for e in output['excerpts']}!={e['evidence_id'] for e in item['excerpt_review']}:raise ValueError('Review omitted an emitted excerpt')
        if any(c['baseline_label']!='omitted' for c in item['checks']):raise ValueError('Unexpected schema-only annotation')
        allowed={'supported','partial','omitted','incorrect','ambiguous'}
        if any(c['prototype_label'] not in allowed for c in item['checks']):raise ValueError('Invalid label')
        semantic={'supported','contradicted','unsupported','ambiguous'}
        if any(c['label'] not in semantic for c in item['excerpt_review']):raise ValueError('Invalid support label')
        counts=Counter(c['prototype_label'] for c in item['checks']);support=Counter(c['label'] for c in item['excerpt_review'])
        t=totals.setdefault(version,dict(targets=Counter(),excerpt_support=Counter(),tables=0))
        t['targets'].update(counts);t['excerpt_support'].update(support);t['tables']+=1
        records.append(dict(version=version,dataset_id=ident,prototype_target_labels=dict(counts),
            baseline_target_labels={'omitted':len(checks)},excerpt_labels=dict(support),
            baseline_words=len(baseline['description'].split()),prototype_words=len(output['description'].split()),
            rows=output['rows'],columns=len(output['columns'])))
        combined+=['## '+version+' — '+ident,'','### Schema-only comparator','',baseline['description'],'','### Frozen prototype output','',output['description'],'','### Target review','','| Target | Result | Reason |','| --- | --- | --- |']
        for target,c in zip(checks,item['checks']):combined.append(f"| {target['target']} | {c['prototype_label']} | {c['reason']} |")
        combined+=['','### Excerpt support','','| Excerpt | Result | Reason |','| --- | --- | --- |']
        for e in item['excerpt_review']:combined.append(f"| {e['evidence_id']} | {e['label']} | {e['reason']} |")
        combined+=['']
    result=dict(method=review['method'],paid_api_calls=0,model_calls=0,
        versions={k:dict(tables=v['tables'],prototype_targets=dict(v['targets']),
            schema_only_targets={'omitted':sum(v['targets'].values())},excerpt_support=dict(v['excerpt_support'])) for k,v in totals.items()},
        datasets=records,limitations=['Small development process with assistant-authored source checks and same-assistant review, not blind or independent.',
            'The schema-only comparator is conservative and contains no semantic definitions; these are not new AutoDDG baseline results.',
            'Version-1 test tables became development inputs for version 2; do not pool the versions as independent evidence for one frozen model.',
            'Both conditions have a 120-word ceiling, but the schema-only comparator uses fewer words. Input information differs.',
            'Verbatim text can still be attached to the wrong field; exact-source provenance alone is not accuracy.',
            'Five supported excerpts in the second test are too few to establish a general accuracy rate.'])
    (root/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
    (root/'OUTPUTS_AND_REVIEW.md').write_text('\n'.join(combined)+'\n')
    print(json.dumps(result['versions'],indent=2))
    return result


if __name__=='__main__':evaluate()
