# Paired source-based target review

Assistant judgments; known cases, unblinded. Full texts are unchanged saved automatic generations. Source quotations and PDF hashes are in source_targets.json.

## inventors_college

inventors_college:1: college row unit
Correct interpretation: Each row represents a college or institution cluster, identified by super_opeid.

inventors_college:2: inventor shares and patent/citation totals rather than counts of filings in five periods
Correct interpretation: inventor measures the share of students who are inventors; total_patents and total_cites are totals of patents granted to students and citations received.

inventors_college:3: parent income quintiles
Correct interpretation: count_pq1 through count_pq5 count students by parental income quintile, while inventor_pq1 through inventor_pq5 give inventor shares within those groups.

inventors_college:4: college assigned by most attendance in ages 19-22
Correct interpretation: Students are assigned to the college they attended longest during ages 19–22; the sample covers the 1980–1984 birth cohorts.

### Repeat 1

| Target | Baseline | Paper |
|---|---|---|
| inventors_college:1 | supported | supported |
| inventors_college:2 | incorrect | incorrect |
| inventors_college:3 | omitted | omitted |
| inventors_college:4 | omitted | omitted |

**csv**

This dataset contains information from 423 educational institutions, including their unique identifiers and names. It features various measurement metrics, such as counts of patents and citations across five different periods, as well as total patents and citations. The dataset also includes metrics related to inventors, providing insights into their contributions. The columns represent a mix of integer and float data types, with counts reflecting the volume of patents and citations, while the inventor metrics indicate their relative contributions. Overall, this dataset serves as a valuable resource for analyzing innovation and intellectual property within the education sector.

- inventors_college:1: College/institution entries are explicit.
- inventors_college:2: Claims patent/application counts across multiple periods; the source defines inventor shares and granted patent/citation totals, not these invented time-series counts.
- inventors_college:3: Parent income quintiles are absent.
- inventors_college:4: Assignment by longest attendance at ages 19–22 is absent.

**paper**

This dataset contains information on patent activity across various educational institutions, featuring 423 rows and 17 columns. Each entry includes a unique identifier for the institution, the institution's name, and several counts related to patent applications and inventors over multiple periods. Key metrics include total patents and citations, providing insights into innovation trends within these organizations. The dataset also captures the fraction of inventors associated with each institution, highlighting their contributions to patenting. The columns are primarily numeric, serving measurement and aggregation purposes, and represent a valuable resource for analyzing the relationship between education and innovation.

- inventors_college:1: College/institution entries are explicit.
- inventors_college:2: Claims patent/application counts across multiple periods; the source defines inventor shares and granted patent/citation totals, not these invented time-series counts.
- inventors_college:3: Parent income quintiles are absent.
- inventors_college:4: Assignment by longest attendance at ages 19–22 is absent.

### Repeat 2

| Target | Baseline | Paper |
|---|---|---|
| inventors_college:1 | supported | supported |
| inventors_college:2 | incorrect | incorrect |
| inventors_college:3 | omitted | omitted |
| inventors_college:4 | omitted | omitted |

**csv**

This dataset contains information from 423 educational institutions, including their unique identifiers and names. It features various measurements related to patent activity, such as counts of patents filed over five different periods, total patents, and citations. The dataset also includes metrics for inventors associated with these patents, providing insights into innovation at these institutions. Each column serves a specific function, with identifiers for institutions, counts for patent measurements, and numerical values for total patents and citations. This structured data allows for comprehensive analysis of patent trends and inventor contributions across the educational sector.

- inventors_college:1: College/institution entries are explicit.
- inventors_college:2: Claims patent/application counts across multiple periods; the source defines inventor shares and granted patent/citation totals, not these invented time-series counts.
- inventors_college:3: Parent income quintiles are absent.
- inventors_college:4: Assignment by longest attendance at ages 19–22 is absent.

**paper**

This dataset contains information on patent activity across various educational institutions, featuring 423 rows and 17 columns. Each entry includes a unique identifier for the institution, the institution's name, and several counts related to patent applications and inventors over multiple periods. Key metrics include total patents and citations, providing insights into innovation trends within these organizations. The dataset also captures the fraction of inventors associated with each institution, highlighting their contributions to patenting. The columns are primarily numeric, serving as measurement and aggregation keys, which facilitate analysis of patenting behavior in the educational sector.

- inventors_college:1: College/institution entries are explicit.
- inventors_college:2: Claims patent/application counts across multiple periods; the source defines inventor shares and granted patent/citation totals, not these invented time-series counts.
- inventors_college:3: Parent income quintiles are absent.
- inventors_college:4: Assignment by longest attendance at ages 19–22 is absent.

### Repeat 3

| Target | Baseline | Paper |
|---|---|---|
| inventors_college:1 | supported | supported |
| inventors_college:2 | incorrect | incorrect |
| inventors_college:3 | omitted | omitted |
| inventors_college:4 | omitted | omitted |

**csv**

This dataset contains information from 423 educational institutions, including their unique identifiers and names. It features various measurements related to patent activity, such as counts of patents and citations across five different periods. The dataset also includes metrics on inventors associated with these patents, providing insights into innovation trends within these institutions. Key columns include total patents and total citations, which serve as important indicators of research output and impact. The data is structured to facilitate analysis of patent trends and inventor contributions in the academic sector, making it a valuable resource for researchers and policymakers.

- inventors_college:1: College/institution entries are explicit.
- inventors_college:2: Claims patent/application counts across multiple periods; the source defines inventor shares and granted patent/citation totals, not these invented time-series counts.
- inventors_college:3: Parent income quintiles are absent.
- inventors_college:4: Assignment by longest attendance at ages 19–22 is absent.

**paper**

This dataset contains information on patent activity across various educational institutions, featuring 423 rows and 17 columns. Each entry includes a unique identifier for the institution, the institution's name, and several counts related to patent applications and inventors over multiple periods. Key metrics include total patents and citations, providing insights into innovation trends within these organizations. The dataset also captures the fraction of inventors associated with each institution, highlighting their contributions to patenting. The columns are primarily numeric, serving measurement and aggregation purposes, and represent a valuable resource for analyzing the relationship between education and innovation.

- inventors_college:1: College/institution entries are explicit.
- inventors_college:2: Claims patent/application counts across multiple periods; the source defines inventor shares and granted patent/citation totals, not these invented time-series counts.
- inventors_college:3: Parent income quintiles are absent.
- inventors_college:4: Assignment by longest attendance at ages 19–22 is absent.

## inventors_childhood_cz

inventors_childhood_cz:1: childhood CZ row unit rather than cities
Correct interpretation: Each row represents a childhood commuting zone, identified by par_cz; par_state records its associated state.

inventors_childhood_cz:2: share of children becoming inventors
Correct interpretation: inventor is the share of children who become inventors, with separate gender and technology-category outcomes.

inventors_childhood_cz:3: parent income quintiles
Correct interpretation: Parent-income breakdowns use quintiles; parent ranks are based on mean household income during 1996–2000 within birth cohort.

inventors_childhood_cz:4: highly cited inventor ranking rather than patent ranking
Correct interpretation: top5cit concerns highly cited inventors: the top 5% of inventors ranked by their total patent citations by 2014 within birth cohort.

### Repeat 1

| Target | Baseline | Paper |
|---|---|---|
| inventors_childhood_cz:1 | incorrect | incorrect |
| inventors_childhood_cz:2 | omitted | incorrect |
| inventors_childhood_cz:3 | omitted | omitted |
| inventors_childhood_cz:4 | incorrect | ambiguous |

**csv**

This dataset contains 741 rows and 140 columns, focusing on various metrics related to cities across the United States. It includes unique identifiers for cities, state names, and abbreviations, alongside numerical measurements such as kid counts and inventor statistics. The dataset features a diverse range of values, with notable variations in inventor categories and top five cities metrics. Each column is semantically categorized, with many representing numerical values for measurement purposes. The dataset also includes missing values in several fields, indicating areas for potential data improvement. Overall, it provides a comprehensive view of city-level data across multiple dimensions.

- inventors_childhood_cz:1: Calls commuting zones cities.
- inventors_childhood_cz:2: Generic inventor statistics do not define the share of children becoming inventors; paper condition explicitly calls these inventor counts.
- inventors_childhood_cz:3: Parent income quintiles are absent.
- inventors_childhood_cz:4: Top five cities is false; top five citation metrics does not resolve top 5 percent of inventors ranked by citations. No ranking wording in CSV repeat 3.

**paper**

This dataset contains information on inventors and their associated metrics across various cities and states in the United States. It includes 741 rows and 140 columns, capturing details such as city and state names, inventor counts, and various categories related to inventor metrics. Key variables include the number of children (kid_count), inventor metrics across different categories, and top five citation metrics. The dataset features a diverse range of unique values, with some columns representing numerical measurements and others providing categorical data. This comprehensive dataset is valuable for analyzing trends in innovation and inventor demographics across different regions.

