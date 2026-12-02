"""Validate reviewed-unit coverage and regression mappings; not a semantic judge."""
import json,re
from pathlib import Path
from local_codebook import sha
from autoddg_review import text_sha
from second_review.review_utils import sentence_units

ROOT=Path(__file__).parent
# Assistant-reviewed mappings to the precise findings of the frozen second pass.
LOSS={
'inventors_college':[['name']],
'inventors_childhood_cz':[['kidcount'],['missing'],['kidcount']],
'atlas_county_covariates':[['commute'],['education']],
'atlas_county_outcomes':[],
'life_national_mortality':[['years'],['summaries']],
'life_county_expectancy':[['population2000']],
'race_national_statistics':[['counts_density']],
'race_cz_income':[['population_races']],
'college_access_mobility':[['child_median'],['trends_counts'],['location']],
'college_characteristics':[['salary_price'],['study_shares'],['enrollment']]}
DETAILS={
'inventors_college':[['citizenship'],['inventor_window'],['exclusion']],
'inventors_childhood_cz':[['sample'],['missing'],['assignment']],
'atlas_county_covariates':[['commute','education','job_growth']],
'atlas_county_outcomes':[['income_time'],['noise']],
'life_national_mortality':[['masking'],['years']],
'life_county_expectancy':[['threshold']],
'race_national_statistics':[['2'],['college_age','hours_age']],
'race_cz_income':[['binning'],['suppression']],
'college_access_mobility':[['child_median'],['cohorts','assignment']],
'college_characteristics':[['sources'],['salary_price','enrollment']]}


def main():
    folder=ROOT/'retention_v2';plan=json.loads((folder/'validation_plan.json').read_text())
    for name,expected in plan['modules'].items():
        if sha(ROOT/name)!=expected:raise ValueError('Policy module changed')
    execution=json.loads((folder/'results/execution.json').read_text())
    for name,expected in execution['modules'].items():
        if sha(ROOT/name)!=expected:raise ValueError('Execution module changed')
    if execution['generation_socket_attempts']or execution['model_calls']or execution['paid_api_calls']:raise ValueError('Unexpected network/model activity')
    old_review=json.loads((ROOT/'second_review/annotations.json').read_text());findings={d['dataset_id']:d for d in old_review['annotations']}
    cases=[];loss_count=detail_count=fact_count=quote_count=csv_count=0
    resolution=['# Retention and missing-detail regression trace',
        'These mappings are assistant-reviewed and checked mechanically for inclusion. They are not an independent semantic assessment or a complete inventory of every possible source fact.']
    for file in sorted((folder/'packets').glob('*.json')):
        if sha(file)!=plan['packet_hashes'][file.name]:raise ValueError('Reviewed packet changed')
        p=json.loads(file.read_text());id=p['dataset_id'];facts={f['fact_id']:f for f in p['facts']}
        r=json.loads((folder/'results'/id/'result.json').read_text())
        if r['packet_sha256']!=sha(file):raise ValueError('Wrong packet used')
        included=set(r['included_fact_ids'])
        if included!=set(facts)or r['brief_omissions']:raise ValueError('Development fact lost from brief')
        if not {id+':'+str(i)for i in range(1,5)}<=included:raise ValueError('Original reviewed assertion omitted')
        texts=[]
        for edit in r['edit_trace']:
            variant=next(v for v in facts[edit['fact_id']]['variants']if v['variant_id']==edit['variant_id'])
            if edit['text']!=variant['text']or variant['review_state']not in {'assistant_source_reviewed','independent_human_reviewed'}:
                raise ValueError('Unreviewed rendered wording')
            texts.append(edit['text'])
        prefix=f"This dataset contains {p['rows']:,} rows and {p['columns']} columns."
        expected=' '.join([prefix]+list(dict.fromkeys(texts)))
        if r['description']!=expected:raise ValueError('Untraced prose in brief')
        for key in ['description','full_description']:
            if r[key].count(prefix)!=1:raise ValueError('Repeated dimensions')
            units=sentence_units(r[key])
            if len(units)!=len(set(units)):raise ValueError('Repeated sentence')
        if len(r['description'].split())>120:raise ValueError('Brief exceeds matched cap')
        if set(r['full_included_fact_ids'])!=set(facts):raise ValueError('Full view lost facts')
        before=(ROOT/'audit/development_results'/id/'revised.md').read_text().strip()
        if text_sha(before)!=findings[id]['draft_sha256']:raise ValueError('Old evaluated draft changed')
        resolution+=['## '+id]
        for field,mapping in [('correct_information_lost',LOSS[id]),('remaining_source_omissions',DETAILS[id])]:
            if len(mapping)!=len(findings[id][field]):raise ValueError('Mapping coverage mismatch')
            for finding,suffixes in zip(findings[id][field],mapping):
                ids=[id+':'+s for s in suffixes]
                if not set(ids)<=included:raise ValueError('Regression finding not addressed')
                resolution+=['- '+finding['finding']+' → '+', '.join(ids)]
                if field=='correct_information_lost':loss_count+=1
                else:detail_count+=1
        fact_count+=len(facts);quote_count+=r['verification']['verified_quotes'];csv_count+=len(r['verification']['csv_checks'])
        cases.append(dict(dataset_id=id,before_words=len(before.split()),brief_words=r['brief_words'],before_characters=len(before),brief_characters=r['brief_characters'],
            full_words=r['full_words'],reviewed_fact_units=len(facts),brief_omissions=0))
    controls={}
    for name,status in [('conflict_control','blocked_source_conflict'),('unreviewed_control','blocked_no_reviewed_facts')]:
        file=next((folder/name).glob('*/result.json'));r=json.loads(file.read_text())
        if r['status']!=status or r['description']is not None or r['full_description']is not None:raise ValueError('Control failed')
        controls[name]=status
    over=json.loads((folder/'overflow_control/life_national_mortality/result.json').read_text())
    if over['brief_words']>30 or not over['brief_omissions']or len(over['full_included_fact_ids'])!=7:raise ValueError('Overflow not transparent')
    controls['30_word_stress']=dict(brief_words=over['brief_words'],explicit_omissions=len(over['brief_omissions']),full_facts=len(over['full_included_fact_ids']))
    summary=dict(datasets=len(cases),reviewed_fact_units_in_all_briefs=fact_count,original_reviewed_assertions=40,
        prior_information_loss_findings_with_mapped_units_included=loss_count,prior_missing_detail_findings_with_mapped_units_included=detail_count,
        mapped_regression_findings_still_missing_from_briefs=0,repeated_dimension_statements_beyond_prefix=0,
        pdf_quotes_verified=quote_count,csv_statistics_or_schema_checks=csv_count,
        average_words=dict(old_draft=sum(c['before_words']for c in cases)/len(cases),new_brief=sum(c['brief_words']for c in cases)/len(cases)),
        average_characters=dict(old_draft=sum(c['before_characters']for c in cases)/len(cases),new_brief=sum(c['brief_characters']for c in cases)/len(cases)),
        cases=cases,controls=controls,model_calls=0,paid_api_calls=0,generation_socket_attempts=0,
        limitation='Known-data coverage of a reviewed fact bank and assistant-defined mappings, not automatic entailment, independent accuracy or unseen-study performance. The broad covariate coverage finding is checked through its named examples, not every possible variable.')
    (folder/'summary.json').write_text(json.dumps(summary,indent=2)+'\n');(folder/'REGRESSION_TRACE.md').write_text('\n\n'.join(resolution)+'\n')
    print(json.dumps({k:v for k,v in summary.items()if k!='cases'},indent=2))


if __name__=='__main__':main()
