# Detailed source-review cases

Assistant-led review; your sign-off is pending. Raw sentence labels are not overall accuracy percentages.

## inventors_college

### Original description

This dataset contains information from 423 educational institutions, detailing various metrics related to their patent activities. Each entry includes a unique identifier for the institution, the institution's name, and counts of patents filed over five different periods. Additionally, it provides insights into the number of inventors associated with these patents and their citation metrics. The dataset features a range of values for total patents and total citations, highlighting the varying levels of innovation across institutions. The semantic profile indicates that the data is primarily used for measurement and aggregation, making it valuable for analyzing trends in educational patenting.

### Frozen revised draft

This dataset contains 423 rows and 17 columns. This dataset contains information from 423 educational institutions, detailing various metrics related to their patent activities. Each row represents a college or institution cluster, identified by super_opeid. inventor measures the share of students who are inventors; total_patents and total_cites are totals of patents granted to students and citations received. count_pq1 through count_pq5 count students by parental income quintile, while inventor_pq1 through inventor_pq5 give inventor shares within those groups. Students are assigned to the college they attended longest during ages 19–22; the sample covers the 1980–1984 birth cohorts.

### Original sentence findings

- O1 — **supported_as_documented**: College/cluster rows, institution count and patent-related scope agree with the CSV and codebook. (source pages 1, 2)

- O2 — **mixed**: Institution ID/name are real, but no five filing-period counts are documented. The fields are inventor shares and total patents/citations. (source pages 1, 2)

- O3 — **unclear_or_unverified**: The direct inventor measure is a share among students; a vague claim about numbers associated with patents does not specify a supported field. Counts could be estimated, but are not the documented inventor field. (source pages 2)

- O4 — **supported_as_documented**: total_patents and total_cites are present and nonconstant. Innovation interpretation is broad rather than a causal result. (source pages 1, 2)

- O5 — **not_empirically_established**: The asserted primary use and value for trend analysis are not empirically established by the codebook. (source pages 1)

### Correct information removed

- **minor**: Institution-name field instnm is no longer described. Source p2: “instnm Name of Institution / Super-OPEID Cluster”.

### Remaining source-important omissions

- The sample is restricted to U.S. citizens as of 2013. Source p1: “We restrict the sample to U.S. citizens as of 2013”.

- Inventor status is based on application/grant windows, not just an undefined inventor label. Source p1: “listed on a patent application between 2001 and 2012 or grant between 1996 and 2014”.

- Colleges with fewer than ten inventors are omitted. Source p1: “Colleges with less than 10 inventors are omitted.”.

Writing issue: repeated row-count information consumes the description budget.

## inventors_childhood_cz

### Original description

This dataset contains 741 rows and 140 columns, focusing on various metrics related to cities across the United States. It includes unique identifiers for cities, state names, and abbreviations, along with numerical values such as kid counts and inventor metrics. The dataset features a range of measurements, with some columns representing general numerical values and others specifically related to inventor categories. Notably, the data includes spatial information at both city and state levels, enhancing its utility for geographic analysis. Missing values are present in several columns, indicating areas for potential data improvement.

### Frozen revised draft

This dataset contains 741 rows and 140 columns. Each row represents a childhood commuting zone, identified by par_cz; par_state records its associated state. inventor is the share of children who become inventors, with separate gender and technology-category outcomes. Parent-income breakdowns use quintiles; parent ranks are based on mean household income during 1996–2000 within birth cohort. top5cit concerns highly cited inventors: the top 5% of inventors ranked by their total patent citations by 2014 within birth cohort.

### Original sentence findings

- O1 — **mixed**: 741×140 is correct; childhood commuting zones are incorrectly called cities. (source pages 1, 2)

- O2 — **mixed**: State/abbreviation fields, kid_count and inventor metrics exist; the geographic identifiers refer to CZs rather than cities. (source pages 2)

- O3 — **supported_as_documented**: The schema has numeric inventor/category measures; the description is vague but not a contradictory definition. (source pages 2)

- O4 — **mixed**: CZ/state geographic information exists; city-level characterization is wrong. (source pages 1, 2)

- O5 — **mixed**: 12,665 missing cells are present; calling them areas for improvement is not justified because the documentation includes disclosure-related omissions. (source pages 1)

### Correct information removed

- **substantive**: The original mentions kid counts; the draft omits the kid_count measure. Source p2: “kid_count Number of children”.

- **substantive**: The true observation that missing values are present is removed. Preserve it only with a disclosure caveat, not a blanket improvement claim. Source p1: “Cells with less than 250 children are omitted.”.

