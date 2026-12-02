# Proposal alignment and scope

This study follows the selected Project 2 direction: enrich AutoDDG with scientific articles and evaluate descriptions, using Opportunity Insights. It does not pursue the alternative multimodal direction or claim large-collection scalability.

| Proposed component | Delivered evidence | Status / scope |
|---|---|---|
| Original AutoDDG baseline | Preserved content/semantic profiles, CSV identity and automatic descriptions; 30 matched baseline generations | Completed |
| Collect research papers and documentation | Ten validated table/documentation pairs; five associated papers, extracted pages, provenance and searchable passages | Completed for this collection |
| Generate 5–10 dataset questions | Eight saved questions per table, exact schema validation | Completed; reused saved questions for offline follow-up |
| Retrieve passages and enrich AutoDDG | Dataset-bound BM25, rank fusion and 12 retained article passages; original matched paper generations | Completed; BM25 replaces the outline's suggested vector database |
| Parse replication scripts | 254 scripts inventoried; 124 static assignment/assembly records; six source-bound construction/assembly cases; two downstream-only cases; two Atlas acquisition gaps | Bounded component completed; original promise to recover construction of every variable is NOT fully met |
| Use script context in generation | Preserved original two-table secondary experiment; new controlled local six-table code ablation | Completed on eligible cases; no unsupported bindings invented |
| Compare accuracy, detail and utility | Original 60-description target audit; final 46-description local audit; per-table results, qualitative extra issues, ROUGE/search; prior offline BERTScore | Completed as same-assistant, targeted development evaluation; not independent human validation |
| Hosted LLM judge | No fresh hosted judge calls | Replaced by transparent source-based assistant ratings to respect no-paid-call constraint |
| Improved codebook condition | Actual local generation on ten tables, semantic-removal ablation and six-table code test | Completed; previous preparation-only status superseded |
| Reproducibility | Pinned models/environment, immutable inputs and outputs, hashes, source excerpts, fixed labels, summary/replay scripts, checks and paper-ready tables/figures | Completed for saved-output evaluation and local replay; external source access/hardware limits documented |
| Paper and slides | Results packet, figures, tables, examples, claims/limitations and method notes | Paper updated in ../report/ with final results; contribution credits pending; slides still need updating |

## Claims the paper may make

* Paper-only enrichment failed to demonstrate reliable targeted accuracy improvement in the original matched AutoDDG experiment.
* Table documentation improves selected semantic coverage and reduces contradictions in a controlled local-model follow-up.
* Removing semantic guesses and adding code are not universally beneficial; the six-table static-code ablation regresses.
* The implementation exposes study-to-table transfer errors and source-selection/context-use limitations.

## Claims the paper must not make

* That the original gpt-4o-mini model was directly improved by the local Qwen experiment.
* That 22/40 supported targets means 55% overall factual accuracy, or two target contradictions means only two errors in the entire condition.
* That documentation-assisted evaluation is independent or held out, that the assistant review was performed by a named student, or that another team member independently checked sources.
* That all ten tables have complete recovered variable lineage, that Stata was executed, or that private microdata was reproduced.
* That a new model was trained, a vector database was implemented, or multimodal alignment/scalability was demonstrated.

The proposal's core research approach is implemented. The paper should explicitly present the above methodological changes and source-availability limits rather than state every original implementation detail was fulfilled. No positive-outcome guarantee is required by the official project brief. Independent review and unseen-table validation remain useful future work, not completed activities.
