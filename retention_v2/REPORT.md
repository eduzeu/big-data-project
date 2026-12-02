# Revision policy v2: preserve reviewed facts, fill known gaps, avoid repetition

The last planned implementation repair is complete for the current project scope. On the ten known development datasets, the new briefs include all **77 supplied, reviewed fact units** within the same **120-word maximum**, print dataset dimensions once, and retain the facts mapped to **17 prior information-loss findings** and **20 missing-detail findings**. All **114 software tests pass**. No models, paid calls or generation socket attempts were used.

This is a repaired review-assisted workflow, not evidence that AutoDDG learned to generate better descriptions or that the method generalizes to unseen studies. The previous failed tests remain unchanged.

## Policy change

The old policy preserved or removed entire sentences. A sentence containing one incorrect clause could lose other correct clauses, and preserved prose could repeat the dimension prefix.

The new policy operates on explicit source-reviewed fact units. Correct original clauses have exact baseline-text bindings; their meaning is represented in reviewed wording rather than requiring the entire original sentence to survive. Each fact can have full and compact reviewed variants. A bounded multiple-choice selection keeps essential facts first, then retained original facts, with the brief word cap enforced. It never invents a shortened paraphrase: the chosen text must already have a review state and matching text hash.

A separate full summary includes every approved unit. If a tighter brief cannot fit everything, the program lists the omitted facts and retains them in the full view. The full summary is not compared against a capped baseline as if lengths were matched.

Only one generated dimension prefix is printed. Exact repeated sentences are deduplicated, and dimensions embedded in fact variants are rejected. Source conflicts still block both outputs; unreviewed evidence cannot edit prose. Recomputed aggregate-cell means must state their unweighted interpretation.

## What information returned

The outputs restore student counts and missingness, commute times and education/population topics, mortality years and properly qualified cell summaries, 2000 population measures, race counts/densities, median child earnings, college cohort trends/counts, names/geography, faculty salaries, tuition/fees, enrollment and fields of study.

Added source details include citizenship and birth-cohort restrictions, inventor qualification windows, small-cell/population thresholds, child-income measurement timing, privacy noise/binning, disclosure rounding, college-assignment rules and source/year coverage. The source appendix and edit trace show the exact supporting quotations and CSV checks.

These units expand the original reviewed evidence packet. Therefore the before/after result reflects **both richer reviewed evidence and a changed selection policy**, not a single-component model ablation.

## Regression results

| Check | Result |
|---|---:|
| Development datasets | 10 |
| Original reviewed assertions still represented | 40/40 |
| Supplied reviewed fact units included in every respective brief | 77/77 |
| Prior loss findings with mapped facts included | 17/17 |
| Prior omission findings with mapped facts included | 20/20 |
| Supplied reviewed units omitted from 120-word briefs | 0 |
| Repeated dimension statements beyond the single prefix | 0 |
| PDF quotation checks | 152 |
| Recomputed CSV checks | 8 |
| Software tests | 114 passed |

The brief lengths are **67–113 words**, averaging **91.0**, versus **82.1** for the earlier drafts. Mean character counts are **675.5** versus **581.8**. Variable identifiers, ranges and slash-separated terms count as one whitespace token, so character counts are included and no identical-length claim is made.

The 17/17 and 20/20 counts mean that assistant-reviewed mappings point to included reviewed wording. They are **regression coverage, not independent factual accuracy**. The broad covariate-coverage finding is checked through its named examples; this does not establish that every field in the source is fully described. The shortened variants were source-reviewed by the same assistant and still need a reader's semantic assessment. See [the regression trace](REGRESSION_TRACE.md).

## Negative and stress tests

The existing real threshold-versus-mean codebook conflict blocks revision. A packet of unreviewed extracted candidates also blocks revision; these controls are local excerpt fixtures, not fresh AutoDDG generations. In a 30-word stress run, four omissions are reported explicitly and the full view retains all seven approved units for that case. No silent completeness claim is emitted.

Tests also cover changed variant text, stale retention bindings, mismatched source receipts, actual CSV recomputation, removal of unweighted-mean caveats, duplicate wording and fixed-budget behavior. Source files and packet/module hashes are checked before output.

## Reproduce locally

Use Python 3.11 from the repository root with the original CSV/PDF sources in `data/validation_sources`:

```bash
python -m pip install -r retention_v2/requirements.txt
python prepare_retention_packets.py \
  --source-inputs data/validation_sources \
  --output /tmp/retention-v2-packets
python run_retention_revision.py \
  --packets /tmp/retention-v2-packets \
  --source-inputs data/validation_sources \
  --output /tmp/retention-v2-results
python evaluate_retention_revision.py
python -m unittest discover -q
```

Choose output paths that do not exist. The evaluator verifies committed artifacts and mapped coverage; it does not assign semantic labels automatically. Raw source files remain outside Git in the NYU project. Results include `brief.md`, `full.md` and `result.json` with source evidence, original-text bindings and edit traces.

## Completion status

This closes the last major coding issue identified in the current plan. The remaining project work is to review the latest wording, update the scientific paper and slides to reflect the complete sequence of successes and failures, and run the final reproducibility/submission checks. The project can report its limitations honestly without claiming an overall AutoDDG win. Earlier confirmation that the user read the previous report does not automatically approve these newly generated drafts.

[Latest briefs and full summaries](DESCRIPTIONS.md) · [Structured summary](summary.json) · [Validation plan](validation_plan.json)
