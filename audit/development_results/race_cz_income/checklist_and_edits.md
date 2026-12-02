# Evidence checklist: race_cz_income

Status: draft_requires_independent_review

These states reflect the reviewed packet, not exhaustive documentation coverage.

- row_unit: reviewed_evidence_available; facts: race_cz_income:1
- population: reviewed_evidence_available; facts: race_cz_income:3
- time: reviewed_evidence_available; facts: race_cz_income:3, race_cz_income:4
- measures: reviewed_evidence_available; facts: race_cz_income:2, race_cz_income:4
- units: reviewed_evidence_available; facts: race_cz_income:2
- denominator: not_established_in_packet; facts: 
- conditioning: reviewed_evidence_available; facts: race_cz_income:3
- uncertainty: not_established_in_packet; facts: 

## Edit trace

- remove_from_draft: This dataset contains demographic information from various cities, focusing on population statistics from the year 2000.
- remove_from_draft: It includes total population figures as well as breakdowns by race, specifically Black, Hispanic, and White populations.
- remove_from_draft: The dataset features 741 rows and 21 columns, with key metrics such as the mean population and specific population percentages for different racial groups.
- remove_from_draft: Each city is represented by its name and a unique identifier.
- remove_from_draft: The data is primarily used for demographic measurement and analysis, providing insights into the racial composition and population dynamics of urban areas.
- add_reviewed_fact: Each row represents the commuting zone where children grew up, identified by cz and cz_name.
- add_reviewed_fact: kfr_* reports mean adult household-income rank and kir_* mean individual-income rank, with race and gender distinctions specified by field.
- add_reviewed_fact: Predictions use parents at the national 25th or 75th income percentile for children born in 1978–1983.
- add_reviewed_fact: cz_pop2000 and race-specific population fields contain counts from the 2000 Census, aggregated from counties to commuting zones.
