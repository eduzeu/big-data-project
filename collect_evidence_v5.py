"""Acquire free, public CSV/PDF inputs, separate from local generation."""
import argparse
import json
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request,urlopen
from local_codebook import csv_shape,sha


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--sources',type=Path,required=True);p.add_argument('--manifest',type=Path,required=True)
    args=p.parse_args()
    if args.sources.exists() or args.manifest.exists():p.error('Choose new destinations')
    specs=json.loads((Path(__file__).parent/'local_prototype/evidence_v5/source_urls.json').read_text())
    args.sources.mkdir(parents=True);manifest=[]
    for entry in specs:
        directory=args.sources/entry['dataset_id'];directory.mkdir()
        assets={}
        for kind,url in [('data',entry['data_url']),('documentation',entry['documentation_url'])]:
            filename=Path(urlparse(url).path).name;path=directory/filename
            with urlopen(Request(url,headers={'User-Agent':'NYU-local-dataset-research/1.0'}),timeout=60) as response:
                with path.open('wb') as stream:
                    size=0
                    while True:
                        block=response.read(1024*1024)
                        if not block:break
                        size+=len(block)
                        if size>100_000_000:raise ValueError('Public file exceeds 100 MB acquisition limit')
                        stream.write(block)
            if kind=='documentation' and not path.read_bytes().startswith(b'%PDF'):raise ValueError('Documentation is not PDF')
            assets[kind]=dict(filename=filename,url=url,bytes=size,sha256=sha(path))
        rows,columns=csv_shape(directory/assets['data']['filename'])
        manifest.append(dict(dataset_id=entry['dataset_id'],project=entry['study'],
            csv_filename=assets['data']['filename'],csv_sha256=assets['data']['sha256'],
            data=assets['data'],documentation=assets['documentation'],rows=rows,columns=len(columns)))
    args.manifest.write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps([{k:e[k] for k in ['dataset_id','rows','columns']} for e in manifest],indent=2))


if __name__=='__main__':main()