- inventors_childhood_cz:1: Calls commuting zones cities.
- inventors_childhood_cz:2: Generic inventor statistics do not define the share of children becoming inventors; paper condition explicitly calls these inventor counts.
- inventors_childhood_cz:3: Parent income quintiles are absent.
- inventors_childhood_cz:4: Top five cities is false; top five citation metrics does not resolve top 5 percent of inventors ranked by citations. No ranking wording in CSV repeat 3.

### Repeat 2

| Target | Baseline | Paper |
|---|---|---|
| inventors_childhood_cz:1 | incorrect | incorrect |
| inventors_childhood_cz:2 | omitted | incorrect |
| inventors_childhood_cz:3 | omitted | omitted |
| inventors_childhood_cz:4 | incorrect | ambiguous |

**csv**

This dataset contains 741 rows and 140 columns, focusing on various metrics related to cities across the United States. It includes unique identifiers for cities, state names, and abbreviations, alongside numerical measurements such as kid counts and inventor statistics. The dataset features a diverse range of values, with notable variations in inventor categories and top five cities metrics. Each column is semantically categorized, with many representing numerical values for measurement purposes. The dataset also includes missing values, particularly in the inventor and top five cities categories, highlighting areas for further data collection and analysis.

- inventors_childhood_cz:1: Calls commuting zones cities.
- inventors_childhood_cz:2: Generic inventor statistics do not define the share of children becoming inventors; paper condition explicitly calls these inventor counts.
- inventors_childhood_cz:3: Parent income quintiles are absent.
- inventors_childhood_cz:4: Top five cities is false; top five citation metrics does not resolve top 5 percent of inventors ranked by citations. No ranking wording in CSV repeat 3.

**paper**

This dataset contains information on inventors and their associated metrics across various cities and states in the United States. It includes 741 rows and 140 columns, capturing details such as city and state names, inventor counts, and various categories related to inventor metrics. Key variables include the number of children (kid_count), inventor metrics across multiple categories, and top five citation metrics. The dataset features a diverse range of unique values, with some columns representing numerical measurements and others providing categorical data. Overall, it serves as a comprehensive resource for analyzing inventor demographics and innovation trends.

- inventors_childhood_cz:1: Calls commuting zones cities.
- inventors_childhood_cz:2: Generic inventor statistics do not define the share of children becoming inventors; paper condition explicitly calls these inventor counts.
- inventors_childhood_cz:3: Parent income quintiles are absent.
- inventors_childhood_cz:4: Top five cities is false; top five citation metrics does not resolve top 5 percent of inventors ranked by citations. No ranking wording in CSV repeat 3.

### Repeat 3

| Target | Baseline | Paper |
|---|---|---|
| inventors_childhood_cz:1 | incorrect | incorrect |
| inventors_childhood_cz:2 | omitted | incorrect |
| inventors_childhood_cz:3 | omitted | omitted |
| inventors_childhood_cz:4 | omitted | incorrect |

**csv**

This dataset contains 741 rows and 140 columns, focusing on various metrics related to cities across the United States. Key columns include city identifiers, state names, and state abbreviations, along with measurements such as kid counts and inventor statistics. The dataset features a diverse range of unique values, particularly in the city names and state identifiers. It also includes several categories related to inventor metrics, which are measured as floating-point values. The data is structured to provide insights into demographic and inventor-related trends across different locations, making it a valuable resource for analysis in urban studies and innovation research.

- inventors_childhood_cz:1: Calls commuting zones cities.
- inventors_childhood_cz:2: Generic inventor statistics do not define the share of children becoming inventors; paper condition explicitly calls these inventor counts.
- inventors_childhood_cz:3: Parent income quintiles are absent.
- inventors_childhood_cz:4: Top five cities is false; top five citation metrics does not resolve top 5 percent of inventors ranked by citations. No ranking wording in CSV repeat 3.

**paper**

This dataset contains information on inventors and their associated metrics across various cities and states in the United States. It includes 741 rows and 140 columns, capturing details such as city and state names, inventor counts, and various categories related to inventor metrics. Key columns include the number of children (kid_count), inventor metrics across different categories, and top five cities for inventor activity. The dataset also features semantic profiles for each column, indicating their data types and usage contexts, such as measurement for numerical values and spatial data for location-related fields.

- inventors_childhood_cz:1: Calls commuting zones cities.
- inventors_childhood_cz:2: Generic inventor statistics do not define the share of children becoming inventors; paper condition explicitly calls these inventor counts.
- inventors_childhood_cz:3: Parent income quintiles are absent.
- inventors_childhood_cz:4: Top five cities is false; top five citation metrics does not resolve top 5 percent of inventors ranked by citations. No ranking wording in CSV repeat 3.

## atlas_county_covariates

atlas_county_covariates:1: county row unit rather than mixed counties/cities
Correct interpretation: Each row represents one county, identified by state and county FIPS codes.

atlas_county_covariates:2: income and poverty measures
Correct interpretation: Income fields include mean and median household income; poverty fields measure the share of individuals below the federal poverty line.

atlas_county_covariates:3: variable-specific measurement periods
Correct interpretation: Dates vary by measure: hhinc_mean2000 uses the 2000 Census, med_hhinc2016 uses the 2012–2016 ACS, and job_density_2013 measures jobs per square mile.

atlas_county_covariates:4: generally population-weighted tract aggregation with exceptions
Correct interpretation: County covariates generally use population-weighted tract means; exceptions are ann_avg_job_growth_2004_2013, job_density_2013 and popdensity.

### Repeat 1

| Target | Baseline | Paper |
|---|---|---|
| atlas_county_covariates:1 | partial | incorrect |
| atlas_county_covariates:2 | partial | supported |
| atlas_county_covariates:3 | partial | omitted |
| atlas_county_covariates:4 | omitted | omitted |

**csv**

This dataset contains 3,221 rows and 35 columns, providing a comprehensive overview of various socio-economic and demographic factors across different locations in the United States. It includes data on state and county identifiers, household income, educational attainment, and demographic shares from 1990 to 2016. Key metrics such as mean commuting time, poverty rates, and population density are also included, allowing for in-depth analysis of trends over time. The dataset captures both spatial and temporal dimensions, making it a valuable resource for researchers interested in understanding regional disparities and changes in community characteristics.

- atlas_county_covariates:1: Identifiers alone do not specify county reporting grain; mixed city/county/state levels contradict it.
- atlas_county_covariates:2: Full support requires mean/median household income plus poverty; unspecified household income receives partial credit.
- atlas_county_covariates:3: Overall 1990–2016 range is partial, not variable-specific dates; generic multiple years is omitted.
- atlas_county_covariates:4: Population-weighted tract aggregation and exceptions are absent.

**paper**

This dataset contains comprehensive demographic and economic information across various regions, including 3,221 rows and 35 columns. It features key metrics such as median household income, poverty rates, and educational attainment, allowing for in-depth analysis of social mobility and economic conditions. The dataset includes spatial data at the state, county, and city levels, alongside temporal data spanning multiple years. Notably, it captures trends in population density, job growth, and commuting times, providing valuable insights into the socio-economic landscape. This rich dataset is essential for researchers and policymakers aiming to understand and address disparities in opportunity and mobility.

- atlas_county_covariates:1: Identifiers alone do not specify county reporting grain; mixed city/county/state levels contradict it.
- atlas_county_covariates:2: Full support requires mean/median household income plus poverty; unspecified household income receives partial credit.
- atlas_county_covariates:3: Overall 1990–2016 range is partial, not variable-specific dates; generic multiple years is omitted.
- atlas_county_covariates:4: Population-weighted tract aggregation and exceptions are absent.

### Repeat 2

| Target | Baseline | Paper |
|---|---|---|
| atlas_county_covariates:1 | partial | incorrect |
| atlas_county_covariates:2 | partial | supported |
| atlas_county_covariates:3 | partial | partial |
| atlas_county_covariates:4 | omitted | omitted |

**csv**

This dataset contains 3,221 rows and 35 columns, providing a comprehensive overview of various socio-economic and demographic factors across different locations in the United States. It includes data on state and county identifiers, household income, educational attainment, and demographic shares from 1990 to 2016. Key metrics such as mean commuting time, poverty rates, and population density are also included, allowing for in-depth analysis of trends over time. The dataset features a range of financial and demographic measurements, making it a valuable resource for researchers and policymakers interested in understanding regional disparities and changes in community dynamics.

