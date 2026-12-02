# Free local description prototype

`local_codebook.py` is a deterministic extractive generator. It reads CSV metadata
and a paired PDF codebook, selects verbatim context/definitions and records the
matching fields and source pages. It uses no model, key, embeddings or paid API.
Version 2 is deliberately conservative about wrapped or merged table cells.

[Read the test findings](REPORT.md) and [all generated outputs](OUTPUTS_AND_REVIEW.md).
Six additional tables were tested in two sequential frozen versions. Version 1
has real binding errors; version 2 retains only five supported excerpts on two
further tables but misses several definitions. Neither is an independently
validated substitute for AutoDDG. Manual reference revisions are not generator
inputs and are not counted as automatic results.

## Install the local-only dependencies

Use Python 3.11 in an isolated environment:

```bash
python3.11 -m venv .venv-local
source .venv-local/bin/activate
python -m pip install -r local_prototype/requirements.txt
```

## Describe a CSV and its codebook

```bash
python local_codebook.py --csv path/to/table.csv --documentation path/to/codebook.pdf --output results/local_description.json
```

Omit `--documentation` for the schema-only comparator. `--word-budget` defaults
to 120. The generator has no network code and does not read API-key environment
variables. Each run records source hashes, matched and unresolved columns,
selected excerpts and the exact generator checksum. An unresolved field may
have a definition the parser could not safely read; it does not mean no definition
exists. A shared maximum word count does not imply equal realized lengths.

## Reproduce the tests

The collector makes only free downloads of the pinned public data and documents.
The runner disables outbound sockets during extraction and generation.

```bash
python collect_local_test_data.py --version v1 --output data/local_test_v1
python run_local_prototype.py --version v1 --inputs data/local_test_v1 --output results/local_replay_v1
python collect_local_test_data.py --version v2 --output data/local_test_v2
python run_local_prototype.py --version v2 --inputs data/local_test_v2 --output results/local_replay_v2
python -m unittest test_local_codebook -v
python evaluate_local_prototype.py
```

The first dataset set has four CSV/PDF pairs from three projects. The gender-gap
source is Excel; its first worksheet is converted to CSV without row filtering,
using the recorded pandas/xlrd versions. The second set has two new projects.
Changed public files or conversion hashes stop replay instead of silently
replacing frozen inputs. Raw downloads stay in the local data folders.

`local_codebook_v1.py` preserves the original frozen implementation. The runner
checks the appropriate generator hash and evaluation-plan hash. It refuses changed
rules under the old test label. Output paths must be new to preserve prior runs.

`evaluate_local_prototype.py` verifies artifact identities and counts the manual
judgments in `review.json`. It does not decide factual truth by matching strings.
The pre-generation target definitions and their exact source excerpts are stored
in `evaluation_plan.json` and `evaluation_plan_v2.json`. Assessment labels were
added after generation and include all failures, omissions and ambiguities.

## Structured parser development

A separate local parser now uses physical PDF cell boundaries and explicit outcome dictionaries. See [development findings and run instructions](STRUCTURED_DEVELOPMENT.md). Its six development tables reuse the earlier test sets; these results are not a fresh holdout or evidence of beating AutoDDG. Frozen v1/v2 code and results remain unchanged.

## Fact selection and unseen-study evaluation

The frozen v4 selector restores useful facts on the six development tables. On two unseen studies it retains 5/10 fully supported targeted checks versus 7/10 for v3, so it is not an overall improvement on this test. Read the [complete comparison and reproduction steps](selection_v4/REPORT.md). Both conditions run locally with no paid calls.

## Latest free extraction and selection hardening

The V5 new-study experiment failed because of merged-cell binding and shared-document scope. V6 repairs those cases in development. On two further unused tables within known study families, V5 and V6 retain 7/11 fully supported targeted checks versus V4's 6/11. This is a small table-level gain, not proof of new-study generalization or beating AutoDDG. All 80 software tests pass; no models or paid calls were used. See the [complete results, retained failures and run instructions](evidence_v6/REPORT.md).

## Review-gated audit around saved AutoDDG output

The new stage binds source evidence to saved descriptions, flags narrow candidate mismatches, preserves reviewed whole sentences and assembles traceable drafts. It runs on the ten original baselines with reused source-reviewed facts; source conflicts and unreviewed candidates block revision. All 95 software tests pass with no model or paid calls. This is an annotation-assisted workflow, not a new semantic accuracy result. [Workflow, outputs and limitations](../audit/README.md).
