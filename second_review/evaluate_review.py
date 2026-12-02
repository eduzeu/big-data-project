"""Check review provenance/coverage and count annotations; not a semantic judge."""
from collections import Counter
import argparse,json
from pathlib import Path
from pypdf import PdfReader
from autoddg_review import text_sha
from local_codebook import norm,sha
from second_review.review_utils import sentence_units

LABELS={'supported_as_documented','mixed','contradicted','unclear_or_unverified','not_empirically_established'}
ROOT=Path(__file__).resolve().parents[1]


def validate_annotations(annotations,observations,source_inputs=None):
    expected={x['dataset_id']:x for x in observations['datasets']}
    if {x['dataset_id'] for x in annotations['annotations']}!=set(expected):raise ValueError('Dataset mismatch')
    if annotations['independent_human_review_completed'] or annotations['user_review_status']!='pending_confirmation':
        raise ValueError('No independent human/user completion has been established')
    totals={name:Counter() for name in ['original','draft']};cases=[];quote_count=0
    for d in annotations['annotations']:
        id=d['dataset_id'];obs=expected[id];pages=None
        if source_inputs:
            match=[p for p in source_inputs.rglob('*.csv') if p.name in {'table_3.csv','table_1a.csv','cty_covariates.csv','county_outcomes_simple.csv','health_ineq_online_table_15.csv','health_ineq_online_table_11.csv','table_1.csv','table_4.csv','mrc_table1.csv','mrc_table10.csv'} and sha(p)==obs['csv_sha256']]
            if len(match)!=1:raise ValueError('Source CSV mismatch: '+id)
            pdf=match[0].parent/obs['documentation_filename']
            if sha(pdf)!=obs['documentation_sha256']:raise ValueError('PDF mismatch')
            pages={str(i):norm(p.extract_text() or '') for i,p in enumerate(PdfReader(pdf).pages,1)}
            if {p:text_sha(t) for p,t in pages.items()}!=obs['source_page_sha256']:raise ValueError('Source extraction changed')
        for condition,file in [('original','original.md'),('draft','revised.md')]:
            text=(ROOT/'audit/development_results'/id/file).read_text().strip()
            if text_sha(text)!=d[condition+'_sha256'] or text_sha(text)!=obs[condition+'_sha256']:raise ValueError('Frozen description changed')
            rows=d[condition+'_sentence_reviews']
            if [r['text'] for r in rows]!=sentence_units(text):raise ValueError('Incomplete sentence review: '+id+'/'+condition)
            for row in rows:
                if row['label'] not in LABELS or text_sha(row['text'])!=row['text_sha256']:raise ValueError('Invalid annotation')
                if not row['reason'] or not row['source_pages']:raise ValueError('Missing review rationale/source')
                if not set(map(str,row['source_pages']))<=set(obs['source_page_sha256']):raise ValueError('Invalid citation page')
                totals[condition][row['label']]+=1
        for finding in d['correct_information_lost']+d['remaining_source_omissions']:
            if pages and norm(finding['source_quote'])not in pages[str(finding['page'])]:raise ValueError('Unsupported quote: '+id+' '+finding['source_quote'])
            quote_count+=1
        severities={f['severity'] for f in d['correct_information_lost']}
        case=dict(dataset_id=id,substantive_correct_information_removed='substantive'in severities,
                  minor_detail_removed='minor'in severities,removed_findings=len(d['correct_information_lost']),
                  remaining_omission_findings=len(d['remaining_source_omissions']),repeated_dimension_wording=d['repeated_dimension_wording'])
        cases.append(case)
    numeric=expected['life_national_mortality']['observations']['numeric_summaries']
    assert abs(numeric['age_at_d']['mean']-55)<.5
    assert abs(numeric['hh_inc']['mean']-97996)<.5
    assert abs(numeric['mortrate']['mean']-.0061)<.00005
    assert (numeric['yod']['min'],numeric['yod']['max'])==(2001,2014)
    return dict(review_type=annotations['review_type'],independent_human_review_completed=False,user_review_status='pending_confirmation',
        datasets=len(cases),sentence_annotation_counts={k:dict(v) for k,v in totals.items()},
        datasets_with_substantive_information_loss=sum(c['substantive_correct_information_removed']for c in cases),
        datasets_with_only_minor_loss=sum(c['minor_detail_removed']and not c['substantive_correct_information_removed']for c in cases),
        datasets_with_no_identified_correct_information_loss=sum(c['removed_findings']==0 for c in cases),
        datasets_with_redundant_dimensions=sum(c['repeated_dimension_wording']for c in cases),
        verified_finding_quotes=quote_count if source_inputs else None,source_files_reverified=bool(source_inputs),
        numeric_summary_weighting='Unweighted arithmetic means across stored aggregate rows, not population-weighted individual estimates.',
        datasets_detail=cases,model_calls=0,paid_api_calls=0,
        limitation='Counts summarize same-assistant judgments, not an independent or blind accuracy estimate. Sentence lengths and granularity differ. Information loss need not always be harmful under a fixed word budget.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--source-inputs',type=Path,required=True);a=p.parse_args()
    folder=ROOT/'second_review';annotations=json.loads((folder/'annotations.json').read_text());observations=json.loads((folder/'source_observations.json').read_text())
    result=validate_annotations(annotations,observations,a.source_inputs)
    (folder/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items()if k!='datasets_detail'},indent=2))
