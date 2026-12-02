# Second-pass source review: corrections improve definitions, but lose useful content

**Status: assistant source check completed; your review/sign-off is pending.** This was not performed by the user or an independent human. The same assistant built the drafts and conducted this follow-up, with knowledge of earlier reviews. No blinding, new-study generalization or independent accuracy estimate is claimed. No paid API calls were made.

## What was examined

The ten saved original AutoDDG descriptions and ten frozen review-gated drafts were compared with their complete table codebooks, actual CSV schemas, missingness and selected recomputed statistics. No descriptions were changed during this review. Their hashes are recorded in `source_observations.json` and `annotations.json`.

The review covers 48 original sentence units and 55 draft sentence units, including assertions outside the old forty targets. Field-led lowercase sentences were segmented explicitly; the audit engine's uppercase-only sentence splitter groups some such sentences together. Sentence boundaries, length and content differ between conditions, so raw label counts are not comparable overall accuracy percentages.

## Main findings

The drafts correct several source-definition problems: childhood commuting zones described as cities, income quartiles described as calendar quarters, parent-income quintiles described as quartiles, and missing distinctions between shares, totals, conditional denominators and adjustment families. The stated draft definitions were consistent with the bound sources in this assistant review. That is source agreement, not independent proof that the sources or all interpretations are correct.

The important negative finding is **over-deletion**. Seven datasets lose substantive correct information from the original; two more lose minor naming/detail, and one has no identified correct-information loss. Severity is a qualitative judgment, not a statistical estimate. The drafting policy removed whole unverified sentences, even when some clauses were true. Not all removed information should be restored: generic promotional wording and hard-to-interpret cell averages may deserve less space than sample restrictions. The method nevertheless needs an explicit information-retention objective.

| Dataset | Correct information removed | Important details still absent from draft |
|---|---|---|
| Inventors by college | Minor institution-name detail | U.S.-citizenship restriction, patent application/grant windows, colleges with fewer than ten inventors excluded |
| Inventors by childhood CZ | Child counts, actual missingness; minor abbreviation detail | 1980–1984 birth cohorts, citizenship restriction, small-cell threshold and childhood-location assignment |
| Atlas county covariates | Commuting times and educational-attainment topics | Broader measure coverage and definitions beyond the selected examples |
| Atlas county outcomes | No clear correct-information loss identified | Child-income measurement years/ages; privacy noise and its contribution to standard errors |
| National mortality | 2001–2014 coverage and correct unweighted stored-cell summaries | Small death-count masking; explicit observed year coverage |
| County life expectancy | Population fields measured in 2000 | Sample limited to counties with populations above 25,000 |
| Race national statistics | Race-specific counts and rank-distribution densities | Exact disclosure thresholds/rounding and definitions of attendance/working-hours measurement ages |
| Race CZ income | Minor specificity of Black/Hispanic/White population groups | Privacy binning, midpoint reporting and small-cell omission |
| College access/mobility | Median child earnings, trend measures and counts; name/location detail | Child earnings measured in 2014, primary/fallback cohorts and college-attendance assignment |
| College characteristics | Salary, sticker prices, enrollment and fields-of-study coverage | Data sources/year coverage and a broader measure summary |

Four drafts also repeat row-count information; three of them repeat both row and column counts. This consumes space that could describe omitted facts. The redundancy is a writing-quality issue, not a factual contradiction.

## Numeric cross-check: an example of correct information lost

Full-file recomputation of the mortality table supports the original rounded numbers:

| Quantity across stored rows | Recomputed value |
|---|---:|
| Age at death range | 40–76 |
| Mean age_at_d | 55.0164 |
| Death-year range | 2001–2014 |
| Mean hh_inc | $97,995.5701 |
| Mean mortrate | 0.00607425 |

These are **unweighted arithmetic summaries of aggregate cells**, not population-weighted mean income, mean age or mortality for individuals. Their numeric correctness does not justify the latter interpretations. The draft's income-lag intervals implicitly cover ages 40–76, but its explicit year span and numerical summaries are gone.

The childhood-inventor table also contains 12,665 missing cells. The original observation that missing values exist is correct. Its suggestion that missingness necessarily identifies quality-improvement opportunities is not established; the codebook documents disclosure-related omissions.

## Interpretation of the labels

Raw sentence annotations are in `annotations.json` and totals in `summary.json`. Original sentences are labeled supported, mixed, contradicted, unclear/unverified, or not empirically established. A sentence can mix correct field information with a wrong unit or speculative interpretation. Generic value/purpose statements are not counted as empirical evidence of accuracy or utility.

All 55 draft sentence units were source-supported in this limited review, but this is not a 100% accuracy result. The text was assembled from previously reviewed source assertions, the same assistant reassessed it, and important omissions remain. Correctness alone can favor a description that says very little; completeness and preservation of correct content must be assessed alongside it.

## Recommended changes after review

1. Preserve verified clauses/fields rather than deleting an entire compound sentence because one clause is wrong or unreviewed.
2. Add a retention check for correct source-backed information in the original, with an explicit decision about what is essential under the word limit.
3. Make sample restrictions, outcome timing and disclosure/uncertainty caveats mandatory evidence-checklist items where applicable.
4. Remove repeated dimension prose before dropping substantive definitions.
5. Fix lowercase field-sentence segmentation before reusing sentence-level audit attestations on additional descriptions.

These are recommendations. The original outputs remain frozen so the review is not silently turned into a post-hoc improved test result.

## Verification and your sign-off

All ten CSV/PDF identities and every linked finding quotation were reverified; 37 source quotations support the information-loss and remaining-omission findings. Software tests check text segmentation, immutable review bindings and that an unperformed human review cannot be recorded as completed. The machine checks verify provenance and annotation accounting, not the semantic judgments themselves.

Read [the detailed case reviews](CASE_REVIEWS.md) and record the scope you actually checked in [USER_SIGNOFF.md](USER_SIGNOFF.md). Reading this summary and independently checking all source documents are different review scopes. No completed review is attributed to you before confirmation. A later sign-off should be saved separately, preserving these original annotations.

Reproduce from the repository root with Python 3.11 and the existing project environment:

```bash
PYTHONPATH=. python second_review/verify_source_facts.py \
  --source-inputs data/validation_sources \
  --output /tmp/second-pass-source-observations.json
PYTHONPATH=. python second_review/evaluate_review.py \
  --source-inputs data/validation_sources
python -m unittest discover -q
```

The raw source files remain in the NYU project, outside Git. Neither script assigns semantic labels automatically or makes paid/model calls.
