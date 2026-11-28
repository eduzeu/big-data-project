# Improving Dataset Descriptions with Research Papers and Table Documentation

## Abstract

We studied whether research-paper evidence helps AutoDDG describe a dataset more accurately. We compared CSV-only descriptions with a stricter paper-supported pipeline and a separate version that also receives the table's documentation. The documentation-assisted outputs clearly expressed 33 of 40 targeted definitions, compared with 7 for the baseline. These counts describe a focused development review. They do not establish overall accuracy, and the added documentation changes the information available to the model.

**Keywords:** Dataset descriptions; AutoDDG; retrieval; table documentation; factual evaluation.

## 1 Introduction

A CSV shows values and column names, but it often leaves out the definitions needed to interpret them. A field can represent a rate, a count, a rank, or a standard error. Geographic identifiers can describe context without defining the observation unit. Our question was whether retrieving evidence from the associated paper could resolve these ambiguities while preventing unsupported statements about a specific released table.

## 2 Problem formulation

Given a tabular dataset D, its sampled rows S and structural profile P, generate a concise natural-language description y that identifies the observation unit, important measures, populations, periods and qualifications. External evidence E may contain passages from the mapped research paper, explicitly linked analysis scripts, or table documentation. A claim is useful only if its meaning and applicability to this released table are supported. We evaluate targeted definition coverage, reference similarity and whether descriptions rank the intended dataset for a natural-language request. Documentation-assisted consistency is a separate task because its reference information is available during generation.

## 3 Related work

AutoDDG combines data-driven content summaries with LLM-derived semantics and description generation, and evaluates both intrinsic description quality and dataset retrieval [7]. Our project extends this setting with mapped research-paper evidence and explicit checks of table applicability. The strict review pipeline is a different generator architecture; the prepared matched experiment retains the original AutoDDG description generator to isolate the input-context change.

Retrieval-augmented generation combines a language generator with external retrieved evidence [8]. Our implementation uses sparse BM25 search rather than training the dense retriever used in that work. ROUGE measures lexical overlap [9], while BERTScore compares contextual token embeddings [10]. We report these as complementary reference-similarity measures; neither verifies a denominator or a variable definition by itself.

## 4 Data and sources

We used ten Opportunity Insights tables associated with five research projects: inventors, the Opportunity Atlas, income and life expectancy, race and economic opportunity, and college mobility [1-5]. The tables vary in size and observation unit. The local paper corpus contains 422 extracted PDF pages and 1,097 indexed passages. The project records the selected paper versions and file checksums; some paper versions and supplied table documentation differ.

*Table 1  Dataset inventory*

| Dataset | Rows | Cols |
| --- | --- | --- |
| Inventors college | 423 | 17 |
| Inventors childhood CZ | 741 | 140 |
| Atlas covariates | 3,221 | 35 |
| Atlas outcomes | 3,219 | 64 |
| National mortality | 85,400 | 8 |
| County life expectancy | 1,559 | 49 |
| Race national outcomes | 100 | 69 |
| Race CZ income | 741 | 21 |
| College access and mobility | 2,202 | 15 |
| College characteristics | 2,463 | 49 |

CSV files supplied the data in every condition. The table codebooks were excluded from CSV-only and paper-only generation, then deliberately added in the documentation-assisted condition. Stata files were not used as generation inputs. Folder labels and codebook table numbers occasionally disagreed, so numeric folder labels were not treated as authoritative definitions.

## 5 Method

The baseline uses the recorded AutoDDG implementation [6] to profile the full CSV and analyze a ten-row sample selected with seed 42. It receives the sample, the content profile, and the tentative semantic profile. Baseline semantic analysis and description generation use gpt-4o-mini. Each revised run reuses the same CSV, sampled rows, content profile, and saved semantic profile. The original semantic guesses are preserved for comparison but excluded from the new model requests.

The three conditions are CSV baseline (CSV sample and profiles; gpt-4o-mini), strict paper support (the same CSV with its mapped paper; gpt-4.1 claims and two gpt-5.1 audits), and documentation assistance (the same evidence plus the linked table PDF).

