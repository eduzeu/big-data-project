# Direct description quality experiment

Status: the paid experiment was not run. The user selected free source-reviewed
editorial revisions instead; see ../../revisions/manual_v1/REPORT.md. The code and
prepared inputs are retained for provenance. `run_plan.json` describes the
unexecuted API proposal. No new API calls were made.

The source-first generator extracts an evidence ledger, writes approximately
100 words using only that ledger, and checks every final sentence against the
original source passages. It excludes the old speculative semantic profile.
Rejected sentences are dropped, with all omissions retained in evaluation.

Four conditions are compared on ten datasets with three description repeats:

1. The 30 preserved CSV-only descriptions from the completed matched experiment.
2. The 30 preserved matched-paper descriptions from that experiment.
3. Thirty new source-first descriptions using the same mapped paper passages.
4. Thirty new source-first descriptions also receiving the paired table documentation.

A frozen copy of the existing 40-target rubric was saved before new generation.
Generation does not receive the target rubric, curated reference corrections or
previous evaluations. A separate gpt-5.1 evaluator receives anonymized sentences,
the original table documentation, observed CSV profiles and mapped paper passages.
It checks every sentence and all four targets for each dataset. Conditions are
hidden from requests, although their writing styles may still reveal them.
Exact evidence IDs and quotations are validated by code.

Report fully supported target coverage out of 120 checks per condition, complete
sentence-support rates, contradiction/unsupported counts, actual word lengths and
abstentions. Exclude pure nonfactual promotion from factual-support denominators.
Also exclude the deterministic dimension-only prefix in the semantic-only metric.
A short abstention must never appear as a complete description simply because its
row and column counts are correct.

This is a development experiment. The model evaluator is not an independent human
rater; the 40 targets do not exhaust completeness. Documentation-assisted source
consistency is not held-out accuracy. Three repeats share a single extracted ledger
per dataset/input condition. Models and review architecture change, so this tests
the improved pipeline, not the isolated causal effect of adding context.

`manual_source_checks.json` records seven exact-source regression checks made
separately by Codex. They are not supplied to generation and do not substitute for
the planned evaluation. Software tests validate enforcement, not scientific truth.

## Run after approval

```bash
python description_quality.py --inputs data/validation_sources --matched results/matched_experiment --output results/description_quality
python description_quality.py --output results/description_quality --generate
```

The second command privately prompts for the key if the environment variable is
absent. Planned calls: 140 generation/review calls and 120 evaluation calls, with
at most one schema/provenance repair per stage (maximum 520 calls). Requests,
responses, validation outcomes and outputs are preserved. Completed stages are
reused on resume; the script refuses changed code, input hashes or target rubric.
No result or improvement claim is established by preparation.