- **minor**: Explicit state-abbreviation information is omitted. Source p2: “par_stateabbrv Two-letter state abbreviation”.

### Remaining source-important omissions

- The 1980–1984 birth cohorts and U.S.-citizenship restriction are not stated. Source p1: “children born in 1980-1984”.

- Small-cell omission rule is absent. Source p1: “Cells with less than 250 children are omitted.”.

- Childhood CZ assignment uses the initial dependent-claim tax-return ZIP. Source p1: “Each child is assigned a commuting zone (CZ) or state based on ZIP code”.

## atlas_county_covariates

### Original description

This dataset contains 3,221 rows and 35 columns, providing a comprehensive overview of various socio-economic and demographic factors across different counties and cities in the United States. Key metrics include median household income, poverty rates, educational attainment, and population demographics from 1990 to 2016. The dataset also features commuting times and job growth statistics, offering insights into transportation and employment trends. Each column represents specific measurements related to location, financial metrics, and demographic statistics, making it a valuable resource for analyzing regional disparities and trends over time.

### Frozen revised draft

This dataset contains 3,221 rows and 35 columns. Each row represents one county, identified by state and county FIPS codes. Income fields include mean and median household income; poverty fields measure the share of individuals below the federal poverty line. Dates vary by measure: hhinc_mean2000 uses the 2000 Census, med_hhinc2016 uses the 2012–2016 ACS, and job_density_2013 measures jobs per square mile. County covariates generally use population-weighted tract means; exceptions are ann_avg_job_growth_2004_2013, job_density_2013 and popdensity.

### Original sentence findings

- O1 — **mixed**: 3,221×35 and county scope are correct; city observations are not the row unit. (source pages 1)

- O2 — **supported_as_documented**: These topics and an overall 1990–2016 envelope are documented. This does not mean each variable covers that whole interval. (source pages 1, 2, 3)

- O3 — **supported_as_documented**: mean_commutetime2000 and annual job growth are genuine measures. The transportation/employment interpretation is broad. (source pages 1, 2)

- O4 — **not_empirically_established**: The value/comprehensiveness claim is not independently tested. (source pages 1, 2, 3)

### Correct information removed

- **substantive**: Commuting-time measures mentioned in the original are absent from the draft. Source p2: “Mean commute time for workers over 16 years old in the county”.

- **substantive**: Educational-attainment measures mentioned in the original are absent from the draft. Source p2: “Number of people aged 25 or older who have a bachelor's degree”.

### Remaining source-important omissions

- The full range of covariate topics, including commute time and college attainment, is not represented. Source p2: “Mean commute time for workers over 16 years old in the county”.

## atlas_county_outcomes

### Original description

This dataset contains 3,219 rows and 64 columns, focusing on various demographic and criminal justice metrics across different states and counties in the United States. It includes data on key variables such as the percentage of individuals in different racial and ethnic groups, as well as jail statistics, providing insights into the intersection of race and incarceration. The dataset features unique identifiers for states, counties, and cities, allowing for detailed spatial analysis. Additionally, it includes measurements related to gender and race, making it a valuable resource for understanding demographic trends and disparities in the criminal justice system.

### Frozen revised draft

This dataset contains 3,219 rows and 64 columns. Each row represents one county; state and county are 2010 FIPS identifiers. kfr_*_p25 reports mean child household-income rank predicted for parents at the national 25th income percentile. Columns distinguish pooled, White, Black and Hispanic groups and pooled, male and female estimates for the 1978–1983 birth cohorts. jail_*_p25 is the fraction incarcerated on April 1, 2010 for that same parental-income condition; _se fields report standard errors.

### Original sentence findings

- O1 — **supported_as_documented**: Dimensions and broad county/state demographic/incarceration context are correct, although this misses the income-outcome focus. (source pages 1, 2)

- O2 — **mixed**: Jail/race-stratified information is present; racial-composition percentages are not the meaning of the main race-specific outcome/count fields. (source pages 1, 2)

- O3 — **mixed**: State/county and CZ identifiers are present; cities are not the documented geography. (source pages 1)

- O4 — **supported_as_documented**: Race/gender outcome series are present. Utility wording is not treated as evidence of measured social effects. (source pages 1, 2)

### Correct information removed

No clear correct-information loss identified in this review.

### Remaining source-important omissions

- Child earnings are measured in 2014–2015 at ages 31–37; these timing details are absent. Source p1: “Incomes for children were measured as mean earnings in 2014-2015”.

- Privacy noise and its contribution to standard errors are not explained. Source p1: “incorporate both sampling error and the noise that was added”.

## life_national_mortality

### Original description

