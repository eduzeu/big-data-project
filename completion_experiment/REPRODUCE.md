# Reproducing the experiments without paid calls

Run commands from the repository root. The final local experiment, the small-model format pilot, and the historical AutoDDG provider experiment are separate. Never pool their counts or replace their outputs.

## Saved-output evaluation

Use the `feature/local-rag-completion` branch (or its pinned commit), not the older default branch. The summaries and figures below reuse saved generations and do not run a model or make paid calls.

Install the pinned dependencies in a fresh Python 3.11 environment (a compatible PyTorch build may be needed on another platform):

```bash
python -m pip install -r completion_experiment/requirements.txt
python -m unittest test_completion_experiment test_prepare_grounded_rag
python summarize_rag_audit.py
python summarize_completion.py
python build_completion_artifacts.py
```

`rag_evaluation/annotations.json` and `source_targets.json` contain the source ratings and evidence for the original 60 descriptions. The summary script validates identities and recomputes fixed labels; it does not independently judge their truth. Supplying `--source-root /path/to/data/validation_sources` additionally verifies source PDF hashes and all quotation/page matches. The source acquisition mappings are in `experiments/data_validation.json` and `papers/manifest.json`.

## Rerun local generations

The model download is free; inference is local. It does not require OPENAI_API_KEY:

```bash
python download_completion_model.py --output /tmp/big-data-model.json
```

Replay the validated frozen requests into a fresh directory:

```bash
python replay_completion.py \
  --output /path/to/new/run \
  --model-info /tmp/big-data-model.json --device cpu
```

Use `--device mps` on a supported Mac for acceleration. All model loading and inference block network socket creation. Frozen requests include the source evidence needed for this replay; no raw provider responses, key or fresh question-generation calls are required. Model weights/revision and environment are pinned. GPU/CPU and library numerical differences may change greedy outputs; exact saved outputs, hashes and ratings remain the reproducible evaluation record. One deterministic repeat per condition is used; copying/rerunning greedy results does not increase independent sample size.

`run_completion_local_v3.py prepare` rebuilds requests from the saved local input folder, prepared codebook evidence and replication audit. The preserved `PROTOCOL_V3.md`, request hashes and source hashes define the final comparison. No target labels, reference descriptions or reviewed prose are generation inputs.

## Rebuild replication audit

Acquire the four official packages described in `REPLICATION_FINDINGS.md`. Verify archive hashes; check out the exact race and health commits before extraction. Extract .do/.ado files as text into local source directories; never execute them. The required command is:

```bash
python collect_replication_audit.py \
  --assets /path/to/assets \
  --health /path/to/healthinequality-code \
  --output /path/to/new/audit
python replication_lineage.py \
  --audit /path/to/new/audit/audit.json \
  --output /path/to/new/lineage.json
```

Expected assets: `inventors.zip`, `college.zip`, extracted trees `inventors/`, `college/`, and cloned/pinned `race/`. `replication_lineage.py` extracts lexical assignments, dependencies, assembly operations and unresolved columns. These are not runtime values or full provenance proofs. Downstream-only code is not eligible for the generation ablation.

The Atlas AEA code deposit requires a terms-of-use download step and was not acquired; do not circumvent that step. Its known location and the absence of acquired source are recorded rather than filled with guessed code. College exhibit code consumes released tables rather than reconstructing their private inputs. Those limitations are part of the reproducible result.
