"""Recompute selected CSV observations and bind the two frozen text conditions."""
import argparse,csv,json,hashlib,statistics
from pathlib import Path
from pypdf import PdfReader
from local_codebook import csv_shape,norm,sha
from autoddg_review import text_sha


def run(source_root,output):
    root=Path(__file__).resolve().parents[1]
    items=json.loads((root/'experiments/data_validation.json').read_text());results=[]
    for item in items:
        choices=[p for p in source_root.rglob(item['csv_filename']) if sha(p)==item['csv_sha256']]
        if len(choices)!=1:raise ValueError('Expected one source CSV')
        csvfile=choices[0];pdf=csvfile.parent/item['documentation_filename']
        if sha(pdf)!=item['documentation_sha256']:raise ValueError('Documentation changed')
        with csvfile.open(newline='',encoding='utf-8-sig') as f:
            reader=csv.DictReader(f);columns=reader.fieldnames;data=list(reader)
        missing={c:sum(not r[c].strip() or r[c].strip().lower() in {'na','nan','null'} for r in data) for c in columns}
        observation=dict(rows=len(data),columns=columns,missing_by_column={c:n for c,n in missing.items() if n},
                         cells_with_missing_values=sum(missing.values()),
                         nonconstant_columns=[c for c in columns if len({r[c] for r in data if r[c].strip()})>1])
        if item['dataset_id']=='life_national_mortality':
            observation['numeric_summaries']={}
            for c in ['age_at_d','yod','hh_inc','mortrate']:
                values=[float(r[c]) for r in data if r[c].strip() and r[c].lower() not in {'na','nan','null'}]
                observation['numeric_summaries'][c]=dict(min=min(values),max=max(values),mean=statistics.mean(values),nonmissing=len(values))
        original=(root/'audit/development_results'/item['dataset_id']/'original.md').read_text().strip()
        draft=(root/'audit/development_results'/item['dataset_id']/'revised.md').read_text().strip()
        source_pages={str(i):norm(p.extract_text() or '') for i,p in enumerate(PdfReader(pdf).pages,1)}
        results.append(dict(dataset_id=item['dataset_id'],csv_sha256=sha(csvfile),documentation_sha256=sha(pdf),
            documentation_filename=pdf.name,original_sha256=text_sha(original),draft_sha256=text_sha(draft),
            observations=observation,source_page_sha256={p:text_sha(t) for p,t in source_pages.items()}))
    output.write_text(json.dumps(dict(method='Full-file observed schema/missingness and unweighted stored-cell summaries. These do not automatically establish semantic accuracy.',datasets=results,model_calls=0,paid_api_calls=0),indent=2)+'\n')
    print(json.dumps([dict(dataset_id=r['dataset_id'],rows=r['observations']['rows'],columns=len(r['observations']['columns']),missing_cells=r['observations']['cells_with_missing_values'],**({'numeric_summaries':r['observations']['numeric_summaries']} if 'numeric_summaries'in r['observations'] else {})) for r in results],indent=2))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--source-inputs',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
    a=p.parse_args();run(a.source_inputs,a.output)