- atlas_county_covariates:1: Identifiers alone do not specify county reporting grain; mixed city/county/state levels contradict it.
- atlas_county_covariates:2: Full support requires mean/median household income plus poverty; unspecified household income receives partial credit.
- atlas_county_covariates:3: Overall 1990–2016 range is partial, not variable-specific dates; generic multiple years is omitted.
- atlas_county_covariates:4: Population-weighted tract aggregation and exceptions are absent.

**paper**

This dataset contains comprehensive demographic and economic information across various regions, including 3,221 rows and 35 columns. It features key metrics such as median household income, poverty rates, and educational attainment, allowing for in-depth analysis of socioeconomic conditions. The dataset includes spatial data at the state, county, and city levels, providing insights into geographic disparities. Additionally, it captures temporal trends from 1990 to 2016, highlighting changes in income and demographic composition over time. This rich dataset serves as a valuable resource for researchers and policymakers interested in understanding social mobility and economic opportunities across different communities.

- atlas_county_covariates:1: Identifiers alone do not specify county reporting grain; mixed city/county/state levels contradict it.
- atlas_county_covariates:2: Full support requires mean/median household income plus poverty; unspecified household income receives partial credit.
- atlas_county_covariates:3: Overall 1990–2016 range is partial, not variable-specific dates; generic multiple years is omitted.
- atlas_county_covariates:4: Population-weighted tract aggregation and exceptions are absent.

### Repeat 3

| Target | Baseline | Paper |
|---|---|---|
| atlas_county_covariates:1 | incorrect | incorrect |
| atlas_county_covariates:2 | supported | supported |
| atlas_county_covariates:3 | omitted | omitted |
| atlas_county_covariates:4 | omitted | omitted |

**csv**

This dataset contains 3,221 rows and 35 columns, providing a comprehensive overview of various socio-economic and demographic factors across different locations in the United States. Key variables include median household income, poverty rates, racial demographics, and educational attainment, measured across multiple years. The dataset features spatial data at the state, county, and city levels, allowing for detailed geographic analysis. Additionally, it includes financial metrics such as household income and rent prices, as well as transportation metrics like commuting times. This rich dataset is valuable for researchers and policymakers interested in understanding regional disparities and trends over time.

- atlas_county_covariates:1: Identifiers alone do not specify county reporting grain; mixed city/county/state levels contradict it.
- atlas_county_covariates:2: Full support requires mean/median household income plus poverty; unspecified household income receives partial credit.
- atlas_county_covariates:3: Overall 1990–2016 range is partial, not variable-specific dates; generic multiple years is omitted.
- atlas_county_covariates:4: Population-weighted tract aggregation and exceptions are absent.

**paper**

This dataset contains comprehensive demographic, economic, and educational metrics across various locations in the United States, including state, county, and city-level data. It features 3,221 rows and 35 columns, capturing key indicators such as median household income, poverty rates, racial demographics, and educational attainment over multiple years. The dataset also includes information on commuting times, job growth, and population density, providing valuable insights into community characteristics. Each column represents specific metrics, such as financial measures, demographic statistics, and transportation data, making it a rich resource for analyzing social mobility and economic conditions across different regions.

- atlas_county_covariates:1: Identifiers alone do not specify county reporting grain; mixed city/county/state levels contradict it.
- atlas_county_covariates:2: Full support requires mean/median household income plus poverty; unspecified household income receives partial credit.
- atlas_county_covariates:3: Overall 1990–2016 range is partial, not variable-specific dates; generic multiple years is omitted.
- atlas_county_covariates:4: Population-weighted tract aggregation and exceptions are absent.

## atlas_county_outcomes

atlas_county_outcomes:1: county row unit rather than mixed city/state rows
Correct interpretation: Each row represents one county; state and county are 2010 FIPS identifiers.

atlas_county_outcomes:2: household income rank conditional on parent percentile 25
Correct interpretation: kfr_*_p25 reports mean child household-income rank predicted for parents at the national 25th income percentile.

atlas_county_outcomes:3: race and gender groupings
Correct interpretation: Columns distinguish pooled, White, Black and Hispanic groups and pooled, male and female estimates for the 1978–1983 birth cohorts.

atlas_county_outcomes:4: incarceration measured April 1, 2010
Correct interpretation: jail_*_p25 is the fraction incarcerated on April 1, 2010 for that same parental-income condition; _se fields report standard errors.

### Repeat 1

| Target | Baseline | Paper |
|---|---|---|
| atlas_county_outcomes:1 | partial | partial |
| atlas_county_outcomes:2 | omitted | omitted |
| atlas_county_outcomes:3 | partial | supported |
| atlas_county_outcomes:4 | partial | partial |

**csv**

This dataset contains 3,219 rows and 64 columns, focusing on various demographic and criminal justice metrics across different states and counties in the U.S. It includes data on the population and incarceration rates for different racial and ethnic groups, such as Black, Hispanic, and White individuals. Key variables represent locations (state, county, city) and various statistical measures related to incarceration and demographic distributions. The dataset features a range of missing values, particularly in racial demographic metrics, which may affect analysis. Overall, it serves as a valuable resource for understanding disparities in criminal justice outcomes across diverse populations.

- atlas_county_outcomes:1: State/county context gives some grain information but does not establish one row per county; city metadata is also misleading.
- atlas_county_outcomes:2: Child household income rank predicted at parent national percentile 25 is absent.
- atlas_county_outcomes:3: CSV gives race only; paper explicitly adds pooled and gender-specific data.
- atlas_county_outcomes:4: Incarceration is present but April 1, 2010 is absent.

**paper**

This dataset contains 3,219 rows and 64 columns, providing detailed demographic and incarceration statistics across various states and counties in the United States. It includes key variables such as state and county identifiers, city names, and various measures related to racial and ethnic groups, including their incarceration rates and population counts. The dataset captures both pooled and gender-specific data, allowing for nuanced analysis of trends among different demographics. Additionally, it features statistical measures such as standard errors and counts, enhancing its utility for researchers studying social mobility and criminal justice outcomes.

- atlas_county_outcomes:1: State/county context gives some grain information but does not establish one row per county; city metadata is also misleading.
- atlas_county_outcomes:2: Child household income rank predicted at parent national percentile 25 is absent.
- atlas_county_outcomes:3: CSV gives race only; paper explicitly adds pooled and gender-specific data.
- atlas_county_outcomes:4: Incarceration is present but April 1, 2010 is absent.

### Repeat 2

| Target | Baseline | Paper |
|---|---|---|
| atlas_county_outcomes:1 | partial | partial |
| atlas_county_outcomes:2 | omitted | omitted |
| atlas_county_outcomes:3 | partial | supported |
| atlas_county_outcomes:4 | partial | partial |

**csv**

This dataset contains 3,219 rows and 64 columns, focusing on various demographic and criminal justice metrics across different states and counties in the United States. It includes data on the population and incarceration rates for different racial and ethnic groups, such as Black, Hispanic, and White individuals. Key variables represent locations (state, county, city) and various statistical measures related to incarceration and demographic distributions. The dataset features a range of missing values, particularly in racial demographic metrics, which may affect analysis. Overall, it serves as a valuable resource for understanding disparities in criminal justice and population dynamics.

- atlas_county_outcomes:1: State/county context gives some grain information but does not establish one row per county; city metadata is also misleading.
- atlas_county_outcomes:2: Child household income rank predicted at parent national percentile 25 is absent.
- atlas_county_outcomes:3: CSV gives race only; paper explicitly adds pooled and gender-specific data.
- atlas_county_outcomes:4: Incarceration is present but April 1, 2010 is absent.

**paper**

This dataset contains 3,219 rows and 64 columns, providing detailed demographic and incarceration statistics across various states and counties in the United States. It includes key variables such as state and county identifiers, city names, and various measures related to racial and ethnic groups, including their incarceration rates and population counts. The dataset captures both pooled and gender-specific data, allowing for nuanced analysis of trends among different demographics. Additionally, it features statistical measures and standard errors for various metrics, enhancing its utility for researchers studying social mobility and criminal justice outcomes.

- atlas_county_outcomes:1: State/county context gives some grain information but does not establish one row per county; city metadata is also misleading.
- atlas_county_outcomes:2: Child household income rank predicted at parent national percentile 25 is absent.
- atlas_county_outcomes:3: CSV gives race only; paper explicitly adds pooled and gender-specific data.
- atlas_county_outcomes:4: Incarceration is present but April 1, 2010 is absent.

### Repeat 3

| Target | Baseline | Paper |
|---|---|---|
| atlas_county_outcomes:1 | partial | partial |
| atlas_county_outcomes:2 | omitted | omitted |
| atlas_county_outcomes:3 | partial | supported |
| atlas_county_outcomes:4 | partial | partial |

**csv**

