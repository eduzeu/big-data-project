# Paper and slides preparation packet

The technical study and saved-output evaluation are complete within the documented scope. The updated six-page manuscript is in ../report/ (Word, PDF and Markdown); individual contributions remain deferred by the user. Start with `REPORT.md`, not earlier extractive/manual-retention experiments. Keep the original and local model experiments separate.

## Research question

Does external context improve the factual correctness and completeness of AutoDDG dataset descriptions, and which sources/processing choices help?

## Research narrative

1. Reproduce AutoDDG table profiling and description generation on ten Opportunity Insights tables.
2. Generate eight schema-specific questions; retrieve associated-paper passages with dataset-bound BM25 and reciprocal-rank fusion.
3. Run the original matched CSV/paper experiment: 10 tables × 2 conditions × 3 repeats. Audit its requests and actual generated descriptions.
4. Diagnose missing/incorrect table-specific definitions rather than equating retrieval/similarity gains with accuracy.
5. Add exact codebooks and audit replication-code availability/meaning. Recover static expressions and release assembly where defensibly linked.
6. Run 46 final local descriptions with controlled source-access and semantic-removal/code ablations. Retain failed pilots separately.
7. Review fixed semantic targets against original source files, document additional errors, and report mixed outcomes honestly.

## Main evidence

Original AutoDDG model: paper context raises supported targets 13/120 → 19/120 but also increases contradictions 19/120 → 24/120. No reliable accuracy improvement demonstrated.

Local matched follow-up: paper → paper+codebook raises supported targets 7/40 → 22/40 and reduces contradictions 10/40 → 2/40. Relative to local CSV baseline, support is 10/40 → 22/40 and contradictions 16/40 → 2/40. These are selected-target improvements on known cases, with a different final generator from the original experiment.

Semantic removal: 22 → 23 supported but 2 → 3 incorrect (40 opportunities). Static code, same six cases: 17 → 13 supported and 1 → 2 incorrect (24 opportunities). Neither step should be advertised as a universal improvement.

Codebook versus paper: eight tables gain fully supported targets and two tie; seven have fewer incorrect targets, two tie and one worsens. Actual mean lengths differ slightly (108.8 vs 112.2 words). Additional unsupported statements remain and citations were not followed. Do not claim length-independent, independently rated or general accuracy gains.

## Assets to use

* `figures/local_targets.png` / `.svg`: supported versus incorrect selected targets for the four ten-table conditions.
* `figures/code_ablation.png` / `.svg`: matched six-table code ablation.
* `tables/condition_metrics.csv`, `tables/dataset_metrics.csv`: exact report-table data.
* `SOURCE_REVIEW.md`: all 46 unchanged paragraphs with source ratings and reasons.
* `additional_issues.json`: selected residual errors, including a false time-trend interpretation of rich–poor life-expectancy gaps.
* `summary.json`: counts, per-table outcomes, paired transitions, lengths and timing.
* `search.json`, `rouge.json`: supplementary development utility/similarity. These are not factuality metrics.
* `REPLICATION_FINDINGS.md`, `replication/audit.json`, `replication/lineage.json`: code sources, explicit bindings, static expressions and coverage gaps.
* `PROTOCOL_V3.md`, `REPRODUCE.md`, `model_manifest.json`, `environment.json`: reproducibility and methodology.
* `../rag_evaluation/REPORT.md`: original-model matched accuracy/completeness evidence.

## Suggested report sections

Introduction: inadequate dataset descriptions; why article context alone may not identify a released table's meanings.
Problem formulation: distinguish source availability, factual correctness, selected-target completeness and search utility.
Related work: AutoDDG, retrieval-augmented generation, BM25 and grounded dataset documentation. Verify bibliographic metadata before submission; do not invent citations.
Methods: source identity, profiles/questions, dataset-bound retrieval, new context types, static code analysis, controlled conditions, local model and source-rating protocol.
Results: original matched experiment first; local source-access/ablation results second; positive and negative examples.
Limitations: ten known tables/five papers, one unblinded assistant rater, selected targets, different models between experiments, actual length variation, failed citation compliance, source-access limits and no full lineage/runtime reproduction.
References and repository link; actual team contributions confirmed by the team.

## Suggested seven-minute presentation sequence

Problem and question → pipeline → experimental controls → codebook result → failed code/semantic-removal ablations → limitations and takeaway. Include names, project name and repository link. Select examples from the full review and label them illustrative, not representative random samples.

## Remaining author work

The paper has been updated around these results. Finalize verified team contributions when the user is ready, review the manuscript, and build the slides. Do not attribute the assistant's source ratings to a student or claim independent human review. If the team later obtains Atlas code or independent ratings, treat them as a new documented addition rather than retroactively rewriting this experiment's provenance.
