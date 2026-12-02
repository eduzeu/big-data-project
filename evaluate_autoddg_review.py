"""Validate saved workflow artifacts and report counts, not factual accuracy."""
from collections import Counter
import json
from pathlib import Path
from autoddg_review import text_sha
from local_codebook import sha


if __name__=='__main__':
    root=Path(__file__).parent;folder=root/'audit';execution=json.loads((folder/'development_results/execution.json').read_text())
    originals={d['dataset_id']:d['conditions']['csv_baseline'] for d in json.loads((root/'evaluation/comparison.json').read_text())['datasets']}
    for name,expected in execution['modules'].items():
        if sha(root/name)!=expected:raise ValueError('Workflow module changed: '+name)
    labels=Counter();alerts=Counter();rows=[]
    for entry in execution['results']:
        id=entry['dataset_id'];file=folder/'development_packets'/(id+'.json');packet=json.loads(file.read_text())
        result=json.loads((folder/'development_results'/id/'audit_and_revision.json').read_text())
        if sha(file)!=result['packet_sha256']:raise ValueError('Review packet changed')
        if packet['baseline']!=originals[id]['description'] or packet['baseline_sha256']!=originals[id]['description_sha256']:raise ValueError('Original AutoDDG output changed')
        facts={f['fact_id']:f for f in packet['facts']}
        if set(result['included_fact_ids'])!=set(facts):raise ValueError('Development fact unexpectedly omitted')
        if result['words']>120 or not result['verification']['source_files_verified']:raise ValueError('Unverified/budget failure')
        for edit in result['edits']:
            if edit['operation']=='add_reviewed_fact' and edit['text']!=facts[edit['fact_id']]['text']:raise ValueError('Unsupported added text')
            if edit['operation']=='keep' and edit['text'] not in packet['baseline']:raise ValueError('Preserved text changed')
        for c in result['audit']['imported_target_reviews']:labels[c['label']]+=1
        for sentence in result['audit']['sentence_audit']:
            for warning in sentence['rule_alerts']:alerts[warning['rule']]+=1
        rows.append(entry)
    controls={}
    for name,expected in [('conflict_control_results','blocked_source_conflict'),('unreviewed_control_results','blocked_no_reviewed_facts')]:
        files=list((folder/name).glob('*/audit_and_revision.json'));r=json.loads(files[0].read_text())
        if r['status']!=expected or r['description'] is not None:raise ValueError('Safety control did not block')
        receipt=json.loads((folder/name/'execution.json').read_text())
        if receipt['socket_attempts'] or receipt['model_calls'] or receipt['paid_api_calls']:raise ValueError('Unexpected control activity')
        controls[name]=expected
    if execution['socket_attempts'] or execution['model_calls'] or execution['paid_api_calls']:raise ValueError('Unexpected generation activity')
    summary=dict(saved_AutoDDG_baselines=len(rows),reviewed_assertions_reused=sum(len(x['included_fact_ids']) for x in rows),
        verified_source_quotes=sum(x['verified_quotes'] for x in rows),whole_sentences_preserved=sum(x['kept_sentences'] for x in rows),
        sentences_removed_from_draft=sum(x['removed_sentences'] for x in rows),automatic_candidate_warnings=dict(alerts),
        imported_prior_review_labels=dict(labels),controls=controls,software_tests=95,
        average_words=dict(original=sum(x['baseline_words'] for x in rows)/len(rows),draft=sum(x['revision_words'] for x in rows)/len(rows)),
        model_calls=0,paid_api_calls=0,generation_socket_attempts=0,
        conclusion='A working annotation-assisted audit/revision stage. No new semantic accuracy score or improvement of the AutoDDG model is established.')
    (folder/'summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
