"""Run frozen old/new selectors on pinned local CSV/PDF pairs, with sockets blocked."""
import argparse
import json
from pathlib import Path
from unittest.mock import patch
import pdfplumber
from fact_selection import describe
from structured_codebook_v3 import describe as previous
from local_codebook import norm, sha


def run(manifest, sources, output):
    if output.exists():
        raise ValueError('Choose a new output directory')
    entries = json.loads(manifest.read_text())
    # Validate the entire input set before writing results.
    for entry in entries:
        directory = sources / entry['dataset_id']
        for filename, expected in [(entry['csv_filename'],entry['csv_sha256']),
                                   (entry['documentation']['filename'],entry['documentation']['sha256'])]:
            if sha(directory/filename) != expected:
                raise ValueError('Source hash mismatch: '+entry['dataset_id']+'/'+filename)
    output.mkdir(parents=True)
    summary=[]
    for entry in entries:
        directory=sources/entry['dataset_id']
        csv=directory/entry['csv_filename'];pdf=directory/entry['documentation']['filename']
        receipts={}
        for method,function in [('v3',previous),('v4',describe)]:
            with patch('socket.socket',side_effect=RuntimeError('Network disabled during generation')) as socket:
                result=function(csv,pdf,120)
            verified=0
            with pdfplumber.open(pdf) as document:
                for record in result['records']:
                    source=norm(document.pages[record['page']-1].crop(record['bbox']).extract_text() or '')
                    if record['quote'] not in source:
                        raise AssertionError('Quote missing from source region: '+record['evidence_id'])
                    verified+=1
            dest=output/entry['dataset_id']/method
            dest.mkdir(parents=True)
            (dest/'description.json').write_text(json.dumps(result,indent=2)+'\n')
            (dest/'description.md').write_text(result['description']+'\n')
            receipts[method]=dict(words=len(result['description'].split()),
                selected_evidence=result['selected_evidence'], extracted_records=len(result['records']),
                verified_source_spans=verified,socket_attempts=socket.call_count,
                model_calls=0,paid_api_calls=0)
        summary.append(dict(dataset_id=entry['dataset_id'],methods=receipts))
    (output/'execution.json').write_text(json.dumps(dict(manifest_sha256=sha(manifest),
        modules={name:sha(Path(__file__).parent/name) for name in
                 ['fact_selection.py','structured_codebook_v3.py','local_codebook.py','run_fact_selection.py']},
        results=summary),indent=2)+'\n')
    print(json.dumps(summary,indent=2))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest',type=Path,required=True)
    parser.add_argument('--sources',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    run(args.manifest,args.sources,args.output)


if __name__=='__main__':main()
