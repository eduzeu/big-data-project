# Local prototype outputs and review

Codex source-based semantic review after generation. The same assistant developed the rules and assessed the results; no independent/blind rater. Evidence copying is assessed separately from contextual support. Baseline column-name lists do not count as semantic definitions.

## v1 — credit_county

### Schema-only comparator

This dataset contains 58,940 rows and 6 columns. Columns include par_state, par_county, kid_race, par_pctile, shrunk_xkid_vscore2020, county_name.

### Frozen prototype output

This dataset contains 58,940 rows and 6 columns.

Each row in these datasets represents a unique combination of county (or commuting zone), child race, and parental income percentile.

### Target review

| Target | Result | Reason |
| --- | --- | --- |
| County × child race × parental income percentile cells, not one row per county alone. | partial | E1 names the joint geography/race/parent-percentile structure but does not resolve county versus CZ. |
| shrunk_xkid_vscore2020 is average Vantage 4.0 Score in 2020. | omitted | No Vantage score definition. |
| Children born in 1978–1985; outcomes measured in 2020. | omitted | No birth cohorts or outcome year. |
| Parental national income percentiles 25, 50, 75; -9 denotes average. | omitted | No percentile values or -9 code explanation. |

### Excerpt support

| Excerpt | Result | Reason |
| --- | --- | --- |
| E1 | ambiguous | Correct shared-codebook sentence leaves the county/CZ alternative unresolved for this file. |

## v1 — student_loan_cz

### Schema-only comparator

This dataset contains 15,712 rows and 5 columns. Columns include par_cz, kid_race, par_pctile, shrunk_xkid_stubalance2020, cz_name.

### Frozen prototype output

This dataset contains 15,712 rows and 5 columns.

Each row in these datasets represents a unique combination of county (or commuting zone), child race, and parental income percentile.

### Target review

| Target | Result | Reason |
| --- | --- | --- |
| Commuting zone × child race × parental income percentile cells. | partial | E1 names the joint grouping but leaves county versus CZ unresolved. |
| shrunk_xkid_stubalance2020 is average student loan balance in 2020. | omitted | No student-loan measure definition. |
| Children born in 1978–1985; outcomes measured in 2020. | omitted | No birth cohorts or measurement year. |
| Parental national income percentiles 25, 50, 75; -9 denotes average. | omitted | No percentile values or average-code definition. |

### Excerpt support

| Excerpt | Result | Reason |
| --- | --- | --- |
| E1 | ambiguous | Shared-codebook row grouping is not specialized to this CZ file. |

## v1 — selective_colleges

### Schema-only comparator

This dataset contains 1,946 rows and 81 columns. Columns include super_opeid, name, par_income_bin, par_income_lab, attend, stderr_attend, attend_level, attend_sat, stderr_attend_sat, attend_level_sat, rel_apply, stderr_rel_apply.

### Frozen prototype output

This dataset contains 1,946 rows and 81 columns.

stderr_[variable]: Standard error for a given variable described above.

This table reports our pipeline analysis numbers by college and parental income bin for students in the US who took the SAT or ACT in 2011, 2013, or 2015 which we can link to parent incomes.

rel_att_cond_app: Calculated as the ratio of rel_attend to rel_apply.

rel_[variable]_instate_sat: score for in-state (out-of-state) students. Only

We calculate each of these six statistics and then add noise; we then calculate the attendance conditional on application rate as the ratio of the post-privacy attendance rate to the post-privacy application rate.

flagship: Indicator for public flagship universities (defined using the College Board Annual Survey of Colleges, 2016)

### Target review

| Target | Result | Reason |
| --- | --- | --- |
| College × parental-income-bin observations. | supported | E2 states college and parental-income-bin grouping. |
| U.S. SAT/ACT takers in 2011, 2013 or 2015 who can be linked to parental income. | supported | E2 states the U.S. SAT/ACT sample, years and parent linkage. |
| rel_att_cond_app is rel_attend divided by rel_apply. | supported | E3 gives the exact relative attendance/application ratio. |
| stderr_[variable] denotes standard error, not standard deviation. | supported | E1 defines the stderr family as standard error. |

### Excerpt support

| Excerpt | Result | Reason |
| --- | --- | --- |
| E1 | supported | Definition or contextual statement applies to this released table. |
| E2 | supported | Definition or contextual statement applies to this released table. |
| E3 | supported | Definition or contextual statement applies to this released table. |
| E4 | unsupported | Truncated phrase ends with Only and lacks the full test-score-band definition. |
| E5 | supported | Definition or contextual statement applies to this released table. |
| E6 | supported | Definition or contextual statement applies to this released table. |

## v1 — gender_childhood_cz

### Schema-only comparator

This dataset contains 742 rows and 130 columns. Columns include cz, czname, stateabbrv, state_id, w2_or_sc_nz_30_q1_f, w2_or_sc_nz_30_q1_m, w2_or_sc_nz_30_q2_f, w2_or_sc_nz_30_q2_m, w2_or_sc_nz_30_q3_f, w2_or_sc_nz_30_q3_m, w2_or_sc_nz_30_q4_f, w2_or_sc_nz_30_q4_m.

