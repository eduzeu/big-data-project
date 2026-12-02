# Guidelines and project-readiness check

Reviewed against the official Project 2 description and Fall 2026 guidelines supplied by the user, plus the saved team proposal/outline. This is a technical readiness audit, not confirmation of submission, instructor acceptance or completion of future presentation duties. Dates are outside this review at the user's request.

## Official project direction

**Met for the selected direction:** extend AutoDDG using additional sources associated with Opportunity Insights tables. Baseline descriptions, paper retrieval, question generation, codebook enrichment, static script analysis and comparative evaluation are implemented. Repository/domain customization and multimodal modeling are alternative directions, not additional mandatory deliverables. No claim of multimodal learning, newly trained model or large-collection scalability is made.

## Requirement traceability

| Guideline / proposal item | Evidence | Status |
|---|---|---|
| Address the proposed dataset-description problem | REPORT.md, PROPOSAL_ALIGNMENT.md | Met for the bounded study |
| Explain approach and milestones | Saved proposal; PROTOCOL_V3.md; WRITING_PACKET.md | Available for final report |
| Establish original AutoDDG baseline | Original profiles/outputs, matched comparison snapshots and request verification | Met |
| Enrich with associated scientific articles | Dataset-bound retrieval and original matched paper condition | Met |
| Evaluate generated description quality | Original and local source-target ratings; paired controls; residual-error audit; supplementary similarity/utility | Met as targeted, same-assistant development evaluation |
| Recover construction using replication code | REPLICATION_FINDINGS.md; source/lineage catalogs; six-table ablation | Partially meets original breadth; full per-variable lineage remains unmet |
| Reproducible results and GitHub instructions | REPRODUCE.md; pinned dependencies/model; saved requests/outputs/labels; replay scripts; verification records | Saved-output replay verified from a clean file export using the existing environment; fresh environment/model replay not newly tested here |
| Three-person team and actual contributions | Team proposal records three members | Actual contribution statement still needs author confirmation; do not turn assigned roles into invented completed work |
| Research-paper format | Existing report draft exists | Updated six-page manuscript verified with latest results; contribution credits remain deferred |
| Introduction, problem formulation, related work, methods/design, results, cited references | WRITING_PACKET.md supplies the plan and evidence | Covered in the updated manuscript, including numbered references and source checks |
| LaTeX/ACM format | Guideline recommends but does not require it | Optional in the official guidelines; user's two-column preference should be followed in final authoring |
| GitHub link in report | https://github.com/eduzeu/big-data-project/tree/feature/local-rag-completion | Include the feature branch/pinned commit so readers see the actual results |
| Presentation covers problem, approach, findings and limitations | WRITING_PACKET.md; figures and tables | Materials ready; final presentation still needs updating |
| Slide names, project title and GitHub link | Known requirements | Verify in final deck; not certified by this audit |
| Presentation PDF, seven-minute talk plus five-minute Q&A | Known requirements | Final export, timing rehearsal, attendance and Q&A preparation remain team tasks |
| All members attend and can answer questions | Course requirement | Future team responsibility, not verified by code or files |

## Reproducibility checks performed in this review

* Added missing ROUGE/Matplotlib dependencies and commands for regenerating the latest source summary and figures.
* Checked availability of the directly pinned packages with pip's dry run; no packages installed. This does not equal a fresh-environment installation test.
* Copied tracked project files into an isolated directory with no repository checkout, raw data folder or local model weights.
* Ran the two targeted test modules, original saved-output summary, final local summary and figure/secondary-metric builder successfully there.
* The latest summary reproduced byte-for-byte. No new descriptions, model inference or paid calls were needed.
* Original source quotations, request/output hashes and static-code rebuild checks remain documented in verification.json. This review does not independently validate the assistant's semantic judgments.

See readiness_verification.json for the clean-export receipt. The full earlier software suite passed 125 tests. Exact model outputs can differ across hardware; original outputs and evaluation labels are retained so the reported evaluation is reproducible.

## What must remain explicit in the final paper

1. The original GPT-based experiment and the local Qwen follow-up use different final generators; their counts must not be pooled or treated as a matched model comparison.
2. Codebook access improves selected target results on known cases; it does not prove overall claim accuracy or unseen-data generalization.
3. The rater is the assistant, unblinded, with no independent human validation. Additional false/unsupported statements remain outside the four-target counts.
4. Static code context did not improve the six-table ablation. Two college sources were downstream-only; two Atlas code packages were not acquired. Stata/private microdata was not executed or reproduced.
5. BM25 replaces the outline's suggested vector database, and source review replaces the proposed fresh hosted judge. These changes are documented, not hidden.
6. Reference-similarity prose is assistant-reviewed and source-derived; it is not an untouched, independent publisher-written gold benchmark. Direct source definitions underpin the factual checks.

## Readiness conclusion

The repository has the technical evidence and assets needed to write the final report and slides. It is **not yet certified submission-ready**: actual team contributions remain deferred and the presentation requirements still need final authoring/checks. The six-page paper and its numbered citations are updated and visually verified. The project's chosen direction is met; the original full-lineage promise is a documented scope limit, not a completed feature.

## What a codebook is

A codebook is the dataset's data dictionary, often supplied as a PDF or README. It defines the reporting unit, field meanings, units, category codes, population, dates and sometimes construction rules. For example, the health tables define income quartiles, life expectancy at age 40 and standard-error fields; the mortality readme defines gnd as gender and count as beginning-of-year population. Those definitions are the extra evidence supplied to the codebook condition. They reduce ambiguity but do not guarantee that a generator follows them correctly.

## Base-framework reference checked

Haoxiang Zhang, Yurong Liu, Aécio Santos, Wei-Lun Hung and Juliana Freire. *AutoDDG: Automated Dataset Description Generation using Large Language Models*. arXiv:2502.01050 (2025). https://arxiv.org/abs/2502.01050. Use the repository's pinned implementation commit when describing what actually ran; the current paper version is not proof that every reported base-framework capability was reproduced in this project.
