# Retention and missing-detail regression trace

These mappings are assistant-reviewed and checked mechanically for inclusion. They are not an independent semantic assessment or a complete inventory of every possible source fact.

## atlas_county_covariates

- Commuting-time measures mentioned in the original are absent from the draft. → atlas_county_covariates:commute

- Educational-attainment measures mentioned in the original are absent from the draft. → atlas_county_covariates:education

- The full range of covariate topics, including commute time and college attainment, is not represented. → atlas_county_covariates:commute, atlas_county_covariates:education, atlas_county_covariates:job_growth

## atlas_county_outcomes

- Child earnings are measured in 2014–2015 at ages 31–37; these timing details are absent. → atlas_county_outcomes:income_time

- Privacy noise and its contribution to standard errors are not explained. → atlas_county_outcomes:noise

## college_access_mobility

- The child median earnings measure mentioned in the original is absent from the draft. → college_access_mobility:child_median

- Cohort trend measures and average student counts are omitted. → college_access_mobility:trends_counts

- Explicit name and location fields are no longer described. → college_access_mobility:location

- Child income is individual labor earnings in 2014; the draft does not give this definition/year. → college_access_mobility:child_median

- The 1980–1982 primary cohorts, fallback cohorts and college-attendance assignment are not stated. → college_access_mobility:cohorts, college_access_mobility:assignment

## college_characteristics

- Faculty salary and sticker-price measures mentioned in the original are absent. → college_characteristics:salary_price

- Fields-of-study shares mentioned in the original are absent. → college_characteristics:study_shares

- Undergraduate enrollment measures mentioned in the original are absent. → college_characteristics:enrollment

- Primary data sources/time coverage are not stated. → college_characteristics:sources

- Salary, sticker price and enrollment topics are missing from the otherwise narrow selected-measure summary. → college_characteristics:salary_price, college_characteristics:enrollment

## inventors_childhood_cz

- The original mentions kid counts; the draft omits the kid_count measure. → inventors_childhood_cz:kidcount

- The true observation that missing values are present is removed. Preserve it only with a disclosure caveat, not a blanket improvement claim. → inventors_childhood_cz:missing

- Explicit state-abbreviation information is omitted. → inventors_childhood_cz:kidcount

- The 1980–1984 birth cohorts and U.S.-citizenship restriction are not stated. → inventors_childhood_cz:sample

- Small-cell omission rule is absent. → inventors_childhood_cz:missing

- Childhood CZ assignment uses the initial dependent-claim tax-return ZIP. → inventors_childhood_cz:assignment

## inventors_college

- Institution-name field instnm is no longer described. → inventors_college:name

- The sample is restricted to U.S. citizens as of 2013. → inventors_college:citizenship

- Inventor status is based on application/grant windows, not just an undefined inventor label. → inventors_college:inventor_window

- Colleges with fewer than ten inventors are omitted. → inventors_college:exclusion

## life_county_expectancy

- The original correctly mentions population fields measured in 2000; those fields disappear from the draft. → life_county_expectancy:population2000

- Coverage excludes counties with population at or below 25,000; the draft does not state that restriction. → life_county_expectancy:threshold

## life_national_mortality

- The verified 2001–2014 death-year coverage is removed. → life_national_mortality:years

- Correct unweighted stored-cell summaries (mean age about 55, hh_inc about $97,996 and mortality about 0.0061) are removed. They require a cell-weighting caveat. → life_national_mortality:summaries

- Small death-count masking is not disclosed. → life_national_mortality:masking

- Observed death-year coverage is missing from the revised prose. → life_national_mortality:years

## race_cz_income

- The explicit Black/Hispanic/White population breakdown is replaced by generic race-specific wording. → race_cz_income:population_races

- Income predictions are privacy-binned midpoint values rather than unrestricted precise continuous estimates. → race_cz_income:binning

- Cells with fewer than twenty children are omitted. → race_cz_income:suppression

## race_national_statistics

- Race-specific child counts and parent-rank distribution densities mentioned in the original are not described in the draft. → race_national_statistics:counts_density

- Exact small-cell suppression and rounding details remain unspecified. → race_national_statistics:2

- College attendance and hours-worked measurement ages/sources are not defined. → race_national_statistics:college_age, race_national_statistics:hours_age
