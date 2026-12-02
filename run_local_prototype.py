"""Replay the frozen, free four-table test with outbound sockets disabled."""
import argparse
import hashlib
import json
import importlib.util
from pathlib import Path
from unittest.mock import patch
from local_codebook import describe,sha,norm

ROOT=Path(__file__).resolve().parent


def run(inputs,output,version='v2'):
    suffix='' if version=='v1' else '_v2'
    source=ROOT/('local_codebook_v1.py' if version=='v1' else 'local_codebook.py')
    spec=importlib.util.spec_from_file_location('frozen_local_generator',source)
    generator=importlib.util.module_from_spec(spec);spec.loader.exec_module(generator)
    freeze=json.loads((ROOT/f'local_prototype/freeze{suffix}.json').read_text())
    evaluation=json.loads((ROOT/f'local_prototype/evaluation_freeze{suffix}.json').read_text())
    if sha(source)!=freeze['generator_sha256'] or freeze['generator_sha256']!=evaluation['generator_sha256']:
        raise ValueError('Generator changed after freeze; preserve this test and declare a new development cycle')
    if sha(ROOT/f'local_prototype/evaluation_plan{suffix}.json')!=evaluation['evaluation_sha256']:raise ValueError('Evaluation plan changed')
    if output.exists() and any(output.iterdir()):raise ValueError('Choose a new output folder')
    manifest=json.loads((ROOT/f'local_prototype/test_sources{suffix}.json').read_text())
    known={d['csv_sha256'] for d in json.loads((ROOT/'experiments/data_validation.json').read_text())}
    if version=='v2':known.update(d['csv_sha256'] for d in json.loads((ROOT/'local_prototype/test_sources.json').read_text()))
    output.mkdir(parents=True,exist_ok=True);summary=[]
    with patch('socket.socket',side_effect=RuntimeError('Outbound network is disabled during generation')):
        for d in manifest:
            csv=inputs/d['dataset_id']/d['csv_filename'];pdf=inputs/d['dataset_id']/d['documentation']['filename']
            if sha(csv)!=d['csv_sha256'] or sha(csv) in known:raise ValueError('Changed input or development CSV reused')
            if sha(pdf)!=d['documentation']['sha256']:raise ValueError('Changed documentation')
            folder=output/d['dataset_id'];folder.mkdir()
            results={}
            for condition,doc in [('schema_only',None),('codebook',pdf)]:
                value=generator.describe(csv,doc,freeze['word_budget'])
                if doc:
                    from pypdf import PdfReader
                    pages={i:norm(p.extract_text(extraction_mode='layout') or '') for i,p in enumerate(PdfReader(pdf).pages,1)}
                    for e in value['excerpts']:
                        if norm(e['quote']) not in pages[e['page']]:raise ValueError('Excerpt is not contiguous source text')
                (folder/f'{condition}.json').write_text(json.dumps(value,indent=2)+'\n')
                (folder/f'{condition}.md').write_text(value['description']+'\n')
                results[condition]=dict(words=len(value['description'].split()),excerpts=len(value['excerpts']),
                    rows=value['rows'],columns=len(value['columns']),candidate_count=value.get('candidate_count',0))
                print(d['dataset_id'],condition,results[condition],flush=True)
            summary.append(dict(dataset_id=d['dataset_id'],project=d['project'],results=results))
    receipt=dict(status='complete',version=version,model_calls=0,paid_api_calls=0,network_calls_during_generation=0,
        outbound_sockets_disabled=True,generator_sha256=freeze['generator_sha256'],
        evaluation_sha256=evaluation['evaluation_sha256'],datasets=summary,
        note='Source downloads are a separate free acquisition step. Tables are disjoint from development inputs. Version 1 has four tables across three projects, with two credit tables sharing a codebook. Version 2 has two additional projects, after the version-1 tests became development data. No AutoDDG API baseline was generated.')
    (output/'execution.json').write_text(json.dumps(receipt,indent=2)+'\n')
    return receipt


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
    p.add_argument('--version',choices=['v1','v2'],default='v2')
    a=p.parse_args();run(a.inputs,a.output,a.version)
