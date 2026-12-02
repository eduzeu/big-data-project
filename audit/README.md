# Evidence checklist, audit and revision around saved AutoDDG descriptions

This adds a **review-gated stage around AutoDDG output**, rather than a standalone excerpt description. It binds a saved description to its CSV/PDF sources, organizes reviewed facts into a checklist, exposes known errors and unresolved claims, preserves approved whole sentences, and assembles a traceable draft. It uses no models or paid calls.

## What is automated and what still requires review

The code checks source-file hashes, dimensions, evidence quotations, exact review bindings, edit provenance and the word limit. Three narrow rules flag possible city/CZ, quarter/quartile and parent-income quartile/quintile mismatches. Those are warnings, not automatic factual verdicts.

Meaning, field binding and source applicability are **not** established by copying a quote. Facts must be reviewed before editing prose. Existing source-reviewed assertions and baseline judgments from `revisions/manual_v1/revisions.json` are reused for this development demonstration. The new pipeline does not rediscover or independently verify their semantic judgments. It does not use the old revisions as fresh model outputs.

For a new dataset, the local extractor only prepares `needs_review` candidates. It cannot approve them. A reviewer must inspect scope, field binding, units, denominators and conflicts, write a review note, and decide which facts are essential. Conflicting sources block revision; no reviewed evidence also blocks revision. All resulting assistant-reviewed drafts still require independent review.

## Development run

- Ten original saved CSV-only AutoDDG baselines remain unchanged and hash-bound to their original generation records.
- Forty existing source-reviewed assertions were reused; 82 supporting quotations were rechecked against the original PDFs and the ten CSV/PDF pairs were hash-verified.
- Four complete baseline sentences were explicitly reviewed and preserved. A supported subclaim never automatically approves its entire compound sentence.
- The remaining sentences were removed from the draft unless verified. **Unverified is not false**; this conservative policy can discard correct information and needs independent information-loss review.
- All forty supplied essential assertions fit within each 120-word draft. This is assembly coverage of an intentionally supplied fact bank, not a new 40/40 factuality score or a claim that every essential fact is known.
- Six automatic candidate warnings were raised. Their precision/recall has not been independently measured.
- The real minimum-threshold-versus-mean codebook discrepancy blocks the conflict control. Unreviewed local extractor output blocks the second control. Both controls use local excerpt fixtures, **not new AutoDDG baselines**.
- All **95 software tests** passed; zero model/paid calls or generation socket attempts occurred.

Checklist categories are row unit, population, time, measures, units, denominator, conditioning and uncertainty. `not_established_in_packet` means unknown in this reviewed packet; it does not mean absent from the documentation or not applicable. Per-dataset JSON includes every edit, supporting quotation, imported review finding, automatic warning and unresolved essential fact.

[Side-by-side outputs](SIDE_BY_SIDE.md) · [Counts and limitations](summary.json) · [Conflict control](conflict_control_results/atlas_income_crosswalk_conflict_demo/audit_and_revision.json)

## Reproduce the saved development workflow

Python 3.11, from the repository root:

```bash
python -m pip install -r audit/requirements.txt
python prepare_autoddg_review.py --saved-development --output /tmp/autoddg-review-packets
python run_autoddg_review.py \
  --packets /tmp/autoddg-review-packets \
  --source-inputs data/validation_sources \
  --output /tmp/autoddg-reviewed-drafts
python evaluate_autoddg_review.py
python -m unittest discover -q
```

The original CSV/PDF inputs must be present under `data/validation_sources`; they are preserved in the NYU project and are not committed to Git. Choose new output paths. The evaluator validates the committed artifacts and counts explicit states; it is not a semantic judge.

## Prepare an additional dataset for review

Put its CSV/PDF together in a local source directory and supply an existing description:

```bash
python prepare_autoddg_review.py \
  --csv /path/to/data.csv \
  --documentation /path/to/codebook.pdf \
  --baseline /path/to/saved-description.md \
  --output /tmp/new-review-packet.json
```

Inspect the packet before changing review states. An approved fact needs an evidence quotation, a source-consistent interpretation and a review note. Mark disagreements `source_conflict`; do not choose whichever wording seems convenient. Whole-sentence preservation needs a separate exact-text attestation covering all its claims. Old review labels cannot transfer to changed description text. The source files remain hash-bound.

Then run `run_autoddg_review.py` with that packet and its source directory. Until facts are reviewed, the expected outcome is a blocked revision. The program will not generate a new AutoDDG baseline or request an API key.

## Scientific status and next test

This is a useful audit/revision workflow with explicit review gates, not an automatic general-purpose fact checker or a demonstrated improvement of AutoDDG. Review is by the same assistant and uses known development evidence. No fresh model-generation experiment, independent accuracy assessment or unseen-study success is claimed.

The next valid evaluation needs independently reviewed fact packets and complete sentence/claim checks on additional saved AutoDDG outputs. Compare original versus revised factual errors, essential omissions, retained correct information and unresolved conflicts under the same length limit. The independent-review worksheet includes prompts for that assessment. New paid generation is not part of this implementation.

## Second-pass source review

An assistant-led full-source follow-up found substantive correct-information loss in seven of ten revised drafts, minor loss in two, and redundant dimensions in four. Original mortality summaries were recomputed and are correct as unweighted stored-cell means. Source definitions improve, but important sample/timing/disclosure details remain omitted. This is not an independent human review; user sign-off remains pending. [Report and source-linked findings](../second_review/REPORT.md).

## Latest retention-policy repair

The v2 policy works with reviewed fact units rather than whole-sentence deletion. Ten known development briefs include all 77 supplied units under 120 words, covering the mapped prior losses and gaps without repeated dimensions. Conflicting/unreviewed evidence remains blocked, and budget omissions are explicit. All 114 tests pass with no paid calls. This is known-data engineering validation, not an independent accuracy or generalization result. [Latest descriptions, results and reproduction](../retention_v2/REPORT.md).