Paper retrieval is restricted to the dataset's mapped paper. We split extracted page text into passages of up to 220 words with 40-word overlap. The revised retriever combines three BM25 searches: a dataset-label query with measurement terms, a label query with online-table terms, and a bounded query built from field tokens. Reciprocal-rank fusion selects up to 12 anchor passages. Neighboring windows on the same PDF page preserve definitions that cross passage boundaries.

The extraction stage uses gpt-4.1 to propose up to eight short claims. Each claim must identify evidence for its meaning and its connection to this table. A gpt-5.1 reviewer separately checks the definition, table linkage, units and denominator, and consistency with the CSV schema and observed values. A second gpt-5.1 audit can reject provisional approvals. Both audits use medium reasoning effort. The documentation-assisted version adds the uniquely paired table PDF, records its checksum, and prioritizes its table-specific definitions over conflicting paper methods.

The final renderer copies surviving claims verbatim and attaches source citations. There is no final writing model that can introduce new claims after approval. If no claim survives, the run records an explicit abstention. Schema and citation checks allow one repair attempt per stage. Failed attempts are preserved. Exact quotations and valid citation IDs establish provenance; the reviewers can still approve a mistaken interpretation.

We also scanned the official life-expectancy replication repository [12] at commit ea86c0d2f8762c8738d1ee8ca506c21d5a1c4ef7. A conservative static scanner extracted 2,300 statements from 118 .do/.ado files and retained file checksums and exact source line ranges. Explicit Online Table 11 and 15 export sections bind script evidence to two of our ten datasets. County-table helper definitions expose the adjusted/unadjusted fields and reshaping operations. This is source inspection, not Stata execution or complete variable-lineage reconstruction; macros and upstream dependencies remain unresolved. None of the previously evaluated descriptions used this new script context.

### Prepared controlled experiment

A separate, unexecuted runner prepares eight LLM-generated questions per dataset using only columns, the saved ten-row sample and structural profile. Answers are supplied as retrieved, source-labeled passages rather than an uncited answer-generation step. The planned primary experiment reuses the same AutoDDG generator, gpt-4o-mini model, semantic profile, temperature zero and 100-word target in CSV-only and question-retrieved paper conditions. Three repeats per dataset give 60 primary description calls. Two script-bound tables add six paper-plus-script calls; question generation adds ten calls. The order is deterministically shuffled. Actual lengths, provider responses, token usage and timings will be preserved. Preparation and mocked tests do not constitute completed generation or evaluation results.

## 6 Evaluation design

We applied four targeted checks to each dataset, giving 40 checks per condition. Targets cover observation units, key measures, groupings, and important qualifications such as adjustment status or rate denominators. Codex prepared the source-based annotations; there was no independent human rater or blinded review. Outcomes remain separate: supported, partial, omitted, incorrect, ambiguous, and abstained. Curated reference descriptions receive no credit as model outputs.

Two documented cases with remaining issues received one fresh run each under unchanged generation code. Both previous outputs were retained, and the fresh outputs were selected regardless of their apparent quality. One verification run per case cannot estimate repeatability or output variance.

For dataset discovery, we froze 40 assistant-authored development requests, four per table, before running the new search experiment. The requests were written after the collection and previous outputs had been inspected; they are not independent or held out. Each request designates one intended table, rather than an exhaustive set of relevant datasets. A common BM25 searcher ranks all ten candidates in description-only and title-plus-description settings. Citation identifiers and deterministic dimension prefixes are removed; abstaining descriptions contribute no text. Zero-score candidates are not returned, and equal-score ties receive expected reciprocal-rank and top-k credit. We report hit rate at 1 and 3, mean reciprocal rank (MRR), and nDCG at 3.

