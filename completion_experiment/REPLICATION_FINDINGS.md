# Replication-code audit

The audit scans 254 Stata scripts across four source packages, recording file hashes, operation counts, exact source spans and source revisions. It never executes downloaded Stata, expands runtime macros or claims to recreate restricted microdata. `replication/audit.json` is the machine-readable inventory and evidence catalog.

| Dataset | What the code establishes | Limit |
|---|---|---|
| Inventors by college | Release formatter explicitly turns internal raw table 4 into released table_3.csv; recomputes inventor/count shares after rounding, filters fewer than 10 inventors, and labels granted patent/citation totals | Restricted upstream data; internal table numbers differ from release numbers |
| Inventors by childhood CZ | Explicit table_1a.csv export, childhood CZ labels, count-denominator divisions, within-cohort citation ranking, quintile/gender masking helper | Macros/private inputs not executed; no reconstructed output hash |
| National race statistics | Named online table 1 assembly joins outcomes on parent percentile, creates counts and densities, labels household-income ranks | Export named pctile_clps_complete.csv; link is semantic/schema-family, not byte identity with table_1.csv |
| Race CZ income | Census population aggregation by CZ, bin-midpoint construction, kfr/kir labels, parent percentile labels and CZ output assembly | Export named cz_collapse.csv; restricted input bins/macros unresolved |
| County life expectancy | Exact online table 11 export and called helper definitions | No Stata runtime or microdata reproduction |
| National mortality | Exact online table 15 export section | No Stata runtime or microdata reproduction |
| College access/mobility | Related exhibit code calculates joint share as conditional rate × parent-group share | Consumes mrc_table2, not selected mrc_table1; not selected-table construction lineage |
| College characteristics | header.do explicitly binds covariates to mrc_table10.dta | Consumes selected data; does not construct its variables |
| Atlas county covariates | Official Dataverse release inspected; separate AEA code deposit identified | No code acquired: AEA download uses a terms-of-use step; not bypassed or accepted |
| Atlas county outcomes | Same source-access audit | No claim of unavailable/nonexistent code; only not acquired in this run |

Six tables have construction/release-assembly context eligible for the local script-context ablation. Two have downstream/related code only, deliberately excluded from construction-context generation. Two have documented acquisition gaps. The audit covers all ten; full construction lineage for every variable is NOT completed.

## Sources and provenance

* Inventors: https://opportunityinsights.org/paper/losteinsteins/ links the code/data ZIP. SHA256 343d02f97fdaf20cd1fe493d8c599e8235faa922554b904001c0ff88a00b79b3.
* College: https://opportunityinsights.org/paper/undermatching/ links replicate.zip. SHA256 085747b67254fe0fa72f81a4490f6af315e678591f56de2e3c5101fa9eb96e4a. README describes public exhibit replication, not construction of private source data.
* Race: https://opportunityinsights.org/paper/race/ links https://github.com/OpportunityInsights/race-and-economic-opportunity, pinned to 12423add9e45c8683b49f81b5d10fb40fda95ac3.
* Health: https://github.com/michaelstepner/healthinequality-code pinned to ea86c0d2f8762c8738d1ee8ca506c21d5a1c4ef7.
* Atlas: official-page-linked Dataverse doi:10.7910/DVN/NKCQM1 inspected through public metadata API (data and documentation). AEA doi:10.3886/E232764V1 contains a build-code directory; its download routes through terms of use. Source code was not inferred from a directory listing.

## Parsed construction records

`replication/lineage.json` records 124 lexical assignment/assembly operations with exact source lines, literal right-hand expressions, exact schema-token matches, and unresolved macro flags. It reports which selected columns lack exact assignments in the selected excerpts. A match is not proof of end-to-end lineage, and missing assignments may be carried inputs, renames or macro families. No wildcard expansion or dependency resolution is invented.

## Scientific interpretation

The proposal's replication-code component can be reported as a static source-grounding extension with explicit coverage limits. Do not write that every released variable's construction has been recovered or that all outputs were numerically reproduced. Static construction evidence, downstream analysis and executed reproduction are distinct. Codebook definitions can support descriptions when code is absent, but that is documentation assistance, not recovered code lineage.
