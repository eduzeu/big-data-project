# Saved RAG extension evaluation

Primary comparison: saved, unedited AutoDDG CSV-only (`csv`) versus question-retrieved paper context (`paper`), on ten datasets and three matched generation repeats. Exclude editorial revisions, the local extractive/retention pipelines and documentation-assisted outputs from this comparison. Six `paper_stata` generations are secondary and are not pooled with primary evidence.

Verify raw saved input/request/generation/description identities, requested model, temperature, sample/profile content, target length and reference-context flags. Recompute BM25 discovery and ROUGE locally. Reuse or recompute BERTScore only from saved inputs/cached local weights, with status explicit. Never call generation or judge APIs. Keep original saved files unchanged.

Assess the actual sixty generated descriptions on the original forty source-based targets: 120 target judgments per condition. The same assistant labels these known development cases; this is neither independent/blind review nor unseen-dataset validation. The rubric predates these summaries, but this follow-up is not preregistered. The earlier user confirmation of reading a different report does not approve these new labels.

Operational labels: supported = complete target meaning; partial = some valid meaning but important parts omitted; omitted = none of the target meaning; incorrect = explicit contradictory target meaning; ambiguous = wording does not resolve the distinction. Target omission is not a correct answer. Generic useful/comprehensive language is not a factuality target.

Observation-unit support requires explicit or unambiguous reporting grain. Geographic metadata alone is partial; an explicit city/mixed-level reporting grain conflicts with county/CZ data. Do not penalize correct state/CZ identifier columns if the row unit is clearly county. A component error does not make unrelated targets incorrect; track additional errors separately.

Inventor-share checks distinguish shares from counts, and college patent totals from invented multi-period filing counts. Parent quintiles need parent-income grouping; top-citation checks require inventor ranking rather than cities/patent ranking (incomplete but correct inventor citation references are partial; unresolved top-five wording is ambiguous). Generic inventor metrics alone are omitted.

Variable-specific date coverage is partial for an overall year range. County income/poverty support requires a correctly named mean/median household-income measure plus poverty. Population-weighted tract aggregation requires its exceptions for full support. Incarceration without April 1, 2010 is partial. Race/gender checks are partial if only race is conveyed.

Mortality-cell support distinguishes aggregate cells from person records; grouping requires gender, death age/year and household-income percentile. Denominator support requires beginning-of-year count. Lag support requires both documented age regimes; generic time intervals alone are omitted. County life expectancy must distinguish income quartiles from calendar quarters, both adjustment families, and standard errors from standard deviations.

National race-table grain is parent-income percentile, with separate cohort and race/gender targets. Income-rank checks distinguish child household and individual ranks from demographic densities; vague income percentile references are partial. CZ population checks use actual 2000 population counts, not geographic densities or percentages.

College access checks distinguish bottom parent quintile from quartile, joint mobility among all students from conditional success within the bottom-parent-quintile group, and a household's five-year income average from the across-student parent-income median. College-characteristic checks require correct per-student versus total expenditure units, combined Asian/Pacific coverage and 150% of normal graduation time. Generic graduation/race/financial metrics are partial only when the corresponding target concept is actually mentioned.

Report each repeat, paired changes and per-dataset results. Replicates are provider repeats, not independent datasets; queries and targets are clustered within tables. Do not infer statistical significance from query-level pseudo-replication. Retrieval and reference similarity are secondary to source-based correctness/completeness and do not establish accuracy. Record input-length/usage differences and residual errors.