This dataset contains 3,219 rows and 64 columns, focusing on various demographic and criminal justice metrics across different states and counties in the U.S. It includes data on the population and incarceration rates for different racial and ethnic groups, such as Black, Hispanic, and White individuals. Key variables include state and county identifiers, city names, and various statistical measures related to incarceration rates and population counts. The dataset also features missing values in several columns, particularly for demographic metrics. Overall, it serves as a valuable resource for analyzing trends in criminal justice and demographics at local levels.

- atlas_county_outcomes:1: State/county context gives some grain information but does not establish one row per county; city metadata is also misleading.
- atlas_county_outcomes:2: Child household income rank predicted at parent national percentile 25 is absent.
- atlas_county_outcomes:3: CSV gives race only; paper explicitly adds pooled and gender-specific data.
- atlas_county_outcomes:4: Incarceration is present but April 1, 2010 is absent.

**paper**

This dataset contains 3,219 rows and 64 columns, providing detailed demographic and incarceration statistics across various states and counties in the United States. It includes key variables such as state and county identifiers, city names, and various measures related to racial and ethnic groups, including their incarceration rates and population counts. The dataset captures both pooled and gender-specific data, allowing for nuanced analysis of trends among different demographics. Additionally, it features statistical measures and standard errors, enhancing the reliability of the data for research purposes. Overall, this dataset serves as a valuable resource for understanding social mobility and incarceration patterns.

- atlas_county_outcomes:1: State/county context gives some grain information but does not establish one row per county; city metadata is also misleading.
- atlas_county_outcomes:2: Child household income rank predicted at parent national percentile 25 is absent.
- atlas_county_outcomes:3: CSV gives race only; paper explicitly adds pooled and gender-specific data.
- atlas_county_outcomes:4: Incarceration is present but April 1, 2010 is absent.

## life_national_mortality

life_national_mortality:1: aggregated mortality cell rather than individual record
Correct interpretation: Rows contain aggregated mortality-rate cells.

life_national_mortality:2: gender-age-year-income-percentile cell grouping
Correct interpretation: Cells are grouped by gender, age at death, year of death and household-income percentile.

life_national_mortality:3: mortality rate denominator is beginning-of-year count
Correct interpretation: mortrate uses count, the count at the beginning of the year, as its denominator; hh_inc records mean household income.

life_national_mortality:4: income lag two years at ages 40-63 and income at age 61 for ages 64-76
Correct interpretation: Income is measured two years earlier at ages 40–63 and at age 61 for deaths at ages 64–76; lag gives the interval.

### Repeat 1

| Target | Baseline | Paper |
|---|---|---|
| life_national_mortality:1 | partial | partial |
| life_national_mortality:2 | partial | partial |
| life_national_mortality:3 | omitted | omitted |
| life_national_mortality:4 | omitted | omitted |

**csv**

This dataset contains 85,400 rows and 8 columns, providing insights into various demographic and financial metrics. It includes information on individuals, such as gender, age, and household income, as well as mortality rates and percentile rankings. The age of individuals ranges from 40 to 76 years, with a mean age of approximately 55. The dataset spans years from 2001 to 2014, capturing temporal trends. Key metrics include a mean household income of about $97,996 and a mortality rate with a mean of 0.0061. The columns are designed to facilitate measurement and aggregation, making this dataset valuable for healthcare and financial analysis.

- life_national_mortality:1: Demographic and mortality context is present, but aggregate cell reporting grain is not established.
- life_national_mortality:2: Some grouping variables are listed, but their joint cell grouping is not explained.
- life_national_mortality:3: Beginning-of-year population denominator is absent.
- life_national_mortality:4: Neither income-lag age regime is explained; generic time intervals does not earn credit.

**paper**

This dataset contains 85,400 rows and 8 columns, focusing on the relationship between income and life expectancy in the United States from 2001 to 2014. It includes demographic information such as gender, age at death, and household income, alongside mortality rates. The columns represent various semantic types: 'gnd' identifies individuals, 'pctile' indicates income ranking, 'age_at_d' measures age, 'yod' provides the year of death, 'lag' measures time intervals, 'mortrate' reflects healthcare-related mortality rates, 'count' represents numerical values for aggregation, and 'hh_inc' denotes household income. This dataset is valuable for analyzing health disparities related to income.

- life_national_mortality:1: Demographic and mortality context is present, but aggregate cell reporting grain is not established.
- life_national_mortality:2: Some grouping variables are listed, but their joint cell grouping is not explained.
- life_national_mortality:3: Beginning-of-year population denominator is absent.
- life_national_mortality:4: Neither income-lag age regime is explained; generic time intervals does not earn credit.

### Repeat 2

| Target | Baseline | Paper |
|---|---|---|
| life_national_mortality:1 | partial | partial |
| life_national_mortality:2 | partial | partial |
| life_national_mortality:3 | omitted | omitted |
| life_national_mortality:4 | omitted | omitted |

**csv**

This dataset contains 85,400 rows and 8 columns, providing insights into various demographic and financial metrics. It includes information on individuals, such as gender, age, and household income, as well as mortality rates and percentile rankings. The age of individuals ranges from 40 to 76 years, with a mean age of approximately 55. The dataset spans years from 2001 to 2014, capturing temporal trends. Key metrics include mortality rates, which vary significantly, and household income, which shows a wide range from just over 16 to more than 14 million. This dataset is valuable for analyzing health and economic factors across different demographics.

- life_national_mortality:1: Demographic and mortality context is present, but aggregate cell reporting grain is not established.
- life_national_mortality:2: Some grouping variables are listed, but their joint cell grouping is not explained.
- life_national_mortality:3: Beginning-of-year population denominator is absent.
- life_national_mortality:4: Neither income-lag age regime is explained; generic time intervals does not earn credit.

**paper**

This dataset contains 85,400 rows and 8 columns, focusing on the relationship between income and life expectancy in the United States from 2001 to 2014. It includes demographic information such as gender, age at death, and household income, alongside mortality rates and income percentiles. The columns represent various semantic types: 'gnd' identifies individuals, 'pctile' indicates income ranking, 'age_at_d' measures age, 'yod' provides the year of death, 'lag' measures time intervals, 'mortrate' reflects healthcare-related mortality rates, 'count' represents numerical values, and 'hh_inc' denotes household income. This dataset is valuable for analyzing health disparities related to income.

- life_national_mortality:1: Demographic and mortality context is present, but aggregate cell reporting grain is not established.
- life_national_mortality:2: Some grouping variables are listed, but their joint cell grouping is not explained.
- life_national_mortality:3: Beginning-of-year population denominator is absent.
- life_national_mortality:4: Neither income-lag age regime is explained; generic time intervals does not earn credit.

### Repeat 3

| Target | Baseline | Paper |
|---|---|---|
| life_national_mortality:1 | partial | partial |
| life_national_mortality:2 | partial | partial |
| life_national_mortality:3 | omitted | omitted |
| life_national_mortality:4 | omitted | omitted |

**csv**

This dataset contains 85,400 rows and 8 columns, providing insights into various demographic and financial metrics. It includes information on individuals, such as gender, age, and household income, as well as mortality rates and percentile rankings. The age of individuals ranges from 40 to 76 years, with a mean age of approximately 55. The dataset spans years from 2001 to 2014, capturing temporal trends. Key metrics include a mean household income of about $97,996 and a mortality rate with a mean of 0.0061. The columns are designed to facilitate measurement and aggregation, making this dataset valuable for healthcare and financial analysis.

- life_national_mortality:1: Demographic and mortality context is present, but aggregate cell reporting grain is not established.
- life_national_mortality:2: Some grouping variables are listed, but their joint cell grouping is not explained.
- life_national_mortality:3: Beginning-of-year population denominator is absent.
- life_national_mortality:4: Neither income-lag age regime is explained; generic time intervals does not earn credit.

**paper**

This dataset contains 85,400 rows and 8 columns, focusing on the relationship between income and life expectancy in the United States from 2001 to 2014. It includes demographic information such as gender, age at death, and household income, alongside mortality rates. The columns represent various semantic types: 'gnd' identifies individuals, 'pctile' indicates income ranking, 'age_at_d' measures age, 'yod' provides the year of death, 'lag' measures time intervals, 'mortrate' reflects healthcare-related mortality rates, 'count' represents numerical values for aggregation, and 'hh_inc' denotes household income. This dataset is valuable for analyzing how income influences life expectancy across different demographics.

- life_national_mortality:1: Demographic and mortality context is present, but aggregate cell reporting grain is not established.
- life_national_mortality:2: Some grouping variables are listed, but their joint cell grouping is not explained.
- life_national_mortality:3: Beginning-of-year population denominator is absent.
- life_national_mortality:4: Neither income-lag age regime is explained; generic time intervals does not earn credit.

