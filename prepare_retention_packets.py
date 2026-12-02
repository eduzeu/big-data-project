"""Reviewed fact/wording expansion for the known ten-table development collection.

No automatic semantic approval: the short texts below are explicit assistant
source-review annotations. Preserve the original packets and prior results.
"""
import argparse,copy,json,re
from pathlib import Path
from pypdf import PdfReader
from autoddg_review import text_sha,locate_sources
from local_codebook import norm,sha

ROOT=Path(__file__).parent
SHORT={
'inventors_college':[
'Rows are colleges/clusters identified by super_opeid.',
'inventor measures the share of students who are inventors; total_patents and total_cites count their granted patents and citations.',
'count_pq1–5 count students by parent income quintile; inventor_pq1–5 give within-quintile inventor shares.',
'College assignment uses longest attendance at ages 19–22; birth cohorts are 1980–1984.'],
'inventors_childhood_cz':[
'Rows are childhood commuting zones (par_cz); par_state identifies their associated state.',
'inventor is the share of children becoming inventors, with gender and technology variants.',
'Parent quintiles use mean 1996–2000 household income ranks within birth cohort.',
'top5cit concerns inventors ranked in the top 5% by total patent citations through 2014 within cohort.'],
'atlas_county_covariates':[
'Rows are counties identified by state/county FIPS.',
'Household income measures include means/medians; poverty is the share below the federal poverty line.',
'hhinc_mean2000 uses Census 2000; med_hhinc2016 uses ACS 2012–2016; job_density_2013 measures jobs per square mile.',
'County values generally population-weight tract means, except ann_avg_job_growth_2004_2013, job_density_2013 and popdensity.'],
'atlas_county_outcomes':[
'Rows are counties; state/county codes use 2010 FIPS.',
'kfr_*_p25 predicts mean child household-income rank at parents’ national 25th percentile.',
'The 1978–1983 cohorts have pooled/White/Black/Hispanic and pooled/male/female estimates.',
'jail_*_p25 is incarceration share on April 1, 2010 under that parent-income condition; _se gives standard errors.'],
'life_national_mortality':[
'Rows are aggregate mortality cells.',
'Cells group gender, age/year of death and household-income percentile.',
'mortrate divides deaths by count at year-start; hh_inc is mean household income.',
'Income precedes death by two years at ages 40–63; deaths at 64–76 use income at 61; lag records the interval.'],
'life_county_expectancy':[
'Rows are residence counties, with commuting-zone/state identifiers.',
'Life expectancy at 40 is reported by gender and national income quartile.',
'le_raceadj_* is race-adjusted; le_agg_* is unadjusted.',
'sd_le_* gives standard errors by quartile, gender and adjustment status.'],
'race_national_statistics':[
'Rows are parent household-income percentiles.',
'Children were born in 1978–1983; disclosure rules suppress small cells.',
'Race series distinguish male, female and pooled estimates; some cover only Black/White children.',
'kfr_* and kir_* give mean child household/individual income ranks; outcomes also include college attendance, hours and incarceration.'],
'race_cz_income':[
'Rows are childhood commuting zones (cz/cz_name).',
'kfr_* gives mean child household-income rank; kir_* gives child individual-income rank, with field-specific race/gender distinctions.',
'Predictions condition on parents’ national 25th/75th percentile for 1978–1983 birth cohorts.',
'cz_pop2000/race-specific fields aggregate Census 2000 county population counts to commuting zones.'],
'college_access_mobility':[
'super_opeid identifies colleges/groups and special attendance categories.',
'par_q1 is the share of students with parents in the bottom income quintile.',
'mr_kq5_pq1 is the share of all students with bottom-quintile parents and top-quintile earnings; kq5_cond_parq1 conditions on bottom-quintile parents.',
'par_median is the median across parents’ household incomes, each averaged over child ages 15–19 in 2015 dollars.'],
'college_characteristics':[
'Rows are super_opeid colleges/groups; grouped characteristics are enrollment-weighted, except location/tier from the largest college.',
'exp_instr_pc_* is instructional expenditure per student; exp_instr_* is total expenditure.',
'asian_or_pacific_share_fall_2000 includes Asian/Pacific Islander undergraduates.',
'grad_rate_150_p_* gives graduation percentages within 150% of normal time at two-/four-year institutions.']}


