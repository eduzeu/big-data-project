"""Prepare, generate and score the matched experiment with one local command."""
import argparse
import getpass
import json
import os
from pathlib import Path
import statistics
import subprocess
import sys
from run_matched import ROOT,prepare,generate,write
from collect_matched import collect


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path,default=ROOT/'results/matched_experiment')
    p.add_argument('--generate',action='store_true')
    p.add_argument('--bertscore',action='store_true')
    a=p.parse_args();a.output=a.output.resolve()
    plan_path=a.output/'experiment.json'
    if not plan_path.exists():
        prepare(None,None,a.output,'gpt-4o-mini',3,None,ROOT/'experiments/inputs.json')
    plan=json.loads(plan_path.read_text())
    if plan['status']=='prepared_not_generated' and a.generate:
        print('Planned provider calls: 10 question calls + 66 description calls. No paid evaluator is included.',flush=True)
        key=os.environ.get('OPENAI_API_KEY') or getpass.getpass('API key (hidden; not saved): ').strip()
        if not key:p.error('No API key')
        try:generate(a.output,key)
        finally:key=None
    plan=json.loads(plan_path.read_text())
    if plan['status']=='prepared_not_generated':
        print('Prepared only. Add --generate to make API calls.');return
    if plan['status']!='generated':p.error('Previous run failed; preserved artifacts are not overwritten. Choose a fresh --output folder.')
    collect(a.output)
    for repeat in range(1,plan['repeats']+1):
        comparison=a.output/f'comparison_repeat_{repeat}.json'
        subprocess.run([sys.executable,str(ROOT/'description_search.py'),'--comparison',str(comparison),
            '--output',str(a.output/f'search_repeat_{repeat}.json')],check=True)
        subprocess.run([sys.executable,str(ROOT/'evaluate_similarity.py'),'--comparison',str(comparison),
            '--output',str(a.output/f'similarity_repeat_{repeat}.json')]+(['--bertscore'] if a.bertscore else []),check=True)
    summary={}
    for kind in ['search','similarity']:
        groups={}
        for repeat in range(1,plan['repeats']+1):
            for row in json.loads((a.output/f'{kind}_repeat_{repeat}.json').read_text())['summary']:
                group=groups.setdefault(row.get('mode','reference')+':'+row['condition'],[]);group.append(row)
        summary[kind]={key:{metric:dict(mean=statistics.mean(row[metric] for row in rows),
            sample_std=statistics.stdev(row[metric] for row in rows))
            for metric in rows[0] if isinstance(rows[0][metric],float)} for key,rows in groups.items()}
    summary['warning']='Three provider repeats are not independent dataset samples or a blind test. Review factual judgments and update the paper manually after inspecting these results. Script-assisted outputs remain a two-table exploratory condition.'
    write(a.output/'metric_summary.json',summary)
    print('Completed matched generation and primary search/reference metrics. See',a.output/'metric_summary.json')


if __name__=='__main__':main()