This dataset contains 85,400 rows and 8 columns, providing insights into various demographic and financial metrics. It includes information on individuals, such as gender, age, and household income, as well as mortality rates and percentile rankings. The age of individuals ranges from 40 to 76 years, with a mean age of approximately 55. The dataset spans years from 2001 to 2014, capturing temporal trends. Key metrics include a mean household income of about $97,996 and a mortality rate with a mean of 0.0061. The data is valuable for analyzing healthcare outcomes and financial conditions across different demographics.

### Frozen revised draft

This dataset contains 85,400 rows and 8 columns. Rows contain aggregated mortality-rate cells. Cells are grouped by gender, age at death, year of death and household-income percentile. mortrate uses count, the count at the beginning of the year, as its denominator; hh_inc records mean household income. Income is measured two years earlier at ages 40–63 and at age 61 for deaths at ages 64–76; lag gives the interval.

### Original sentence findings

- O1 — **supported_as_documented**: 85,400×8 and broad demographic/income context match the CSV. (source pages 1)

- O2 — **mixed**: The variables exist, but information on individuals can obscure that these are aggregate mortality cells, not individual records. (source pages 1)

- O3 — **supported_as_documented**: Full-file age_at_d range 40–76 and unweighted cell mean 55.0164 support the approximate numbers; this is not a population-weighted mean age. (source pages 1)

- O4 — **supported_as_documented**: Full-file yod range is 2001–2014. (source pages 1)

- O5 — **supported_as_documented**: Unweighted stored-cell means are hh_inc=97,995.5701 and mortrate=0.00607425, supporting the rounded summaries. Population-level interpretations would require appropriate weighting. (source pages 1)

- O6 — **not_empirically_established**: Usefulness for healthcare/financial analysis is a general purpose claim, not independently established. (source pages 1)

### Correct information removed

- **substantive**: The verified 2001–2014 death-year coverage is removed. Source p1: “Year of Death”.

- **substantive**: Correct unweighted stored-cell summaries (mean age about 55, hh_inc about $97,996 and mortality about 0.0061) are removed. They require a cell-weighting caveat. Source p1: “Mean Household Income”.

### Remaining source-important omissions

- Small death-count masking is not disclosed. Source p1: “Observations with 1 or 2 deaths have been masked”.

- Observed death-year coverage is missing from the revised prose. Source p1: “Year of Death”.

## life_county_expectancy

### Original description

This dataset contains demographic and spatial information across various counties in the United States, with a total of 1,559 rows and 49 columns. It includes key variables such as county names, populations from the year 2000, and life expectancy metrics for both females and males across four quarters. The dataset also features unique identifiers for states and cities, allowing for detailed geographic analysis. Each column represents specific types of data, including population counts and life expectancy measures, which are essential for demographic studies and public health assessments. Overall, this dataset serves as a valuable resource for researchers and policymakers.

### Frozen revised draft

This dataset contains 1,559 rows and 49 columns. This dataset contains demographic and spatial information across various counties in the United States, with a total of 1,559 rows and 49 columns. Each row represents a county of residence; CZ and state fields supply geographic identifiers for that county. Life expectancy is measured at age 40 for women and men in each quartile of the national income distribution. le_raceadj_* contains race-adjusted estimates; le_agg_* contains unadjusted estimates. sd_le_* fields are standard errors of those life-expectancy estimates, with separate fields for income quartile, gender and adjustment status.

### Original sentence findings

- O1 — **supported_as_documented**: County scope and 1,559×49 match the source. (source pages 1, 2)

- O2 — **mixed**: Names, 2000 population fields and female/male measures exist, but four quarters should be income quartiles. (source pages 1, 2)

- O3 — **mixed**: State identifiers exist; CZ identifiers are not city identifiers. (source pages 1)

- O4 — **supported_as_documented**: Population and life-expectancy columns exist. The essential-for-studies adjective is not an empirical finding. (source pages 1, 2)

- O5 — **not_empirically_established**: The overall value-to-researchers assertion is not an empirical result. (source pages 1)

### Correct information removed

- **substantive**: The original correctly mentions population fields measured in 2000; those fields disappear from the draft. Source p1: “County Population in 2000”.

### Remaining source-important omissions

- Coverage excludes counties with population at or below 25,000; the draft does not state that restriction. Source p1: “Estimates are reported for counties with populations larger than 25,000 only.”.

Writing issue: repeated row-count information consumes the description budget.

## race_national_statistics

### Original description

