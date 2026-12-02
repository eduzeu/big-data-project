# Local extraction and fact selection: hardening and further validation

The latest pipeline fixes specific merged-cell and shared-file scope failures. On two further unused tables, it fully supports 7/11 targeted checks versus 6/11 for the older v4 pipeline. V5 also reaches 7/11 on these tables, so the additional v6 scope safeguards have no measured gain on this validation set. **There is still no demonstrated broad unseen-study improvement or win over AutoDDG.** All work used zero models and zero paid calls.

## What changed

V5 extracts numbered definitions and later introductory paragraphs, separates distinct unit roles, and records unselected evidence. Its frozen new-study experiment failed: merged PDF cells attached definitions to the wrong fields, and a shared migration dictionary supplied a paragraph for the wrong CSV. The complete failure and extraction/selection ablations remain in [the V5 report](../evidence_v5/REPORT.md). Correctly copied text was nevertheless incorrectly applied.

V6 then used those failures as development examples. It adds:

- File-specific paragraph scope, including continuation sentences, keyed to the actual CSV filename.
- Matching subsection scope for multi-table codebooks.
- Rejection of composite multi-label PDF cells; top-aligned two-column definitions are bounded by neighboring labels rather than sharing one merged definition.
- Explicit field-bullet extraction that keeps formulas and denominator continuation lines.
- Separate selection value for different formula denominators, explicit primary measures and primary samples.
- Core definitions with dependent qualifier records. Unselected records and unmapped columns remain visible in JSON; those signals do not identify every semantic omission.

On the known Social Capital/Migration development cases, v6 removes the selected college-OPEID-to-county misbinding and wrong-file pool definition. Its twelve targeted checks have 6 supported, 2 partial and 4 omitted, compared with V5's earlier 1 supported, 9 omitted and 2 contradicted. This is development repair, not a new test of generalization. Several facts still do not fit or are not selected within 120 words.

## Frozen validation on further unused tables

V6 code, dependencies and runner were frozen in commit `526f780` before discovering or opening the new table documents. Source hashes and eleven source-derived checks were committed in `533321a` before any condition was generated. The algorithms remained unchanged after test inspection. See `freeze.json`, `evaluation_freeze.json` and `test_checks.json`.

The further inputs are the Atlas income/wage percentile-to-dollar crosswalk (101 rows × 7 fields) and education transition matrices by race/gender (15 × 27). Their table codebooks had not been used previously, but their study families had. This is **unused-table validation within known study families**, a weaker test than unseen-study generalization.

| Targeted result | V4 | V5 | V6 |
|---|---:|---:|---:|
| Fully supported | 6/11 | 7/11 | 7/11 |
| Partial | 2 | 1 | 1 |
| Omitted | 3 | 3 | 3 |
| Contradicted on these targeted checks | 0 | 0 | 0 |

The single added fully supported check is the child individual-income age-26 variant in the crosswalk. V4 retained only the household age-26 variant. All conditions retain the education-table sample sources/ages and conditional child-given-parent denominator. All still omit mother-priority wording, education-code meanings and F/M/P meanings from the brief; CPI-U adjustment is also omitted. Some of those facts are extracted but not selected. The dangling “see categories above” wording is explicitly recorded as an incomplete meaning dependency.

There is a source discrepancy in the Atlas codebook: its introduction describes interpolated minimum thresholds while field definitions use “Mean.” None of the generated briefs flags that conflict. It is recorded separately in `test_checks.json` and `review.json`. Agreement with a copied field definition does not independently establish the dataset's true statistic. Zero contradicted targeted checks must not be read as zero errors overall.

The first acquisition candidate, the tract-boundary crosswalk, had DOCX rather than PDF documentation and was replaced before generation. All acquisition decisions are in `acquisition_log.md`; no table was removed based on generated quality.

## Validation and limits

The full software suite passed **80 tests**. Frozen module/input/check hashes and evidence dependencies were checked; each extracted quote was verified against its recorded PDF region. All generation ran with socket creation blocked, with zero socket attempts or model calls. Execution receipts and every condition's output are saved in `development/` and `unused_table_results/`.

Semantic labels were assigned by the same assistant that developed the method. These are small, targeted source-consistency checks, not a blind or independent factuality benchmark. Different test sets must not be combined into one accuracy rate. No new paid AutoDDG baseline was generated, so these comparisons isolate changes among the local pipelines.

A worksheet with anonymized output labels is saved in `human_review_worksheet.md` for a teammate to review against the source PDFs. It has not been independently rated; `human_review_key.json` keeps the method mapping separate. No messages or review requests were sent to anyone.

## Reproduce without an API key

From the repository root, using Python 3.11:

```bash
python -m pip install -r local_prototype/evidence_v6/requirements.txt

# Public source downloads only; choose destinations that do not already exist.
python collect_evidence_v6.py \
  --sources /tmp/oi-hardening-inputs \
  --manifest /tmp/oi-hardening-downloaded-manifest.json

# Uses the fixed committed source hashes, not a newly changed manifest.
python run_evidence_pipeline_v6.py \
  --manifest local_prototype/evidence_v6/test_sources.json \
  --sources /tmp/oi-hardening-inputs \
  --output /tmp/oi-hardening-replay

# Validates the committed experiments and counts explicit review labels.
python evaluate_local_hardening.py
python -m unittest discover -q
```

The collectors keep raw public inputs and convert Stata with pandas 3.1.1 without recoding columns or sampling rows. Generation rejects mismatched input hashes and existing output directories. The evaluator validates artifacts and counts labels; it does not assign semantic judgments automatically.

## Current conclusion

The scope and layout safeguards repair concrete failure modes, and the unused-table test shows a small completeness gain over v4. The stronger V5 new-study test failed and remains part of the evidence. The next scientific milestone is an independent source review and a new study-level test of the frozen hardened method. Source contradictions and indispensable qualifier/category dependencies still need explicit handling before claiming reliable automatic accuracy and completeness.
