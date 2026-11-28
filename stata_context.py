"""Extract static Stata evidence with exact lines; never execute downloaded code."""
import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def statements(text):
    """Join /// continuations while preserving original evidence and line ranges.

    This is a conservative scanner, not a Stata interpreter. Macro expansion,
    loops, dependencies and runtime values remain unresolved.
    """
    pending=[]; start=1; in_block=False
    for number, line in enumerate(text.splitlines(),1):
        stripped=line.strip()
        if not pending: start=number
        if stripped.startswith('/*'): in_block=True
        if in_block:
            if '*/' in stripped: in_block=False
            continue
        if not stripped or stripped.startswith('*'):continue
        pending.append(line)
        if stripped.endswith('///'):continue
        raw='\n'.join(pending)
        command=re.sub(r'///\s*\n\s*',' ',raw).strip()
        yield dict(line_start=start,line_end=number,source_text=raw,command=command)
        pending=[]
    if pending:
        yield dict(line_start=start,line_end=len(text.splitlines()),source_text='\n'.join(pending),command=' '.join(pending))


def extract_script(path, relative_path, source_url):
    text=path.read_text(errors='replace')
    found=[]
    pattern=re.compile(r'^(?:(?:cap(?:ture)?|qui(?:etly)?|noi(?:sily)?)\s+)*(gen(?:erate)?|egen|replace|ren(?:ame)?|collapse|reshape|merge|keep|drop|label|use|save(?:12)?|export|import|program|syntax)\b',re.I)
    for statement in statements(text):
        match=pattern.match(statement['command'])
        if match:
            found.append(dict(statement,operation=match.group(1).lower(),
                source_path=relative_path,source_url=source_url,
                file_sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    return found


def collect(source_dir, output):
    import subprocess
    commit=subprocess.check_output(['git','-C',str(source_dir),'rev-parse','HEAD'],text=True).strip()
    base='https://github.com/michaelstepner/healthinequality-code'
    evidence=[]
    for path in sorted(source_dir.rglob('*')):
        if path.suffix.lower() not in {'.do','.ado'}:continue
        rel=path.relative_to(source_dir).as_posix()
        evidence.extend(extract_script(path,rel,f'{base}/blob/{commit}/{rel}'))
    # Bind only explicitly exported tables; generic study-wide code is not
    # automatically evidence for every dataset associated with the paper.
    bindings={}
    exports={'life_county_expectancy':'health_ineq_online_table_11',
             'life_national_mortality':'health_ineq_online_table_15'}
    for dataset_id,target in exports.items():
        path=source_dir/'code/create_online_tables.do'
        lines=path.read_text().splitlines()
        marker=next(i for i,line in enumerate(lines) if re.match(r'\*\*\* Online Data Table '+target.rsplit('_',1)[1]+r'\s*$',line))
        stop=next((i for i in range(marker+1,len(lines)) if lines[i].startswith('*** Online Data Table')),len(lines))
        snippets=[dict(source_path='code/create_online_tables.do',line_start=marker+1,line_end=stop,
                       source_text='\n'.join(lines[marker:stop]),source_url=f'{base}/blob/{commit}/code/create_online_tables.do',
                       file_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),binding='explicit table export section')]
        if dataset_id=='life_county_expectancy':
            snippets.append(dict(source_path='code/create_online_tables.do',line_start=22,line_end=103,
                source_text='\n'.join(lines[21:103]),source_url=f'{base}/blob/{commit}/code/create_online_tables.do',
                file_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),binding='helper definitions called by table export; unresolved macros retained'))
        bindings[dataset_id]=snippets
    result=dict(repository=base,commit=commit,landing_url='https://opportunityinsights.org/paper/lifeexpectancy/',
        scripts_scanned=len(list(source_dir.rglob('*.do')))+len(list(source_dir.rglob('*.ado'))),
        static_statements=len(evidence),dataset_context=bindings,statements=evidence,
        limitations=['Static source inspection only; no Stata execution, complete lineage reconstruction or microdata verification.',
                     'Only two of ten dataset exports are explicitly bound. Other datasets have no script context in this collection.',
                     'Raw expressions preserve macros and loops; do not infer final values or definitions without resolving their dependencies.'])
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ['commit','scripts_scanned','static_statements','limitations']},indent=2))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source-dir',type=Path,required=True)
    p.add_argument('--output',type=Path,default=ROOT/'replication/local/context.json')
    args=p.parse_args();collect(args.source_dir,args.output)
