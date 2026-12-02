# Research-oriented dataset descriptions

This project extends [AutoDDG](https://arxiv.org/abs/2502.01050) with evidence from
research papers and table documentation. It uses ten Opportunity Insights tables
associated with five research projects. Code and results for the current work
are on several feature branches; the final follow-up is on **feature/local-rag-completion**.

## Final local source-grounding study

The [completed experiment](completion_experiment/REPORT.md) includes **46 actual
local generations**, source-based accuracy/completeness ratings, semantic-profile
and static-code ablations, reproduction scripts, tables and figures. No new paid
calls were made. In the same local model, adding codebooks changes fully supported
targets **7/40 → 22/40** and incorrect targets **10/40 → 2/40** versus paper-only.
These are selected semantic targets on known tables, not overall factual accuracy
or an independently reviewed benchmark. Additional errors remain.

Static code was audited across ten table cases: six have construction/assembly
evidence, two have downstream-only code, and two Atlas packages were not acquired.
Adding code on the same six eligible tables **regresses** support (17/24 → 13/24).
The complete per-variable-lineage proposal is therefore explicitly narrowed.

See the [guidelines/readiness check](completion_experiment/GUIDELINES_CHECK.md)
for verified requirements and remaining authoring tasks.

Start with the [writing packet](completion_experiment/WRITING_PACKET.md),
[proposal alignment](completion_experiment/PROPOSAL_ALIGNMENT.md),
[all final output ratings](completion_experiment/SOURCE_REVIEW.md), and
[reproduction instructions](completion_experiment/REPRODUCE.md).
This local Qwen experiment is separate from the original AutoDDG model below.

## Matched RAG accuracy and completeness comparison

The [completed source-based evaluation](rag_evaluation/REPORT.md) assesses all
60 saved automatic descriptions (10 tables × 2 conditions × 3 repeats), separately
from reviewed revisions and older unmatched experiments. Fully supported semantic
targets increase from **13/120 to 19/120**, but incorrect targets also increase
from **19/120 to 24/120**. This is a small targeted coverage gain, **not demonstrated
factual accuracy improvement**. Labels are assistant source judgments, not an
independent human evaluation. No new paid calls were made.

See the [paired review](rag_evaluation/TARGET_REVIEW.md),
[annotations](rag_evaluation/annotations.json),
[source evidence](rag_evaluation/source_targets.json), and
[reproduction instructions](rag_evaluation/REPORT.md#reproduction-and-limits).
The historical results below are different experiments and should not be pooled
with this matched comparison.

## Current results and status

The saved development comparison contains CSV-only, strict paper-only and
documentation-assisted descriptions. Four targeted definition checks per table
produce 40 checks per condition. Supported counts are 7, 5 and 33 respectively.
These are incomplete, Codex-assisted source checks, not overall factual accuracy.
Documentation is an input to the last condition, so its agreement with the
reference is source consistency rather than held-out performance.

The completed search experiment uses 40 development queries and ten candidates.
Description-only hit rate at one is .350 / .325 / .550; adding the same dataset
titles gives .675 / .675 / .700. ROUGE and BERTScore results are saved separately.
Models, review stages and lengths differ across these older conditions.

**The matched experiment has completed all 76 API calls.** See the
[matched experiment report](evaluation/MATCHED_EXPERIMENT_REPORT.md) and
[recorded results](evaluation/matched_results.json). It keeps AutoDDG generation,
model, semantic profile, temperature and target word count fixed. Eight questions
per dataset drive paper retrieval. Three repeats give 60 primary descriptions,
plus six script-assisted descriptions on two tables and ten question calls.
Static script evidence has been extracted from 118 official .do/.ado files,
but no Stata analysis has been executed. The paper is updated with the completed experiments; the slides still need the
completed matched results incorporated. Individual team credits remain deferred for confirmation. See [submission checklist](SUBMISSION_CHECKLIST.md).

## Free local prototype and new-table tests

The [local codebook prototype](local_prototype/README.md) runs without any model
or paid API. Six additional tables were tested across two frozen versions.
The first test exposed wrong PDF row bindings. The conservative second version
produced five supported excerpts on two further tables but covered only 3/8
semantic targets. [Read the full findings and failures](local_prototype/REPORT.md).
These new tests use a local schema-only comparator, not newly generated AutoDDG
baselines. Do not report the manual revisions or exact-copy provenance as proof
of automated accuracy.

## Fact selection: new unseen-study test

A frozen local selector was tested on two previously unused studies with the
same parser and 120-word cap. It improves several known development descriptions
but retains only 5/10 fully supported targeted checks on the unseen tables,
versus 7/10 for the previous selector. This is a regression, not proof of beating
AutoDDG. [Results, failures and free reproduction steps](local_prototype/selection_v4/REPORT.md)
are saved on **feature/structured-codebook-parser**. No paid calls were made.

## Source-reviewed revisions without new API calls

The [ten revised descriptions](revisions/manual_v1/REVISED_DESCRIPTIONS.md) and
[manual comparison](revisions/manual_v1/REPORT.md) correct definitions directly
from the original table documentation. Fully supported coverage is 6/40 for the
original ten CSV-only baselines and 40/40 for these targeted editorial revisions.
The baseline recheck downgrades one earlier date-range judgment from supported
to partial; the old evaluation is preserved. These edits and scores were made
by the same assistant on known development targets. They do not demonstrate an
improvement of the automated model or independent accuracy. No paid API calls
were made for this revision. The proposed paid quality experiment was not run.

## Reproduce saved metrics without an API key

Use Python 3.11. The dependency versions were checked on macOS ARM64; other
platforms may need a compatible PyTorch build.

```bash
git clone --branch feature/final-project-completion --single-branch https://github.com/eduzeu/big-data-project.git
cd big-data-project
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-evaluation.txt
python description_search.py --output results/search_reproduced.json
python evaluate_similarity.py --bertscore --output results/similarity_reproduced.json
```

The first BERTScore run downloads the pinned evaluation model; it makes no paid
OpenAI calls. Inputs are `evaluation/comparison.json`, the frozen search queries,
and the reviewed reference descriptions. A new checkout can reproduce these
metrics without the private Drive folder or the original full CSV files.

- [Targeted factual checks and provenance](evaluation/REPORT.md)
- [Original side-by-side outputs](evaluation/SIDE_BY_SIDE.md)
- [Search results including all query rankings](evaluation/search_results.json)
- [ROUGE and BERTScore](evaluation/similarity_results.json)
- [Recorded timing and token coverage](evaluation/efficiency_results.json)
- [Scientific manuscript](report/PROJECT_REPORT.md)
- [Editable Word manuscript](report/Dataset_Description_Project_Report.docx)
- [PDF manuscript](report/Dataset_Description_Project_Report.pdf)
- [Presentation PDF](presentation/Project_Presentation.pdf)

These references and queries were created during development with AI assistance.
They are not independent human labels or a held-out benchmark. Six paper-only
abstentions remain in every metric denominator and contribute no description text.
No significance or dollar-cost claim is made.

## Prepare and run the matched experiment

In the activated environment, install AutoDDG and paper extraction dependencies:

```bash
python -m pip install -r requirements.txt -r requirements-papers.txt
python collect_papers.py
python paper_retrieval.py build
python finish_experiment.py
```

The last command only prepares the experiment. The versioned input snapshot
contains the original ten-row CSV samples, full-table structural profiles,
semantic guesses, and exact script excerpts for two explicitly linked tables.
Replaying those preserved inputs is different from recomputing profiles from
full CSVs. The paper index is rebuilt from the downloaded PDFs; refreshed source
versions or PDF extraction changes may alter new generation results.

To execute and score the experiment:

```bash
python finish_experiment.py --generate --bertscore
```

It prompts for your key privately if `OPENAI_API_KEY` is not set. The key is not
written into source files or run logs. This makes **76 paid generation calls**
before any extra evaluator: ten question calls and 66 description calls. Requests,
provider responses, usage, execution order and actual output lengths are saved
under `results/matched_experiment`. There are no automatic paid retries.
A failed run stays preserved; use a new `--output results/matched_retry` to retry.
A completed run can be rescored without new generation calls.

For optional model-based source checking after generation:

```bash
python judge_matched.py --root results/matched_experiment --output results/matched_judge --generate
```

This adds one paid judge call per generated description. Condition labels are
hidden from the request, but writing style can reveal the condition. This is
neither independent human validation nor a complete audit of all claims.
Review `metric_summary.json` and the source checks before updating the manuscript.
The script-assisted condition has only two tables and is exploratory; the primary
metric collector compares the same ten datasets in CSV and paper conditions.

## Recompute profiles from the original datasets

The full-table inputs are public [Opportunity Insights data](https://opportunityinsights.org/data/).
The team's preserved CSV/documentation folders are local under
`data/validation_sources`; raw downloaded material and provider logs are not
committed. `experiments/data_validation.json` records the ten observed CSV hashes,
dimensions and paired documentation hashes. `papers/manifest.json` retains its
historical acquisition-stage flags; those do not supersede the later validation.

To prepare from full CSVs and saved baseline artifacts instead of the snapshot:

```bash
python run_matched.py --inputs data/validation_sources --baselines results/dataset_validation --stata replication/local/context.json --output results/matched_from_csv
```

The preserved sample must match exactly. This command checks the full CSV hash
against the baseline and refuses mismatched or already-populated output folders.
See [replication evidence](replication/README.md) for rebuilding script context.

## Tests and architecture

```bash
python -m unittest discover -v
```

The full test suite requires installed AutoDDG and the locally built paper index.
It verifies execution, source binding, citation handling and evaluation logic;
it does not establish that generated scientific claims are correct.

```mermaid
flowchart TD
  D[CSV sample and full-table profile] --> S[Saved CSV semantic profile]
  D --> Q[Eight dataset-dependent questions]
  Q --> R[BM25 search in mapped paper]
  R --> G[Matched AutoDDG description generator]
  S --> G
  T[Explicitly linked static Stata excerpts] --> G
  G --> E[Target checks, reference similarity and dataset discovery]
```

`run_matched.py` is the controlled follow-up runner. `run_strict.py` and
`run_documented.py` preserve the earlier extraction/audit/verbatim architecture.
`description_search.py`, `evaluate_similarity.py` and `summarize_efficiency.py`
implement distinct evaluations. The initial one-table pilot is documented in
[historical setup notes](docs/HISTORICAL_BASELINE_SETUP.md); it is not one of the ten
tables in the current comparison.

## Latest free extraction and selection hardening

The V5 new-study experiment failed because of merged-cell binding and shared-document scope. V6 repairs those cases in development. On two further unused tables within known study families, V5 and V6 retain 7/11 fully supported targeted checks versus V4's 6/11. This is a small table-level gain, not proof of new-study generalization or beating AutoDDG. All 80 software tests pass; no models or paid calls were used. See the [complete results, retained failures and run instructions](local_prototype/evidence_v6/REPORT.md).

## Review-gated audit around saved AutoDDG output

The new stage binds source evidence to saved descriptions, flags narrow candidate mismatches, preserves reviewed whole sentences and assembles traceable drafts. It runs on the ten original baselines with reused source-reviewed facts; source conflicts and unreviewed candidates block revision. All 95 software tests pass with no model or paid calls. This is an annotation-assisted workflow, not a new semantic accuracy result. [Workflow, outputs and limitations](audit/README.md).

## Second-pass source review

An assistant-led full-source follow-up found substantive correct-information loss in seven of ten revised drafts, minor loss in two, and redundant dimensions in four. Original mortality summaries were recomputed and are correct as unweighted stored-cell means. Source definitions improve, but important sample/timing/disclosure details remain omitted. This is not an independent human review; user sign-off remains pending. [Report and source-linked findings](second_review/REPORT.md).

## Latest retention-policy repair

The v2 policy works with reviewed fact units rather than whole-sentence deletion. Ten known development briefs include all 77 supplied units under 120 words, covering the mapped prior losses and gaps without repeated dimensions. Conflicting/unreviewed evidence remains blocked, and budget omissions are explicit. All 114 tests pass with no paid calls. This is known-data engineering validation, not an independent accuracy or generalization result. [Latest descriptions, results and reproduction](retention_v2/REPORT.md).
