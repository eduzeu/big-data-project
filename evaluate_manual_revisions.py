"""Validate source provenance and total the explicitly manual revision annotations.

This script does not decide factual correctness. Codex authored and assessed the
revisions; it verifies the cited material and computes the recorded review counts.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
LABELS={'supported','partial','omitted','incorrect','ambiguous'}


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def norm(text):return ' '.join(text.split())


def validate(data,comparison,rubric,inputs=None):
    if len(data['datasets'])!=10:raise ValueError('Expected ten datasets')
    originals={d['dataset_id']:d for d in comparison['datasets']}
    if {d['dataset_id'] for d in data['datasets']}!=set(originals):raise ValueError('Dataset mismatch')
    for d in data['datasets']:
        ident=d['dataset_id'];original=originals[ident]['conditions']['csv_baseline']
        if d['baseline']!=original['description'] or hashlib.sha256(d['baseline'].encode()).hexdigest()!=original['description_sha256']:
            raise ValueError('Original baseline changed')
        if d['csv_sha256']!=original['csv_sha256']:raise ValueError('CSV hash changed')
        claims={c['claim_id']:c for c in d['claims']}
        if len(claims)!=4:raise ValueError('Expected four source-reviewed claims')
        if d['description']!=d['dimension_prefix']+' '+' '.join(c['text'] for c in d['claims']):
            raise ValueError('Description includes unreviewed text')
        expected_prefix=f"This dataset contains {original['rows']:,} rows and {original['columns']} columns."
        if d['dimension_prefix']!=expected_prefix:raise ValueError('Dimension prefix mismatch')
        if len(d['checks'])!=4 or [c['target'] for c in d['checks']]!=rubric['datasets'][ident]:raise ValueError('Target rubric changed')
        source_ids={s['source_id'] for s in d['sources']}
        for c in d['checks']:
            if c['baseline']['label'] not in LABELS or c['revision']['label'] not in LABELS:raise ValueError('Invalid review label')
            excerpt=c['baseline']['description_excerpt']
            if excerpt and excerpt not in d['baseline']:raise ValueError('Baseline quote was invented')
            if c['revision']['claim_id'] not in claims:raise ValueError('Missing revised claim')
        for c in d['claims']:
            if not c['evidence'] or any(e['source_id'] not in source_ids or not e['quote'].strip() for e in c['evidence']):
                raise ValueError('Missing source evidence')
        if inputs:
            from pypdf import PdfReader
            files=list(inputs.rglob('*.csv'))
            csvs=[p for p in files if sha(p)==d['csv_sha256']]
            if len(csvs)!=1:raise ValueError('CSV hash is not uniquely matched')
            pdf=csvs[0].parent/d['documentation']['filename']
            if sha(pdf)!=d['documentation']['sha256']:raise ValueError('Original documentation changed')
            pages={f'DOC:p{i}':norm(p.extract_text() or '') for i,p in enumerate(PdfReader(pdf).pages,1)}
            for s in d['sources']:
                if hashlib.sha256(pages[s['source_id']].encode()).hexdigest()!=s['page_text_sha256']:raise ValueError('Page extraction changed')
            for claim in d['claims']:
                for e in claim['evidence']:
                    if norm(e['quote']) not in pages[e['source_id']]:raise ValueError('Revised claim quote was invented')
    return data


def summarize(data,verified):
    totals={c:Counter() for c in ['baseline','revision']};rows=[]
    for d in data['datasets']:
        counts={c:Counter(check[c]['label'] for check in d['checks']) for c in totals}
        for c in totals:totals[c].update(counts[c])
        rows.append(dict(dataset_id=d['dataset_id'],baseline=dict(counts['baseline']),revision=dict(counts['revision']),
            baseline_words=len(d['baseline'].split()),revision_words=len(d['description'].split()),
            baseline_characters=len(d['baseline']),revision_characters=len(d['description'])))
    return dict(method=data['method'],baseline_selection=data['baseline_selection'],paid_api_calls=0,
        source_files_verified=verified,checks_per_condition=40,counts={k:dict(v) for k,v in totals.items()},
        fully_supported_coverage={k:v['supported']/40 for k,v in totals.items()},datasets=rows,
        average_words={k:sum(r[k+'_words'] for r in rows)/10 for k in totals},
        average_characters={k:sum(r[k+'_characters'] for r in rows)/10 for k in totals},
        baseline_reassessments=[dict(check_id=c['check_id'],**c['baseline_reassessment']) for d in data['datasets'] for c in d['checks'] if c['baseline_reassessment']],
        limitations=[data['limitation'],'Same assistant authored and scored the revisions; no blind or independent evaluation.',
            'Counts describe the 40 stated targets, not all factual assertions, all columns or overall accuracy.',
            'The revisions use documentation unavailable to the CSV-only baseline.',
            'Word counts split on whitespace, so variable identifiers count as one token; character counts are also reported.',
            'No paid API run or automated-pipeline improvement was demonstrated by these edits.'])


def render(data,result,output):
    desc=output/'descriptions';desc.mkdir(parents=True,exist_ok=True)
    side=['# Original baselines and source-reviewed revisions','',data['method'],'']
    combined=['# Revised dataset descriptions','','Codex-authored, source-reviewed editorial revisions. These are not automated pipeline outputs. Original documentation was used to correct the 40 known development targets. No paid API calls were made.','']
    for d in data['datasets']:
        evidence=[]
        for c in d['claims']:
            for e in c['evidence']:
                evidence.append(f"- {c['claim_id']} — {d['documentation']['filename']}, {e['source_id']}: “{e['quote']}”")
        (desc/f"{d['dataset_id']}.md").write_text('# '+d['dataset_id']+'\n\n'+d['description']+'\n\nStatus: Codex-authored, source-reviewed editorial revision. Not an automated generation result.\n\n## Source evidence\n\n'+'\n'.join(evidence)+'\n')
        combined+=['## '+d['dataset_id'],'',d['description'],'','Source: '+d['documentation']['filename']+'. [Exact supporting excerpts](descriptions/'+d['dataset_id']+'.md).','']
        side+=['## '+d['dataset_id'],'','### Original CSV-only baseline','',d['baseline'],'','### Source-reviewed revision','',d['description'],'','| Check | Baseline | Revision |','| --- | --- | --- |']
        for c in d['checks']:side.append(f"| {c['target']} | {c['baseline']['label']} | {c['revision']['label']} |")
        side+=['','[Source excerpts](descriptions/'+d['dataset_id']+'.md)','']
    (output/'SIDE_BY_SIDE.md').write_text('\n'.join(side)+'\n')
    (output/'REVISED_DESCRIPTIONS.md').write_text('\n'.join(combined)+'\n')
    report=['# Source-reviewed description improvements','','The ten descriptions were revised directly from the original table documentation without paid API calls. Each revision explicitly addresses the same four existing checks per dataset. The same assistant authored and assessed these edits, so this is a documented editorial review rather than an independent experiment.','','## Results','','| Outcome on 40 checks | Original CSV-only baseline | Source-reviewed revision |','| --- | ---: | ---: |']
    for label in ['supported','partial','omitted','incorrect','ambiguous']:report.append(f"| {label.capitalize()} | {result['counts']['baseline'].get(label,0)} | {result['counts']['revision'].get(label,0)} |")
    report+=['',f"Fully supported target coverage increased from {result['counts']['baseline']['supported']}/40 to {result['counts']['revision']['supported']}/40. Seven contradicted targets and one ambiguous target in the original descriptions were corrected. Omissions remain separate from errors; this is not an overall accuracy percentage.",'',f"Mean length: {result['average_words']['baseline']:.1f} versus {result['average_words']['revision']:.1f} whitespace-separated words; {result['average_characters']['baseline']:.1f} versus {result['average_characters']['revision']:.1f} characters. Variable identifiers count as one word, so character counts provide an additional length check.",'','## What changed','','The revisions define counties versus commuting zones, income quartiles versus calendar quarters, standard errors, adjusted and unadjusted estimates, highly cited inventors, joint versus conditional mobility rates, and the distinction between a household’s five-year income average and the college-level median. They remove generic promotional language to make room for definitions.','','## Baseline reassessment','','The previous development review gave atlas_county_covariates:3 full credit for a broad 1990–2016 range. Under the existing target, variable-specific measurement periods, that is partial coverage. The revised audit therefore gives the baseline six fully supported checks rather than the previously reported seven. The old evaluation is preserved unchanged; the new annotation explains this correction.','','## Scope of the conclusion','','These source-reviewed edits are more complete on the 40 stated checks and remove the identified contradictions. They were intentionally written using the same documentation and known checks used to assess them. Forty supported checks do not establish exhaustive correctness, independent validation, performance on unseen datasets, or improvement of the automated model. This is a reference revision case study, not a model benchmark.','','The baseline is the original set of ten CSV-only AutoDDG outputs, one per table, not the later 30-output matched experiment. Raw provider outputs, prior evaluations and prior BERTScore references were not changed.','','## Reproduce the accounting','','```bash','python evaluate_manual_revisions.py --source-inputs data/validation_sources','```','','Source-file verification requires the preserved CSV/documentation folders and pypdf. Omitting --source-inputs replays the annotations and counts only; it does not reverify the original PDFs. The script checks baseline identity, rubric identity, document hashes and exact source excerpts. It does not decide semantic correctness.','','[All revised descriptions and baselines](SIDE_BY_SIDE.md) · [Structured annotations](revisions.json) · [Counts and provenance](summary.json)']
    (output/'REPORT.md').write_text('\n'.join(report)+'\n')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--revisions',type=Path,default=ROOT/'revisions/manual_v1/revisions.json')
    p.add_argument('--source-inputs',type=Path)
    p.add_argument('--output',type=Path,default=ROOT/'revisions/manual_v1');a=p.parse_args()
    data=json.loads(a.revisions.read_text());rubric=ROOT/'evaluation/rubric.json'
    if sha(rubric)!=data['evaluation_target_sha256']:raise ValueError('Rubric changed')
    validate(data,json.loads((ROOT/'evaluation/comparison.json').read_text()),json.loads(rubric.read_text()),a.source_inputs)
    result=summarize(data,bool(a.source_inputs));a.output.mkdir(parents=True,exist_ok=True)
    (a.output/'summary.json').write_text(json.dumps(result,indent=2)+'\n');render(data,result,a.output)
    print(json.dumps({k:result[k] for k in ['counts','fully_supported_coverage','average_words','average_characters','source_files_verified','paid_api_calls']},indent=2))


if __name__=='__main__':main()
