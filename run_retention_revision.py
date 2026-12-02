"""Run the reviewed fact-retention policy without models or network calls."""
import argparse,json
from pathlib import Path
from unittest.mock import patch
from local_codebook import sha
import revision_policy_v2 as policy


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--packets',type=Path,required=True);p.add_argument('--source-inputs',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True);p.add_argument('--word-budget',type=int,default=120)
    a=p.parse_args()
    if a.output.exists():p.error('Choose a new output folder')
    if a.word_budget<30:p.error('Use at least 30 words')
    files=sorted(a.packets.glob('*.json')) if a.packets.is_dir()else[a.packets]
    work=[]
    with patch('socket.socket',side_effect=RuntimeError('Network disabled during revision'))as socket:
        for file in files:
            packet=json.loads(file.read_text());verification=policy.validate_packet(packet,a.source_inputs)
            result=policy.revise(packet,verification,a.word_budget);work.append((file,packet,verification,result))
        if len({p['dataset_id']for _,p,_,_ in work})!=len(work):raise ValueError('Duplicate dataset IDs')
        a.output.mkdir(parents=True);receipt=[]
        for file,packet,verification,result in work:
            d=a.output/packet['dataset_id'];d.mkdir()
            (d/'result.json').write_text(json.dumps(dict(packet_sha256=sha(file),verification=verification,**result),indent=2)+'\n')
            if result['description']:
                (d/'brief.md').write_text(result['description']+'\n');(d/'full.md').write_text(result['full_description']+'\n')
            receipt.append(dict(dataset_id=packet['dataset_id'],status=result['status'],brief_words=result.get('brief_words'),full_words=result.get('full_words'),
                facts_in_brief=len(result.get('included_fact_ids',[])),facts_in_full=len(result.get('full_included_fact_ids',[])),
                brief_omissions=len(result.get('brief_omissions',[])),verified_pdf_quotes=verification['verified_quotes'],verified_csv_checks=len(verification['csv_checks'])))
    modules=['revision_policy_v2.py','prepare_retention_packets.py','run_retention_revision.py','autoddg_review.py','second_review/review_utils.py']
    result=dict(policy=policy.VERSION,word_budget=a.word_budget,results=receipt,modules={n:sha(Path(__file__).parent/n)for n in modules},
        generation_socket_attempts=socket.call_count,model_calls=0,paid_api_calls=0,
        limitation='Known development inputs and assistant-reviewed wordings; this is a policy/provenance test, not independently scored factual accuracy.')
    (a.output/'execution.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
