# Accuracy and completeness of the saved AutoDDG RAG outputs

## Conclusion

Paper retrieval modestly improves coverage of the selected semantic targets, but does not demonstrate improved factual accuracy. Fully supported targets rise from 13/120 to 19/120, while explicitly incorrect targets rise from 19/120 to 24/120. This implementation therefore cannot be described as producing reliably more accurate and complete descriptions overall.

These are targeted, assistant-rated source-consistency results, not whole-description accuracy percentages or independent human judgments. Missing detail, partial coverage, ambiguity and contradiction are reported separately.

## Comparison and controls

We reviewed all 60 preserved automatic descriptions: 10 Opportunity Insights tables, two conditions, three generation repeats. `csv` is the original AutoDDG baseline with its saved content and LLM semantic profiles; `paper` is the same workflow augmented with question-retrieved article passages. The primary comparison excludes later manually reviewed descriptions, local extractive revisions and six secondary paper-plus-Stata generations.

Saved provider requests were verified for all 30 pairs: same requested model (`gpt-4o-mini`), temperature 0, CSV sample, content profile, semantic profile, system instruction and approximately 100-word target. Replacing the baseline's no-context placeholder with the saved retrieved paper context reproduces the paper request exactly. Article context was therefore the controlled prompt difference; input token counts necessarily differ. Three provider repeats are not three independent dataset collections.

No new generation or paid judge calls were made. ROUGE and BERTScore were recomputed locally. An attempted network socket was blocked during the offline metric run; no network connection was permitted by the script.

## Source-based assessment

The existing rubric specifies four important semantic targets for each table, covering reporting unit, variable definitions, population/time interpretation and related statistical distinctions. We assessed these same 40 targets in each repeat: 120 target opportunities per condition, 240 judgments in total. Codebooks/readmes were evaluation sources, not inputs to the primary generation conditions. All 82 supporting quotation/page references were checked against the original PDF files, whose hashes match the saved provenance.

`annotations.json` preserves every candidate verbatim, its hash, four labels and rationale. `source_targets.json` supplies the correct interpretation and source quotations. `TARGET_REVIEW.md` presents the paired labels alongside both full descriptions. Labels were assigned by the Codex assistant after seeing condition identities, on known development cases. No independent human review, blinding, preregistration or unseen-data claim is made. The original rubric predates this follow-up, but the operational interpretation was refined during this review.

| Target label | Original AutoDDG | Paper-enriched |
|---|---:|---:|
| Fully supported | 13 (10.8%) | 19 (15.8%) |
| Partially supported | 32 (26.7%) | 28 (23.3%) |
| Omitted | 55 (45.8%) | 47 (39.2%) |
| Explicitly incorrect | 19 (15.8%) | 24 (20.0%) |
| Ambiguous | 1 (0.8%) | 2 (1.7%) |
| Total target opportunities | 120 | 120 |

Completeness here means full coverage of the selected targets, not a requirement that a 100-word description include every fact in its codebook. Target coverage improves by 5 percentage points, but remains low in both conditions. Contradictions increase by 4.2 percentage points of target opportunities. Neither rate is claim-level precision: omitted targets are not correct assertions, and unselected assertions are outside these counts.

| Repeat | Fully supported: baseline → paper | Incorrect: baseline → paper |
|---|---:|---:|
| 1 | 4 → 6 | 6 → 8 |
| 2 | 4 → 6 | 7 → 7 |
| 3 | 5 → 7 | 6 → 9 |

Of 30 paired descriptions, six gain a fully supported target, 24 tie and none lose one. All six gains upgrade partial coverage: two income/poverty descriptions, three race-and-gender grouping descriptions, and one additional race-and-gender description in the national race table. However, eight target judgments become explicitly incorrect (six previously omitted and two previously partial); 16 contradictions persist. Three baseline contradictions become ambiguous or omitted, rather than becoming fully correct. A coverage gain is therefore not evidence of a simultaneous accuracy gain.

## Results by dataset