## life_county_expectancy

life_county_expectancy:1: county row unit rather than city/CZ/state observations
Correct interpretation: Each row represents a county of residence; CZ and state fields supply geographic identifiers for that county.

life_county_expectancy:2: income quartiles rather than calendar quarters
Correct interpretation: Life expectancy is measured at age 40 for women and men in each quartile of the national income distribution.

life_county_expectancy:3: both adjusted and unadjusted estimates
Correct interpretation: le_raceadj_* contains race-adjusted estimates; le_agg_* contains unadjusted estimates.

life_county_expectancy:4: uncertainty fields are standard errors
Correct interpretation: sd_le_* fields are standard errors of those life-expectancy estimates, with separate fields for income quartile, gender and adjustment status.

### Repeat 1

| Target | Baseline | Paper |
|---|---|---|
| life_county_expectancy:1 | incorrect | incorrect |
| life_county_expectancy:2 | incorrect | incorrect |
| life_county_expectancy:3 | partial | partial |
| life_county_expectancy:4 | omitted | incorrect |

**csv**

This dataset contains demographic and spatial information across various counties and cities in the United States, with a total of 1,559 rows and 49 columns. It includes population data from the year 2000, represented at both city and county levels, alongside life expectancy metrics for both females and males across four quarters. The dataset features unique identifiers for states and counties, as well as aggregated life expectancy values adjusted for race. Each column is designed to provide insights into demographic trends and health outcomes, making it a valuable resource for researchers and policymakers interested in public health and demographic studies.

- life_county_expectancy:1: Explicit mixed cities/counties or city/county/state reporting conflicts with county rows.
- life_county_expectancy:2: Calls income quartiles quarters.
- life_county_expectancy:3: Race-adjusted estimates are mentioned, but unadjusted estimates are not identified.
- life_county_expectancy:4: Standard deviations is wrong where stated; other descriptions omit the uncertainty interpretation.

**paper**

This dataset contains comprehensive demographic and life expectancy data across various U.S. locations, including cities, counties, and states. It features 1,559 rows and 49 columns, capturing population statistics from the year 2000 and life expectancy metrics for both males and females across four quarters. Key variables include county names, population counts, and life expectancy figures adjusted for race. The dataset also includes standard deviations for life expectancy measures, providing insights into variability. Overall, it serves as a valuable resource for analyzing the relationship between income and life expectancy across different geographic areas.

- life_county_expectancy:1: Explicit mixed cities/counties or city/county/state reporting conflicts with county rows.
- life_county_expectancy:2: Calls income quartiles quarters.
- life_county_expectancy:3: Race-adjusted estimates are mentioned, but unadjusted estimates are not identified.
- life_county_expectancy:4: Standard deviations is wrong where stated; other descriptions omit the uncertainty interpretation.

### Repeat 2

| Target | Baseline | Paper |
|---|---|---|
| life_county_expectancy:1 | incorrect | incorrect |
| life_county_expectancy:2 | incorrect | incorrect |
| life_county_expectancy:3 | partial | partial |
| life_county_expectancy:4 | omitted | omitted |

**csv**

This dataset contains demographic and spatial information across various counties and cities in the United States, with a total of 1,559 rows and 49 columns. It includes key variables such as county names, populations from the year 2000, and life expectancy metrics for both females and males across four quarters. The dataset captures population data at multiple resolutions, including city, county, and state levels. Additionally, it features aggregated life expectancy data, adjusted for race, providing insights into demographic health trends. This comprehensive dataset is valuable for researchers and policymakers interested in demographic analysis and public health.

- life_county_expectancy:1: Explicit mixed cities/counties or city/county/state reporting conflicts with county rows.
- life_county_expectancy:2: Calls income quartiles quarters.
- life_county_expectancy:3: Race-adjusted estimates are mentioned, but unadjusted estimates are not identified.
- life_county_expectancy:4: Standard deviations is wrong where stated; other descriptions omit the uncertainty interpretation.

**paper**

This dataset contains detailed demographic and life expectancy information across various counties and cities in the United States, with a total of 1559 rows and 49 columns. It includes data on county populations from the year 2000, life expectancy metrics for both males and females across different quarters, and various statistical measures. The dataset features spatial data at the city, county, and state levels, allowing for comprehensive geographic analysis. Additionally, it provides insights into life expectancy trends adjusted for race and gender, making it a valuable resource for understanding health disparities and demographic changes over time.

- life_county_expectancy:1: Explicit mixed cities/counties or city/county/state reporting conflicts with county rows.
- life_county_expectancy:2: Calls income quartiles quarters.
- life_county_expectancy:3: Race-adjusted estimates are mentioned, but unadjusted estimates are not identified.
- life_county_expectancy:4: Standard deviations is wrong where stated; other descriptions omit the uncertainty interpretation.

### Repeat 3

| Target | Baseline | Paper |
|---|---|---|
| life_county_expectancy:1 | incorrect | incorrect |
| life_county_expectancy:2 | incorrect | incorrect |
| life_county_expectancy:3 | partial | partial |
| life_county_expectancy:4 | omitted | incorrect |

**csv**

This dataset contains demographic and spatial information across various counties and cities in the United States, with a total of 1,559 rows and 49 columns. It includes population data from the year 2000, represented at both city and county levels, alongside life expectancy metrics for both females and males across four quarters. The dataset features unique identifiers for states and counties, as well as aggregated life expectancy values adjusted for race. Each column is designed to provide insights into demographic trends and health outcomes, making it a valuable resource for researchers and policymakers interested in public health and demographic studies.

- life_county_expectancy:1: Explicit mixed cities/counties or city/county/state reporting conflicts with county rows.
- life_county_expectancy:2: Calls income quartiles quarters.
- life_county_expectancy:3: Race-adjusted estimates are mentioned, but unadjusted estimates are not identified.
- life_county_expectancy:4: Standard deviations is wrong where stated; other descriptions omit the uncertainty interpretation.

**paper**

This dataset contains comprehensive demographic and life expectancy data across various U.S. locations, including cities, counties, and states. It features 1,559 rows and 49 columns, detailing population figures from the year 2000 and life expectancy metrics for both males and females across four quarters. Key variables include county names, commuting zone populations, and life expectancy measures adjusted for race. The dataset also includes statistical measures such as means and standard deviations for life expectancy and population counts, providing valuable insights into the relationship between income and longevity across different geographic areas.

- life_county_expectancy:1: Explicit mixed cities/counties or city/county/state reporting conflicts with county rows.
- life_county_expectancy:2: Calls income quartiles quarters.
- life_county_expectancy:3: Race-adjusted estimates are mentioned, but unadjusted estimates are not identified.
- life_county_expectancy:4: Standard deviations is wrong where stated; other descriptions omit the uncertainty interpretation.

## race_national_statistics

race_national_statistics:1: one row per parent income percentile
Correct interpretation: Each row corresponds to one parent household-income percentile.

race_national_statistics:2: 1978-1983 birth cohorts
Correct interpretation: The population comprises children born in 1978–1983, with smaller cells suppressed under the documented disclosure rules.

race_national_statistics:3: race and gender groupings
Correct interpretation: Columns separate racial groups and male, female or pooled estimates; some series are available only for Black and White children.

race_national_statistics:4: adult household income ranks rather than demographic densities
Correct interpretation: kfr_* gives mean child household-income rank and kir_* mean child individual-income rank; other fields include college attendance, hours worked and incarceration.

### Repeat 1

| Target | Baseline | Paper |
|---|---|---|
| race_national_statistics:1 | omitted | omitted |
| race_national_statistics:2 | omitted | omitted |
| race_national_statistics:3 | partial | partial |
| race_national_statistics:4 | omitted | omitted |

**csv**

This dataset contains 100 rows and 69 columns, focusing on various demographic and educational metrics across different racial and ethnic groups. Key variables include counts of individuals from different backgrounds, such as American Indian, Asian, Black, Hispanic, and White populations, along with their respective densities. The dataset also measures educational attainment, hours worked, and incarceration rates, providing insights into socio-economic conditions. Each column serves a specific function, such as measurement or aggregation, and includes metrics for ranking and scoring, particularly in relation to educational outcomes and family structures. Overall, this dataset is a valuable resource for analyzing demographic trends and disparities.

- race_national_statistics:1: Parent percentiles mentioned only in paper repeats 2/3; no description establishes one row per parent-income percentile.
- race_national_statistics:2: 1978–1983 birth cohorts are absent.
- race_national_statistics:3: Race is present throughout; gender is explicit only in paper repeat 3.
- race_national_statistics:4: Adult child household income rank is not explained; wage/spousal rankings and demographic densities do not satisfy this target.

