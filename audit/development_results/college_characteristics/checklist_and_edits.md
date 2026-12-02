# Evidence checklist: college_characteristics

Status: draft_requires_independent_review

These states reflect the reviewed packet, not exhaustive documentation coverage.

- row_unit: reviewed_evidence_available; facts: college_characteristics:1
- population: reviewed_evidence_available; facts: college_characteristics:3
- time: reviewed_evidence_available; facts: college_characteristics:4
- measures: reviewed_evidence_available; facts: college_characteristics:2, college_characteristics:4
- units: reviewed_evidence_available; facts: college_characteristics:2
- denominator: reviewed_evidence_available; facts: college_characteristics:1
- conditioning: not_established_in_packet; facts: 
- uncertainty: not_established_in_packet; facts: 

## Edit trace

- remove_from_draft: This dataset contains information on various educational institutions across the United States, including details such as institution name, location, enrollment figures, and financial metrics.
- keep: It features 2,463 rows and 49 columns, with key identifiers like super_opeid and geographic data including state and county.
- remove_from_draft: The dataset also includes financial data such as average faculty salaries and sticker prices for tuition over different years.
- remove_from_draft: Additionally, it provides demographic breakdowns of student populations by race and field of study.
- remove_from_draft: Each column is carefully categorized, allowing for comprehensive analysis of educational trends and institutional performance.
- add_reviewed_fact: Each row represents a college or college group identified by super_opeid; group characteristics generally use enrollment-weighted means, with location and tier taken from the largest college.
- add_reviewed_fact: exp_instr_pc_* records instructional expenditure per student, whereas exp_instr_* records total instructional expenditure.
- add_reviewed_fact: asian_or_pacific_share_fall_2000 includes Asian or Pacific Islander undergraduate students.
- add_reviewed_fact: grad_rate_150_p_* is the percentage graduating within 150% of normal time at four-year and two-year institutions.