### Frozen prototype output

This dataset contains 742 rows and 130 columns.

This table reports measures of employment rates, by commuting zone (CZ) of childhood, at age 30 for children whose parents are "permanent residents" (the parents did not leave the CZ for the duration of the sample window) sorted by child's gender and parent's income quintile.

e_rank_b_kir26_[gender]_p25: Hendren (2015) for precise definition. Causal effect of each year spent in the CZ on percentile in the national individual income income distribution at age 26, given child is of gender [gender] with parents at p25. See Chetty

pop2000: CZ population in 2000 census Outcome for kids of gender [gender] with parents in income quintile [quintile] and with

Bj_p25_czkir26_[gender]_cc2: and Hendren (2015) for precise definition.

### Target review

| Target | Result | Reason |
| --- | --- | --- |
| Employment by childhood CZ at age 30, for children of parents who remain in the CZ throughout the sample window. | supported | E1 explains childhood CZ, age 30 and permanent-resident parents. |
| Employment outcomes separated by child gender and parental income quintile. | supported | E1 specifies gender and parental-income quintile. |
| w2_pos_30 indicates positive W-2 earnings and is the preferred baseline employment measure. | omitted | No positive-W-2 employment definition. |
| [outcome]_var_* is the variance of the estimator, equal to squared standard error. | omitted | No definition of outcome estimator variance as squared standard error. |

### Excerpt support

| Excerpt | Result | Reason |
| --- | --- | --- |
| E1 | supported | Complete introductory description applies to this table. |
| E2 | contradicted | The parser attaches the neighboring causal-effect definition to e_rank_b_kir26, which is an expected income-rank level. |
| E3 | contradicted | The parser appends the neighboring child-outcome definition to pop2000, a CZ population count. |
| E4 | unsupported | Bibliographic fragment supplies no definition of the causal-effect field. |

## v2 — hope_vi_candidates

### Schema-only comparator

This dataset contains 1,333 rows and 11 columns. Columns include tract_code_2010, tract_code_2020, lat, lon, city, state, msa_name, opportunity_gap, upward_mobility, poverty_rate_2020, median_household_income_2020.

### Frozen prototype output

This dataset contains 1,333 rows and 11 columns.

There is one row per Census tract.

This dataset contains 1,333 low-income, low -opportunity Census tracts that are surrounded by higher-opportunity neighborhoods and therefore candidates for connection-based revitalization.

### Target review

| Target | Result | Reason |
| --- | --- | --- |
| One row per Census tract, identified by 2010 tract FIPS. | partial | E1 establishes one row per tract, but omits the target's 2010 FIPS identifier definition. |
| Low-income, low-opportunity tracts surrounded by higher-opportunity neighborhoods are candidate connection-based revitalization sites. | supported | E2 states the low-income/low-opportunity selection and higher-opportunity neighbors. |
| poverty_rate_2020 is ACS poverty rate for 2019–2023, in percent, despite the 2020 suffix. | omitted | No ACS 2019–2023 period or percentage-unit definition. |
| upward_mobility is household income rank at parent percentile 25 from Opportunity Atlas. | omitted | No household-rank-at-parent-p25 definition. |

### Excerpt support

| Excerpt | Result | Reason |
| --- | --- | --- |
| E1 | supported | The source states one row per Census tract. |
| E2 | supported | The selected sample description and 1,333-tract count match the codebook and observed CSV. |

## v2 — changing_opportunity_national

### Schema-only comparator

This dataset contains 15 rows and 553 columns. Columns include cohort, kfr_aian_female_p1, kfr_asian_female_p1, kfr_black_female_p1, kfr_hisp_female_p1, kfr_pooled_female_p1, kfr_white_female_p1, kfr_aian_male_p1, kfr_asian_male_p1, kfr_black_male_p1, kfr_hisp_male_p1, kfr_pooled_male_p1.

### Frozen prototype output

This dataset contains 15 rows and 553 columns.

This table reports outcomes for children born between 1978 and 1992 at the national level by race, gender, and parent percentile.

There is exactly one row per birth cohort.

We provide predictions of outcomes at the 1st, 25th, 50th, 75th, and 100th percentile of the parent national income distribution by race and gender for all birth cohorts between 1978 and 1992.

### Target review

| Target | Result | Reason |
| --- | --- | --- |
| One row per birth cohort, covering 1978–1992. | supported | E1 and E2 establish one row per birth cohort and the 1978–1992 range. |
| National outcomes by race and gender at parent income percentiles 1, 25, 50, 75 and 100. | supported | E1 and E3 state national race/gender predictions at all five parent percentiles. |
| kfr and kir are household and individual income percentile ranks measured at child age 27. | omitted | No explanation of household versus individual income ranks or age 27. |
| emp is the fraction of children employed at age 27. | omitted | No definition of child employment measured at age 27. |

### Excerpt support

| Excerpt | Result | Reason |
| --- | --- | --- |
| E1 | supported | Complete first-page context is applicable to this table. |
| E2 | supported | Complete first-page context is applicable to this table. |
| E3 | supported | Complete first-page context is applicable to this table. |