ROUGE-1, ROUGE-2 and ROUGE-L F1 use stemming and the ten assistant-reviewed reference corrections, excluding their source/status footers. BERTScore uses bert-base-uncased at pinned model revision 86b5e0934494bd15c9632b12f734a8a67f723594, layer 9, without IDF weighting or baseline rescaling. All inputs fit its 512-token limit. Abstentions receive zero similarity and remain in the ten-dataset mean. These references were derived from table documentation, so their agreement with documentation-assisted outputs remains source consistency. Different output lengths also affect the comparison.

## 7 Results

All ten revised cases completed after the preserved formatting failures were resolved. The stricter paper-only condition produced semantic claims for four datasets and abstained for six. The documented condition produced drafts for all ten. All 44 local tests passed, including the new search and mocked matched-generator checks. These tests cover execution and integrity, including input matching, evidence IDs, final rendering, and evaluation labels; they do not establish that every claim is true.

*Table 2  Target check outcomes out of 40*

| Target outcome | CSV | Paper | Docs |
| --- | --- | --- | --- |
| Supported | 7 | 5 | 33 |
| Partial | 5 | 3 | 1 |
| Omitted | 20 | 8 | 5 |
| Incorrect | 7 | 0 | 0 |
| Ambiguous | 1 | 0 | 1 |
| Abstained | 0 | 24 | 0 |

Each condition column totals 40 target checks. The 24 paper-only abstentions correspond to six datasets with four targets each. Supported means that the full target definition is clearly expressed. Partial means that valid content is incomplete. An omitted definition is not counted as incorrect, and a withheld description is not counted as a successful semantic description. The zero incorrect entries in the revised conditions apply only to these selected targets, not to all generated claims.

### What the added evidence clarified

The CSV-only descriptions sometimes treated commuting zones as cities, income quartiles as calendar quarters, or bottom income quintiles as quartiles. The documented outputs generally identified the released table more precisely. For county life expectancy, the revised text states that estimates are measured at age 40, both adjusted and unadjusted estimates are present, and the uncertainty measures are standard errors. For national mortality, it identifies the beginning-of-year count as the rate denominator and gives the correct income timing: two years earlier at ages 40-63 and income fixed at age 61 for ages 64-76.

The college-characteristics review also exposed an error in our earlier audit. The actual CSV contains both exp_instr_* totals and exp_instr_pc_* per-student fields. A per-student statement is valid when linked to the latter. The revised paper-only output names exp_instr_pc_2000 explicitly and includes Pacific Islanders in the Asian-or-Pacific-Islander share. The comparison therefore does not reuse the earlier claim that per-student wording was inherently wrong.

### What remains unresolved

In the fresh childhood-inventor run, the misleading statements that ranked patents instead of inventors disappeared because the relevant claims were omitted. The output still lacks the correct highly cited inventor definition. In the fresh college-mobility run, the joint share of students with bottom-quintile parents and top-quintile adult income is distinguished from success conditional on low-income parents. However, the median-income sentence still fails to separate the household's five-year income average from the median across students at a college.

Coverage also remains uneven. The documented outputs omit five targets and express one only partially. The stricter paper-only condition clearly expresses five targets, expresses three partially, and omits eight in its non-abstaining outputs. Its cautious behavior reduces unsupported detail at the cost of leaving much of the table unexplained.

### Dataset discovery results

*Table 3  Dataset discovery hit rate at one*

| Condition | Desc H@1 | Title H@1 |
| --- | --- | --- |
| CSV | 0.350 | 0.675 |
| Paper | 0.325 | 0.675 |
| Docs | 0.550 | 0.700 |

In description-only search, hit rate at 1 was 0.350 for CSV, 0.325 for strict paper-only and 0.550 for documentation assistance; MRR was 0.502, 0.350 and 0.721. With the same dataset titles added to every condition, hit rate at 1 became 0.675, 0.675 and 0.700, with MRR 0.806, 0.765 and 0.808. Thus titles account for much of the apparent discovery gain. Documentation assistance did not improve every metric: its title-plus-description hit rate at 3 was 0.900 versus 0.950 for CSV. The strict condition suffered from six abstentions. These small, post-development results demonstrate the implemented utility test, not general search superiority or an isolated retrieval effect.

