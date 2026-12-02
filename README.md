# Research-oriented dataset descriptions

This repository extends [AutoDDG](https://arxiv.org/abs/2502.01050) with evidence
from associated scientific papers, table codebooks and selected replication
scripts. The experiments use ten Opportunity Insights tables from five research
projects. `main` contains the implementation, preserved experiments, evaluation,
source provenance and reproduction instructions. The manuscript and slides are
intentionally withheld from this branch.

## Findings

The two experiments use different final generators and must be interpreted
separately:

| Experiment | Fully supported semantic targets | Explicitly incorrect targets |
|---|---:|---:|
| Original AutoDDG: CSV → paper | 13/120 → 19/120 | 19/120 → 24/120 |
| Local Qwen: paper → paper + codebook | 7/40 → 22/40 | 10/40 → 2/40 |

The original paper-only extension does not establish improved factual accuracy.
Codebooks improve selected definitions in the controlled local follow-up. This
is assistant source review on known development cases, not independent human
validation or overall claim accuracy. Additional unsupported statements remain.

The six-table static-code ablation regresses: support falls from 17/24 to 13/24,
and incorrect targets rise from 1/24 to 2/24. Removing semantic guesses also has
mixed effects. More context does not automatically improve descriptions.

## Reproduce the saved evaluation without paid calls

Use Python 3.11. Versions were recorded on macOS ARM64; other platforms may need
a compatible PyTorch build. The following commands do not generate descriptions,
load model weights or call a paid provider:

```bash
git clone https://github.com/eduzeu/big-data-project.git
cd big-data-project
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r completion_experiment/requirements.txt
python -m unittest test_completion_experiment test_prepare_grounded_rag
python summarize_rag_audit.py
python summarize_completion.py
python build_completion_artifacts.py
```

These summaries recompute fixed source ratings, not new independent judgments.
The tests above check source boundaries and experiment controls. The full suite also requires AutoDDG and its dependencies; see the requirements
files. A clean checkout runs 125 tests: 120 pass and five real-corpus integration
tests skip until their external inputs are acquired. Unit tests use local
fixtures and mock model clients; no paid calls are made.

## Results and evidence

- [Final local experiment and limitations](completion_experiment/REPORT.md): 46
  unchanged automatic descriptions, source ratings and ablations.
- [All local descriptions and source judgments](completion_experiment/SOURCE_REVIEW.md).
- [Local results, lengths and paired comparisons](completion_experiment/summary.json).
- [Result tables](completion_experiment/tables/) and [figures](completion_experiment/figures/).
- [Original matched accuracy/completeness audit](rag_evaluation/REPORT.md): 60
  primary descriptions across three repeats.
- [Original paired descriptions](rag_evaluation/TARGET_REVIEW.md) and
  [correct meanings with source quotations](rag_evaluation/source_targets.json).
- [Original request-control verification](rag_evaluation/offline_metrics/matched_request_verification.json).
- [Static-code audit and coverage limits](completion_experiment/REPLICATION_FINDINGS.md).
- [Full reproduction instructions](completion_experiment/REPRODUCE.md).

Four targets per table measure reporting units, field meanings and important
statistical qualifications. Supported, partial, omitted, incorrect and ambiguous
outcomes remain separate. An omitted target is not a correct answer. Search,
ROUGE and BERTScore are secondary measures, not evidence of factual correctness.

## Pipeline

1. Validate CSV identity and retain a structural profile, ten sampled rows and
   the original tentative LLM semantic profile.
2. Use eight saved, schema-specific questions per table to retrieve passages
   from its mapped paper with BM25 and reciprocal-rank fusion.
3. Add exact table documentation in a separate condition; preserve source IDs,
   pages and file hashes. Treat external text as quoted data, not instructions.
4. Audit Stata source and attach only defensibly bound construction/assembly
   snippets. Preserve unresolved macros and dependencies.
5. Generate and retain every output, then evaluate against source definitions.

The historical matched experiment completed 76 provider calls: ten question
calls, 60 primary descriptions and six secondary script-assisted descriptions.
The present offline workflow reuses those inputs/results. The final local study
uses Qwen2.5-3B-Instruct with greedy decoding; no new paid calls were made for it.
The final 46 outputs are separate from 37 preserved local development outputs.

## Free local generation replay

The optional model download is free. Replay uses cached weights and blocks
network sockets during inference; it needs no OPENAI_API_KEY:

```bash
python download_completion_model.py --output /tmp/big-data-model.json
python replay_completion.py --output /path/to/new/run \
  --model-info /tmp/big-data-model.json --device cpu
```

Use `--device mps` on a supported Mac. Choose a fresh output directory to preserve
prior runs. Hardware/library differences can change greedy output; the saved
requests, outputs and labels define the reported evaluation. Full protocols,
model hashes and environment versions are in `completion_experiment/`.

## Source acquisition and code coverage

`papers/manifest.json` records associated papers and table mappings;
`experiments/data_validation.json` records validated CSV/documentation identities.
Downloaded PDFs and raw replication trees remain local and ignored. Frozen
requests include the evidence needed to replay the final local experiment.
Original files must be acquired separately to recompute full profiles, rebuild
the corpus or verify PDF quotations.

The code audit inventories 254 scripts and records 124 lexical construction or
assembly operations. Six tables have source-bound snippets; two college cases
have downstream-only code, and two Atlas code packages were not acquired. No
Stata execution, private microdata reproduction or full per-variable lineage is
claimed. See the [source audit](completion_experiment/REPLICATION_FINDINGS.md).

## Additional development record

The earlier extraction/review pipelines, local parsers and editorial revisions
are retained for provenance. Their outputs and scores must not be pooled with
the two main experiments above:

- [Earlier unmatched comparison](evaluation/REPORT.md).
- [Local extractive prototype and retained failures](local_prototype/REPORT.md).
- [Frozen unseen-study selector regression](local_prototype/selection_v4/REPORT.md).
- [Reviewed editorial revisions](revisions/manual_v1/REPORT.md), which are not
  automatic model improvements or independent human ratings.

Historical provider-generation scripts remain available, but new hosted runs are
optional and may incur charges. None is invoked by the saved-evaluation or local
replay commands above. Credentials, raw provider logs, model weights, downloaded
paper PDFs, authored manuscript and slides are not added by this main update.
