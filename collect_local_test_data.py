"""Download only the pinned public test sources; no model/API credentials used."""
import argparse
import hashlib
import json
from pathlib import Path
import urllib.request

ROOT=Path(__file__).resolve().parent


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def collect(version,output):
    suffix='' if version=='v1' else '_v2'
    manifest=json.loads((ROOT/f'local_prototype/test_sources{suffix}.json').read_text())
    for d in manifest:
        folder=output/d['dataset_id'];folder.mkdir(parents=True,exist_ok=True)
        for kind in ['data','documentation']:
            source=d[kind];target=folder/source['filename']
            if not target.exists():
                request=urllib.request.Request(source['url'],headers={'User-Agent':'BigDataProjectLocalPrototype/1.0'})
                with urllib.request.urlopen(request,timeout=120) as response:content=response.read(50*1024*1024+1)
                if len(content)>50*1024*1024:raise ValueError('Source exceeds 50MB')
                if hashlib.sha256(content).hexdigest()!=source['sha256']:raise ValueError('Public source changed; do not silently replace the frozen test')
                target.write_bytes(content)
            if sha(target)!=source['sha256']:raise ValueError('Cached input changed')
        if d.get('conversion'):
            import pandas as pd
            conversion=d['conversion']
            if pd.__version__!=conversion['pandas_version']:raise ValueError('Use the recorded pandas version for the Excel conversion')
            csv=folder/d['csv_filename']
            if not csv.exists():pd.read_excel(folder/d['data']['filename'],engine='xlrd',sheet_name=0).to_csv(csv,index=False)
            if sha(csv)!=d['csv_sha256']:raise ValueError('Converted CSV differs from frozen test')
        print(d['dataset_id'],'source hashes verified',flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--version',choices=['v1','v2'],default='v2')
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args();collect(a.version,a.output)
