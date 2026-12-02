"""Audit saved prose and assemble review-gated drafts without model calls."""
import argparse,json
from pathlib import Path
from unittest.mock import patch
import autoddg_review as tool
from local_codebook import sha


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--packets',type=Path,required=True);p.add_argument('--source-inputs',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True);p.add_argument('--word-budget',type=int,default=120)
    a=p.parse_args()
    if a.output.exists():p.error('Choose a new output directory')
    if a.word_budget<30:p.error('Use at least 30 words')
    inputs=sorted(a.packets.glob('*.json')) if a.packets.is_dir() else [a.packets]
    results=[];all_outputs=[]
    with patch('socket.socket',side_effect=RuntimeError('Network disabled during audit/revision')) as socket:
        for file in inputs:
            packet=json.loads(file.read_text());receipt=tool.validate(packet,a.source_inputs)
            result=tool.revise(packet,receipt,a.word_budget)
            all_outputs.append((packet,result,receipt))
        if len({p['dataset_id'] for p,_,_ in all_outputs})!=len(all_outputs):raise ValueError('Duplicate dataset IDs')
        # Nothing is written until all provenance validation succeeds.
        a.output.mkdir(parents=True)
        for packet,result,receipt in all_outputs:
            d=a.output/packet['dataset_id'];d.mkdir()
            (d/'audit_and_revision.json').write_text(json.dumps(dict(packet_sha256=sha(next(f for f in inputs if json.loads(f.read_text())['dataset_id']==packet['dataset_id'])),verification=receipt,**result),indent=2)+'\n')
            (d/'original.md').write_text(packet['baseline']+'\n')
            if result['description']:(d/'revised.md').write_text(result['description']+'\n')
            notes=['# Evidence checklist: '+packet['dataset_id'],'','Status: '+result['status'],'','These states reflect the reviewed packet, not exhaustive documentation coverage.','']
            for category,entry in result.get('checklist',result['audit']['checklist']).items():
                notes.append('- '+category+': '+entry['state']+'; facts: '+', '.join(entry['fact_ids']))
            notes+=['','## Edit trace','']
            for edit in result['edits']:notes.append('- '+edit['operation']+': '+edit.get('text',''))
            (d/'checklist_and_edits.md').write_text('\n'.join(notes)+'\n')
            results.append(dict(dataset_id=packet['dataset_id'],baseline_origin=packet['baseline_origin'],status=result['status'],
                baseline_words=len(packet['baseline'].split()),revision_words=len((result['description'] or '').split()),
                verified_quotes=receipt['verified_quotes'],kept_sentences=sum(e['operation']=='keep' for e in result['edits']),
                removed_sentences=sum(e['operation']=='remove_from_draft' for e in result['edits']),
                included_fact_ids=result.get('included_fact_ids',[]),unresolved_essential_fact_ids=result.get('unresolved_essential_fact_ids',[])))
    summary=dict(version=tool.VERSION,results=results,socket_attempts=socket.call_count,model_calls=0,paid_api_calls=0,
        modules={name:sha(Path(__file__).parent/name) for name in ['autoddg_review.py','prepare_autoddg_review.py','run_autoddg_review.py']},
        limitation='Deterministic review-gated workflow over reused facts/annotations. No automatic semantic evaluation or new model-quality experiment.')
    (a.output/'execution.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