### Reference similarity and efficiency

*Table 4  Mean reference similarity across ten tables*

| Condition | R1 F1 | RL F1 | BERT F1 |
| --- | --- | --- | --- |
| CSV | 0.340 | 0.212 | 0.584 |
| Paper | 0.127 | 0.065 | 0.221 |
| Docs | 0.451 | 0.259 | 0.610 |

The documentation-assisted outputs had higher mean reference similarity, but also averaged 131.0 words after cleaning versus 94.7 for the CSV baseline. Strict paper-only outputs averaged 40.9 words across all ten datasets because six abstained. Higher lexical or embedding similarity cannot establish that every stated definition is correct. The unresolved median-income and highly cited inventor cases remain part of the factual findings.

Median recorded per-dataset duration was 59.9 seconds for CSV, 129.7 seconds for strict paper-only and 64.4 seconds for documentation assistance. Selected strict runs recorded 357,282 prompt tokens and 145,469 completion tokens; selected documented runs recorded 332,251 and 86,541. Baseline provider usage was not retained. These totals exclude earlier failed/unselected runs, mix models and include review work. Serial duration sums are not batch wall time. We therefore do not estimate a dollar cost or claim comparative efficiency.

## 8 Discussion and limitations

The results support a practical distinction between paper context and released-table definitions. Papers can explain how a study measures income or constructs an outcome, but a figure's sample, an appendix regression, and an online table may differ. The table's own documentation often provides the missing link between a definition and a specific CSV field. Retrieving a relevant passage is therefore insufficient unless the system also establishes that the passage applies to this table.

The comparison does not isolate the causal effect of retrieval. Models, prompts, review stages, retrieved context, and output lengths changed together. The documented condition also receives additional information. Its agreement with those same documents is a source-consistency result, not held-out accuracy. The targeted checks are incomplete and correlated, the datasets were inspected during development, and the annotations were produced with AI assistance. No statistical significance claim or general performance estimate follows from these counts.

The main operational finding is that explicit table linkage and conservative review make uncertainty visible, but can also suppress useful content. Automatic reviews still miss subtle errors about ranked entities and statistical aggregation. A stronger follow-up evaluation would use unseen datasets, independent human annotations, repeated runs, matched output budgets, and separate experiments for retrieval, review, and documentation access. Static Stata context is now extracted for two tables, but its effect and the matched context comparison remain unmeasured. The single-model evaluation runner prepared for future outputs hides condition labels from its requests; output style may still reveal them. It is not independent human validation.

## 9 Conclusion

We built a reproducible pipeline that compares CSV-only AutoDDG descriptions with evidence-supported alternatives. Table documentation enabled much fuller expression of the selected definitions, while the paper-only path frequently withheld uncertain claims. The results show the value of linking evidence to the released table and preserving unresolved meanings explicitly. They also show why citations, successful execution, and model approval must be checked separately from factual correctness. The completed development search experiment shows that documentation-assisted text helps more in description-only search than when informative titles are already available. The controlled generation experiment is prepared and must run before any matched-comparison conclusion is added.

## 10 Reproducibility

The repository preserves separate runners for the baseline, strict paper-only, and documented conditions. Run records contain input and code hashes, samples, profiles, source passages, requests, responses, decisions, and descriptions. evaluate_outputs.py reproduces the comparison without new API calls from evaluation/rubric.json and evaluation/annotations.json. The comparison JSON and side-by-side report identify every selected output. The ten reviewed reference descriptions are stored separately from generated drafts. Reproduction commands and artifact locations are documented in the project README and report directory. The team repository is https://github.com/eduzeu/big-data-project, with this work on feature/final-project-completion [11]. Versioned comparison text, frozen search queries, references, model-input snapshots and metric outputs permit offline metric reproduction. Full CSV profile regeneration and new provider runs are distinct workflows. The acquisition manifest retains its historical unverified flags; experiments/data_validation.json records the later CSV checks without rewriting that provenance.