Each condition has 12 opportunities per dataset (four targets × three repeats).

| Dataset | Fully supported: baseline → paper | Incorrect: baseline → paper |
|---|---:|---:|
| inventors_college | 3 → 3 | 3 → 3 |
| inventors_childhood_cz | 0 → 0 | 5 → 7 |
| atlas_county_covariates | 1 → 3 | 1 → 3 |
| atlas_county_outcomes | 0 → 3 | 0 → 0 |
| life_national_mortality | 0 → 0 | 0 → 0 |
| life_county_expectancy | 0 → 0 | 6 → 8 |
| race_national_statistics | 0 → 1 | 0 → 0 |
| race_cz_income | 3 → 3 | 3 → 3 |
| college_access_mobility | 3 → 3 | 1 → 0 |
| college_characteristics | 3 → 3 | 0 → 0 |

## Concrete findings

* County covariates: paper descriptions explicitly name median household income alongside poverty, whereas two baseline repeats say only household income. But the paper descriptions also claim state/county/city-level data instead of establishing county rows.
* County outcomes: paper descriptions add pooled and gender-specific estimates to the baseline's race categories. Neither condition explains the child household-income rank predicted at parent percentile 25, or dates incarceration to April 1, 2010.
* Childhood inventor data: both conditions call commuting zones cities. Paper descriptions explicitly describe inventor counts where the relevant field measures the share of children becoming inventors. Parent-income quintiles remain absent.
* County life expectancy: both conditions call income quartiles quarters and identify race-adjusted estimates without explaining the unadjusted family. Two paper repeats additionally call standard-error fields standard deviations.
* College mobility: neither condition explains joint mobility among all students versus conditional success within the bottom-parent-quintile group. The paper versions avoid one baseline quartile error but omit the bottom-quintile meaning instead of explaining it.
* Mortality: neither condition specifies the beginning-of-year denominator or the two income-lag age regimes. All three paper descriptions also say that `gnd` identifies individuals; the codebook defines it as gender. This additional error is documented in `additional_errors.json`, outside the four-target counts, and is not silently added to those totals.

The output suggests that broad article context can add topical/grouping information without resolving table-specific definitions. Incorrect interpretations in the shared semantic profile may persist, but this evaluation does not isolate their causal contribution. It also does not determine whether failures arise from retrieval, generation, the word budget or their interaction.

## Supplementary metrics

The offline re-evaluation reproduces modest increases in reference similarity (ROUGE-1 F1 0.3307 → 0.3473; BERTScore F1 0.5791 → 0.5892). Search Hit@1 averages 40% → 45% for descriptions alone and 67.5% → 78.3% with titles. These development-query/reference results measure relatedness and discoverability, not factual correctness; they do not override the source audit. Search decreases in repeat 2.

## Reproduction and limits

Run from the repository with the project Python environment:

```bash
python summarize_rag_audit.py
```

This validates all 60 description identities, judgment IDs and label values against the saved snapshots and regenerates the summary. To also verify the 82 PDF quotations and original PDF hashes:

```bash
python summarize_rag_audit.py --source-root '/path/to/data/validation_sources'
```

The script recomputes counts from fixed annotations; it does not automatically establish that the annotations are correct. Review `TARGET_REVIEW.md` and the quoted sources to assess those judgments. Raw PDF files must be supplied separately for quotation verification.

The optional `evaluate_saved_rag.py --raw-root /path/to/results/matched_experiment --output /new/output/path --bertscore` verifies saved request controls and recomputes secondary metrics. It requires local dependencies and cached BERT weights; socket access is blocked and it will not download weights or call an API. Existing result directories are not overwritten.

The collection comprises only ten known tables associated with five papers. Targets are selected rather than exhaustive, and repeated generations are clustered within datasets. No statistical significance, broad generalization or independent human agreement is claimed. A stronger future experiment would improve table-specific evidence retrieval and grounding, then evaluate frozen outputs on new tables with independent source reviewers. The present project can report this controlled, mixed result without claiming a successful accuracy improvement.
