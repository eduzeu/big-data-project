"""Collect completed matched runs; refuse to summarize preparation as results."""
import argparse
import json
from pathlib import Path
from run_matched import write,sha


def collect(root):
    plan=json.loads((root/'experiment.json').read_text())
    if plan['status']!='generated':raise ValueError('Experiment has not completed successfully')
    for repeat in range(1,plan['repeats']+1):
        datasets=[]
        for dataset_id in plan['datasets']:
            conditions={}
            for condition in ['csv','paper']:
                folder=root/dataset_id/condition/f'repeat_{repeat}'
                info=json.loads((folder/'generation.json').read_text())
                if info['status']!='generated':raise ValueError('Incomplete matched pair')
                conditions[condition]=dict(status='generated',description=(folder/'description.md').read_text(),
                    csv_sha256=info['csv_sha256'],description_sha256=sha(folder/'description.md'))
            if conditions['csv']['csv_sha256']!=conditions['paper']['csv_sha256']:raise ValueError('CSV mismatch')
            datasets.append(dict(dataset_id=dataset_id,conditions=conditions))
        write(root/f'comparison_repeat_{repeat}.json',dict(condition_order=['csv','paper'],datasets=datasets,
            experiment_sha256=sha(root/'experiment.json'),repeat=repeat,
            note='Matched primary comparison. Script-assisted results are separate, limited to two tables.'))
    print('Collected',plan['repeats'],'matched repeat comparisons.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,required=True)
    collect(p.parse_args().root)
