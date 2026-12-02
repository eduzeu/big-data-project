# race_cz_income

This dataset contains 741 rows and 21 columns. Each row represents the commuting zone where children grew up, identified by cz and cz_name. kfr_* reports mean adult household-income rank and kir_* mean individual-income rank, with race and gender distinctions specified by field. Predictions use parents at the national 25th or 75th income percentile for children born in 1978–1983. cz_pop2000 and race-specific population fields contain counts from the 2000 Census, aggregated from counties to commuting zones.

Status: Codex-authored, source-reviewed editorial revision. Not an automated generation result.

## Source evidence

- race_cz_income:1 — table_4.pdf, DOC:p1: “There is one row in each of these tables per CZ.”
- race_cz_income:1 — table_4.pdf, DOC:p2: “cz Unique identifier for commuting zone (analogous to metro area) where child grew up cz_name Name of commuting zone where child grew up”
- race_cz_income:2 — table_4.pdf, DOC:p2: “kfr_pooled_p25 Mean kid household income rank”
- race_cz_income:2 — table_4.pdf, DOC:p2: “kir_[race]_[gender]_p[pctile] Mean kid individual income rank”
- race_cz_income:3 — table_4.pdf, DOC:p1: “for children born in years 1978-1983.”
- race_cz_income:3 — table_4.pdf, DOC:p1: “at the 25th (corresponding to the outcomes of children of below-median-income parents) and 75th percentile (above-median-income parents) in the national income distribution using a linear specification.”
- race_cz_income:4 — table_4.pdf, DOC:p1: “We obtain population counts by race and ethnicity for each county from the 2000 decennial Census”
- race_cz_income:4 — table_4.pdf, DOC:p1: “We then aggregate the counts to the CZ-level using a county to CZ crosswalk.”
- race_cz_income:4 — table_4.pdf, DOC:p2: “cz_pop2000 CZ population in 2000 Census”