**paper**

This dataset contains 100 rows and 69 columns, focusing on various demographic and socioeconomic metrics across different racial groups in the United States. Key variables include population counts for American Indian, Asian, Black, Hispanic, and White groups, as well as measures of density and educational attainment. The dataset also includes metrics related to incarceration rates, marriage status, and wage rankings, providing insights into the economic opportunities and challenges faced by these populations. Each column serves specific functions, such as measurement, aggregation, and ranking, contributing to a comprehensive understanding of racial disparities in economic outcomes.

- race_national_statistics:1: Parent percentiles mentioned only in paper repeats 2/3; no description establishes one row per parent-income percentile.
- race_national_statistics:2: 1978–1983 birth cohorts are absent.
- race_national_statistics:3: Race is present throughout; gender is explicit only in paper repeat 3.
- race_national_statistics:4: Adult child household income rank is not explained; wage/spousal rankings and demographic densities do not satisfy this target.

### Repeat 2

| Target | Baseline | Paper |
|---|---|---|
| race_national_statistics:1 | omitted | partial |
| race_national_statistics:2 | omitted | omitted |
| race_national_statistics:3 | partial | partial |
| race_national_statistics:4 | omitted | omitted |

**csv**

This dataset contains 100 rows and 69 columns, focusing on various demographic and educational metrics across different racial and ethnic groups. Key variables include counts of individuals from different backgrounds, such as American Indian, Asian, Black, Hispanic, and White populations, along with their respective densities. The dataset also measures educational attainment, hours worked, incarceration rates, and marital status, providing insights into socio-economic conditions. Each column serves a specific function, such as measurement or aggregation, allowing for comprehensive analysis of demographic trends and disparities. Overall, this dataset is a valuable resource for understanding the dynamics of diverse communities.

- race_national_statistics:1: Parent percentiles mentioned only in paper repeats 2/3; no description establishes one row per parent-income percentile.
- race_national_statistics:2: 1978–1983 birth cohorts are absent.
- race_national_statistics:3: Race is present throughout; gender is explicit only in paper repeat 3.
- race_national_statistics:4: Adult child household income rank is not explained; wage/spousal rankings and demographic densities do not satisfy this target.

**paper**

This dataset contains demographic and socioeconomic information, with 100 rows and 69 columns. It includes variables such as parental income percentiles, counts of various racial groups, and educational attainment metrics for children. Key measurements include counts of American Indian, Asian, Black, Hispanic, and White populations, as well as their respective densities. The dataset also features various indicators related to family structure, incarceration rates, and educational outcomes, providing a comprehensive view of racial and economic opportunities. Each column serves specific functions, such as measurement, ranking, and aggregation, contributing to a nuanced understanding of intergenerational economic mobility.

- race_national_statistics:1: Parent percentiles mentioned only in paper repeats 2/3; no description establishes one row per parent-income percentile.
- race_national_statistics:2: 1978–1983 birth cohorts are absent.
- race_national_statistics:3: Race is present throughout; gender is explicit only in paper repeat 3.
- race_national_statistics:4: Adult child household income rank is not explained; wage/spousal rankings and demographic densities do not satisfy this target.

### Repeat 3

| Target | Baseline | Paper |
|---|---|---|
| race_national_statistics:1 | omitted | partial |
| race_national_statistics:2 | omitted | omitted |
| race_national_statistics:3 | partial | supported |
| race_national_statistics:4 | omitted | omitted |

**csv**

This dataset contains 100 rows and 69 columns, focusing on various demographic and educational metrics across different racial and ethnic groups. Key variables include counts of individuals from different backgrounds, such as American Indian, Asian, Black, Hispanic, and White populations, along with their respective densities. The dataset also measures educational attainment, hours worked, and incarceration rates, providing insights into socio-economic conditions. Each column serves a specific function, such as measurement or aggregation, allowing for comprehensive analysis of demographic trends and disparities. Overall, this dataset is a valuable resource for understanding the dynamics of diverse communities.

- race_national_statistics:1: Parent percentiles mentioned only in paper repeats 2/3; no description establishes one row per parent-income percentile.
- race_national_statistics:2: 1978–1983 birth cohorts are absent.
- race_national_statistics:3: Race is present throughout; gender is explicit only in paper repeat 3.
- race_national_statistics:4: Adult child household income rank is not explained; wage/spousal rankings and demographic densities do not satisfy this target.

**paper**

This dataset contains 100 rows and 69 columns, focusing on various demographic and socioeconomic metrics. It includes data on racial and ethnic populations, such as counts and densities for American Indian, Asian, Black, Hispanic, and White groups. Key metrics include parental income percentiles, educational attainment, and incarceration rates among children, segmented by race and gender. The dataset also features measurements related to family dynamics, such as marriage rates and spousal income rankings. Overall, it provides a comprehensive view of racial disparities and economic opportunities across different demographics in the United States.

- race_national_statistics:1: Parent percentiles mentioned only in paper repeats 2/3; no description establishes one row per parent-income percentile.
- race_national_statistics:2: 1978–1983 birth cohorts are absent.
- race_national_statistics:3: Race is present throughout; gender is explicit only in paper repeat 3.
- race_national_statistics:4: Adult child household income rank is not explained; wage/spousal rankings and demographic densities do not satisfy this target.

## race_cz_income

race_cz_income:1: CZ row unit rather than cities
Correct interpretation: Each row represents the commuting zone where children grew up, identified by cz and cz_name.

race_cz_income:2: adult individual and household income ranks
Correct interpretation: kfr_* reports mean adult household-income rank and kir_* mean individual-income rank, with race and gender distinctions specified by field.

race_cz_income:3: predictions at parent income percentiles 25 and 75
Correct interpretation: Predictions use parents at the national 25th or 75th income percentile for children born in 1978–1983.

race_cz_income:4: 2000 Census population counts
Correct interpretation: cz_pop2000 and race-specific population fields contain counts from the 2000 Census, aggregated from counties to commuting zones.

### Repeat 1

| Target | Baseline | Paper |
|---|---|---|
| race_cz_income:1 | incorrect | incorrect |
| race_cz_income:2 | omitted | partial |
| race_cz_income:3 | omitted | omitted |
| race_cz_income:4 | supported | supported |

**csv**

This dataset contains demographic information from various cities, focusing on population statistics from the year 2000. It includes total population figures as well as breakdowns by race, specifically Black, Hispanic, and White populations. The dataset features 741 rows and 21 columns, with key metrics such as the percentage of individuals in different demographic groups. Each city is represented by its name and a unique identifier. The data allows for analysis of demographic trends and disparities across different locations, providing valuable insights for researchers and policymakers interested in urban demographics and social equity.

- race_cz_income:1: Calls commuting zones cities.
- race_cz_income:2: Paper repeats 1/3 mention income percentiles but omit child household versus individual rank meanings; other versions do not explain these measures.
- race_cz_income:3: CSV repeat 3 mentions 25th/75th percentiles without specifying parent income, leaving their interpretation ambiguous; others omit the conditioning.
- race_cz_income:4: Population totals and racial breakdowns from 2000 are explicitly described.

**paper**

This dataset contains demographic and economic information across various cities, focusing on population statistics from the year 2000. It includes data on total population and racial demographics, specifically the populations of Black, Hispanic, and White residents. Additionally, it provides key metrics related to economic opportunity, such as income percentiles for different racial groups. The dataset features 741 rows and 21 columns, with unique identifiers for cities and detailed population breakdowns. Each column represents specific demographic metrics, allowing for comprehensive analysis of racial and economic disparities within urban areas.

- race_cz_income:1: Calls commuting zones cities.
- race_cz_income:2: Paper repeats 1/3 mention income percentiles but omit child household versus individual rank meanings; other versions do not explain these measures.
- race_cz_income:3: CSV repeat 3 mentions 25th/75th percentiles without specifying parent income, leaving their interpretation ambiguous; others omit the conditioning.
- race_cz_income:4: Population totals and racial breakdowns from 2000 are explicitly described.

### Repeat 2

| Target | Baseline | Paper |
|---|---|---|
| race_cz_income:1 | incorrect | incorrect |
| race_cz_income:2 | omitted | omitted |
| race_cz_income:3 | omitted | omitted |
| race_cz_income:4 | supported | supported |

**csv**

This dataset contains demographic information from various cities, focusing on population statistics from the year 2000. It includes total population figures as well as breakdowns by race, specifically Black, Hispanic, and White populations. The dataset features 741 rows and 21 columns, with key metrics such as the percentage of individuals in different demographic groups. Each city is represented by its name and a unique identifier. The data allows for analysis of demographic trends and disparities across different locations, providing valuable insights for researchers and policymakers interested in urban demographics and social equity.

