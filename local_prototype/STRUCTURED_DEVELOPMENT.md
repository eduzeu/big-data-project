# Structured codebook parser: development results

This free prototype reads CSVs and PDF documentation locally. It uses no LLM and makes no paid API calls. It supplements, rather than replaces, the frozen v1/v2 experiments.

## What changed

`structured_codebook.py` reads complete cells in ruled PDF tables, keeping the definition inside its physical row even when the field label is vertically centered. For unruled tables it accepts explicit Type/Description headers and top-aligned typed rows. It can connect an explicitly documented `[outcome]` family to an Outcome/Description dictionary, carrying the family conditioning context into the evidence metadata. Alias excerpts require that conditioning sentence in the rendered description.

Outputs contain page and bounding-box provenance, field patterns, matching CSV columns, unresolved columns, and category availability/selection signals. Categories are lexical signals, not a semantic completeness score. A bare placeholder such as `[covariate]` is rejected because it could match arbitrary fields. Unresolved “same as above” definitions and complex merged tables remain excluded.

## What the six development tables show

All six tables were already inspected in earlier experiments. These are development results, not an unseen test, and the same assistant developed and reviewed the method.

| Table | Columns with documentary pattern matches | Finding in the 120-word description |
|---|---:|---|
| Credit county | 6/6 | Recovers Vantage 4.0, birth cohorts and parent-percentile codes. The county/CZ alternative in shared context remains unspecialized. |
| Student loan CZ | 5/5 | Recovers average student loan balance, cohorts and percentile codes. Shared geography wording still needs resolution. |
| Selective colleges | 17/81 | Recovers complete attendance definitions, but misses many complex rows. Selection omits sample years, uncertainty and conditional-rate details that v1 included: a regression. |
| Childhood gender CZ | 72/130 | Keeps expected income and causal effects in their correct rows; population is no longer attached to the wrong definition. Employment definitions, optional family suffixes and variance dependencies remain unresolved. |
| HOPE VI | 11/11 | Retains wrapped poverty-period/units, mobility, tract FIPS, neighborhood selection and income definitions. |
| Changing opportunity | 553/553 | Connects outcome aliases and includes age-27 income/employment definitions with family conditioning. The short description still omits cohort dates, household-income definition and listed parent-percentile values. |

Pattern matches do not mean that every matched field has a complete, correct semantic definition. In particular, generic families are distinct from their specific outcome definitions. The complete structured evidence contains more information than the short description.

The selected text was capped at 120 words per table (actual lengths 91–119). All 82 extracted evidence records were checked against their recorded physical PDF regions. This verifies copying and location, not entailment, applicability or overall accuracy. All six generations ran with socket creation disabled. The project test suite passed 63 tests, including new row-binding and conditioning-dependency regression tests.

## Run it

Use the existing project Python environment or install the pinned requirements below. Downloads are separate from generation; use the existing source collectors/manifests for the original six tables.

```bash
python -m pip install -r local_prototype/structured_requirements.txt
python run_structured_development.py \
  --sources /path/to/local-prototype \
  --output /path/to/a-new-results-directory
python -m unittest discover -q
```

`--sources` contains `test-sources/` and `v2-test-sources/`, with a directory for each dataset. The runner validates CSV/PDF hashes against the existing manifests and refuses an existing output directory. Results and provenance are saved in `structured_development/` beside this report.

For one CSV/PDF pair:

```bash
python structured_codebook.py --csv data.csv --documentation codebook.pdf \
  --output new-description.json --word-budget 120
```

## Research interpretation and next experiment

Physical table boundaries fix specific known extraction failures. They do not yet establish a better overall description system, and these runs do not demonstrate superiority over AutoDDG. The remaining priority is a selector that preserves essential qualifiers and substantive measures while avoiding identifiers consuming the word budget, plus cautious handling of multi-page/merged rows and shared geography definitions.

Before claiming generalization: freeze the revised parser and selector, choose unseen studies, write source-based checks before generating descriptions, and have another person assess correctness and completeness. Keep the same evidence inputs and word limits for a fair comparison. No further paid calls are needed for local parser development.
