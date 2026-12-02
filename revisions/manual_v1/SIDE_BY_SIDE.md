# Original baselines and source-reviewed revisions

Codex-authored, source-reviewed revisions and Codex-assisted manual assessment against the original table documentation. Same reviewer authored and assessed the edits; no independent human rater, blind evaluation or new model-generation experiment.

## inventors_college

### Original CSV-only baseline

This dataset contains information from 423 educational institutions, detailing various metrics related to their patent activities. Each entry includes a unique identifier for the institution, the institution's name, and counts of patents filed over five different periods. Additionally, it provides insights into the number of inventors associated with these patents and their citation metrics. The dataset features a range of values for total patents and total citations, highlighting the varying levels of innovation across institutions. The semantic profile indicates that the data is primarily used for measurement and aggregation, making it valuable for analyzing trends in educational patenting.

### Source-reviewed revision

This dataset contains 423 rows and 17 columns. Each row represents a college or institution cluster, identified by super_opeid. inventor measures the share of students who are inventors; total_patents and total_cites are totals of patents granted to students and citations received. count_pq1 through count_pq5 count students by parental income quintile, while inventor_pq1 through inventor_pq5 give inventor shares within those groups. Students are assigned to the college they attended longest during ages 19–22; the sample covers the 1980–1984 birth cohorts.

| Check | Baseline | Revision |
| --- | --- | --- |
| college row unit | supported | supported |
| inventor shares and patent/citation totals rather than counts of filings in five periods | incorrect | supported |
| parent income quintiles | omitted | supported |
| college assigned by most attendance in ages 19-22 | omitted | supported |

[Source excerpts](descriptions/inventors_college.md)

## inventors_childhood_cz

### Original CSV-only baseline

This dataset contains 741 rows and 140 columns, focusing on various metrics related to cities across the United States. It includes unique identifiers for cities, state names, and abbreviations, along with numerical values such as kid counts and inventor metrics. The dataset features a range of measurements, with some columns representing general numerical values and others specifically related to inventor categories. Notably, the data includes spatial information at both city and state levels, enhancing its utility for geographic analysis. Missing values are present in several columns, indicating areas for potential data improvement.

### Source-reviewed revision

This dataset contains 741 rows and 140 columns. Each row represents a childhood commuting zone, identified by par_cz; par_state records its associated state. inventor is the share of children who become inventors, with separate gender and technology-category outcomes. Parent-income breakdowns use quintiles; parent ranks are based on mean household income during 1996–2000 within birth cohort. top5cit concerns highly cited inventors: the top 5% of inventors ranked by their total patent citations by 2014 within birth cohort.

| Check | Baseline | Revision |
| --- | --- | --- |
| childhood CZ row unit rather than cities | incorrect | supported |
| share of children becoming inventors | partial | supported |
| parent income quintiles | omitted | supported |
| highly cited inventor ranking rather than patent ranking | omitted | supported |

[Source excerpts](descriptions/inventors_childhood_cz.md)

## atlas_county_covariates

### Original CSV-only baseline

This dataset contains 3,221 rows and 35 columns, providing a comprehensive overview of various socio-economic and demographic factors across different counties and cities in the United States. Key metrics include median household income, poverty rates, educational attainment, and population demographics from 1990 to 2016. The dataset also features commuting times and job growth statistics, offering insights into transportation and employment trends. Each column represents specific measurements related to location, financial metrics, and demographic statistics, making it a valuable resource for analyzing regional disparities and trends over time.

### Source-reviewed revision

This dataset contains 3,221 rows and 35 columns. Each row represents one county, identified by state and county FIPS codes. Income fields include mean and median household income; poverty fields measure the share of individuals below the federal poverty line. Dates vary by measure: hhinc_mean2000 uses the 2000 Census, med_hhinc2016 uses the 2012–2016 ACS, and job_density_2013 measures jobs per square mile. County covariates generally use population-weighted tract means; exceptions are ann_avg_job_growth_2004_2013, job_density_2013 and popdensity.

| Check | Baseline | Revision |
| --- | --- | --- |
| county row unit rather than mixed counties/cities | incorrect | supported |
| income and poverty measures | supported | supported |
| variable-specific measurement periods | partial | supported |
| generally population-weighted tract aggregation with exceptions | omitted | supported |

[Source excerpts](descriptions/atlas_county_covariates.md)

## atlas_county_outcomes

### Original CSV-only baseline

