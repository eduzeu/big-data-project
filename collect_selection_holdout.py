"""Download two pinned public-study inputs and convert Excel sheet 0 or Stata to CSV.

Acquisition is separate from generation. It calls no models or paid services.
"""
import argparse
import importlib.metadata
import json
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, urlopen
import pandas as pd
from local_codebook import sha


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--manifest',type=Path,required=True)
    args=p.parse_args()
    if args.output.exists() or args.manifest.exists():
        p.error('Choose new destinations to preserve previous downloads')
    versions={name:importlib.metadata.version(name) for name in ['pandas','openpyxl']}
    if versions != {'pandas':'3.1.1','openpyxl':'3.1.5'}:
        p.error('Use the pinned pandas/openpyxl versions')
    spec=Path(__file__).parent/'local_prototype/selection_v4/source_urls.json'
    entries=json.loads(spec.read_text());manifest=[]
    args.output.mkdir(parents=True)
    for e in entries:
        d=args.output/e['dataset_id'];d.mkdir()
        assets={}
        for label,url in [('data',e['data_url']),('documentation',e['documentation_url'])]:
            path=d/Path(urlparse(url).path).name
            with urlopen(Request(url,headers={'User-Agent':'NYU-local-dataset-research/1.0'}),timeout=60) as response:
                content=response.read(50_000_001)
            if len(content)>50_000_000:raise ValueError('File exceeds acquisition size limit')
            path.write_bytes(content)
            assets[label]=dict(filename=path.name,url=url,sha256=sha(path),bytes=len(content))
        raw=d/assets['data']['filename']
        if raw.suffix=='.dta':
            frame=pd.read_stata(raw,convert_categoricals=False)
            conversion=dict(format='stata',convert_categoricals=False,versions=versions)
        else:
            frame=pd.read_excel(raw,sheet_name=0,engine='openpyxl')
            conversion=dict(format='excel',sheet_index=0,header_row=0,index=False,versions=versions)
        csv=raw.with_suffix('.csv');frame.to_csv(csv,index=False,lineterminator='\n')
        manifest.append(dict(dataset_id=e['dataset_id'],project=e['study'],csv_filename=csv.name,
            csv_sha256=sha(csv),data=assets['data'],documentation=assets['documentation'],
            conversion=conversion,
            rows=len(frame),columns=len(frame.columns)))
    args.manifest.parent.mkdir(parents=True,exist_ok=True)
    args.manifest.write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps([{k:e[k] for k in ['dataset_id','rows','columns']} for e in manifest],indent=2))


if __name__=='__main__':main()
