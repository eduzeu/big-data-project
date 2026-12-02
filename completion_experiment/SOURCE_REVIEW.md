# Final local output source review

Same-assistant, unblinded assessment on known development cases. These are fixed source judgments, not independent human ratings. Every candidate is included. Correct target meanings and PDF quotations are in ../rag_evaluation/source_targets.json.

## inventors_college — csv

This dataset contains information on educational institutions, including Johns Hopkins University and the University of Cincinnati, among others. Key metrics include total patents (ranging from 0 to 1309) and total citations (ranging from 0 to 3115), measured at five different quantile levels (PQ1 to PQ5). Each institution's performance is also gauged by the proportion of its inventors contributing to these metrics, expressed as floats ranging from 0.0006394 to 0.141732. The count of patents and citations per institution varies significantly, with means of 99.52 and 229.68 respectively, indicating a wide range of research activity across the sampled institutions.

| Target | Label | Rationale |
|---|---|---|
| inventors_college:1 | supported | Institutions are the reporting context. |
| inventors_college:2 | incorrect | Places patent/citation totals at five quantile levels and describes the inventor fraction without the student denominator. |
| inventors_college:3 | omitted | The target meaning is absent from this candidate. |
| inventors_college:4 | omitted | The target meaning is absent from this candidate. |

## inventors_college — paper

This dataset profiles educational institutions' inventors, detailing counts and percentages of inventors across various patent categories and years, alongside demographic and citation metrics. Key measures include inventor rates (counts and proportions), total patents, and total citations, stratified by institution, student demographics, and patent characteristics. Rows represent unique institutions, with counts varying widely, from 4247 to 32656 inventors. Inventor rates are quantified using proportions and percentages, with standard deviations indicating variability. Notably, the data explores how exposure to innovation through parental inventors influences children's likelihood of becoming inventors, highlighting potential intergenerational transmission of innovation skills.

| Target | Label | Rationale |
|---|---|---|
| inventors_college:1 | supported | Explicitly says rows represent unique institutions. |
| inventors_college:2 | incorrect | Calls counts of students (4247–32656) counts of inventors and invents category/year stratifications. |
| inventors_college:3 | omitted | The target meaning is absent from this candidate. |
| inventors_college:4 | omitted | The target meaning is absent from this candidate. |

## inventors_college — codebook

The dataset profiles innovation rates among students attending various U.S. colleges, focusing on the share of students who become inventors and the number of patents and citations they receive. Key variables include student count, categorized by parents' income quintile, and the share of students who are inventors or in the top 5% of patent citation distribution. Each college is represented by a single row, omitting those with fewer than ten inventors. Measures like unconditional and conditional rates of invention, as well as total patents and citations, are provided to gauge innovation exposure and impact. Data sources indicate that inventors are identified based on patents filed between 2001 and 2012 or grants between 1996 and 2014, and top 5% citation inventors are those with the highest patent citations within their birth cohort. The dataset aims to explore how college environments influence innovation rates, particularly among socio-economic groups.

| Target | Label | Rationale |
|---|---|---|
| inventors_college:1 | supported | Explicitly says each college is one row. |
| inventors_college:2 | supported | Identifies student inventor shares and total patents/citations. |
| inventors_college:3 | supported | Explicit parent-income quintiles. |
| inventors_college:4 | omitted | The target meaning is absent from this candidate. |

## inventors_college — codebook_nosem

