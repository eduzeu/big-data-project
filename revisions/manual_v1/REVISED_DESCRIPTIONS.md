# Revised dataset descriptions

Codex-authored, source-reviewed editorial revisions. These are not automated pipeline outputs. Original documentation was used to correct the 40 known development targets. No paid API calls were made.

## inventors_college

This dataset contains 423 rows and 17 columns. Each row represents a college or institution cluster, identified by super_opeid. inventor measures the share of students who are inventors; total_patents and total_cites are totals of patents granted to students and citations received. count_pq1 through count_pq5 count students by parental income quintile, while inventor_pq1 through inventor_pq5 give inventor shares within those groups. Students are assigned to the college they attended longest during ages 19–22; the sample covers the 1980–1984 birth cohorts.

Source: Inventors-Codebook-Table-3.pdf. [Exact supporting excerpts](descriptions/inventors_college.md).

## inventors_childhood_cz

This dataset contains 741 rows and 140 columns. Each row represents a childhood commuting zone, identified by par_cz; par_state records its associated state. inventor is the share of children who become inventors, with separate gender and technology-category outcomes. Parent-income breakdowns use quintiles; parent ranks are based on mean household income during 1996–2000 within birth cohort. top5cit concerns highly cited inventors: the top 5% of inventors ranked by their total patent citations by 2014 within birth cohort.

Source: Inventors-Codebook-Table-1.pdf. [Exact supporting excerpts](descriptions/inventors_childhood_cz.md).

## atlas_county_covariates

This dataset contains 3,221 rows and 35 columns. Each row represents one county, identified by state and county FIPS codes. Income fields include mean and median household income; poverty fields measure the share of individuals below the federal poverty line. Dates vary by measure: hhinc_mean2000 uses the 2000 Census, med_hhinc2016 uses the 2012–2016 ACS, and job_density_2013 measures jobs per square mile. County covariates generally use population-weighted tract means; exceptions are ann_avg_job_growth_2004_2013, job_density_2013 and popdensity.

Source: Codebook-for-Table-10.pdf. [Exact supporting excerpts](descriptions/atlas_county_covariates.md).

## atlas_county_outcomes

This dataset contains 3,219 rows and 64 columns. Each row represents one county; state and county are 2010 FIPS identifiers. kfr_*_p25 reports mean child household-income rank predicted for parents at the national 25th income percentile. Columns distinguish pooled, White, Black and Hispanic groups and pooled, male and female estimates for the 1978–1983 birth cohorts. jail_*_p25 is the fraction incarcerated on April 1, 2010 for that same parental-income condition; _se fields report standard errors.

Source: Codebook-for-Table-2.pdf. [Exact supporting excerpts](descriptions/atlas_county_outcomes.md).

## life_national_mortality

This dataset contains 85,400 rows and 8 columns. Rows contain aggregated mortality-rate cells. Cells are grouped by gender, age at death, year of death and household-income percentile. mortrate uses count, the count at the beginning of the year, as its denominator; hh_inc records mean household income. Income is measured two years earlier at ages 40–63 and at age 61 for deaths at ages 64–76; lag gives the interval.

Source: health_ineq_online_table_15_readme.pdf. [Exact supporting excerpts](descriptions/life_national_mortality.md).

## life_county_expectancy

This dataset contains 1,559 rows and 49 columns. Each row represents a county of residence; CZ and state fields supply geographic identifiers for that county. Life expectancy is measured at age 40 for women and men in each quartile of the national income distribution. le_raceadj_* contains race-adjusted estimates; le_agg_* contains unadjusted estimates. sd_le_* fields are standard errors of those life-expectancy estimates, with separate fields for income quartile, gender and adjustment status.

Source: health_ineq_online_table_11_readme.pdf. [Exact supporting excerpts](descriptions/life_county_expectancy.md).

## race_national_statistics

This dataset contains 100 rows and 69 columns. Each row corresponds to one parent household-income percentile. The population comprises children born in 1978–1983, with smaller cells suppressed under the documented disclosure rules. Columns separate racial groups and male, female or pooled estimates; some series are available only for Black and White children. kfr_* gives mean child household-income rank and kir_* mean child individual-income rank; other fields include college attendance, hours worked and incarceration.

Source: table_1.pdf. [Exact supporting excerpts](descriptions/race_national_statistics.md).

## race_cz_income

This dataset contains 741 rows and 21 columns. Each row represents the commuting zone where children grew up, identified by cz and cz_name. kfr_* reports mean adult household-income rank and kir_* mean individual-income rank, with race and gender distinctions specified by field. Predictions use parents at the national 25th or 75th income percentile for children born in 1978–1983. cz_pop2000 and race-specific population fields contain counts from the 2000 Census, aggregated from counties to commuting zones.

Source: table_4.pdf. [Exact supporting excerpts](descriptions/race_cz_income.md).

## college_access_mobility

This dataset contains 2,202 rows and 15 columns. Rows represent colleges, college groups or the special attendance categories identified by super_opeid. par_q1 is the share of students whose parents fall in the bottom income quintile. mr_kq5_pq1 measures the joint share: bottom-quintile parents and top-quintile child income, divided by all students. kq5_cond_parq1 instead divides by students with bottom-quintile parents. par_median is the median across students’ parent-household incomes, where each household’s income is its average annual income over the child’s ages 15–19, adjusted to 2015 dollars.

Source: Codebook-MRC-Table-1.pdf. [Exact supporting excerpts](descriptions/college_access_mobility.md).

## college_characteristics

This dataset contains 2,463 rows and 49 columns. Each row represents a college or college group identified by super_opeid; group characteristics generally use enrollment-weighted means, with location and tier taken from the largest college. exp_instr_pc_* records instructional expenditure per student, whereas exp_instr_* records total instructional expenditure. asian_or_pacific_share_fall_2000 includes Asian or Pacific Islander undergraduate students. grad_rate_150_p_* is the percentage graduating within 150% of normal time at four-year and two-year institutions.

Source: Codebook-MRC-Table-10.pdf. [Exact supporting excerpts](descriptions/college_characteristics.md).