Table 5 reports fully supported targets out of four per dataset. CSV denotes the baseline, Paper the strict paper-only condition, and Docs the documentation-assisted condition. Partial credit and abstentions are not included in these fully supported counts.

*Table 5  Fully supported targets out of four per dataset*

| Dataset | CSV | Paper | Docs |
| --- | --- | --- | --- |
| Inventors college | 1 | 0 | 3 |
| Inventors childhood CZ | 0 | 1 | 3 |
| Atlas covariates | 2 | 0 | 3 |
| Atlas outcomes | 1 | 0 | 4 |
| National mortality | 0 | 0 | 4 |
| County life expectancy | 1 | 0 | 4 |
| Race national outcomes | 0 | 1 | 4 |
| Race CZ income | 1 | 0 | 3 |
| College access and mobility | 1 | 0 | 3 |
| College characteristics | 0 | 3 | 2 |

## 11 Team contributions and AI use

Codex assisted implementation, debugging, source inspection, evaluation scripts, development annotations and manuscript preparation. The stored baseline artifacts verify the baseline task, but the individual allocation of completed team work has not yet been confirmed. A verified member-by-member contribution statement remains required before final submission; planned assignments are not treated as completed contributions.

## References

[1] [Who Becomes an Inventor in America The Importance of Exposure to Innovation. Selected author-hosted paper, November 2018 version, and supplied Tables 1 and 3 codebooks.](https://opportunityinsights.org/paper/losteinsteins/)

[2] [The Opportunity Atlas Mapping the Childhood Roots of Social Mobility. Selected January 2025 paper and supplied county covariate and outcome codebooks.](https://opportunityinsights.org/paper/the-opportunity-atlas/)

[3] [The Association Between Income and Life Expectancy in the United States 2001-2014. Selected 2016 JAMA reprint and supplied Online Data Tables 11 and 15 documentation.](https://opportunityinsights.org/paper/lifeexpectancy/)

[4] [Race and Economic Opportunity in the United States An Intergenerational Perspective. Selected December 2019 paper and supplied Tables 1 and 4 codebooks.](https://opportunityinsights.org/paper/race/)

[5] [Income Segregation and Intergenerational Mobility Across Colleges in the United States. Selected February 2020 paper and supplied Mobility Report Cards Tables 1 and 10 codebooks.](https://opportunityinsights.org/paper/undermatching/)

[6] [VIDA NYU AutoDDG. Source pinned to commit f286ac697bdb0a199eac1ce0778401f30341b4bb. Project results and evaluation are recorded separately in this repository.](https://github.com/VIDA-NYU/AutoDDG/tree/f286ac697bdb0a199eac1ce0778401f30341b4bb)

[7] [Zhang, H., Liu, Y., Hung, W.-L., Santos, A., and Freire, J. AutoDDG Automated Dataset Description Generation using Large Language Models. arXiv 2502.01050, 2025.](https://arxiv.org/abs/2502.01050)

[8] [Lewis, P., et al. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. NeurIPS, 2020.](https://arxiv.org/abs/2005.11401)

[9] [Lin, C.-Y. ROUGE A Package for Automatic Evaluation of Summaries. Text Summarization Branches Out, pp. 74-81, 2004.](https://aclanthology.org/W04-1013/)

[10] [Zhang, T., Kishore, V., Wu, F., Weinberger, K. Q., and Artzi, Y. BERTScore Evaluating Text Generation with BERT. ICLR, 2020.](https://arxiv.org/abs/1904.09675)

[11] [Team ILuvData. Research-oriented dataset descriptions. Project implementation, saved evaluation and reproduction instructions. Branch feature/final-project-completion.](https://github.com/eduzeu/big-data-project/tree/feature/final-project-completion)

[12] [Stepner, M., et al. Health Inequality Project replication code. Source pinned to commit ea86c0d2f8762c8738d1ee8ca506c21d5a1c4ef7.](https://github.com/michaelstepner/healthinequality-code/tree/ea86c0d2f8762c8738d1ee8ca506c21d5a1c4ef7)