This dataset contains 100 rows and 69 columns, focusing on various demographic and educational metrics across different racial and ethnic groups. Key variables include counts of individuals from different backgrounds, such as American Indian, Asian, Black, Hispanic, and White populations, along with their respective densities and educational attainment levels. The dataset also measures factors like the percentage of children attending college, hours worked, and incarceration rates, providing a comprehensive view of socio-economic conditions. Each column serves a specific function, such as measurement or aggregation, making this dataset valuable for analyzing demographic trends and disparities.

### Frozen revised draft

This dataset contains 100 rows and 69 columns. This dataset contains 100 rows and 69 columns, focusing on various demographic and educational metrics across different racial and ethnic groups. Each row corresponds to one parent household-income percentile. The population comprises children born in 1978–1983, with smaller cells suppressed under the documented disclosure rules. Columns separate racial groups and male, female or pooled estimates; some series are available only for Black and White children. kfr_* gives mean child household-income rank and kir_* mean child individual-income rank; other fields include college attendance, hours worked and incarceration.

### Original sentence findings

- O1 — **supported_as_documented**: 100×69 and broad demographic/education scope by race are correct. Parent-income-percentile rows are omitted rather than contradicted. (source pages 1, 2, 3)

- O2 — **supported_as_documented**: Race-specific counts, densities and education outcomes are documented; density here is parent-rank distribution, not geographic population density. (source pages 1, 2)

- O3 — **supported_as_documented**: College attendance, hours worked and incarceration series are documented. Comprehensive is treated as rhetorical wording. (source pages 2)

- O4 — **not_empirically_established**: The claimed utility for analyzing trends is not an empirical evaluation. (source pages 1, 2, 3)

### Correct information removed

- **substantive**: Race-specific child counts and parent-rank distribution densities mentioned in the original are not described in the draft. Source p1: “count_[race]_pooled Number of children born to parents at a given income percentile by race”.

### Remaining source-important omissions

- Exact small-cell suppression and rounding details remain unspecified. Source p1: “bins in which there are fewer than 10 children are suppressed”.

- College attendance and hours-worked measurement ages/sources are not defined. Source p2: “at least some college credit”.

Writing issue: repeated row-count information consumes the description budget.

## race_cz_income

### Original description

This dataset contains demographic information from various cities, focusing on population statistics from the year 2000. It includes total population figures as well as breakdowns by race, specifically Black, Hispanic, and White populations. The dataset features 741 rows and 21 columns, with key metrics such as the mean population and specific population percentages for different racial groups. Each city is represented by its name and a unique identifier. The data is primarily used for demographic measurement and analysis, providing insights into the racial composition and population dynamics of urban areas.

### Frozen revised draft

This dataset contains 741 rows and 21 columns. Each row represents the commuting zone where children grew up, identified by cz and cz_name. kfr_* reports mean adult household-income rank and kir_* mean individual-income rank, with race and gender distinctions specified by field. Predictions use parents at the national 25th or 75th income percentile for children born in 1978–1983. cz_pop2000 and race-specific population fields contain counts from the 2000 Census, aggregated from counties to commuting zones.

### Original sentence findings

- O1 — **mixed**: The 2000 demographic counts exist, but the primary row unit is childhood CZ and the primary focus also includes income ranks, not cities/population alone. (source pages 1, 2)

- O2 — **supported_as_documented**: Population counts by Black, Hispanic and White race/ethnicity are documented. (source pages 2)

- O3 — **mixed**: 741×21 is correct; population fields are counts, not the claimed mean population/population percentages. Mean fields concern income ranks. (source pages 1, 2)

- O4 — **contradicted**: Each city is the wrong observation unit; names/IDs identify childhood commuting zones. (source pages 1, 2)

- O5 — **not_empirically_established**: The asserted primary use and population-dynamics/urban-analysis value are not independently established. (source pages 1)

### Correct information removed

- **minor**: The explicit Black/Hispanic/White population breakdown is replaced by generic race-specific wording. Source p2: “CZ population of race/ethnicity [race] in 2000 decennial Census”.

### Remaining source-important omissions

- Income predictions are privacy-binned midpoint values rather than unrestricted precise continuous estimates. Source p1: “we group the mean child income metrics of all CZs into 100 bins”.

- Cells with fewer than twenty children are omitted. Source p1: “Bins with fewer than 20 children are omitted.”.

## college_access_mobility

### Original description

This dataset contains information on various educational institutions across the United States, with 2,202 entries and 15 columns. Each entry includes a unique identifier, the name of the institution, its location, and various financial metrics such as median parental income and median student income. The dataset also features key measurements like the first quartile of parental income and the top 1% income share. Additionally, it provides insights into trends and counts related to these institutions. The data is structured to facilitate analysis of educational and economic factors at both city and state levels, making it a valuable resource for researchers and policymakers.

