# Fact selection v4: development gains, unseen-study regression

The selector now searches combinations of complete source excerpts within a 120-word maximum. It improves several known development descriptions, but **does not beat the previous selector on the two unseen studies**: fully supported targeted checks fall from 7/10 to 5/10. No paid calls or models were used.

## Change and controls

The v3 parser is preserved byte-for-byte in `structured_codebook_v3.py`. Both conditions use that parser, identical CSV/PDF inputs and the same word cap. The changed component is `fact_selection.py`: a deterministic bounded search over excerpt combinations, with weighted descriptive roles, evidence dependencies, deduplication and a small capped bonus for additional substantive definitions. Routine names/IDs receive little selection value. The method selects whole excerpts and does not paraphrase or generate new claims. It is a heuristic, not an exact optimization or semantic judge.

The six earlier local test tables became development data. On those tables, v4 restores college sample years and conditional-rate definitions, the gender table's primary employment definition, and national cohort dates/conditioning values plus household-income and child-employment meanings. The known parser still misses variance dependencies and complex merged tables. Development iterations, including failures, were used to choose weights; the final outputs are in `final_development/`.

Freeze order:

1. Commit `75f5d5f` fixes the parser, selector, runner and module hashes before new-study document discovery or inspection (`freeze.json`).
2. Two new studies were selected from the [official Opportunity Insights data library](https://opportunityinsights.org/data/). The county Excel presentation headers were rejected before generation and its published Stata file substituted; see `acquisition_log.md` and both acquisition manifests.
3. Commit `e6f091f` fixes source hashes and ten source-derived checks before either test description (`evaluation_freeze.json`, `test_checks.json`).
4. Both conditions were generated locally with socket creation disabled; no selector/parser changes followed test inspection.

“Unseen” means not previously used in this project's implementation or evaluation, not a claim about any model's training corpus. These two studies differ from the studies represented by the original ten project tables and the later six local development tables. This remains a small convenience sample within one data publisher.

## Unseen results

| Dataset | Shape | Fully supported: v3 | Fully supported: v4 | Description words: v3 → v4 |
|---|---|---:|---:|---:|
| Fading American Dream: state/cohort absolute mobility | 246 × 4 | 4/4 | 4/4 | 69 → 53 |
| Neighborhoods: preferred county causal place effects | 2,873 × 26 | 3/6 | 1/6 | 120 → 100 |
| Total | Two studies | **7/10** | **5/10** | Same maximum of 120 |

Across all ten checks, v3 has 7 supported, 1 partial and 2 omitted; v4 has 5 supported, 3 partial and 2 omitted. A partial check contains some required parts, not all of them; it is not treated as a half-credit accuracy score. Checks were chosen from sources before generation, reviewed by the same assistant after generation, and are not exhaustive or independently rated. See `review.json` for every judgment and reason.

The state table preserves all four checked facts in fewer words: state/cohort scope, absolute-mobility probability, outcome ages and decade-cohort range. This is a concise success, not evidence of higher factual accuracy than v3.

The county table exposes two selection regressions. V4 drops the 1990/2000 county FIPS distinction and the percentage-point definition, although the latter fits in the remaining allowance. The role heuristics do not recognize the second unit definition as adding enough value. V3 retains both. Both selectors also miss parent-percentile definitions, individual-income meaning and shrinkage details because those source paragraphs are absent from the extracted record set. Better selection cannot recover unavailable evidence.

All 16 extracted test records were verified against their physical PDF regions in each condition (32 record checks), with no socket attempts or model calls during generation. The selected excerpts were also reviewed for source applicability; no contradicted selected claims were identified in this limited review. Exact copying, however, does not establish complete or generally error-free descriptions.

The complete project suite passed **68 tests**. The new tests cover coding versus birth-year lists, incidental dates in administrative fields, budget limits, sample/definition retention and conditioning dependencies. Test success validates those software behaviors, not the research hypothesis.

## Reproduce without a key

Use Python 3.11 and run from the repository root:

```bash
python -m pip install -r local_prototype/selection_v4/requirements.txt

# Only free public file downloads. Choose destinations that do not exist.
python collect_selection_holdout.py \
  --output /tmp/oi-selection-test-inputs \
  --manifest /tmp/oi-selection-downloaded-manifest.json

# Uses the committed, fixed source hashes, not a newly changed manifest.
python run_fact_selection.py \
  --manifest local_prototype/selection_v4/test_sources.json \
  --sources /tmp/oi-selection-test-inputs \
  --output /tmp/oi-selection-replay

# Validate the committed experiment and summarize its explicit review labels.
python evaluate_fact_selection.py
python -m unittest discover -q
```

The collector saves original Excel/Stata/PDF inputs and CSV conversions. The generation runner rejects existing output folders, validates source hashes, runs both conditions with sockets disabled, and writes descriptions, provenance and an execution receipt. The evaluator checks frozen hashes and review coverage and counts supplied labels; it does not assign semantic labels automatically. Saved outputs are under `unseen_results/` and can be inspected without downloading anything.

## Decision

Keep v4 as an experimental branch rather than replace the previous method on the strength of these results. This experiment supports neither an unseen completeness improvement nor superiority over AutoDDG. No new AutoDDG baseline was generated because this task excludes paid generation.

The next development cycle should treat these two tables as development examples, preserve distinct unit/denominator definitions even when their roles overlap, and improve extraction of numbered definitions and later introductory paragraphs. Any revised rules need another freeze and new study-level test inputs. An independent reviewer remains necessary for a stronger scientific claim.
