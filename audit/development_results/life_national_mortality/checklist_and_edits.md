# Evidence checklist: life_national_mortality

Status: draft_requires_independent_review

These states reflect the reviewed packet, not exhaustive documentation coverage.

- row_unit: reviewed_evidence_available; facts: life_national_mortality:1
- population: reviewed_evidence_available; facts: life_national_mortality:2
- time: reviewed_evidence_available; facts: life_national_mortality:2, life_national_mortality:4
- measures: reviewed_evidence_available; facts: life_national_mortality:3
- units: not_established_in_packet; facts: 
- denominator: reviewed_evidence_available; facts: life_national_mortality:3
- conditioning: reviewed_evidence_available; facts: life_national_mortality:2
- uncertainty: not_established_in_packet; facts: 

## Edit trace

- remove_from_draft: This dataset contains 85,400 rows and 8 columns, providing insights into various demographic and financial metrics.
- remove_from_draft: It includes information on individuals, such as gender, age, and household income, as well as mortality rates and percentile rankings.
- remove_from_draft: The age of individuals ranges from 40 to 76 years, with a mean age of approximately 55.
- remove_from_draft: The dataset spans years from 2001 to 2014, capturing temporal trends.
- remove_from_draft: Key metrics include a mean household income of about $97,996 and a mortality rate with a mean of 0.0061.
- remove_from_draft: The data is valuable for analyzing healthcare outcomes and financial conditions across different demographics.
- add_reviewed_fact: Rows contain aggregated mortality-rate cells.
- add_reviewed_fact: Cells are grouped by gender, age at death, year of death and household-income percentile.
- add_reviewed_fact: mortrate uses count, the count at the beginning of the year, as its denominator; hh_inc records mean household income.
- add_reviewed_fact: Income is measured two years earlier at ages 40–63 and at age 61 for deaths at ages 64–76; lag gives the interval.
