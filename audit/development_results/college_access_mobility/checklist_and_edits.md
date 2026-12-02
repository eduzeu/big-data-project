# Evidence checklist: college_access_mobility

Status: draft_requires_independent_review

These states reflect the reviewed packet, not exhaustive documentation coverage.

- row_unit: reviewed_evidence_available; facts: college_access_mobility:1
- population: not_established_in_packet; facts: 
- time: reviewed_evidence_available; facts: college_access_mobility:4
- measures: reviewed_evidence_available; facts: college_access_mobility:2, college_access_mobility:4
- units: reviewed_evidence_available; facts: college_access_mobility:4
- denominator: reviewed_evidence_available; facts: college_access_mobility:3
- conditioning: reviewed_evidence_available; facts: college_access_mobility:2, college_access_mobility:3
- uncertainty: not_established_in_packet; facts: 

## Edit trace

- remove_from_draft: This dataset contains information on various educational institutions across the United States, with 2,202 entries and 15 columns.
- remove_from_draft: Each entry includes a unique identifier, the name of the institution, its location, and various financial metrics such as median parental income and median student income.
- remove_from_draft: The dataset also features key measurements like the first quartile of parental income and the top 1% income share.
- remove_from_draft: Additionally, it provides insights into trends and counts related to these institutions.
- remove_from_draft: The data is structured to facilitate analysis of educational and economic factors at both city and state levels, making it a valuable resource for researchers and policymakers.
- add_reviewed_fact: Rows represent colleges, college groups or the special attendance categories identified by super_opeid.
- add_reviewed_fact: par_q1 is the share of students whose parents fall in the bottom income quintile.
- add_reviewed_fact: mr_kq5_pq1 measures the joint share: bottom-quintile parents and top-quintile child income, divided by all students. kq5_cond_parq1 instead divides by students with bottom-quintile parents.
- add_reviewed_fact: par_median is the median across students’ parent-household incomes, where each household’s income is its average annual income over the child’s ages 15–19, adjusted to 2015 dollars.