def build(source_root,output):
    if output.exists():raise ValueError('Choose a new packet folder')
    output.mkdir(parents=True)
    for file in sorted((ROOT/'audit/development_packets').glob('*.json')):
        p=json.loads(file.read_text());id=p['dataset_id'];csv,pdf=locate_sources(p,source_root)
        pages={i:norm(x.extract_text()or'')for i,x in enumerate(PdfReader(pdf).pages,1)}
        def q(page,needle):
            exact=norm(needle)
            if exact not in pages[page]:
                pattern=re.escape(exact).replace(r'\-',r'\s*-\s*')
                found=re.search(pattern,pages[page])
                if not found:raise ValueError('Quote missing '+id+': '+needle)
                exact=found.group(0)
            return dict(kind='pdf',page=page,quote=exact)
        def csv_ev(op,col,expected):return dict(kind='csv_statistic',operation=op,column=col,expected=expected)
        def variants(full,short):return [dict(variant_id=name,text=text,text_sha256=text_sha(text),review_state='assistant_source_reviewed',
            review_note='Assistant reviewed this wording against the cited source and schema; not independent/human approval.')for name,text in [('full',full),('compact',short)]]
        for i,f in enumerate(p['facts']):
            f['variants']=variants(f['text'],SHORT[id][i]);f['purpose']='existing_reviewed_definition';f['retains_original_spans']=[]
        def add(suffix,text,evidence,categories,purpose='missing_source_detail',retain=None,essential=True):
            spans=[dict(text=t,baseline_sha256=p['baseline_sha256'])for t in (retain or [])]
            for s in spans:
                if s['text']not in p['baseline']:raise ValueError('Retention span missing: '+id+' '+s['text'])
            p['facts'].append(dict(fact_id=id+':'+suffix,text=text,variants=variants(text,text),evidence=evidence,categories=categories,
                essential=essential,purpose=purpose,retains_original_spans=spans,review_state='assistant_source_reviewed',
                review_note='Additional assistant source review following the second-pass findings. No independent semantic evaluation.'))
        if id=='inventors_college':
            add('name','instnm identifies institution/cluster names.',[q(2,'instnm Name of Institution / Super-OPEID Cluster')],['row_unit'],'retained_original_detail',["the institution's name"],False)
            add('citizenship','The sample includes U.S. citizens as of 2013.',[q(1,'We restrict the sample to U.S. citizens as of 2013')],['population'])
            add('inventor_window','Inventors are listed on applications (2001–2012) or grants (1996–2014).',[q(1,'listed on a patent application between 2001 and 2012 or grant between 1996 and 2014')],['measures','time'])
            add('exclusion','Colleges with fewer than ten inventors are omitted.',[q(1,'Colleges with less than 10 inventors are omitted.')],['population'])
        elif id=='inventors_childhood_cz':
            add('kidcount','kid_count counts children; par_stateabbrv gives state abbreviations.',[q(2,'kid_count Number of children'),q(2,'par_stateabbrv Two-letter state abbreviation')],['measures','row_unit'],'retained_original_information',['kid counts','abbreviations'])
            add('missing','There are 12,665 missing cells; disclosure rules omit cells with fewer than 250 children.',[csv_ev('missing_cells',None,12665),q(1,'Cells with less than 250 children are omitted.')],['population'],'retained_missingness_with_caveat',['Missing values are present'])
            add('sample','The sample covers 1980–1984 births, restricted to U.S. citizens as of 2013.',[q(1,'children born in 1980-1984'),q(1,'We restrict the sample to U.S. citizens as of 2013')],['population','time'])
            add('assignment','Childhood geography uses parents’ ZIP when the child was first claimed as dependent.',[q(1,'Each child is assigned a commuting zone (CZ) or state based on ZIP code'),q(1,'in the year the child was first claimed as a dependent')],['row_unit','time'])
        elif id=='atlas_county_covariates':
            add('commute','Commute time covers workers over 16 in Census 2000.',[q(2,'Mean commute time for workers over 16 years old in the county')],['measures','population','time'],'retained_original_information',['commuting times'])
            add('education','College-attainment shares concern adults aged 25 or older.',[q(2,"Number of people aged 25 or older who have a bachelor's degree")],['measures','population'],'retained_original_information',['educational attainment'])
            add('population_fields','Population measures include density, race shares and household structure.',[q(3,'Number of residents per square mile'),q(3,'Racial Shares in the decennial Census.'),q(3,'households with own children present')],['measures','population'],'retained_original_information',['population demographics'])
            add('job_growth','Job growth is annualized over 2004–2013.',[q(1,'Average annualized job growth rate over the time period 2004 to 2013.')],['measures','time'],'retained_original_information',['job growth statistics'])
        elif id=='atlas_county_outcomes':
            add('income_time','Child incomes use 2014–2015 earnings at ages 31–37.',[q(1,'Incomes for children were measured as mean earnings in 2014-2015'),q(1,'between the ages 31-37')],['time','population'])
            add('household','Household income combines own and spouse income.',[q(1,'Household income is defined as the sum of own and spouse’s income.')],['measures'])
            add('noise','Standard errors include sampling and added privacy noise.',[q(1,'incorporate both sampling error and the noise that was added')],['uncertainty'])
        elif id=='life_national_mortality':
            add('years','Death years span 2001–2014 and ages span 40–76.',[csv_ev('min','yod',2001),csv_ev('max','yod',2014),csv_ev('min','age_at_d',40),csv_ev('max','age_at_d',76)],['time'],'retained_original_information',['The dataset spans years from 2001 to 2014','age of individuals ranges from 40 to 76 years'])
            add('summaries','Unweighted stored-cell means are age 55.0164, hh_inc $97,995.57 and mortrate 0.00607425; these are not population-weighted summaries.',
                [csv_ev('mean','age_at_d',55.01639344262295),csv_ev('mean','hh_inc',97995.57011572632),csv_ev('mean','mortrate',0.006074249418193765)],['measures','units'],'retained_numeric_summaries_with_weighting_caveat',
                ['mean age of approximately 55','a mean household income of about $97,996','a mortality rate with a mean of 0.0061'])
            add('masking','Rates reflecting one or two deaths are recoded to reflect three.',[q(1,'all mortality rates that reflect only 1 or 2 deaths have been recoded to reflect 3 deaths.')],['uncertainty'])
        elif id=='life_county_expectancy':
            add('population2000','County and commuting-zone populations are measured in 2000.',[q(1,'County Population in 2000'),q(1,'Commuting Zone Population in 2000')],['measures','time'],'retained_original_information',['populations from the year 2000'])
            add('threshold','Only counties with populations above 25,000 are reported.',[q(1,'Estimates are reported for counties with populations larger than 25,000 only.')],['population'])
            add('names','county_name, cz_name and state identifiers provide geographic labels.',[q(1,'County Name'),q(1,'Commuting Zone Name'),q(1,'State FIPS')],['row_unit'],'retained_original_detail',['county names'],False)
        elif id=='race_national_statistics':
            add('counts_density','Race counts and income-rank densities distinguish American Indian/Alaska Native, Asian, Black, Hispanic and White children.',[q(1,'Number of children born to parents at a given income percentile by race'),q(1,'Percentage of children born to parents at a given income'),q(1,'aian (American Indian and Alaska Native children)'),q(1,'asian (Asian non-Hispanic children)'),q(1,'black (black non-Hispanic children)'),q(1,'hisp (Hispanic children)'),q(1,'white (white non-Hispanic children)')],['measures','conditioning'],'retained_original_information',['counts of individuals from different backgrounds','respective densities'])
            expanded='Children were born in 1978–1983; bins with fewer than ten children, or fewer than ten in either binary outcome, are omitted; values are rounded to four significant digits.'
            population=p['facts'][1];population['legacy_fact_text']=population['text'];population['text']=expanded
            population['variants']=variants(expanded,expanded);population['purpose']='existing_population_definition_with_disclosure_details'
            population['evidence'] += [q(1,'bins in which there are fewer than 10 children are suppressed'),q(1,'fewer than 10 children with one of the two outcomes'),q(1,'rounded to four significant digits')]
            add('college_age','College attendance uses some college credit at age 20+ in ACS 2005–2015.',[q(2,'at least some college credit'),q(2,'age 20 or older'),q(2,'2005-2015 ACS')],['measures','time'])
            add('hours_age','Weekly hours use ACS respondents aged 30+, including zeros for nonworkers.',[q(2,'children sampled at age 30 or older'),q(2,'coded as zero for those who do not work')],['measures','population'])
        elif id=='race_cz_income':
            add('population_races','Population counts distinguish Black, Hispanic and White residents.',[q(2,'CZ population of race/ethnicity [race] in 2000 decennial Census')],['population'],'retained_original_detail',['Black, Hispanic, and White populations'],False)
            add('binning','Income metrics use 100 privacy bins, reported as midpoints and rounded to two decimals.',[q(1,'we group the mean child income metrics of all CZs into 100 bins'),q(1,'we report the midpoint of the bin'),q(1,'All income ranks are rounded to the second decimal.')],['uncertainty'])
            add('suppression','Bins with fewer than twenty children are omitted.',[q(1,'Bins with fewer than 20 children are omitted.')],['population','uncertainty'])
        elif id=='college_access_mobility':
            add('child_median','k_median reports median 2014 individual earnings (wages plus self-employment).',[q(1,'k_median Median child individual earnings in 2014'),q(1,'We define child income as individual labor earnings'),q(1,'self-employment earnings) in 2014')],['measures','time'],'retained_original_information',['median student income'])
            add('trends_counts','Trend fields describe changes in parent-income shares; count is average children per cohort.',[q(2,'Change in % of Parents'),q(2,'count Average number of children per cohort')],['measures'],'retained_original_information',['trends and counts'])
            add('location','name, czname and state describe college/group names and locations.',[q(1,'name Name of college (or college group)'),q(1,'state State in which college is located')],['row_unit'],'retained_original_detail',['the name of the institution, its location'],False)
            add('cohorts','Primary cohorts are 1980–1982, using 1983–1984 when data are incomplete.',[q(1,'1980, 1981 and 1982 birth cohorts'),q(1,'we use data from 1983 and 1984 cohorts')],['population','time'])
            add('assignment','College assignment uses most frequent attendance at ages 19–22.',[q(1,'institution the child attended most frequently'),q(1,'child turned 19-22')],['row_unit','time'])
        elif id=='college_characteristics':
            add('salary_price','Fields include faculty salaries and annual sticker prices covering tuition plus fees.',[q(2,'avgfacsal_[YEAR] Avg. Faculty Salary'),q(2,'Average Annual Cost of Attendance (Tuition + Fees)')],['measures'],'retained_original_information',['average faculty salaries and sticker prices for tuition'])
            add('enrollment','IPEDS enrollment includes full-time and part-time undergraduates.',[q(2,'Total IPEDS undergraduate enrollment (full time + part time)')],['measures','population'],'retained_original_information',['enrollment figures'])
            add('study_shares','Demographic and major shares cover race and fields such as STEM, business and humanities.',[q(2,'black_share_fall_2000 Share of Black undergraduate students'),q(3,'pct_stem_2000 STEM Major Share in 2000'),q(2,'pct_business_2000 Business Major Share in 2000')],['measures','population'],'retained_original_information',['race and field of study'])
            add('names_geography','name, state, county and cz describe institutional names and geography.',[q(1,'name Name of Institution / Super-OPEID Cluster'),q(1,'state State'),q(1,'county County name'),q(1,'cz Commuting Zone ID')],['row_unit'],'retained_original_information',['institution name','geographic data including state and county'])
            add('sources','Sources are mainly IPEDS 2000/2013 and the College Scorecard.',[q(1,'IPEDS database in 2000 and 2013 and the College Scorecard.')],['time'])
        p['policy_version']='2.0';p['sentence_reviews']=[]
        p['packet_note']='Existing semantic assertions plus explicit source-reviewed retention and missing-detail units. This is known-data engineering validation, not independent generalization.'
        (output/file.name).write_text(json.dumps(p,indent=2)+'\n')
        words=9+sum(min(len(v['text'].split())for v in f['variants'])for f in p['facts'])
        print(id,len(p['facts']),'facts; minimum complete words',words)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--source-inputs',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
    a=p.parse_args();build(a.source_inputs,a.output)
