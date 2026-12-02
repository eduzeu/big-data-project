# Evidence checklist: life_county_expectancy

Status: draft_requires_independent_review

These states reflect the reviewed packet, not exhaustive documentation coverage.

- row_unit: reviewed_evidence_available; facts: life_county_expectancy:1
- population: not_established_in_packet; facts: 
- time: reviewed_evidence_available; facts: life_county_expectancy:2
- measures: reviewed_evidence_available; facts: life_county_expectancy:2, life_county_expectancy:3
- units: not_established_in_packet; facts: 
- denominator: not_established_in_packet; facts: 
- conditioning: reviewed_evidence_available; facts: life_county_expectancy:2, life_county_expectancy:4
- uncertainty: reviewed_evidence_available; facts: life_county_expectancy:4

## Edit trace

- keep: This dataset contains demographic and spatial information across various counties in the United States, with a total of 1,559 rows and 49 columns.
- remove_from_draft: It includes key variables such as county names, populations from the year 2000, and life expectancy metrics for both females and males across four quarters.
- remove_from_draft: The dataset also features unique identifiers for states and cities, allowing for detailed geographic analysis.
- remove_from_draft: Each column represents specific types of data, including population counts and life expectancy measures, which are essential for demographic studies and public health assessments.
- remove_from_draft: Overall, this dataset serves as a valuable resource for researchers and policymakers.
- add_reviewed_fact: Each row represents a county of residence; CZ and state fields supply geographic identifiers for that county.
- add_reviewed_fact: Life expectancy is measured at age 40 for women and men in each quartile of the national income distribution.
- add_reviewed_fact: le_raceadj_* contains race-adjusted estimates; le_agg_* contains unadjusted estimates.
- add_reviewed_fact: sd_le_* fields are standard errors of those life-expectancy estimates, with separate fields for income quartile, gender and adjustment status.
