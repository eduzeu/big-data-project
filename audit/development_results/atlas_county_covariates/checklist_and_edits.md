# Evidence checklist: atlas_county_covariates

Status: draft_requires_independent_review

These states reflect the reviewed packet, not exhaustive documentation coverage.

- row_unit: reviewed_evidence_available; facts: atlas_county_covariates:1
- population: not_established_in_packet; facts: 
- time: reviewed_evidence_available; facts: atlas_county_covariates:3
- measures: reviewed_evidence_available; facts: atlas_county_covariates:2
- units: reviewed_evidence_available; facts: atlas_county_covariates:2, atlas_county_covariates:3
- denominator: reviewed_evidence_available; facts: atlas_county_covariates:4
- conditioning: not_established_in_packet; facts: 
- uncertainty: not_established_in_packet; facts: 

## Edit trace

- remove_from_draft: This dataset contains 3,221 rows and 35 columns, providing a comprehensive overview of various socio-economic and demographic factors across different counties and cities in the United States.
- remove_from_draft: Key metrics include median household income, poverty rates, educational attainment, and population demographics from 1990 to 2016.
- remove_from_draft: The dataset also features commuting times and job growth statistics, offering insights into transportation and employment trends.
- remove_from_draft: Each column represents specific measurements related to location, financial metrics, and demographic statistics, making it a valuable resource for analyzing regional disparities and trends over time.
- add_reviewed_fact: Each row represents one county, identified by state and county FIPS codes.
- add_reviewed_fact: Income fields include mean and median household income; poverty fields measure the share of individuals below the federal poverty line.
- add_reviewed_fact: Dates vary by measure: hhinc_mean2000 uses the 2000 Census, med_hhinc2016 uses the 2012–2016 ACS, and job_density_2013 measures jobs per square mile.
- add_reviewed_fact: County covariates generally use population-weighted tract means; exceptions are ann_avg_job_growth_2004_2013, job_density_2013 and popdensity.