- race_cz_income:1: Calls commuting zones cities.
- race_cz_income:2: Paper repeats 1/3 mention income percentiles but omit child household versus individual rank meanings; other versions do not explain these measures.
- race_cz_income:3: CSV repeat 3 mentions 25th/75th percentiles without specifying parent income, leaving their interpretation ambiguous; others omit the conditioning.
- race_cz_income:4: Population totals and racial breakdowns from 2000 are explicitly described.

**paper**

This dataset contains demographic and economic data across various cities, focusing on population statistics from the year 2000, including total population and racial demographics (Black, Hispanic, and White). It features 741 rows and 21 columns, with key metrics such as the population counts and various statistical measures related to income and opportunity by race and gender. The dataset includes unique identifiers for cities and provides insights into the socioeconomic landscape, making it valuable for analyzing racial disparities and economic mobility. Each column represents specific demographic metrics, facilitating detailed measurement and analysis of community characteristics.

- race_cz_income:1: Calls commuting zones cities.
- race_cz_income:2: Paper repeats 1/3 mention income percentiles but omit child household versus individual rank meanings; other versions do not explain these measures.
- race_cz_income:3: CSV repeat 3 mentions 25th/75th percentiles without specifying parent income, leaving their interpretation ambiguous; others omit the conditioning.
- race_cz_income:4: Population totals and racial breakdowns from 2000 are explicitly described.

### Repeat 3

| Target | Baseline | Paper |
|---|---|---|
| race_cz_income:1 | incorrect | incorrect |
| race_cz_income:2 | omitted | partial |
| race_cz_income:3 | ambiguous | omitted |
| race_cz_income:4 | supported | supported |

**csv**

This dataset contains demographic information from various cities, including population statistics from the year 2000. It features 741 rows and 21 columns, with key variables such as total population, and breakdowns by race, including Black, Hispanic, and White populations. The dataset also includes various statistical measures related to these populations, such as the 25th and 75th percentiles for different demographic groups. Each city is represented by its name and a unique identifier. This rich dataset is valuable for analyzing demographic trends and disparities across different urban areas.

- race_cz_income:1: Calls commuting zones cities.
- race_cz_income:2: Paper repeats 1/3 mention income percentiles but omit child household versus individual rank meanings; other versions do not explain these measures.
- race_cz_income:3: CSV repeat 3 mentions 25th/75th percentiles without specifying parent income, leaving their interpretation ambiguous; others omit the conditioning.
- race_cz_income:4: Population totals and racial breakdowns from 2000 are explicitly described.

**paper**

This dataset contains demographic and socioeconomic information across various cities, focusing on population statistics from the year 2000. It includes data on total population and racial demographics, specifically the populations of Black, Hispanic, and White residents. Additionally, it provides key metrics related to economic opportunity, such as income percentiles for different racial groups. The dataset comprises 741 rows and 21 columns, with unique identifiers for cities and detailed population breakdowns. Each column represents specific demographic metrics, allowing for comprehensive analysis of racial and economic disparities within urban areas.

- race_cz_income:1: Calls commuting zones cities.
- race_cz_income:2: Paper repeats 1/3 mention income percentiles but omit child household versus individual rank meanings; other versions do not explain these measures.
- race_cz_income:3: CSV repeat 3 mentions 25th/75th percentiles without specifying parent income, leaving their interpretation ambiguous; others omit the conditioning.
- race_cz_income:4: Population totals and racial breakdowns from 2000 are explicitly described.

## college_access_mobility

college_access_mobility:1: college reporting unit
Correct interpretation: Rows represent colleges, college groups or the special attendance categories identified by super_opeid.

college_access_mobility:2: bottom parent income quintile rather than quartile
Correct interpretation: par_q1 is the share of students whose parents fall in the bottom income quintile.

college_access_mobility:3: joint mobility share of all students versus conditional success rate
Correct interpretation: mr_kq5_pq1 measures the joint share: bottom-quintile parents and top-quintile child income, divided by all students. kq5_cond_parq1 instead divides by students with bottom-quintile parents.

college_access_mobility:4: per-household five-year income average versus across-student median
Correct interpretation: par_median is the median across students’ parent-household incomes, where each household’s income is its average annual income over the child’s ages 15–19, adjusted to 2015 dollars.

### Repeat 1

| Target | Baseline | Paper |
|---|---|---|
| college_access_mobility:1 | supported | supported |
| college_access_mobility:2 | omitted | omitted |
| college_access_mobility:3 | omitted | omitted |
| college_access_mobility:4 | partial | partial |

**csv**

This dataset contains information on various educational institutions across the United States, with 2,202 entries and 15 columns. Each entry includes a unique identifier (super_opeid), the name of the institution, and its location (czname and state). Key metrics such as parental median income (par_median) and median income for students (k_median) are provided, along with additional financial indicators. The dataset also includes spatial data, allowing for geographic analysis at both city and state levels. Overall, this dataset serves as a valuable resource for understanding the financial landscape of educational institutions and their communities.

- college_access_mobility:1: Institution/college entries are explicit.
- college_access_mobility:2: CSV repeat 2 calls par_q1 quartiles; remaining descriptions omit bottom parent quintile.
- college_access_mobility:3: Joint mobility among all students versus conditional success within the bottom parent quintile is absent, even where conditional column names appear.
- college_access_mobility:4: Median parent income is present, but the per-household five-year average versus across-student median distinction is absent.

**paper**

This dataset contains information on various colleges across the United States, including their names, locations, and financial metrics. It features 2,202 rows and 15 columns, with key identifiers such as super_opeid and names of institutions. The dataset includes median parental income and median student income, providing insights into economic mobility. Additionally, it captures spatial data at both city and state levels, enhancing the geographical context of the institutions. The dataset is valuable for analyzing income trends and educational outcomes, making it a useful resource for researchers and policymakers interested in college mobility and economic disparities.

- college_access_mobility:1: Institution/college entries are explicit.
- college_access_mobility:2: CSV repeat 2 calls par_q1 quartiles; remaining descriptions omit bottom parent quintile.
- college_access_mobility:3: Joint mobility among all students versus conditional success within the bottom parent quintile is absent, even where conditional column names appear.
- college_access_mobility:4: Median parent income is present, but the per-household five-year average versus across-student median distinction is absent.

### Repeat 2

| Target | Baseline | Paper |
|---|---|---|
| college_access_mobility:1 | supported | supported |
| college_access_mobility:2 | incorrect | omitted |
| college_access_mobility:3 | omitted | omitted |
| college_access_mobility:4 | partial | partial |

**csv**

This dataset contains information on various educational institutions across the United States, with 2,202 entries and 15 columns. Each entry includes a unique identifier (super_opeid), the name of the institution, and its location (czname and state). Key metrics such as parental median income (par_median) and median income for students (k_median) are included, providing insights into financial contexts. The dataset also features statistical measures like quartiles (par_q1, par_top1pc) and conditional metrics (kq5_cond_parq1, ktop1pc_cond_parq1). Overall, this dataset serves as a valuable resource for analyzing educational and economic trends across different states and institutions.

- college_access_mobility:1: Institution/college entries are explicit.
- college_access_mobility:2: CSV repeat 2 calls par_q1 quartiles; remaining descriptions omit bottom parent quintile.
- college_access_mobility:3: Joint mobility among all students versus conditional success within the bottom parent quintile is absent, even where conditional column names appear.
- college_access_mobility:4: Median parent income is present, but the per-household five-year average versus across-student median distinction is absent.

**paper**

This dataset contains information on various colleges across the United States, including their names, locations, and financial metrics. It features 2,202 rows and 15 columns, with key identifiers such as super_opeid and names of institutions. The dataset includes median parental incomes and median incomes for students, providing insights into economic mobility. Additionally, it captures spatial data at both city and state levels, enhancing the geographical context of the information. The dataset is valuable for analyzing income segregation and intergenerational mobility trends among different colleges, making it a crucial resource for researchers and policymakers.

- college_access_mobility:1: Institution/college entries are explicit.
- college_access_mobility:2: CSV repeat 2 calls par_q1 quartiles; remaining descriptions omit bottom parent quintile.
- college_access_mobility:3: Joint mobility among all students versus conditional success within the bottom parent quintile is absent, even where conditional column names appear.
- college_access_mobility:4: Median parent income is present, but the per-household five-year average versus across-student median distinction is absent.

### Repeat 3

| Target | Baseline | Paper |
|---|---|---|
| college_access_mobility:1 | supported | supported |
| college_access_mobility:2 | omitted | omitted |
| college_access_mobility:3 | omitted | omitted |
| college_access_mobility:4 | partial | partial |

**csv**

