"""Summarize observed saved-run timings and usage without estimating missing cost."""
import argparse
import json
from pathlib import Path
import statistics

ROOT=Path(__file__).resolve().parent


def summarize(baseline,revised,fresh):
    comparison=json.loads((ROOT/'evaluation/comparison.json').read_text())
    roots={'baseline':baseline,'revised':revised,'fresh':fresh};rows=[]
    for d in comparison['datasets']:
        for condition,record in d['conditions'].items():
            folder=roots[record['source_root']]/record['source_directory']
            info=json.loads((folder/'generation.json').read_text())
            usage=[]
            for path in folder.glob('*_provider_*.json'):
                value=json.loads(path.read_text())
                if value.get('usage'):usage.append(value['usage'])
            rows.append(dict(dataset_id=d['dataset_id'],condition=condition,
                seconds=info.get('seconds',info.get('generation_seconds')),
                recorded_provider_calls=len(usage),
                prompt_tokens=sum(u['prompt_tokens'] for u in usage) if usage else None,
                completion_tokens=sum(u['completion_tokens'] for u in usage) if usage else None))
    summary=[]
    for condition in comparison['totals']:
        selected=[r for r in rows if r['condition']==condition]
        times=[r['seconds'] for r in selected if r['seconds'] is not None]
        summary.append(dict(condition=condition,timed_datasets=len(times),
            median_seconds=statistics.median(times) if times else None,
            sum_serial_seconds=sum(times) if times else None,
            datasets_with_provider_usage=sum(r['prompt_tokens'] is not None for r in selected),
            recorded_prompt_tokens=sum(r['prompt_tokens'] or 0 for r in selected),
            recorded_completion_tokens=sum(r['completion_tokens'] or 0 for r in selected)))
    return dict(summary=summary,per_dataset=rows,
        limitations=['Selected saved successful/abstaining outputs only; excluded earlier failed runs and unselected retries are not billed here.',
                     'Baseline usage was not recorded; absence is not zero tokens.',
                     'Sum of serial per-dataset durations is not elapsed batch wall time; workloads and models differ.',
                     'No dollar cost estimate: incomplete baseline usage and cached/reasoning-token accounting prevent a defensible total.'])


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--baseline',type=Path,required=True);p.add_argument('--revised',type=Path,required=True)
    p.add_argument('--fresh',type=Path,required=True);p.add_argument('--output',type=Path,default=ROOT/'evaluation/efficiency_results.json')
    a=p.parse_args();result=summarize(a.baseline,a.revised,a.fresh)
    a.output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result['summary'],indent=2))
