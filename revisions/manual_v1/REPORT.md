# Source-reviewed description improvements

The ten descriptions were revised directly from the original table documentation without paid API calls. Each revision explicitly addresses the same four existing checks per dataset. The same assistant authored and assessed these edits, so this is a documented editorial review rather than an independent experiment.

## Results

| Outcome on 40 checks | Original CSV-only baseline | Source-reviewed revision |
| --- | ---: | ---: |
| Supported | 6 | 40 |
| Partial | 6 | 0 |
| Omitted | 20 | 0 |
| Incorrect | 7 | 0 |
| Ambiguous | 1 | 0 |

Fully supported target coverage increased from 6/40 to 40/40. Seven contradicted targets and one ambiguous target in the original descriptions were corrected. Omissions remain separate from errors; this is not an overall accuracy percentage.

Mean length: 94.7 versus 74.2 whitespace-separated words; 664.2 versus 526.9 characters. Variable identifiers count as one word, so character counts provide an additional length check.

## What changed

The revisions define counties versus commuting zones, income quartiles versus calendar quarters, standard errors, adjusted and unadjusted estimates, highly cited inventors, joint versus conditional mobility rates, and the distinction between a household’s five-year income average and the college-level median. They remove generic promotional language to make room for definitions.

## Baseline reassessment

The previous development review gave atlas_county_covariates:3 full credit for a broad 1990–2016 range. Under the existing target, variable-specific measurement periods, that is partial coverage. The revised audit therefore gives the baseline six fully supported checks rather than the previously reported seven. The old evaluation is preserved unchanged; the new annotation explains this correction.

## Scope of the conclusion

These source-reviewed edits are more complete on the 40 stated checks and remove the identified contradictions. They were intentionally written using the same documentation and known checks used to assess them. Forty supported checks do not establish exhaustive correctness, independent validation, performance on unseen datasets, or improvement of the automated model. This is a reference revision case study, not a model benchmark.

The baseline is the original set of ten CSV-only AutoDDG outputs, one per table, not the later 30-output matched experiment. Raw provider outputs, prior evaluations and prior BERTScore references were not changed.

## Reproduce the accounting

```bash
python evaluate_manual_revisions.py --source-inputs data/validation_sources
```

Source-file verification requires the preserved CSV/documentation folders and pypdf. Omitting --source-inputs replays the annotations and counts only; it does not reverify the original PDFs. The script checks baseline identity, rubric identity, document hashes and exact source excerpts. It does not decide semantic correctness.

[All revised descriptions and baselines](SIDE_BY_SIDE.md) · [Structured annotations](revisions.json) · [Counts and provenance](summary.json)
