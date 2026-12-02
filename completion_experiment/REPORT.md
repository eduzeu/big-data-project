# Completed local source-grounding experiment

## Findings

Adding exact table codebooks improves the selected semantic targets in this controlled local follow-up: fully supported targets rise from 10/40 (CSV) and 7/40 (paper) to 22/40 (paper + codebook), while explicit target contradictions fall from 16 and 10 to 2. This is evidence of better targeted source consistency and completeness on these known tables, not proof of general factual accuracy or improvement of the original gpt-4o-mini model.

Removing semantic guesses is not uniformly beneficial: supported targets rise slightly to 23/40, but incorrect targets rise to 3/40. Adding static code on six eligible tables reduces support from 17/24 to 13/24 and increases contradictions from 1/24 to 2/24. More context alone is not a reliable improvement policy.

| Local condition | Fully supported | Partial | Omitted | Incorrect | Ambiguous | Targets |
|---|---:|---:|---:|---:|---:|---:|
| CSV/profile baseline | 10 | 4 | 9 | 16 | 1 | 40 |
| Paper | 7 | 9 | 14 | 10 | 0 | 40 |
| Paper + codebook | 22 | 10 | 6 | 2 | 0 | 40 |
| Paper + codebook, semantic guesses removed | 23 | 10 | 4 | 3 | 0 | 40 |
| Same six eligible tables, no code | 17 | 5 | 1 | 1 | 0 | 24 |
| Same six tables + static code | 13 | 4 | 4 | 2 | 1 | 24 |

The final two rows are a matched six-table ablation, not a comparison of six tables against all ten. Omission is not accuracy. Counts are selected-target judgments rather than percentages of all claims that are correct. Additional errors occur outside these targets.

## What ran

We generated 46 unedited final descriptions using the pinned free Qwen2.5-3B-Instruct model, locally on an Apple GPU, with network sockets blocked. Four conditions cover ten Opportunity Insights tables: CSV/profile, paper, codebook, and codebook with semantic guesses excluded. A fifth condition adds static code to the latter on six source-bound tables. All use the same system instruction, 100–120-word target, greedy decoding and 512-token cap. Only the named evidence/semantic-profile condition changes. No evaluation rubric, reviewed reference description or ratings are generation input. Saved dataset-specific questions and retrieved article passages are reused without paid regeneration.

The first three conditions share the same original CSV sample, content profile and unverified semantic profile. The semantic-removal ablation holds everything else fixed. The code ablation uses identical no-semantic-profile/codebook inputs plus source snippets. All requests and source identities are preserved; automated checks verify these controls.

These are locally generated descriptions from a cached-profile AutoDDG adaptation. They are NOT new outputs of the original gpt-4o-mini generator. Historical original-AutoDDG results remain in `../rag_evaluation/REPORT.md`: 13/120 → 19/120 supported, but 19/120 → 24/120 incorrect for paper enrichment over three repeats. Do not pool those counts or claim a controlled direct comparison between that model and this one.

### Technical attempts retained

The earlier 1.5B pilot often returned column lists and hit the token cap. The first 3B attempt stopped at a context-length guard on the larger childhood-CZ table. Both are preserved, not used as best-of candidates. The final v3 projection removes redundant provenance metadata from model-visible evidence while keeping every evidence text, profile and sample. Source catalogs retain full provenance. All 46 final inputs pass context preflight; none of the final outputs hits the generation cap. `PROTOCOL.md`, `PROTOCOL_V2.md` and `PROTOCOL_V3.md` record the development sequence.

Actual lengths vary despite a common instruction: mean words are 110.3 (CSV), 108.8 (paper), 112.2 (codebook), 118.7 (no semantic profile) and 120.5 (six-table code). Only 16/46 outputs fall within the requested 100–120 words. No output contains a valid requested evidence-ID citation. These are instruction-following failures, not automatically factual errors; they show that prompt instructions alone did not enforce the proposed citation/length contract. Outputs were not clipped or rewritten. Length differences may contribute to coverage differences, so this is not a length-matched study.