This dataset contains 3,219 rows and 64 columns, focusing on various demographic and criminal justice metrics across different states and counties in the United States. It includes data on key variables such as the percentage of individuals in different racial and ethnic groups, as well as jail statistics, providing insights into the intersection of race and incarceration. The dataset features unique identifiers for states, counties, and cities, allowing for detailed spatial analysis. Additionally, it includes measurements related to gender and race, making it a valuable resource for understanding demographic trends and disparities in the criminal justice system.

### Source-reviewed revision

This dataset contains 3,219 rows and 64 columns. Each row represents one county; state and county are 2010 FIPS identifiers. kfr_*_p25 reports mean child household-income rank predicted for parents at the national 25th income percentile. Columns distinguish pooled, White, Black and Hispanic groups and pooled, male and female estimates for the 1978–1983 birth cohorts. jail_*_p25 is the fraction incarcerated on April 1, 2010 for that same parental-income condition; _se fields report standard errors.

| Check | Baseline | Revision |
| --- | --- | --- |
| county row unit rather than mixed city/state rows | ambiguous | supported |
| household income rank conditional on parent percentile 25 | omitted | supported |
| race and gender groupings | supported | supported |
| incarceration measured April 1, 2010 | omitted | supported |

[Source excerpts](descriptions/atlas_county_outcomes.md)

## life_national_mortality

### Original CSV-only baseline

This dataset contains 85,400 rows and 8 columns, providing insights into various demographic and financial metrics. It includes information on individuals, such as gender, age, and household income, as well as mortality rates and percentile rankings. The age of individuals ranges from 40 to 76 years, with a mean age of approximately 55. The dataset spans years from 2001 to 2014, capturing temporal trends. Key metrics include a mean household income of about $97,996 and a mortality rate with a mean of 0.0061. The data is valuable for analyzing healthcare outcomes and financial conditions across different demographics.

### Source-reviewed revision

This dataset contains 85,400 rows and 8 columns. Rows contain aggregated mortality-rate cells. Cells are grouped by gender, age at death, year of death and household-income percentile. mortrate uses count, the count at the beginning of the year, as its denominator; hh_inc records mean household income. Income is measured two years earlier at ages 40–63 and at age 61 for deaths at ages 64–76; lag gives the interval.

| Check | Baseline | Revision |
| --- | --- | --- |
| aggregated mortality cell rather than individual record | incorrect | supported |
| gender-age-year-income-percentile cell grouping | partial | supported |
| mortality rate denominator is beginning-of-year count | omitted | supported |
| income lag two years at ages 40-63 and income at age 61 for ages 64-76 | omitted | supported |

[Source excerpts](descriptions/life_national_mortality.md)

## life_county_expectancy

### Original CSV-only baseline

This dataset contains demographic and spatial information across various counties in the United States, with a total of 1,559 rows and 49 columns. It includes key variables such as county names, populations from the year 2000, and life expectancy metrics for both females and males across four quarters. The dataset also features unique identifiers for states and cities, allowing for detailed geographic analysis. Each column represents specific types of data, including population counts and life expectancy measures, which are essential for demographic studies and public health assessments. Overall, this dataset serves as a valuable resource for researchers and policymakers.

### Source-reviewed revision

This dataset contains 1,559 rows and 49 columns. Each row represents a county of residence; CZ and state fields supply geographic identifiers for that county. Life expectancy is measured at age 40 for women and men in each quartile of the national income distribution. le_raceadj_* contains race-adjusted estimates; le_agg_* contains unadjusted estimates. sd_le_* fields are standard errors of those life-expectancy estimates, with separate fields for income quartile, gender and adjustment status.

| Check | Baseline | Revision |
| --- | --- | --- |
| county row unit rather than city/CZ/state observations | supported | supported |
| income quartiles rather than calendar quarters | incorrect | supported |
| both adjusted and unadjusted estimates | omitted | supported |
| uncertainty fields are standard errors | omitted | supported |

[Source excerpts](descriptions/life_county_expectancy.md)

## race_national_statistics

### Original CSV-only baseline

This dataset contains 100 rows and 69 columns, focusing on various demographic and educational metrics across different racial and ethnic groups. Key variables include counts of individuals from different backgrounds, such as American Indian, Asian, Black, Hispanic, and White populations, along with their respective densities and educational attainment levels. The dataset also measures factors like the percentage of children attending college, hours worked, and incarceration rates, providing a comprehensive view of socio-economic conditions. Each column serves a specific function, such as measurement or aggregation, making this dataset valuable for analyzing demographic trends and disparities.

### Source-reviewed revision

