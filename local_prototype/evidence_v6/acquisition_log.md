# Unused-table validation ordering

V6 was frozen in commit `526f780` before discovering or reading these further table codebooks. The Social Capital and Migration study inputs are now development and are not used as fresh evidence of generalization.

The new tables/codebooks are the Opportunity Atlas income/wage percentile-to-dollar crosswalk and the Race and Economic Opportunity education transition matrices. Their study families were used earlier, so this is **table-level validation within known studies**, not new-study generalization.

The first acquisition candidate, the 2010/2020 tract crosswalk, linked to DOCX documentation rather than PDF. It was rejected for unsupported input format before generation and replaced with the Atlas income crosswalk. No candidate was rejected after inspecting generated quality. Public Stata files were converted with pandas 3.1.1, without category conversion, renamed fields or row sampling. Raw files and hashes are retained.

The Atlas codebook contains a source discrepancy: introductory wording describes interpolated minimum thresholds, while variable definitions use “Mean.” This is flagged separately rather than silently resolving it. Eleven other source-derived checks are committed before any generation. The race table has a `count` field not defined in its PDF; unmapped/missing meanings remain explicit.

Source discovery: https://opportunityinsights.org/data/
