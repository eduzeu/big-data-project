"""Pinned-input local comparison, including extraction/selection ablations."""
import argparse
import copy
import json
from pathlib import Path
from unittest.mock import patch
import pdfplumber
import evidence_pipeline_v5 as new
import fact_selection as old
from structured_codebook_v3 import describe as old_extract
from local_codebook import norm,sha

MODULES=['evidence_pipeline_v5.py','fact_selection.py','structured_codebook_v3.py','local_codebook.py','run_evidence_pipeline_v5.py']


def render(result,selector,budget=120):
    result=copy.deepcopy(result)
    prefix=f"This dataset contains {result['rows']:,} rows and {len(result['columns'])} columns."
    chosen=selector(result['records'],budget-len(prefix.split()))
    result.update(selected_evidence=[r['evidence_id'] for r in chosen],
                  description='\n\n'.join([prefix]+[(r['field_pattern']+': ' if r.get('field_pattern') else '')+r['quote'] for r in chosen]))
    if len(result['description'].split())>budget:raise AssertionError('Word budget exceeded')
    return result


def run(manifest,sources,output):
    if output.exists():raise ValueError('Choose a new output folder')
    entries=json.loads(manifest.read_text())
    for entry in entries:
        directory=sources/entry['dataset_id']
        for filename,expected in [(entry['csv_filename'],entry['csv_sha256']),
                                  (entry['documentation']['filename'],entry['documentation']['sha256'])]:
            if sha(directory/filename)!=expected:raise ValueError('Source hash mismatch: '+filename)
    output.mkdir(parents=True);summary=[]
    for entry in entries:
        directory=sources/entry['dataset_id'];csv=directory/entry['csv_filename'];pdf=directory/entry['documentation']['filename']
        with patch('socket.socket',side_effect=RuntimeError('Generation network disabled')) as socket:
            # Extract once per parser; hold evidence constant in each selector ablation.
            old_evidence=old_extract(csv,pdf,120)
            new_evidence=new.extract(csv,pdf)
            conditions={
                'v4':render(old_evidence,old.select),
                'extraction_only':render(new_evidence,old.select),
                'selection_only':render(old_evidence,new.select),
                'v5':render(new_evidence,new.select),
            }
        receipts={}
        with pdfplumber.open(pdf) as document:
            for method,result in conditions.items():
                for item in result['records']:
                    source=norm(document.pages[item['page']-1].crop(item['bbox']).extract_text() or '')
                    if item['quote'] not in source:raise AssertionError('Source-span mismatch: '+method+'/'+item['evidence_id'])
                chosen=[r for r in result['records'] if r['evidence_id'] in result['selected_evidence']]
                available=set().union(*(new.roles(r) for r in result['records'])) if result['records'] else set()
                covered=set().union(*(new.roles(r) for r in chosen)) if chosen else set()
                result.update(condition=method,word_budget=120,model_calls=0,paid_api_calls=0,
                              available_but_unselected_roles=sorted(available-covered),
                              unselected_evidence=[r['evidence_id'] for r in result['records'] if r not in chosen])
                dest=output/entry['dataset_id']/method;dest.mkdir(parents=True)
                (dest/'description.json').write_text(json.dumps(result,indent=2)+'\n')
                (dest/'description.md').write_text(result['description']+'\n')
                receipts[method]=dict(words=len(result['description'].split()),records=len(result['records']),
                    verified_spans=len(result['records']),selected_evidence=result['selected_evidence'])
        summary.append(dict(dataset_id=entry['dataset_id'],conditions=receipts,socket_attempts=socket.call_count,model_calls=0,paid_api_calls=0))
    receipt=dict(manifest_sha256=sha(manifest),modules={name:sha(Path(__file__).parent/name) for name in MODULES},results=summary)
    (output/'execution.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(summary,indent=2))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--manifest',type=Path,required=True);p.add_argument('--sources',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
    args=p.parse_args();run(args.manifest,args.sources,args.output)


if __name__=='__main__':main()