## Source ratings and residual errors

We reviewed every final description against the same four predefined semantic targets per table. Correct interpretations and 82 supporting quotations are in `../rag_evaluation/source_targets.json`; those quotations and original PDF identities were verified locally in the preceding source audit. `ratings.json` is the fixed manual label input. `annotations.json` records the full outputs, hashes, labels and reasons. `SOURCE_REVIEW.md` is the readable review. `summary.json` contains per-table counts and paired transitions.

The same assistant built and assessed this pipeline with condition identities visible. The cases and their failures were already known. There is no independent human rating, unseen test set, preregistration or significance claim. This follow-up evaluates consistency with supplied documentation, not held-out reference recovery or an external truth benchmark. Source copying/citation validity alone does not establish entailment, applicability or completeness.

Examples of actual improvements:

* The college-inventor codebook condition correctly explains student inventor shares and parent-income quintiles, unlike the local baseline's misleading quantile interpretation of patent totals.
* The CZ income codebook condition correctly names commuting zones, child household/individual income ranks, parent percentile conditioning and Census-2000 counts: all four selected targets are supported.
* The county-outcomes codebook condition correctly links child household-income ranks to parents at national percentile 25 and distinguishes race/gender estimates; its incarceration date remains missing.
* Mortality codebook descriptions add both income-lag age regimes, but still omit the beginning-of-year population denominator.

Regressions and limits:

* Semantic-profile removal loses the county-outcomes parent-p25 condition and incorrectly groups college mobility data by CZ, despite a small net support gain across tables.
* Added code drops income-lag detail in mortality, weakens the CZ income definitions and can transfer paper-level results into claims about a specific release.
* A code-assisted county life-expectancy description falsely turns roughly 15/10-year rich–poor gaps into increases over 2001–2014.
* A codebook-assisted national race description mislabels a working-hours field as an income rank, despite correctly describing kfr itself.

`additional_issues.json` preserves 15 selected, source-traceable issues outside the four-target counts, including unsupported released-field contents and study-to-table transfers. This list is not exhaustive and has no comparable claim-count denominator. In particular, the codebook condition's two target contradictions do NOT mean that all its other sentences are accurate.

## Replication-code contribution

The static audit covers all ten dataset cases and inventories 254 Stata scripts from four official source packages. `replication/lineage.json` records 124 lexical assignment/assembly operations, with exact source text, lines, hashes and unresolved macros. Six tables have source-bound construction/release-assembly snippets. Two college cases have downstream/related code without selected-table construction. Atlas code was located in a separate AEA deposit, but was not acquired through its gated download. See `REPLICATION_FINDINGS.md` for exact coverage and source URLs.

This completes a bounded static-code component and its six-table generation test. It does not recover every variable's complete lineage, execute Stata, reproduce private microdata or establish byte identity between raw script exports and renamed public releases. The proposal's broader per-variable construction promise must be narrowed explicitly in the paper.

## What the project can conclude

Article retrieval alone did not reliably improve selected factual definitions. Adding table-specific documentation produces a clear targeted improvement within the controlled local experiment, but coverage remains incomplete and unsupported extra statements remain. Unverified-semantic removal and source-code addition require evaluation rather than being assumed beneficial. The best-supported next design is selective table-bound evidence plus claim verification; a verifier's effectiveness has not been demonstrated here.

The technical study is ready to write up with those limits. It supports a research contribution about source selection and failure modes, not a claim of universally accurate RAG descriptions. Main proposal milestones—baseline, paper ingestion, question retrieval, context integration and comparative evaluation—are implemented. Vector retrieval was replaced by BM25; script construction coverage is limited; the proposed hosted judge was replaced with transparent same-assistant source review. These implementation choices and scope limits are documented above and in `REPLICATION_FINDINGS.md`.

No new paid calls were made. Reproduction instructions, pinned environment/model, frozen requests, unedited outputs, source catalog, ratings, figures and tables are included. A genuinely independent review and new-table validation would strengthen the evidence, but have not been performed or attributed to a team member.
