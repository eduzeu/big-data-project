"""Compare fixed v4/v5/v6 pipelines locally on hash-pinned inputs."""
import argparse,json
from pathlib import Path
from unittest.mock import patch
import pdfplumber
import fact_selection as v4
import evidence_pipeline_v5 as v5
import evidence_pipeline_v6 as v6
from local_codebook import norm,sha

MODULES=['evidence_pipeline_v6.py','evidence_pipeline_v5.py','fact_selection.py','structured_codebook_v3.py','local_codebook.py','run_evidence_pipeline_v6.py']


def run(manifest,sources,output):
    if output.exists():raise ValueError('Choose a new output directory')
    entries=json.loads(manifest.read_text())
    for e in entries:
        d=sources/e['dataset_id']
        for filename,expected in [(e['csv_filename'],e['csv_sha256']),(e['documentation']['filename'],e['documentation']['sha256'])]:
            if sha(d/filename)!=expected:raise ValueError('Source hash mismatch: '+filename)
    output.mkdir(parents=True);summaries=[]
    for e in entries:
        d=sources/e['dataset_id'];csv=d/e['csv_filename'];pdf=d/e['documentation']['filename'];results={}
        with patch('socket.socket',side_effect=RuntimeError('Generation network disabled')) as socket:
            for method,module in [('v4',v4),('v5',v5),('v6',v6)]:
                r=module.describe(csv,pdf,120)
                with pdfplumber.open(pdf) as document:
                    for field in r['records']:
                        source=norm(document.pages[field['page']-1].crop(field['bbox']).extract_text() or '')
                        if field['quote'] not in source:raise AssertionError(method+' source mismatch '+field['evidence_id'])
                dest=output/e['dataset_id']/method;dest.mkdir(parents=True)
                (dest/'description.json').write_text(json.dumps(r,indent=2)+'\n');(dest/'description.md').write_text(r['description']+'\n')
                results[method]=dict(words=len(r['description'].split()),records=len(r['records']),verified_spans=len(r['records']),selected_evidence=r['selected_evidence'])
        summaries.append(dict(dataset_id=e['dataset_id'],conditions=results,socket_attempts=socket.call_count,model_calls=0,paid_api_calls=0))
    receipt=dict(manifest_sha256=sha(manifest),modules={name:sha(Path(__file__).parent/name) for name in MODULES},results=summaries)
    (output/'execution.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(summaries,indent=2))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--manifest',type=Path,required=True);p.add_argument('--sources',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
    a=p.parse_args();run(a.manifest,a.sources,a.output)
