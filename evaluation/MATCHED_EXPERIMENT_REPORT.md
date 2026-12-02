# Matched API experiment results

All 76 planned API calls completed: ten question calls, 60 primary descriptions and six script-assisted descriptions. Each dataset received eight questions and three description repeats per applicable condition. The original runs remain preserved.

## Primary search results

Means across three repeats; 40 development queries and ten candidate datasets per repeat.

| Metric | CSV only | Paper context |
| --- | ---: | ---: |
| Description only: Hit at 1 | 0.400 ± 0.066 | 0.450 ± 0.109 |
| Description only: MRR | 0.544 ± 0.044 | 0.628 ± 0.057 |
| Title plus description: Hit at 1 | 0.675 ± 0.109 | 0.783 ± 0.088 |
| Title plus description: MRR | 0.805 ± 0.058 | 0.870 ± 0.056 |

The ± values are sample standard deviations across provider repeats, not confidence intervals. Paper context improved average description-only hit rate from 40% to 45%, and title-plus-description hit rate from 67.5% to 78.3%. It did not win every repeat: in repeat two, paper context had lower hit rate at one in both settings.

## Reference similarity

| Mean F1 | CSV only | Paper context |
| --- | ---: | ---: |
| ROUGE-1 | 0.331 | 0.347 |
| ROUGE-2 | 0.091 | 0.117 |
| ROUGE-L | 0.201 | 0.211 |
| BERTScore | 0.579 | 0.589 |

Mean cleaned length was 95.7 words for CSV and 93.9 for paper context. The target was 100 words, not an enforced exact length. The reference descriptions are assistant-reviewed corrections derived from table documentation; similarity is not a measure of overall factual accuracy.

## Verification and remaining issues

All ten question sets contain eight valid questions. All 66 descriptions are nonempty and have generated metadata. The 30 primary pairs share CSV hashes and model settings. Provider usage was recorded for all 76 calls: 732,141 prompt tokens and 12,153 completion tokens. No additional paid judge was run.

Spot checks remain concerning: county life expectancy in the first paper-only repeat still describes income quartiles as quarters and uncertainty as standard deviations. Script context corrected the quartile wording in that example but did not eliminate confusion about geographic units. This is evidence of residual error, not a full factual audit. Static scripts were not executed, and only two tables have explicitly bound script context.

The paper and presentation currently describe this experiment as prepared. Their matched-results sections must be revised using these completed results before submission. The older 7/5/33 target counts belong to the separate development comparison; do not reuse them as factual scores for these new outputs.

Raw requests, responses, descriptions and all per-repeat metrics are in `results/matched_experiment`. Public comparison snapshots and this summary permit inspection of the primary outputs without publishing credentials or raw provider logs.