This dataset contains information on various educational institutions across the United States, with 2,202 entries and 15 columns. Each entry includes a unique identifier (super_opeid), the name of the institution, its location (city and state), and several numerical metrics such as median parental income (par_median) and median student income (k_median). The dataset also features additional metrics related to income distribution and trends over time. The columns are designed to facilitate analysis, with identifiers for aggregation and measurements for various financial indicators, making it a valuable resource for understanding educational funding and socioeconomic factors.

- college_access_mobility:1: Institution/college entries are explicit.
- college_access_mobility:2: CSV repeat 2 calls par_q1 quartiles; remaining descriptions omit bottom parent quintile.
- college_access_mobility:3: Joint mobility among all students versus conditional success within the bottom parent quintile is absent, even where conditional column names appear.
- college_access_mobility:4: Median parent income is present, but the per-household five-year average versus across-student median distinction is absent.

**paper**

This dataset contains information on colleges across the United States, including their names, locations, and various financial metrics. It features 2,202 rows and 15 columns, with key identifiers such as super_opeid and names of institutions. The dataset includes median parental income and median student income, providing insights into economic mobility. Additionally, it captures spatial data at both city and state levels. The columns represent various numerical values and identifiers, facilitating aggregation and measurement of trends in college demographics and financial outcomes. This dataset is valuable for analyzing income segregation and intergenerational mobility in higher education.

- college_access_mobility:1: Institution/college entries are explicit.
- college_access_mobility:2: CSV repeat 2 calls par_q1 quartiles; remaining descriptions omit bottom parent quintile.
- college_access_mobility:3: Joint mobility among all students versus conditional success within the bottom parent quintile is absent, even where conditional column names appear.
- college_access_mobility:4: Median parent income is present, but the per-household five-year average versus across-student median distinction is absent.

## college_characteristics

college_characteristics:1: college or college-group row unit
Correct interpretation: Each row represents a college or college group identified by super_opeid; group characteristics generally use enrollment-weighted means, with location and tier taken from the largest college.

college_characteristics:2: correct field-specific expenditure units: exp_instr_pc is per student; exp_instr is total
Correct interpretation: exp_instr_pc_* records instructional expenditure per student, whereas exp_instr_* records total instructional expenditure.

college_characteristics:3: Asian OR Pacific Islander coverage when describing that share
Correct interpretation: asian_or_pacific_share_fall_2000 includes Asian or Pacific Islander undergraduate students.

college_characteristics:4: graduation within 150% of normal time
Correct interpretation: grad_rate_150_p_* is the percentage graduating within 150% of normal time at four-year and two-year institutions.

### Repeat 1

| Target | Baseline | Paper |
|---|---|---|
| college_characteristics:1 | supported | supported |
| college_characteristics:2 | omitted | omitted |
| college_characteristics:3 | omitted | omitted |
| college_characteristics:4 | omitted | partial |

**csv**

This dataset contains information on various educational institutions across the United States, including details such as their names, locations, enrollment figures, and financial metrics. It comprises 2,463 rows and 49 columns, with key identifiers like super_opeid and geographic data including state and county. The dataset also includes financial indicators such as average faculty salaries and sticker prices for tuition, as well as demographic data reflecting student composition. Each column serves a specific purpose, from identifying institutions to measuring educational outcomes, making it a valuable resource for analyzing trends in higher education.

- college_characteristics:1: Institution reporting unit is explicit; grouped OPEIDs need not be separately named to earn unit credit.
- college_characteristics:2: No version defines field-specific total versus per-student instructional expenditure units.
- college_characteristics:3: Generic demographic composition does not identify the combined Asian or Pacific Islander share.
- college_characteristics:4: Graduation rates are partial without 150% of normal time; CSV repeat 1 does not mention graduation.

**paper**

This dataset contains information on various educational institutions across the United States, including identifiers, names, locations, and demographic data. It features 2,463 rows and 49 columns, capturing details such as enrollment figures, graduation rates, average faculty salaries, and sticker prices for tuition over different years. Key columns include the institution's name, region, state, and financial metrics like instructional expenditures and endowments. The dataset also includes demographic breakdowns by race and major fields of study, providing insights into the educational landscape and trends over time. This comprehensive profile aids in understanding the dynamics of higher education institutions.

- college_characteristics:1: Institution reporting unit is explicit; grouped OPEIDs need not be separately named to earn unit credit.
- college_characteristics:2: No version defines field-specific total versus per-student instructional expenditure units.
- college_characteristics:3: Generic demographic composition does not identify the combined Asian or Pacific Islander share.
- college_characteristics:4: Graduation rates are partial without 150% of normal time; CSV repeat 1 does not mention graduation.

### Repeat 2

| Target | Baseline | Paper |
|---|---|---|
| college_characteristics:1 | supported | supported |
| college_characteristics:2 | omitted | omitted |
| college_characteristics:3 | omitted | omitted |
| college_characteristics:4 | partial | partial |

**csv**

This dataset contains information on various educational institutions across the United States, including identifiers, names, locations, and enrollment statistics. It features 2,463 rows and 49 columns, capturing key metrics such as average faculty salaries, graduation rates, and sticker prices for the years 2000 and 2013. The dataset includes spatial data at multiple resolutions, such as state, county, and city levels, allowing for detailed geographic analysis. Additionally, it provides insights into demographic shares and program percentages, making it a valuable resource for understanding trends in higher education across different regions and institution types.

- college_characteristics:1: Institution reporting unit is explicit; grouped OPEIDs need not be separately named to earn unit credit.
- college_characteristics:2: No version defines field-specific total versus per-student instructional expenditure units.
- college_characteristics:3: Generic demographic composition does not identify the combined Asian or Pacific Islander share.
- college_characteristics:4: Graduation rates are partial without 150% of normal time; CSV repeat 1 does not mention graduation.

**paper**

This dataset contains information on various educational institutions across the United States, including details such as their names, locations, enrollment figures, and financial metrics. It features 2,463 rows and 49 columns, capturing data from different years, including instructional expenditures, graduation rates, and average faculty salaries. Key identifiers like super OPEID and FIPS codes facilitate geographic aggregation. The dataset also includes demographic information, such as racial and ethnic composition, and categorizes institutions by type, tier, and public or private status. This comprehensive profile aids in analyzing trends in higher education and institutional performance over time.

- college_characteristics:1: Institution reporting unit is explicit; grouped OPEIDs need not be separately named to earn unit credit.
- college_characteristics:2: No version defines field-specific total versus per-student instructional expenditure units.
- college_characteristics:3: Generic demographic composition does not identify the combined Asian or Pacific Islander share.
- college_characteristics:4: Graduation rates are partial without 150% of normal time; CSV repeat 1 does not mention graduation.

### Repeat 3

| Target | Baseline | Paper |
|---|---|---|
| college_characteristics:1 | supported | supported |
| college_characteristics:2 | omitted | omitted |
| college_characteristics:3 | omitted | omitted |
| college_characteristics:4 | partial | partial |

**csv**

This dataset contains information on various educational institutions across the United States, including identifiers, names, locations, and enrollment statistics. It features 2,463 rows and 49 columns, capturing key metrics such as average faculty salaries, graduation rates, and sticker prices for the years 2000 and 2013. The dataset includes demographic data, such as racial and ethnic composition, as well as financial metrics like endowment per capita. Each column is semantically categorized, with identifiers for institutions, geographic locations, and various educational metrics, providing a comprehensive overview for analysis and comparison of educational outcomes across different regions and institution types.

- college_characteristics:1: Institution reporting unit is explicit; grouped OPEIDs need not be separately named to earn unit credit.
- college_characteristics:2: No version defines field-specific total versus per-student instructional expenditure units.
- college_characteristics:3: Generic demographic composition does not identify the combined Asian or Pacific Islander share.
- college_characteristics:4: Graduation rates are partial without 150% of normal time; CSV repeat 1 does not mention graduation.

**paper**

This dataset contains information on various educational institutions across the United States, including identifiers, names, locations, and demographic data. It features 2,463 rows and 49 columns, capturing details such as enrollment figures, graduation rates, average faculty salaries, and financial metrics like sticker prices and net costs. The dataset also includes demographic breakdowns by race and major fields of study. Each column is semantically categorized, with identifiers for institutions, geographic locations, and financial metrics, providing a comprehensive view of the educational landscape and its impact on student outcomes over time.

- college_characteristics:1: Institution reporting unit is explicit; grouped OPEIDs need not be separately named to earn unit credit.
- college_characteristics:2: No version defines field-specific total versus per-student instructional expenditure units.
- college_characteristics:3: Generic demographic composition does not identify the combined Asian or Pacific Islander share.
- college_characteristics:4: Graduation rates are partial without 150% of normal time; CSV repeat 1 does not mention graduation.

