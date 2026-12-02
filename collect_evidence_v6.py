"""Acquire two unused public tables; convert Stata using pandas without relabeling."""
import argparse,importlib.metadata,json
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request,urlopen
import pandas as pd
from local_codebook import sha


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--sources',type=Path,required=True);p.add_argument('--manifest',type=Path,required=True)
    a=p.parse_args()
    if a.sources.exists() or a.manifest.exists():p.error('Choose new destinations')
    if importlib.metadata.version('pandas')!='3.1.1':p.error('Use pandas 3.1.1 for this conversion')
    entries=json.loads((Path(__file__).parent/'local_prototype/evidence_v6/source_urls.json').read_text());result=[]
    a.sources.mkdir(parents=True)
    for e in entries:
        d=a.sources/e['dataset_id'];d.mkdir();assets={}
        for kind,url in [('data',e['data_url']),('documentation',e['documentation_url'])]:
            path=d/Path(urlparse(url).path).name
            with urlopen(Request(url,headers={'User-Agent':'NYU-local-dataset-research/1.0'}),timeout=60) as response:body=response.read(100_000_001)
            if len(body)>100_000_000:raise ValueError('Public file too large')
            path.write_bytes(body);assets[kind]=dict(filename=path.name,url=url,sha256=sha(path),bytes=len(body))
        csv=(d/assets['data']['filename']).with_suffix('.csv')
        frame=pd.read_stata(d/assets['data']['filename'],convert_categoricals=False)
        frame.to_csv(csv,index=False,lineterminator='\n')
        result.append(dict(dataset_id=e['dataset_id'],project=e['study'],csv_filename=csv.name,csv_sha256=sha(csv),
            data=assets['data'],documentation=assets['documentation'],rows=len(frame),columns=len(frame.columns),
            conversion=dict(format='stata',convert_categoricals=False,pandas='3.1.1')))
    a.manifest.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps([{k:e[k] for k in ['dataset_id','rows','columns']} for e in result],indent=2))
