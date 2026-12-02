# V5 unseen-study failure, retained before further development

V5 adds numbered introductory definitions, later introductory paragraphs, distinct unit roles, explicit omitted-evidence metadata and a four-condition comparison. It fixes particular known development omissions but **fails on the two new study families**. No paid calls or models were used.

Code was frozen in `0101d28`; sources and twelve checks were committed in `16e8175` before generating any condition. The two new inputs are county social capital (3,089 × 26) and pooled migration (549,081 × 12). All conditions use the same inputs and a 120-word maximum. “Unseen” refers to project development history. The review is by the same assistant, not independent or blinded.

| Targeted check result | V4 | New extraction only | New selection only | Full V5 |
|---|---:|---:|---:|---:|
| Supported | 1 | 1 | 1 | 1 |
| Partial | 1 | 1 | 1 | 0 |
| Omitted | 8 | 8 | 8 | 9 |
| Contradicted | 2 | 2 | 2 | 2 |

These are twelve selected checks, not overall accuracy rates. A definition that includes a correct core plus incompatible neighboring-field content is scored contradicted. All judgments and selected-claim failures are preserved in `review.json`.

The shared v3 table component accepts a PDF cell containing multiple labels and descriptions as though each label shared the entire definition. This misbinds clustering and support-ratio definitions; V5 additionally selects a college OPEID/enrollment definition under the county field. The migration dictionary describes four files, and all conditions select a race-by-income pool definition belonging to a different CSV. V5 also selects a contextless ZIP-code exclusion percentage for the county table.

Every evidence quote passed source-region verification. That demonstrates why correct copying does not establish correct variable binding or applicability. Generation used no sockets or models. The software suite passed 75 tests, which did not cover these newly exposed cases.

The algorithms remain unchanged after this test. These two inputs are now development examples for a separate scope/row-binding revision. They must not be presented again as unseen evaluation of that revision. The next revision requires a new freeze and further unused inputs; any test within known study families will be described as such.

Reproduce saved outputs with `run_evidence_pipeline_v5.py`, the committed `test_sources.json` and downloaded files. `collect_evidence_v5.py` obtains the two public CSV/PDF pairs. Raw files are outside Git; their stable source URLs and hashes are committed. `unseen_results/execution.json` records module hashes, source-manifest hash, selected evidence, lengths and zero socket/model calls. The extraction/selection ablations are included alongside both primary conditions.
