"""Prepare review packets from old reviewed assertions or unreviewed local evidence."""
import argparse,json,re
from pathlib import Path
import autoddg_review as review
from local_codebook import csv_shape,sha

ROOT=Path(__file__).parent
# Explicit category annotations on previously source-reviewed development claims.
CATEGORIES={
 'inventors_college':[['row_unit'],['measures','units'],['conditioning','denominator'],['population','time']],
 'inventors_childhood_cz':[['row_unit'],['measures','denominator'],['conditioning','time'],['measures','population','time']],
 'atlas_county_covariates':[['row_unit'],['measures','units'],['time','units'],['denominator']],
 'atlas_county_outcomes':[['row_unit'],['measures','conditioning','units'],['population','time'],['measures','time','uncertainty']],
 'life_national_mortality':[['row_unit'],['population','time','conditioning'],['denominator','measures'],['time']],
 'life_county_expectancy':[['row_unit'],['measures','time','conditioning'],['measures'],['uncertainty','conditioning']],
 'race_national_statistics':[['row_unit','conditioning'],['population','time'],['population'],['measures','units']],
 'race_cz_income':[['row_unit'],['measures','units'],['population','conditioning','time'],['measures','time']],
 'college_access_mobility':[['row_unit'],['measures','conditioning'],['denominator','conditioning'],['measures','time','units']],
 'college_characteristics':[['row_unit','denominator'],['measures','units'],['population'],['measures','time']],
}
# Whole sentences newly checked against reviewed facts and observed CSV schema.
# A supported target does not automatically approve a compound baseline sentence.
PRESERVE={'inventors_college':[0],'life_county_expectancy':[0],
          'race_national_statistics':[0],'college_characteristics':[1]}


def from_saved(output):
    if output.exists():raise ValueError('Choose a new output directory')
    legacy=json.loads((ROOT/'revisions/manual_v1/revisions.json').read_text())
    originals={d['dataset_id']:d['conditions']['csv_baseline'] for d in json.loads((ROOT/'evaluation/comparison.json').read_text())['datasets']}
    output.mkdir(parents=True)
    for d in legacy['datasets']:
        ident=d['dataset_id'];original=originals[ident]
        if d['baseline']!=original['description'] or review.text_sha(d['baseline'])!=original['description_sha256']:
            raise ValueError('Saved baseline changed')
        facts=[]
        for i,claim in enumerate(d['claims']):
            facts.append(dict(fact_id=claim['claim_id'],text=claim['text'],categories=CATEGORIES[ident][i],essential=True,priority=i,
                review_state='assistant_source_reviewed',review_note='Reused existing Codex source-reviewed editorial assertion; no independent review or new automated entailment judgment.',
                evidence=[dict(page=int(e['source_id'].split('p')[-1]),quote=e['quote']) for e in claim['evidence']]))
        preserved=[];ss=review.sentences(d['baseline'])
        for index in PRESERVE.get(ident,[]):
            sentence=ss[index]
            preserved.append(dict(sentence=sentence,sentence_sha256=review.text_sha(sentence),
                supporting_fact_ids=[c['fact_id'] for c in facts],complete_fact_ids=[],
                review_note='Assistant reviewed this whole sentence as broad source-consistent scope/schema. Dimensions checked against CSV; no automatic approval from a supported subclaim.'))
        packet=dict(dataset_id=ident,baseline_origin='saved_original_AutoDDG_csv_baseline',baseline=d['baseline'],
            baseline_sha256=d['baseline_sha256'],reviews_description_sha256=d['baseline_sha256'],
            csv_filename=original.get('csv_filename') or next(x['csv_filename'] for x in json.loads((ROOT/'experiments/data_validation.json').read_text()) if x['dataset_id']==ident),
            baseline_generation_sha256=d['baseline_generation_sha256'],
            upstream_review_sha256=sha(ROOT/'revisions/manual_v1/revisions.json'),csv_sha256=d['csv_sha256'],documentation=d['documentation'],rows=d['observed_rows'],columns=d['observed_columns'],
            facts=facts,sentence_reviews=preserved,
            coverage_review=[dict(check_id=c['check_id'],fact_id=c['revision']['claim_id'],target=c['target'],label=c['baseline']['label'],
                reason=c['baseline']['rationale'],excerpt=c['baseline']['description_excerpt'],origin='imported_prior_source_review_not_auto_judgment') for c in d['checks']],
            limitation='Known development facts and reviews reused from manual_v1; this is a workflow test, not a new accuracy benchmark.')
        (output/(ident+'.json')).write_text(json.dumps(packet,indent=2)+'\n')
    print('Prepared ten packets from existing source-reviewed assertions; four whole-sentence retention attestations.')


def from_unreviewed(csv,pdf,baseline,output):
    if output.exists():raise ValueError('Choose a new output file')
    from evidence_pipeline_v6 import extract
    data=extract(csv,pdf);text=baseline.read_text().strip()
    facts=[dict(fact_id=csv.stem+':'+r['evidence_id'],text=(r.get('field_pattern','')+': ' if r.get('field_pattern') else '')+r['quote'],
        categories=r.get('categories',[]),essential=False,priority=50,review_state='needs_review',review_note='',
        evidence=[dict(page=r['page'],bbox=r['bbox'],quote=r['quote'])]) for r in data['records']]
    packet=dict(dataset_id=csv.stem,baseline_origin='user_supplied_description_unverified_origin',baseline=text,baseline_sha256=review.text_sha(text),
        reviews_description_sha256=None,csv_filename=csv.name,csv_sha256=sha(csv),documentation=dict(filename=pdf.name,sha256=sha(pdf)),
        rows=data['rows'],columns=len(data['columns']),facts=facts,sentence_reviews=[],coverage_review=[],
        limitation='All extracted candidates require field-binding, scope, meaning and conflict review before they can edit prose.')
    # The extractor categories use groups; normalize this metadata into the review vocabulary.
    for fact in packet['facts']:fact['categories']=[('conditioning' if c=='groups' else c) for c in fact['categories'] if c in review.CATEGORIES or c=='groups']
    output.parent.mkdir(parents=True,exist_ok=True);output.write_text(json.dumps(packet,indent=2)+'\n')
    print('Prepared unreviewed candidates; automatic revision remains blocked.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--saved-development',action='store_true');p.add_argument('--csv',type=Path);p.add_argument('--documentation',type=Path);p.add_argument('--baseline',type=Path);p.add_argument('--output',type=Path,required=True)
    a=p.parse_args()
    if a.saved_development:from_saved(a.output)
    elif a.csv and a.documentation and a.baseline:from_unreviewed(a.csv,a.documentation,a.baseline,a.output)
    else:p.error('Use --saved-development or supply --csv --documentation --baseline')