This dataset contains 100 rows and 69 columns. Each row corresponds to one parent household-income percentile. The population comprises children born in 1978–1983, with smaller cells suppressed under the documented disclosure rules. Columns separate racial groups and male, female or pooled estimates; some series are available only for Black and White children. kfr_* gives mean child household-income rank and kir_* mean child individual-income rank; other fields include college attendance, hours worked and incarceration.

| Check | Baseline | Revision |
| --- | --- | --- |
| one row per parent income percentile | omitted | supported |
| 1978-1983 birth cohorts | omitted | supported |
| race and gender groupings | partial | supported |
| adult household income ranks rather than demographic densities | omitted | supported |

[Source excerpts](descriptions/race_national_statistics.md)

## race_cz_income

### Original CSV-only baseline

This dataset contains demographic information from various cities, focusing on population statistics from the year 2000. It includes total population figures as well as breakdowns by race, specifically Black, Hispanic, and White populations. The dataset features 741 rows and 21 columns, with key metrics such as the mean population and specific population percentages for different racial groups. Each city is represented by its name and a unique identifier. The data is primarily used for demographic measurement and analysis, providing insights into the racial composition and population dynamics of urban areas.

### Source-reviewed revision

This dataset contains 741 rows and 21 columns. Each row represents the commuting zone where children grew up, identified by cz and cz_name. kfr_* reports mean adult household-income rank and kir_* mean individual-income rank, with race and gender distinctions specified by field. Predictions use parents at the national 25th or 75th income percentile for children born in 1978–1983. cz_pop2000 and race-specific population fields contain counts from the 2000 Census, aggregated from counties to commuting zones.

| Check | Baseline | Revision |
| --- | --- | --- |
| CZ row unit rather than cities | incorrect | supported |
| adult individual and household income ranks | omitted | supported |
| predictions at parent income percentiles 25 and 75 | omitted | supported |
| 2000 Census population counts | supported | supported |

[Source excerpts](descriptions/race_cz_income.md)

## college_access_mobility

### Original CSV-only baseline

This dataset contains information on various educational institutions across the United States, with 2,202 entries and 15 columns. Each entry includes a unique identifier, the name of the institution, its location, and various financial metrics such as median parental income and median student income. The dataset also features key measurements like the first quartile of parental income and the top 1% income share. Additionally, it provides insights into trends and counts related to these institutions. The data is structured to facilitate analysis of educational and economic factors at both city and state levels, making it a valuable resource for researchers and policymakers.

### Source-reviewed revision

This dataset contains 2,202 rows and 15 columns. Rows represent colleges, college groups or the special attendance categories identified by super_opeid. par_q1 is the share of students whose parents fall in the bottom income quintile. mr_kq5_pq1 measures the joint share: bottom-quintile parents and top-quintile child income, divided by all students. kq5_cond_parq1 instead divides by students with bottom-quintile parents. par_median is the median across students’ parent-household incomes, where each household’s income is its average annual income over the child’s ages 15–19, adjusted to 2015 dollars.

| Check | Baseline | Revision |
| --- | --- | --- |
| college reporting unit | supported | supported |
| bottom parent income quintile rather than quartile | incorrect | supported |
| joint mobility share of all students versus conditional success rate | omitted | supported |
| per-household five-year income average versus across-student median | partial | supported |

[Source excerpts](descriptions/college_access_mobility.md)

## college_characteristics

### Original CSV-only baseline

This dataset contains information on various educational institutions across the United States, including details such as institution name, location, enrollment figures, and financial metrics. It features 2,463 rows and 49 columns, with key identifiers like super_opeid and geographic data including state and county. The dataset also includes financial data such as average faculty salaries and sticker prices for tuition over different years. Additionally, it provides demographic breakdowns of student populations by race and field of study. Each column is carefully categorized, allowing for comprehensive analysis of educational trends and institutional performance.

### Source-reviewed revision

This dataset contains 2,463 rows and 49 columns. Each row represents a college or college group identified by super_opeid; group characteristics generally use enrollment-weighted means, with location and tier taken from the largest college. exp_instr_pc_* records instructional expenditure per student, whereas exp_instr_* records total instructional expenditure. asian_or_pacific_share_fall_2000 includes Asian or Pacific Islander undergraduate students. grad_rate_150_p_* is the percentage graduating within 150% of normal time at four-year and two-year institutions.

| Check | Baseline | Revision |
| --- | --- | --- |
| college or college-group row unit | partial | supported |
| correct field-specific expenditure units: exp_instr_pc is per student; exp_instr is total | omitted | supported |
| Asian OR Pacific Islander coverage when describing that share | omitted | supported |
| graduation within 150% of normal time | omitted | supported |

[Source excerpts](descriptions/college_characteristics.md)

