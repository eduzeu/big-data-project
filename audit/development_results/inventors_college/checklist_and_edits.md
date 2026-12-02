# Evidence checklist: inventors_college

Status: draft_requires_independent_review

These states reflect the reviewed packet, not exhaustive documentation coverage.

- row_unit: reviewed_evidence_available; facts: inventors_college:1
- population: reviewed_evidence_available; facts: inventors_college:4
- time: reviewed_evidence_available; facts: inventors_college:4
- measures: reviewed_evidence_available; facts: inventors_college:2
- units: reviewed_evidence_available; facts: inventors_college:2
- denominator: reviewed_evidence_available; facts: inventors_college:3
- conditioning: reviewed_evidence_available; facts: inventors_college:3
- uncertainty: not_established_in_packet; facts: 

## Edit trace

- keep: This dataset contains information from 423 educational institutions, detailing various metrics related to their patent activities.
- remove_from_draft: Each entry includes a unique identifier for the institution, the institution's name, and counts of patents filed over five different periods.
- remove_from_draft: Additionally, it provides insights into the number of inventors associated with these patents and their citation metrics.
- remove_from_draft: The dataset features a range of values for total patents and total citations, highlighting the varying levels of innovation across institutions.
- remove_from_draft: The semantic profile indicates that the data is primarily used for measurement and aggregation, making it valuable for analyzing trends in educational patenting.
- add_reviewed_fact: Each row represents a college or institution cluster, identified by super_opeid.
- add_reviewed_fact: inventor measures the share of students who are inventors; total_patents and total_cites are totals of patents granted to students and citations received.
- add_reviewed_fact: count_pq1 through count_pq5 count students by parental income quintile, while inventor_pq1 through inventor_pq5 give inventor shares within those groups.
- add_reviewed_fact: Students are assigned to the college they attended longest during ages 19–22; the sample covers the 1980–1984 birth cohorts.