The dataset 'inventors_college' provides detailed innovation rates by college, including the share of students who are inventors (unconditional and conditional on parents' income quintile), the share of students in the top 5% of the patent citation distribution of their birth cohort, and the total number of patents granted and patent citations received by students. It covers 423 institutions, focusing on children born in the 1980-84 birth cohorts attending college between ages 19-22, with restrictions on U.S. citizenship and data from 2001-2012 or grants from 1996-2014. Key variables include student count, parent income quintile, inventor status, and patent metrics, offering insights into how college environments influence innovation potential.

| Target | Label | Rationale |
|---|---|---|
| inventors_college:1 | supported | Profiles rates by college/institution. |
| inventors_college:2 | supported | Explicit student inventor shares and granted patent/citation totals. |
| inventors_college:3 | supported | Explicit parents income quintile. |
| inventors_college:4 | partial | Mentions attending ages 19–22 but not assignment by most attendance. |

## inventors_college — codebook_code

The dataset 'inventors_college' provides detailed innovation rates by college, including the number of students, patent rates, and citations by institution. It includes counts and proportions of students who are inventors and their parents' income quintile, alongside top 5% patent citation shares and total patents and citations. Each row represents a college, excluding those with fewer than 10 inventors. Key measures like student inventors and highly cited inventors are presented both unconditionally and conditionally on parents' income. The data also offers insights into the impact of parental exposure to innovation on children's likelihood of becoming inventors, stratified by gender and racial groups. This comprehensive view allows researchers to explore how college environments influence innovation rates and the role of socioeconomic factors in shaping these outcomes.

| Target | Label | Rationale |
|---|---|---|
| inventors_college:1 | supported | Each row represents a college. |
| inventors_college:2 | supported | Student inventor proportions and total patents/citations are identified. |
| inventors_college:3 | supported | Explicit parents income quintile. |
| inventors_college:4 | omitted | The target meaning is absent from this candidate. |

## inventors_childhood_cz — csv

This dataset comprises detailed demographic and economic indicators for various U.S. counties, including inventor counts, top cited citations, and categorical breakdowns by gender and quartile periods. Key metrics like inventor counts per county (kid_count) and proportions (inventor, top5cit) are provided, alongside broader regional statistics (kid_count_g_m, inventor_g_m). The data also includes nuanced categorizations (inventor_cat_1 to inventor_cat_7, top5cit_cat_1 to top5cit_cat_7) segmented by gender (g_m, g_f) and quartile periods (pq_1 to pq_5), offering insights into regional innovation and citation patterns across different socioeconomic groups.

| Target | Label | Rationale |
|---|---|---|
| inventors_childhood_cz:1 | incorrect | Explicitly calls the locations counties. |
| inventors_childhood_cz:2 | incorrect | Calls kid_count inventor counts; it counts children. |
| inventors_childhood_cz:3 | incorrect | Calls parent quintiles quartile periods. |
| inventors_childhood_cz:4 | ambiguous | Top cited citations does not resolve highly cited inventor ranking. |

## inventors_childhood_cz — paper

This dataset tracks inventors' lives from birth to adulthood, linking patent records to income tax returns for 1.2 million individuals between 1996 and 2014. Key measures include inventor count, inventor's share of children who become inventors, and inventor's share of patents in specific categories. Data is disaggregated by gender, race, and socioeconomic status, allowing analysis of how childhood environment influences innovation propensity. Notably, children of inventors are more likely to become inventors themselves, suggesting exposure to innovation plays a crucial role in determining who pursues innovation. However, controlling for factors like household income does not significantly alter exposure estimates, indicating that exposure to innovation itself drives these effects.

| Target | Label | Rationale |
|---|---|---|
| inventors_childhood_cz:1 | omitted | The target meaning is absent from this candidate. |
| inventors_childhood_cz:2 | incorrect | Explicit inventor count and share of patents do not define the released inventor shares correctly. |
| inventors_childhood_cz:3 | omitted | The target meaning is absent from this candidate. |
| inventors_childhood_cz:4 | omitted | The target meaning is absent from this candidate. |

## inventors_childhood_cz — codebook

This dataset tracks inventors' lives from birth to adulthood, linking patent records to income tax returns for 1.2 million individuals between 1996 and 2014. Key measures include inventor rates, highly cited inventors, and patent categories by childhood commuting zone or state, gender, and parent income quintile. Statistics are provided for males, females, and quintiles of parental income, with robustness checks including clustering standard errors by industry and exact name and location matching. The data reveals that children's exposure to inventors, particularly through their parents and coworkers, significantly influences their likelihood of becoming inventors and the types of innovations they pursue, highlighting the importance of early exposure to innovation in shaping future inventors.

| Target | Label | Rationale |
|---|---|---|
| inventors_childhood_cz:1 | partial | CZ or state breakdown is mentioned, but exact released CZ row unit is not established. |
| inventors_childhood_cz:2 | partial | Inventor rates are mentioned without the share-of-children denominator. |
| inventors_childhood_cz:3 | supported | Explicit parent income quintile. |
| inventors_childhood_cz:4 | partial | Highly cited inventors are mentioned without top-5-percent within-cohort ranking. |

## inventors_childhood_cz — codebook_nosem

This dataset tracks inventors' lives from birth to adulthood, linking patent records to income tax returns for 1.2 million individuals. Key measures include inventor rates, highly cited inventors, and patent categories by childhood commuting zone or state, gender, and parent income quintile. Analysis reveals that children's exposure to inventors, particularly through their parents, significantly influences their likelihood of becoming inventors and the technology fields they choose. Exposure appears to be more impactful than financial incentives alone, suggesting that fostering innovation environments could boost overall innovation rates.

| Target | Label | Rationale |
|---|---|---|
| inventors_childhood_cz:1 | partial | CZ or state breakdown leaves exact file row unit unresolved. |
| inventors_childhood_cz:2 | partial | Inventor rates lack the children denominator. |
| inventors_childhood_cz:3 | supported | Explicit parent income quintile. |
| inventors_childhood_cz:4 | partial | Highly cited inventors lacks ranking rule. |

## inventors_childhood_cz — codebook_code

This dataset explores the origins of inventors, linking patent records to income tax returns to track 1.2 million inventors from birth to adulthood. Key measures include the share of children who become inventors and highly cited inventors, broken down by childhood commuting zone or state, gender, and parent income quintile. Statistics are provided for all children, males, and females, as well as for children in specific income quintiles. The data reveals significant disparities in inventorship by race, parental income, and gender, suggesting that early exposure to innovation plays a crucial role in determining who becomes an inventor.

| Target | Label | Rationale |
|---|---|---|
| inventors_childhood_cz:1 | partial | CZ or state breakdown leaves selected CZ row unit unresolved. |
| inventors_childhood_cz:2 | supported | Explicit share of children who become inventors. |
| inventors_childhood_cz:3 | supported | Explicit parent income quintile. |
| inventors_childhood_cz:4 | partial | Highly cited inventors lacks top-5-percent within-cohort ranking. |

## atlas_county_covariates — csv

This dataset contains comprehensive socioeconomic and demographic metrics for various counties within states, including mean household income (hhinc_mean2000), commute times (mean_commutetime2000), foreign-born share (foreign_share2010), poverty rates (poor_share2010), racial composition (share_white2010, share_black2010, share_hisp2010, share_asian2010), educational attainment (gsmn_math_g3_2013), rental costs (rent_twobed2015), single-parent family shares (singleparent_share2010), travel time to work (traveltime15_2010), employment levels (emp2000), return rates on mail (mail_return_rate2010), wage growth among high school graduates (ln_wage_growth_hs_grad), population densities (popdensity2010, popdensity2000), annual average job growth (ann_avg_job_growth_2004_2013), and job density (job_density_2013). Key measures are reported annually, with some missing values present. Geographic resolution varies from state-level (state) to county-level (county) to city-level (czname).

| Target | Label | Rationale |
|---|---|---|
| atlas_county_covariates:1 | incorrect | Explicitly claims state/county/city-level resolution for a county table. |
| atlas_county_covariates:2 | supported | Names mean household income and poverty rates. |
| atlas_county_covariates:3 | incorrect | Says key measures are reported annually, although these are variable-specific snapshots/windows. |
| atlas_county_covariates:4 | omitted | The target meaning is absent from this candidate. |

## atlas_county_covariates — paper

This dataset provides comprehensive socioeconomic indicators for various U.S. counties and census tracts, including income levels, employment rates, educational attainment, poverty rates, and demographic composition. Key measures like household income mean and median, commutes times, and employment rates span decades, offering insights into economic conditions and workforce dynamics. Demographic breakdowns by race and ethnicity highlight disparities, while educational attainment data reveal gaps in post-secondary completion. Additionally, job growth and density metrics track employment shifts over time, providing context for regional economic development. These detailed metrics enable analyses of mobility, inequality, and neighborhood effects on life outcomes, supporting targeted policy interventions.

| Target | Label | Rationale |
|---|---|---|
| atlas_county_covariates:1 | incorrect | Describes counties and census tracts as the dataset reporting scope. |
| atlas_county_covariates:2 | supported | Names mean and median household income and poverty rates. |
| atlas_county_covariates:3 | omitted | The target meaning is absent from this candidate. |
| atlas_county_covariates:4 | omitted | The target meaning is absent from this candidate. |

## atlas_county_covariates — codebook

The dataset atlas_county_covariates comprises 3221 rows and 35 columns detailing county-level characteristics across the United States, focusing on factors like household income, employment rates, educational attainment, poverty levels, and demographic composition. Key measures include mean household income (2000 and 2016), employment rate, college graduation rate, poverty share, racial composition, and various demographic indicators. Variables are sourced from public databases and represent temporal data with resolutions ranging from yearly to decade-long averages. For instance, mean household income is available for 2000 and 2016, while employment rates span 2000 and 2013. The dataset supports analyses of neighborhood characteristics and their impacts on future outcomes, offering insights into how different areas fare economically and socially.

| Target | Label | Rationale |
|---|---|---|
| atlas_county_covariates:1 | supported | Explicit county-level characteristics. |
| atlas_county_covariates:2 | incorrect | Calls the 2016 household-income measure a mean; it is median household income. |
| atlas_county_covariates:3 | incorrect | Invents employment rates for 2013; the selected employment-rate field is emp2000, while job density/growth are different measures. |
| atlas_county_covariates:4 | omitted | The target meaning is absent from this candidate. |

## atlas_county_covariates — codebook_nosem

The dataset atlas_county_covariates comprises 35 columns detailing various socioeconomic and demographic factors across U.S. counties, including mean household income, employment rates, poverty shares, racial composition, educational attainment, and job growth. Key measures like mean household income and employment rates are derived from census data, while poverty shares and racial compositions are from American Community Survey estimates. Educational attainment is gauged by the fraction of adults holding bachelor's degrees or higher, and job growth is assessed using Bureau of Labor Statistics data. Population density and travel time to work are also included, offering insights into urban structure and commuting patterns. These covariates span multiple years, enabling analyses of temporal trends and spatial variations in county characteristics.

| Target | Label | Rationale |
|---|---|---|
| atlas_county_covariates:1 | supported | Explicit U.S. county characteristics. |
| atlas_county_covariates:2 | supported | Correctly mentions mean household income and poverty shares. |
| atlas_county_covariates:3 | omitted | The target meaning is absent from this candidate. |
| atlas_county_covariates:4 | omitted | The target meaning is absent from this candidate. |

## atlas_county_outcomes — csv

This dataset provides detailed socioeconomic and criminal justice metrics across various counties and cities within states, including pooled proportions and standard errors for key indicators like racial disparities in incarceration rates and female vs male ratios. Key measures include pooled proportions of black, Hispanic, and white populations (kfr_pooled_pooled_p25), jail incarceration rates (jail_pooled_pooled_p25), and counts of individuals by race and gender (e.g., white_pooled_count, black_pooled_count, pooled_male_count). Standard errors (kfr_pooled_pooled_p25_se, jail_pooled_pooled_p25_se) accompany these estimates to indicate variability. Data spans multiple years, covering pooled proportions of female and male populations (kfr_pooled_female_p25, kfr_pooled_male_p25, jail_pooled_female_p25, jail_pooled_male_p25) and their respective standard errors. Counts of individuals by race and gender (e.g., white_male_count, black_male_count, hisp_male_count, white_female_count, black_female_count, hisp_female_count) are also provided, along with standard errors for these counts. The dataset offers insights into demographic composition and incarceration trends across different regions, though specific geographic resolutions vary, ranging from states to cities.

| Target | Label | Rationale |
|---|---|---|
| atlas_county_outcomes:1 | incorrect | Explicit counties/cities/state reporting scope. |
| atlas_county_outcomes:2 | incorrect | Calls kfr household-income ranks population proportions. |
| atlas_county_outcomes:3 | supported | Names race and male/female groupings. |
| atlas_county_outcomes:4 | partial | Mentions incarceration but not April 1, 2010. |

## atlas_county_outcomes — paper

This dataset provides detailed socioeconomic and demographic metrics for various counties and census tracts across the United States, including key measures like child and adult income, incarceration rates, and educational attainment. Principal measures include pooled percentages of individuals in different racial and ethnic groups falling into specific income categories, along with corresponding standard errors indicating the precision of these estimates. Additionally, it offers jail incarceration rates and counts, broken down by race and gender, providing insights into criminal justice system involvement. The data also includes white, black, and hispanic population counts, and female and male-specific statistics, offering comprehensive views on social and economic conditions. Notably, the dataset incorporates statistical noise to protect individual privacy, with variance components estimated to account for both signal and noise contributions to the observed data.

| Target | Label | Rationale |
|---|---|---|
| atlas_county_outcomes:1 | incorrect | Explicit county and census-tract reporting scope. |
| atlas_county_outcomes:2 | incorrect | Describes percentages in income categories, not child household-income rank at parent p25. |
| atlas_county_outcomes:3 | supported | Explicit race and gender breakdowns. |
| atlas_county_outcomes:4 | partial | Incarceration is mentioned without April 1, 2010. |

## atlas_county_outcomes — codebook

The dataset provides detailed socioeconomic and incarceration metrics for U.S. counties, including predicted outcomes for children by state and county, broken down by race and gender. Key measures include household income ranks, incarceration rates, and population counts, with pooled and disaggregated data available. Estimates incorporate noise to protect privacy, and standard errors account for both sampling and added noise. Data spans 1978-1983 birth cohorts, focusing on parents at the 25th percentile of the national income distribution. Measures like jail incarceration rates and household income ranks are presented for pooled, black, hispanic, and white populations, along with specific genders. The dataset offers insights into how parental income affects children's outcomes, including incarceration and income levels, across different racial and gender groups.

| Target | Label | Rationale |
|---|---|---|
| atlas_county_outcomes:1 | supported | Explicit U.S. county metrics. |
| atlas_county_outcomes:2 | supported | Predicted child household-income ranks and parent national percentile 25 are linked. |
| atlas_county_outcomes:3 | supported | Explicit race and gender groupings. |
| atlas_county_outcomes:4 | partial | Incarceration is present without April 1, 2010. |

## atlas_county_outcomes — codebook_nosem

The dataset provides detailed socioeconomic outcomes for children across U.S. counties, stratified by race and gender. Key measures include predicted household income ranks, incarceration rates, and family characteristics like education levels and employment statuses. Data is presented for children born between 1978 and 1983, with household income ranked relative to the national distribution. Estimates incorporate noise to protect privacy, and standard errors account for both sampling and added noise. The dataset covers a wide range of outcomes, including employment, incarceration, and educational attainment, offering insights into how these factors vary by county, race, and gender. Notably, the noise added to protect privacy does not aggregate perfectly, and the variance components due to sampling error and noise are estimated to understand the reliability of the reported statistics.

| Target | Label | Rationale |
|---|---|---|
| atlas_county_outcomes:1 | supported | Explicit outcomes across U.S. counties. |
| atlas_county_outcomes:2 | partial | Child household-income rank is identified but the parent p25 condition is missing. |
| atlas_county_outcomes:3 | supported | Explicit race and gender. |
| atlas_county_outcomes:4 | partial | Incarceration is present without its April 1, 2010 reference date. |

## life_national_mortality — csv

This dataset contains mortality rate statistics aggregated by gender (gnd), age at death (age_at_d), year of death (yod), lag period (lag), household income (hh_inc), and count (count) of deaths. Mortality rates are measured as percentages (mortrate) and represent the number of deaths per 100,000 population. The data spans from 2001 to 2014, with each row representing a specific combination of these variables. Age ranges from 40 to 76 years old, and the lag periods range from 2 to 15 years. Household income varies widely, from $16.5 to over $1.4 million. The mean mortality rate is approximately 0.0061%, with a standard deviation of 0.0064%. The total count of deaths ranges from 5,606 to 21,762.

| Target | Label | Rationale |
|---|---|---|
| life_national_mortality:1 | supported | Explicitly calls the statistics aggregated and rows combinations of variables. |
| life_national_mortality:2 | incorrect | Says rows group by lag, household income and death count, omitting the household-income-percentile cell interpretation. |
| life_national_mortality:3 | incorrect | Calls count a count of deaths; it is the beginning-of-year population denominator. |
| life_national_mortality:4 | omitted | The target meaning is absent from this candidate. |

## life_national_mortality — paper

The dataset examines life expectancy and mortality rates across different income groups in the United States, focusing on individuals aged 40 to 76 years from 1999 to 2014. Key measures include mortality rates, life expectancy, and income percentile, with data disaggregated by gender, income quartile, and commuting zone. Mortality rates are estimated using Gompertz models up to age 76, with extrapolations beyond this age. Adjustments are made for racial and ethnic composition, and trends in life expectancy vary significantly across local areas, influenced by factors like health behaviors, access to healthcare, environmental factors, income inequality, and social cohesion. Notably, life expectancy was higher in the South for individuals in the bottom income quartile, though this gap narrowed over time.

| Target | Label | Rationale |
|---|---|---|
| life_national_mortality:1 | omitted | The target meaning is absent from this candidate. |
| life_national_mortality:2 | incorrect | Adds commuting-zone and income-quartile breakdowns to a national income-percentile mortality table. |
| life_national_mortality:3 | omitted | The target meaning is absent from this candidate. |
| life_national_mortality:4 | omitted | The target meaning is absent from this candidate. |

## life_national_mortality — codebook

The dataset reports US mortality rates by gender, age, year, and household income percentile, with income measured two years prior to the mortality rate for ages 40-63 and at age 61 for ages 64-76. Observations with fewer than three deaths have been adjusted to reflect three deaths. Mortality rates are estimated using a Gompertz model, fitting log-mortality rates as a linear function of age. The study finds increasing life expectancy across most income groups, with notable variations by commuting zone, influenced by health behaviors, access to healthcare, environmental factors, income inequality, and social cohesion. Notably, life expectancy was shorter in the South relative to national averages among those in the bottom income quartile, though within this group, life expectancy in the South was closer to national means.

| Target | Label | Rationale |
|---|---|---|
| life_national_mortality:1 | supported | Mortality rates by the explicit grouped attributes establish aggregate reporting. |
| life_national_mortality:2 | supported | Explicit gender, age, year and household-income-percentile grouping. |
| life_national_mortality:3 | omitted | The target meaning is absent from this candidate. |
| life_national_mortality:4 | supported | Both income-lag age regimes are correctly stated. |

## life_national_mortality — codebook_nosem

The dataset reports US mortality rates by gender, age, year, and household income percentile, with income measured two years prior to the mortality rate for ages 40-63 and at age 61 for ages 64-76, using a lag variable indicating the number of years between income measurement and mortality. Mortality rates are presented as percentages and are adjusted for racial and ethnic composition, with estimates constructed using maximum likelihood and binomial distributions. Key findings include increasing life expectancy across most income groups, particularly for higher income quartiles, while there is substantial variation in life expectancy across local areas, influenced by health behaviors, access to healthcare, environmental factors, income inequality, and social cohesion. Notably, life expectancy was shorter in the South relative to national averages among those in the bottom income quartile, though within this group, life expectancy in the South was closer to national means.

| Target | Label | Rationale |
|---|---|---|
| life_national_mortality:1 | supported | Reports mortality by aggregate grouping attributes. |
| life_national_mortality:2 | supported | Explicit gender, age, year and household-income-percentile grouping. |
| life_national_mortality:3 | omitted | The target meaning is absent from this candidate. |
| life_national_mortality:4 | supported | Both income-lag age regimes are stated. |

## life_national_mortality — codebook_code

The dataset presents national mortality rates by gender, age, year, and household income percentile, with observations spanning from 2001 to 2014. Mortality rates vary significantly by income percentile, with higher income generally correlating with longer life expectancy. For instance, men in the bottom 1% of the income distribution had an expected age of death of 72.7 years, while those in the top 1% had an expected age of 87.3 years, indicating a 14.6-year difference. Adjustments were made to control for racial and ethnic composition, and the data shows substantial variations in life expectancy across different income quartiles and commuting zones, ranging from about 4 years difference between the lowest and highest longevity in the bottom income quartile to more than 2 years loss in some areas during the 2000s.

| Target | Label | Rationale |
|---|---|---|
| life_national_mortality:1 | supported | National mortality rates are grouped by stated attributes. |
| life_national_mortality:2 | supported | Explicit gender, age, year and household-income-percentile grouping. |
| life_national_mortality:3 | omitted | The target meaning is absent from this candidate. |
| life_national_mortality:4 | omitted | The target meaning is absent from this candidate. |

## life_county_expectancy — csv

This dataset provides detailed life expectancy measurements across various counties within different states, including aggregated and race-adjusted figures for each quarter of the year, along with standard deviations and counts of observations. Key measures like life expectancy at birth (LE) are presented both unadjusted and adjusted for racial factors, offering insights into health disparities. Data spans multiple years, with county-level population estimates from 2000 serving as denominators. Notably, the dataset includes standard errors (SDs) for these measures, providing a sense of precision in the reported statistics. Counties are grouped by Census regions, allowing for comparisons between urban and rural areas.

| Target | Label | Rationale |
|---|---|---|
| life_county_expectancy:1 | supported | Explicit county-level measurements within states. |
| life_county_expectancy:2 | incorrect | Explicitly says each quarter of the year. |
| life_county_expectancy:3 | supported | Explicitly distinguishes unadjusted and race-adjusted figures. |
| life_county_expectancy:4 | incorrect | Claims standard deviations as well as standard errors (SDs), contradicting the SE-only uncertainty fields. |

## life_county_expectancy — paper

This dataset provides comprehensive life expectancy measurements across various U.S. counties and commuting zones, stratified by gender and income quartiles, from 1999 to 2014. Key variables include aggregated and race-adjusted life expectancy scores (LE_agg_qX_F, LE_raceadj_qX_F) for females and males, along with standard deviations (SD) and counts (COUNT) of individuals in different income categories. Notably, life expectancy varies significantly across geographical areas, with substantial differences observed between the lowest and highest quintiles in some regions. For instance, in the bottom income quartile, life expectancy differed by about 4 years for women and 5 years for men between the lowest and highest longevity commuting zones (P < .001 for both sexes). The study reveals that while higher incomes are associated with longer life expectancy, the relationship varies substantially across areas, influenced by local labor market conditions, health behaviors, and social cohesion.

| Target | Label | Rationale |
|---|---|---|
| life_county_expectancy:1 | incorrect | Explicit county and commuting-zone reporting scope. |
| life_county_expectancy:2 | supported | Explicit income quartiles. |
| life_county_expectancy:3 | partial | Aggregated and race-adjusted families are named, but aggregated is not explained as unadjusted. |
| life_county_expectancy:4 | incorrect | Explicitly calls the uncertainty fields standard deviations. |

## life_county_expectancy — codebook

The dataset provides comprehensive life expectancy estimates for men and women, stratified by income quartiles, across various geographical areas in the United States. It includes detailed metrics such as aggregated and race-adjusted life expectancy points, standard errors, counts of individuals, and socio-economic correlates. Key insights reveal that higher incomes are consistently linked with longer life expectancy, with notable variations across different regions and income levels. Notably, the study finds that life expectancy gaps widened over the period 2001-2014, particularly for the top and bottom income quintiles, suggesting that socioeconomic disparities in longevity are substantial and evolving over time.

| Target | Label | Rationale |
|---|---|---|
| life_county_expectancy:1 | omitted | The target meaning is absent from this candidate. |
| life_county_expectancy:2 | supported | Explicit income quartiles. |
| life_county_expectancy:3 | partial | Aggregated and race-adjusted families are named without defining the unadjusted family. |
| life_county_expectancy:4 | supported | Explicitly says standard errors. |

## life_county_expectancy — codebook_nosem

The dataset provides comprehensive life expectancy estimates for men and women across various income quartiles, stratified by county and commuting zone in the United States from 1999 to 2014. Key measures include race-adjusted and unadjusted life expectancy points and standard errors, along with counts of individuals by income quartile. Notably, life expectancy varies substantially across local areas, with substantial gaps between the lowest and highest quartiles in some regions. Trends show that while life expectancy increased nationally, these improvements were unevenly distributed, with some areas experiencing declines. Factors associated with higher life expectancy for low-income individuals included living in areas with higher education levels, higher incomes, and greater government spending. These findings underscore the importance of local policy responses aimed at reducing health disparities and improving outcomes for disadvantaged populations.

| Target | Label | Rationale |
|---|---|---|
| life_county_expectancy:1 | incorrect | Explicitly stratified by county and commuting zone rather than county rows with CZ metadata. |
| life_county_expectancy:2 | supported | Explicit income quartiles. |
| life_county_expectancy:3 | supported | Explicit race-adjusted and unadjusted estimates. |
| life_county_expectancy:4 | supported | Explicit standard errors. |

## life_county_expectancy — codebook_code

This dataset provides detailed life expectancy estimates for men and women across various income quartiles, stratified by county and commuting zone in the United States from 1999 to 2014. Key metrics include race-adjusted and unadjusted life expectancy points and standard errors, along with demographic and socioeconomic characteristics like county population and commuting zone size. The data reveals substantial variations in life expectancy across different income groups and geographical areas, with some regions experiencing significant gains or losses in life expectancy over the period studied. Notably, life expectancy for individuals in the bottom income quartile increased by about 15 years for men and 10 years for women between 2001 and 2014, while the gap widened between the top and bottom income groups. These findings highlight the importance of local area characteristics and health behaviors in shaping longevity disparities.

| Target | Label | Rationale |
|---|---|---|
| life_county_expectancy:1 | incorrect | Explicit county and commuting-zone stratification rather than the county reporting unit. |
| life_county_expectancy:2 | supported | Explicit income quartiles. |
| life_county_expectancy:3 | supported | Explicit race-adjusted and unadjusted estimates. |
| life_county_expectancy:4 | supported | Explicit standard errors. |

## race_national_statistics — csv

This dataset comprises 100 rows and 69 columns detailing various demographic and socioeconomic metrics across different racial groups in the United States. Key measures include counts and densities of specific racial demographics, such as American Indians and Alaska Natives (AAN), Asians, Blacks, Hispanics, and Whites, alongside family formation and educational attainment indicators. For instance, 'kfr_black_pooled' represents the proportion of Black individuals married, while 'kid_pos_hours_black_female' indicates the number of positive working hours per week for Black female children. Measures like 'density_black_pooled' offer insights into the concentration of Black populations within regions, and 'kir_black_pooled' reflects the average wage rank among Black individuals. Overall, these statistics provide a comprehensive view of racial disparities and socio-economic conditions across different demographic groups.

| Target | Label | Rationale |
|---|---|---|
| race_national_statistics:1 | omitted | The target meaning is absent from this candidate. |
| race_national_statistics:2 | omitted | The target meaning is absent from this candidate. |
| race_national_statistics:3 | supported | Race categories and gender-specific Black female estimates are explicitly mentioned. |
| race_national_statistics:4 | incorrect | Misdefines kfr_black_pooled as proportion married, rather than mean child household-income rank. |

## race_national_statistics — paper

This dataset provides detailed statistics on various demographic and socioeconomic indicators for children and parents, segmented by race and gender. Key measures include population density, home ownership rates, median rent, and home values, alongside educational attainment, incarceration rates, and income rankings. The data also captures child welfare metrics like college attendance, employment hours, and wage ranks, while examining racial disparities in upward mobility and family wealth. Notably, the analysis reveals significant racial gaps in income and educational attainment, particularly for black males, with stark contrasts across different regions. These findings underscore the need for targeted interventions to mitigate racial disparities in socio-economic outcomes.

| Target | Label | Rationale |
|---|---|---|
| race_national_statistics:1 | omitted | The target meaning is absent from this candidate. |
| race_national_statistics:2 | omitted | The target meaning is absent from this candidate. |
| race_national_statistics:3 | supported | Explicit race and gender segmentation. |
| race_national_statistics:4 | partial | Mentions income rankings but does not define mean child household-income ranks. |

## race_national_statistics — codebook

The dataset comprises 100 rows and 69 columns detailing national statistics by parent income percentile, gender, and race, including counts, densities, and family income ranks for various child outcomes like college attendance, employment, incarceration, and wage ranks. Key metrics like kfr_pooled, kfr_black_female, and kid_hours_black_male represent mean child family income ranks, while kir_black_female and kid_wage_rank_white_male indicate mean child individual income ranks by gender and race. Counts are aggregated by race and rounded to the nearest 100, with densities expressed as percentages. Values are rounded to four significant digits for confidentiality. The sample includes 21.3 million children, predominantly white (67%), with Hispanic children accounting for 13%, Asian for 3%, and American Indian for 0.8%.

| Target | Label | Rationale |
|---|---|---|
| race_national_statistics:1 | partial | Mentions parent-income-percentile stratification but does not establish one row per parent percentile. |
| race_national_statistics:2 | omitted | The target meaning is absent from this candidate. |
| race_national_statistics:3 | supported | Explicit gender and race groupings. |
| race_national_statistics:4 | supported | Correctly defines kfr family-income ranks; the erroneous kid_hours mapping is tracked separately. |

## race_national_statistics — codebook_nosem

The dataset provides detailed statistics on various socioeconomic indicators for children born between 1978 and 1983, stratified by parent income percentile, race, and gender. Key measures include child family income rank (kfr), college attendance rates (kid_college), employment status (kid_pos_hours), incarceration rates (kid_jail), and wage ranks (kid_wage_rank). Data is presented for five racial categories—American Indian and Alaska Native (AIAN), Asian, Black, Hispanic, and White—and aggregated into pooled totals. Statistics are reported for both genders and across different racial groups, offering insights into disparities in educational attainment, labor force participation, and economic outcomes. The data is derived from linking tax records to census data, ensuring a robust sample of nearly 21 million children, with a focus on maintaining confidentiality through suppression of small cell counts and rounding.

| Target | Label | Rationale |
|---|---|---|
| race_national_statistics:1 | partial | Parent-income-percentile stratification is mentioned without exact row grain. |
| race_national_statistics:2 | supported | Explicit 1978–1983 birth cohorts. |
| race_national_statistics:3 | supported | Explicit race and gender groupings. |
| race_national_statistics:4 | supported | Explicit child family-income rank (kfr). |

## race_national_statistics — codebook_code

The dataset provides detailed statistics on various child outcomes by parent income percentile, gender, and race, including household income rank (kfr_pooled), college attendance (kid_college_*), employment hours (kid_hours_*), incarceration rates (kid_jail_*), marital status (kid_married_*), educational attainment (kid_no_hs_*), and wage ranks (kid_wage_rank_*). Key measures like child family income rank (kfr_*), individual income rank (kir_*), and spouse income rank (spouse_rank_) are also presented. Data spans multiple racial categories—Asian, Black, Hispanic, American Indian and Alaska Native, and White—and includes both native-born and foreign-born mothers. Statistics are stratified by gender and show significant racial disparities in outcomes, particularly in household income rank and individual income rank, indicating persistent economic disadvantages for minority children despite higher parental income.

| Target | Label | Rationale |
|---|---|---|
| race_national_statistics:1 | partial | Parent-percentile stratification is stated without one-row-per-percentile grain. |
| race_national_statistics:2 | omitted | The target meaning is absent from this candidate. |
| race_national_statistics:3 | supported | Explicit race and gender. |
| race_national_statistics:4 | supported | Explicit child household/family and individual income ranks. |

## race_cz_income — csv

This dataset profiles 741 commuting zones (cz) across the United States, detailing their 2000 population demographics including racial composition (black, Hispanic, white), and socioeconomic indicators such as pooled percentiles (kfr_pooled_p25, kfr_black_pooled_p25, kfr_white_pooled_p25) and individual gender-specific income ratios (kir_black_female_p25, kir_black_female_p75, etc.). Key measures include black and white population percentages (cz_pop_black2000, cz_pop_hisp2000, cz_pop_white2000), with some data points missing due to varying percentages of null entries. Population figures range widely from 11,930 to 1,639,340 inhabitants, while income metrics span from 28.98% to 62.37%, indicating significant disparities in economic status among these urban areas.

| Target | Label | Rationale |
|---|---|---|
| race_cz_income:1 | supported | Explicitly profiles commuting zones. |
| race_cz_income:2 | incorrect | Calls individual income ranks ratios and does not define the household-income rank. |
| race_cz_income:3 | omitted | The target meaning is absent from this candidate. |
| race_cz_income:4 | incorrect | Explicitly calls the race-specific population count fields population percentages. |

## race_cz_income — paper

This dataset profiles census tracts (CZs) across the United States, detailing demographic and socioeconomic indicators. Key metrics include population counts by race and Hispanic origin, along with pooled percentile income rankings and specific racial breakdowns for black and white populations. Measures like kfr_pooled_p25 represent overall income distribution, while kir_black_female_p25 and kir_black_male_p25 focus on black males and females respectively. Data spans multiple years, capturing changes in population composition and economic status. The dataset aims to understand how neighborhood characteristics influence intergenerational income disparities, particularly between black and white populations, through detailed analysis of children's outcomes and parent-child income relationships.

| Target | Label | Rationale |
|---|---|---|
| race_cz_income:1 | incorrect | Expands CZ as census tracts. |
| race_cz_income:2 | partial | Mentions income rankings without child household versus individual rank definitions. |
| race_cz_income:3 | omitted | The target meaning is absent from this candidate. |
| race_cz_income:4 | partial | Population counts are stated but not the 2000 Census date. |

## race_cz_income — codebook

The dataset profiles commuting zones (CZs) in the United States, detailing demographic and economic indicators for children born between 1978 and 1983. Key measures include the mean household income ranks (kfr_pooled_p25) and individual income ranks (kir_[race]_[gender]_p[pctile]) of children by race and parent income level, stratified by 25th and 75th percentile income categories. Data elements like cz_pop2000, cz_pop_black2000, cz_pop_hisp2000, and cz_pop_white2000 represent the 2000 Census population counts for each CZ by race. The dataset provides insights into intergenerational mobility patterns, focusing on racial disparities in income outcomes, while accounting for varying population sizes and ensuring confidentiality through aggregation and anonymization techniques.

| Target | Label | Rationale |
|---|---|---|
| race_cz_income:1 | supported | Explicit commuting zones. |
| race_cz_income:2 | supported | Explicit mean child household and individual income ranks. |
| race_cz_income:3 | supported | Links parent income level with 25th/75th percentile categories. |
| race_cz_income:4 | supported | Explicit 2000 Census population counts. |

## race_cz_income — codebook_nosem

The dataset "race_cz_income" provides commuting zone (CZ) level statistics on intergenerational income mobility by race and parent income level, covering the 1978-1983 birth cohorts. Key measures include mean child household and individual income ranks in CZs, stratified by race and parent income percentile. Data covers CZ population counts by race, pooled and by race/ethnicity, derived from 2000 decennial Census. The mean income ranks are calculated for children of below-median-income and above-median-income parents, pooled across genders, at the 25th and 75th percentiles of the national income distribution. These statistics are grouped into 100 bins to protect confidentiality, with CZs reported by the midpoint of their bin. The dataset aims to understand how CZ-level factors influence intergenerational mobility among children of different racial backgrounds, offering insights into potential racial disparities in income outcomes.

| Target | Label | Rationale |
|---|---|---|
| race_cz_income:1 | supported | Explicit CZ-level statistics. |
| race_cz_income:2 | supported | Explicit mean child household and individual income ranks. |
| race_cz_income:3 | supported | Explicit parents at 25th/75th percentiles of national income distribution. |
| race_cz_income:4 | supported | Explicit population counts from 2000 decennial Census. |

## race_cz_income — codebook_code

The dataset profiles commuting zones (CZs) in the United States, detailing their populations and intergenerational income mobility metrics for children born between 1978 and 1983. Key measures include the mean income ranks of children by race and gender, pooled across CZs, at the 25th and 75th percentiles of the national income distribution. Data is sourced from the 2000 decennial Census and the 2015 American Community Survey (ACS), covering CZ populations and racial demographics. The analysis focuses on the impact of CZ characteristics on intergenerational mobility, distinguishing between black and white children, and examining how mobility rates vary by race and gender. This dataset provides insights into how neighborhood environments influence child outcomes, contributing to a deeper understanding of racial disparities in intergenerational income mobility.

| Target | Label | Rationale |
|---|---|---|
| race_cz_income:1 | supported | Explicitly profiles commuting zones. |
| race_cz_income:2 | incorrect | Says child mean income ranks are pooled across CZs instead of the released CZ-specific household/individual statistics. |
| race_cz_income:3 | ambiguous | Gives 25th/75th percentiles without identifying them as parent income, leaving the conditioning unresolved. |
| race_cz_income:4 | partial | Mentions 2000 Census populations, but not clearly the count interpretation; it also adds an unsupported ACS source. |

## college_access_mobility — csv

This dataset profiles 2202 educational institutions across the United States, detailing median family income (par_median), median student income (k_median), quartile values (par_q1, kq5_cond_parq1), top percentile income (par_top1pc, ktop1pc_cond_parq1), mobility ratios (mr_kq5_pq1, mr_ktop1_pq1), trend indicators (trend_parq1, trend_bottom40), and count statistics (count) for each institution. Key measures include median family income (par_median) and median student income (k_median), both expressed as integers, with means of 77695.5 and 36904.1 respectively, and standard deviations of 28456.8 and 12843.5. The dataset also captures conditional quartile values (kq5_cond_parq1) and top percentile income (ktop1pc_cond_parq1) at a finer resolution, indicating how these metrics vary within specific quartiles. Trends (trend_parq1, trend_bottom40) are provided for each institution, showing changes over time, with mean values of -0.164648 and -0.853922 respectively, and standard deviations of 4.58624 and 7.26625. Institution counts (count) range from 50 to 955065, reflecting the diversity in the number of institutions represented.

| Target | Label | Rationale |
|---|---|---|
| college_access_mobility:1 | supported | Explicit institutional entries. |
| college_access_mobility:2 | incorrect | Calls par_q1 quartile values. |
| college_access_mobility:3 | omitted | The target meaning is absent from this candidate. |
| college_access_mobility:4 | partial | Names median family income but not per-household five-year average versus across-student median. |

## college_access_mobility — paper

This dataset profiles college access and mobility, detailing characteristics like parent and child median income, quartile rankings, and conditional probabilities for students from lower-income backgrounds reaching top earnings quintiles. Key measures include par_q1, kq5_cond_parq1, and ktop1pc_cond_parq1, capturing fractions of low-income parents whose children achieve certain earnings outcomes. Data spans multiple states, showing disparities in college access and outcomes, particularly highlighting the underrepresentation of middle-income students at elite institutions compared to those from higher or lower socioeconomic backgrounds. Trends and adjustments are noted, offering insights into how college environments influence economic mobility, though specific policy implications are not detailed.

| Target | Label | Rationale |
|---|---|---|
| college_access_mobility:1 | supported | Explicit college access/mobility profile. |
| college_access_mobility:2 | incorrect | Describes quartile rankings instead of bottom-parent quintile. |
| college_access_mobility:3 | partial | Describes conditional upward mobility for lower-income students, but not joint mobility among all students or its denominator. |
| college_access_mobility:4 | partial | Mentions parent median income without the two-stage average/median construction. |

## college_access_mobility — codebook

The dataset profiles college access and mobility rates by examining parents' and children's income distributions. Key measures include median parent household income, median child earnings, and fractions in the bottom and top income quintiles. The primary focus is on mobility rates, such as the percentage of children whose parents were in the bottom income quintile but reached the top quintile. Data is sourced from tax and administrative records, covering the 1980 to 1982 birth cohorts, and adjusted for inflation. Reports are organized by college, showing differences in mobility rates and income distributions between parents and children. These metrics help understand socioeconomic mobility and income segregation across different colleges, providing insights into how college attendance affects income trajectories.

| Target | Label | Rationale |
|---|---|---|
| college_access_mobility:1 | supported | Explicitly says reports are organized by college. |
| college_access_mobility:2 | supported | Explicit parents in the bottom income quintile. |
| college_access_mobility:3 | partial | Describes the bottom-parent/top-child joint event but not the all-student denominator versus conditional success. |
| college_access_mobility:4 | partial | Parent household-income median is mentioned, but the per-household five-year average is absent. |

## college_access_mobility — codebook_nosem

The dataset profiles college access and mobility rates by examining parental and child income distributions for students who attended college between ages 19 and 22 in the early 2000s. Key measures include median parent household income, median child earnings, fractions in the bottom and top income quintiles, and mobility rates—percentages of children whose parents were in the bottom quintile but reached the top quintile. Data are sourced from tax and administrative records, adjusted for inflation, and grouped by commuting zones. Estimates are provided for changes in parental income distribution between 1980 and 1991 cohorts, and mobility rates are conditional on parents being in the bottom income quintile. The dataset aims to understand how college attendance affects income mobility, particularly for low-income students, while accounting for differences in college selectivity and student characteristics.

| Target | Label | Rationale |
|---|---|---|
| college_access_mobility:1 | incorrect | Says data are grouped by commuting zones, not colleges. |
| college_access_mobility:2 | supported | Explicit parents in the bottom income quintile. |
| college_access_mobility:3 | incorrect | Calls mobility rates conditional on bottom-quintile parents, conflating joint mobility with conditional success. |
| college_access_mobility:4 | partial | Parent household-income median is mentioned without the two-stage construction. |

## college_characteristics — csv

This dataset provides comprehensive characteristics of various educational institutions across the United States, including identifiers like super_opeid and name, spatial data such as region, state, fips, and zip codes, and educational metrics like enrollment numbers, sticker prices, graduation rates, faculty salaries, and student demographics. Key measures include per capita expenditure on instruction (both 2000 and 2013), average faculty salary (2013 and 2001), SAT scores (2013 and 2001), and endowments (2000). It also captures institutional attributes like tier level, type (four-year public, two-year public, etc.), and whether they are for-profit or not-for-profit. Notably, it offers detailed breakdowns by race and ethnicity, allowing for insights into diversity within these institutions. Data spans from 2000 to 2013, providing a decade-long view of educational trends and characteristics.

| Target | Label | Rationale |
|---|---|---|
| college_characteristics:1 | supported | Explicit college/institution reporting unit. |
| college_characteristics:2 | partial | Per-student instructional expenditure is identified, but the total-expenditure family is not distinguished. |
| college_characteristics:3 | omitted | The target meaning is absent from this candidate. |
| college_characteristics:4 | partial | Graduation rates are named without the 150%-of-normal-time definition. |

## college_characteristics — paper

This dataset contains detailed characteristics of educational institutions including super_opeid identifiers, names, regions, states, and demographic data like racial and ethnic composition. Key metrics include instructional expenditures per student, endowments, sticker prices, and graduation rates. Data spans from 2000 to 2013, covering enrollment numbers and financial metrics. Institution types are categorized into public and private, for-profit, and selective or non-selective. Geographic details like zip codes and county fips codes are provided, along with measures of college tier and prestige. The dataset supports analysis of institutional performance, financial health, and student demographics, offering insights into higher education trends and outcomes.

| Target | Label | Rationale |
|---|---|---|
| college_characteristics:1 | supported | Explicit college/institution reporting unit. |
| college_characteristics:2 | partial | Per-student instructional expenditure is identified, but the total-expenditure family is not distinguished. |
| college_characteristics:3 | omitted | The target meaning is absent from this candidate. |
| college_characteristics:4 | partial | Graduation rates are named without the 150%-of-normal-time definition. |

## college_characteristics — codebook

The dataset profiles college characteristics including identifiers like super_opeid and name, spatial identifiers such as fips and zip, and educational classifications like tier and type. Key metrics cover instructional expenditures per student, enrollment numbers, sticker prices, graduation rates, faculty salaries, SAT scores, and endowments. Data spans years 2000 and 2013, providing insights into institutional selectivity, financial resources, and student demographics. This comprehensive collection supports analyses on college effectiveness, financial health, and student diversity across varying levels of education.

| Target | Label | Rationale |
|---|---|---|
| college_characteristics:1 | supported | Explicit college/institution reporting unit. |
| college_characteristics:2 | partial | Per-student instructional expenditure is identified, but the total-expenditure family is not distinguished. |
| college_characteristics:3 | omitted | The target meaning is absent from this candidate. |
| college_characteristics:4 | partial | Graduation rates are named without the 150%-of-normal-time definition. |

## college_characteristics — codebook_nosem

The dataset profiles college characteristics including super_opeid identifiers, names, regions, states, and FIPS codes, along with detailed financial metrics like instructional expenditures per student, sticker prices, and endowments, alongside demographic data such as racial and ethnic composition and major distribution. Key measures include instructional expenditures per student, sticker prices, endowment per student, and graduation rates, capturing institutional selectivity and type, public/private status, and enrollment trends from 2000 to 2013. Data is sourced from IPEDS and College Scorecard databases, providing insights into educational attainment, financial costs, and student demographics across diverse institutions.

| Target | Label | Rationale |
|---|---|---|
| college_characteristics:1 | supported | Explicit college/institution reporting unit. |
| college_characteristics:2 | partial | Per-student instructional expenditure is identified, but the total-expenditure family is not distinguished. |
| college_characteristics:3 | omitted | The target meaning is absent from this candidate. |
| college_characteristics:4 | partial | Graduation rates are named without the 150%-of-normal-time definition. |