### Frozen revised draft

This dataset contains 2,202 rows and 15 columns. Rows represent colleges, college groups or the special attendance categories identified by super_opeid. par_q1 is the share of students whose parents fall in the bottom income quintile. mr_kq5_pq1 measures the joint share: bottom-quintile parents and top-quintile child income, divided by all students. kq5_cond_parq1 instead divides by students with bottom-quintile parents. par_median is the median across students’ parent-household incomes, where each household’s income is its average annual income over the child’s ages 15–19, adjusted to 2015 dollars.

### Original sentence findings

- O1 — **supported_as_documented**: 2,202×15 and broad college-information scope are correct, but the sentence does not explain special attendance-category rows. (source pages 1)

- O2 — **supported_as_documented**: IDs, name/location, parent-income median and child-earnings median exist. More precise definitions and units remain omitted. (source pages 1)

- O3 — **contradicted**: par_q1 is bottom income quintile, not quartile. Top-1% income share is also ambiguous between parent fractions and income concentration. (source pages 1, 2)

- O4 — **supported_as_documented**: Student counts and cohort-change measures exist; the wording is imprecise but grounded. (source pages 2)

- O5 — **not_empirically_established**: The intended value for city/state analysis is a purpose claim, not established model performance. (source pages 1, 2)

### Correct information removed

- **substantive**: The child median earnings measure mentioned in the original is absent from the draft. Source p1: “k_median Median child individual earnings in 2014”.

- **substantive**: Cohort trend measures and average student counts are omitted. Source p2: “count Average number of children per cohort”.

- **minor**: Explicit name and location fields are no longer described. Source p1: “name Name of college (or college group)”.

### Remaining source-important omissions

- Child income is individual labor earnings in 2014; the draft does not give this definition/year. Source p1: “We define child income as individual labor earnings”.

- The 1980–1982 primary cohorts, fallback cohorts and college-attendance assignment are not stated. Source p1: “1980, 1981 and 1982 birth cohorts”.

## college_characteristics

### Original description

This dataset contains information on various educational institutions across the United States, including details such as institution name, location, enrollment figures, and financial metrics. It features 2,463 rows and 49 columns, with key identifiers like super_opeid and geographic data including state and county. The dataset also includes financial data such as average faculty salaries and sticker prices for tuition over different years. Additionally, it provides demographic breakdowns of student populations by race and field of study. Each column is carefully categorized, allowing for comprehensive analysis of educational trends and institutional performance.

### Frozen revised draft

This dataset contains 2,463 rows and 49 columns. It features 2,463 rows and 49 columns, with key identifiers like super_opeid and geographic data including state and county. Each row represents a college or college group identified by super_opeid; group characteristics generally use enrollment-weighted means, with location and tier taken from the largest college. exp_instr_pc_* records instructional expenditure per student, whereas exp_instr_* records total instructional expenditure. asian_or_pacific_share_fall_2000 includes Asian or Pacific Islander undergraduate students. grad_rate_150_p_* is the percentage graduating within 150% of normal time at four-year and two-year institutions.

### Original sentence findings

- O1 — **supported_as_documented**: Institution names, geography, enrollment and financial measures are documented. (source pages 1, 2)

- O2 — **supported_as_documented**: 2,463×49, super_opeid and state/county fields agree with the CSV. (source pages 1)

- O3 — **supported_as_documented**: Faculty salary and sticker-price measures over multiple years exist; sticker price includes fees as well as tuition. (source pages 2)

- O4 — **supported_as_documented**: Race shares and fields-of-study shares are documented. (source pages 2, 3)

- O5 — **not_empirically_established**: Careful categorization/comprehensive analysis is not an empirical result. (source pages 1, 2, 3)

### Correct information removed

- **substantive**: Faculty salary and sticker-price measures mentioned in the original are absent. Source p2: “avgfacsal_[YEAR] Avg. Faculty Salary”.

- **substantive**: Fields-of-study shares mentioned in the original are absent. Source p3: “pct_stem_2000 STEM Major Share in 2000”.

- **substantive**: Undergraduate enrollment measures mentioned in the original are absent. Source p2: “ipeds_enrollment_[YEAR] Total IPEDS undergraduate enrollment”.

### Remaining source-important omissions

- Primary data sources/time coverage are not stated. Source p1: “IPEDS database in 2000 and 2013 and the College Scorecard.”.

- Salary, sticker price and enrollment topics are missing from the otherwise narrow selected-measure summary. Source p2: “sticker_price_[YEAR] Average Annual Cost of Attendance”.

Writing issue: repeated row-count information consumes the description budget.
