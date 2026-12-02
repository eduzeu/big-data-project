# Extending AutoDDG with Papers, Codebooks, and Replication Code

Team ILuvData

## Abstract

We investigate whether external evidence improves automatically generated descriptions of released research tables. We extend AutoDDG with dataset-specific questions and retrieved scientific-paper passages, then study table codebooks and static replication-code evidence. On ten Opportunity Insights tables, a matched original-generator experiment contains 60 primary descriptions over three repeats. Paper enrichment increases fully supported semantic targets from 13/120 to 19/120, but also increases contradictory targets from 19/120 to 24/120. A separate, controlled local-model follow-up generates 46 descriptions. Adding codebooks to paper context increases support from 7/40 to 22/40 and reduces contradictions from 10/40 to 2/40. Removing semantic guesses has mixed effects; adding static code on six source-bound tables reduces support from 17/24 to 13/24. These unblinded, assistant-rated development results show the value of table-specific definitions, while additional unsupported statements and source-access gaps prevent claims of general factual accuracy.

**Keywords:** Dataset descriptions; AutoDDG; retrieval-augmented generation; table documentation; source-based evaluation.

## 1 Introduction

Dataset descriptions connect tabular data to the questions users want to answer. Column names and numerical profiles often leave key meanings unresolved: a field may represent a count, a rank, a conditional rate or an uncertainty estimate. AutoDDG combines algorithmic content profiling with LLM-derived semantics to generate readable tabular descriptions [7]. Our project follows the external-information extension of this approach: enrich descriptions with the contents of scientific articles associated with the data, using Opportunity Insights as the target collection [1–5].

The central difficulty is applicability. A paper can accurately explain a study-wide result while failing to define a particular released CSV. Geographic context is not necessarily the reporting unit; a rich–poor life-expectancy gap is not a time trend; and a regression sample need not match an online table. Retrieving topically relevant text therefore does not establish that a generated claim belongs in the table description.

We ask three questions. First, does paper retrieval improve selected factual definitions and completeness when the original AutoDDG generator is held fixed? Second, does adding the table’s own documentation improve those properties in a controlled local follow-up? Third, do removing tentative semantic guesses or adding replication-code excerpts provide further gains? Our contributions are a reproducible context-augmentation pipeline, a source-bound static-code audit, and a comparative evaluation that separates source correctness from retrieval utility and text similarity.

## 2 Problem formulation

Given a table T, a sampled subset S, content profile C, tentative semantic profile M and optional external evidence E, generate a concise description y = G(S, C, M, E). Evidence may include paper passages P, the exact table codebook D and source-bound replication snippets K. A useful description identifies the reporting unit, principal measures, relevant population and periods, groupings, and statistical qualifications. A claim must be both supported by its source and applicable to the released table.

We distinguish two quality properties. Target completeness counts how many selected definitions are fully expressed. Target correctness records explicit contradictions of those definitions. An omitted definition is not a correct assertion, and a correctly cited statement may still be misapplied. We therefore report five outcomes separately—supported, partial, omitted, incorrect and ambiguous—without converting their complement into an overall accuracy score. Our comparisons concern automatic generated outputs, not manually corrected descriptions.

## 3 Related work

AutoDDG profiles table contents, obtains semantic context from an LLM and synthesizes natural-language descriptions; its evaluation combines retrieval and description-quality measures [7]. We extend the source inputs while retaining the original final generator in the first experiment. A later local-model adaptation enables new experiments without paid inference. We do not train a new model or reproduce every capability reported for the base framework.

Retrieval-augmented generation combines a language generator with external evidence [8]. Our implementation uses sparse BM25 ranking [13] and reciprocal-rank fusion, rather than a trained dense retriever or vector database. Dataset-to-paper restrictions and exact CSV-to-codebook pairing are central to evidence selection. Qwen2.5 provides the open-weight generator used for the local follow-up [14].

ROUGE measures lexical overlap [9], and BERTScore compares contextual token embeddings [10]. These are useful secondary measures but do not establish a variable’s denominator or the applicability of a paper result. Our main evidence is source-based review against published table definitions. The reference prose used for similarity is assistant-reviewed and derived from the same documentation; it is not an untouched, independent publisher-written gold benchmark.

## 4 Data and source collection

The collection contains ten Opportunity Insights tables associated with five research projects: inventorship, the Opportunity Atlas, income and life expectancy, race and economic opportunity, and college mobility [1–5]. We chose this repository as the suggested scientific-article use case; Zenodo and multimodal modeling were alternative directions and were not pursued. Table 1 summarizes the input sizes and available code evidence. The selected CSVs, codebooks and paper versions have recorded identities and checksums.

*Table 1. Ten-table collection. C: construction/assembly; D: downstream only; A: code not acquired.*

| Dataset | Rows | Cols | Code |
| --- | --- | --- | --- |
| Inventors: college | 423 | 17 | C |
| Inventors: childhood CZ | 741 | 140 | C |
| Atlas: county covariates | 3,221 | 35 | A |
| Atlas: county outcomes | 3,219 | 64 | A |
| National mortality | 85,400 | 8 | C |
| County life expectancy | 1,559 | 49 | C |
| Race: national statistics | 100 | 69 | C |
| Race: CZ income | 741 | 21 | C |
| College access/mobility | 2,202 | 15 | D |
| College characteristics | 2,463 | 49 | D |

A codebook is the table’s data dictionary, usually a PDF or README defining field meanings, units, population, time periods and construction rules. For example, the health documentation distinguishes income quartiles from calendar quarters, life expectancy at age 40 from life expectancy at birth, and standard errors from standard deviations. These released-table definitions complement the broader explanations in the associated articles.

Folder numbering was not treated as sufficient evidence of table identity. The inventor college formatter, for example, reads an internal raw table numbered 4 and exports the released table_3.csv. Officially associated articles and table-specific documentation were bound using the acquisition manifest and subsequent CSV/content checks. This avoids transferring a definition solely because two files share a number.

## 5 Methods

### 5.1 Baseline, questions and paper retrieval

The original baseline uses the pinned AutoDDG implementation [6], full-table structural profiles, a ten-row sample selected with seed 42, and the saved LLM semantic profile. Eight schema-specific questions per table were generated from column names, sampled rows and the content profile. Questions address ambiguous measures, populations, periods, denominators and adjustment. These saved questions are reused in the offline follow-up; no additional paid question-generation calls were made.

Paper text is split page by page into passages of up to 220 words with 40-word overlap. Each question retrieves four passages using BM25, restricted to the dataset’s mapped paper. Reciprocal-rank fusion sums 1/(60 + rank) across question results, retaining up to 12 passages. Source IDs, PDF pages and file hashes accompany retrieved evidence. These passages are inserted into the original AutoDDG request; the CSV condition receives a no-external-context placeholder.

### 5.2 Original matched experiment

The primary original-model comparison has ten tables, two conditions and three provider repeats: 30 CSV descriptions and 30 paper-enriched descriptions. Both request gpt-4o-mini at temperature zero with an approximately 100-word target; the observed provider version is gpt-4o-mini-2024-07-18. Saved samples, content and semantic profiles, system instructions and generation settings are paired. An offline request audit verifies that substituting the saved paper context for the baseline placeholder reproduces every paired paper request exactly.

The historical execution contains 76 API calls: ten question calls, 60 primary descriptions and six secondary paper-plus-Stata descriptions on two health tables. The secondary descriptions are not pooled into the primary comparison. The current analysis reuses these records; historical provider inference is distinct from the new, fully local follow-up.

### 5.3 Documentation and code grounding

For documentation assistance, we verify the paired CSV/codebook identities and retain whole documentation pages within a 2,200-word budget. All ten short codebooks fit in full, with 134–834 extracted words. Longer inputs would rank pages by exact field matches and definition/reporting-unit terms, recording exclusions rather than silently clipping definitions. Codebooks define released fields; papers supply broader context. A lexical check finds all 82 known source quotations in the augmented evidence. This measures source-text availability, not generation accuracy or independent retrieval recall.

We audit 254 Stata scripts from four official replication packages, recording revisions, file hashes and source lines [12,15–17]. A conservative parser extracts 124 assignment or assembly records from selected source spans, preserving literal expressions, exact schema-token matches and unresolved macros. It does not execute Stata, expand runtime macros or establish full lineage. Six tables have construction/release-assembly context, including two race-table links with different export filenames. Those links are semantic/schema-family bindings, not byte-for-byte reproduction of the released CSVs.

The two college sources contain downstream or related analysis rather than construction of our selected releases. Atlas build code was located in a separate AEA deposit, but its gated download was not acquired. We neither infer nonexistent code nor fill missing lineage with guesses. Recovering every variable’s complete construction therefore remains beyond the implemented scope. The six eligible cases supply the controlled code-context ablation.

### 5.4 Controlled local follow-up

The final follow-up uses Qwen2.5-3B-Instruct at a pinned revision [14]. Four conditions cover all ten tables: CSV/profile, paper, paper plus codebook, and the same codebook condition with tentative semantic guesses removed. A fifth condition adds source-bound static code to the latter on six eligible tables. These give 46 final automatic descriptions. The first three conditions share the same sample, content and tentative semantic profiles; the named ablations change only the semantic-profile input or code excerpts.

All final requests use the same system instruction, a 100–120-word target, greedy decoding and a 512-token output cap. Evidence is quoted input rather than executable instructions. The generator is asked to prioritize reporting units, measures, population/time, groupings and uncertainty, and to cite source IDs. Model loading and inference use cached weights with network socket creation blocked. No new paid calls or hosted model judges are used.

The local experiment is an adaptation with a different final generator and prompt from the historical AutoDDG run. Comparisons are matched within each experiment, not between models. The final prompt projection removes repeated provenance metadata while retaining all evidence text, profiles and samples; full provenance stays in the catalogs. All 46 final inputs pass context-length preflight and all outputs terminate without hitting the cap.

### 5.5 Development record

Earlier extract-and-review pipelines, local extractive fact selection and retention-policy revisions informed the error analysis. Their models, review stages and editorial involvement differed, so their scores are excluded from the main comparisons. Reviewed revisions are not evidence that automatic paper RAG improved. A 30-output 1.5B local pilot frequently produced lists and hit its cap; a subsequent 3B attempt preserved seven outputs before a context-limit guard stopped it. Both attempts remain in the repository and are not used as best-of alternatives to the final 46 outputs.

## 6 Evaluation

We reuse four predefined semantic targets for each table, covering reporting units, key measures and important statistical qualifications. Examples include child household-income rank at a specified parent percentile, mortality’s beginning-of-year denominator, and joint versus conditional college mobility. Each description receives one of the five labels for every target. There are 120 opportunities per condition in the original three-repeat experiment and 40 per ten-table local condition; the six-table code ablation has 24 per condition.

Codex performed the source-based ratings with condition identities visible. The cases and prior failure modes were known during development. The annotations are not independent human review, preregistered judgments or unseen-dataset validation. Exact quotations, PDF pages and source hashes support the correct interpretations; the fixed annotations, rationales and full candidate texts permit inspection and recomputation. All 82 supporting quotations were checked against the original PDFs. Software integrity checks do not independently verify the semantic judgments.

The rubric is targeted rather than exhaustive. We additionally document 15 selected errors or unsupported scope transfers outside the four-target counts, without claiming a complete claim-level denominator. We do not report statistical significance: targets are clustered within ten related tables, and provider repeats are not independent dataset collections.

Secondary evaluation uses 40 assistant-authored development queries, four per table, with ten candidates and one intended table per query. A common BM25 searcher evaluates description-only and title-plus-description retrieval, giving expected credit for score ties. ROUGE uses stemming and assistant-reviewed source-derived references. Original-experiment BERTScore uses pinned bert-base-uncased weights, layer 9, without IDF or baseline rescaling. Search and similarity are supplementary; neither is a factuality test.

## 7 Results

### 7.1 Paper context with the original generator

*Table 2. Original AutoDDG experiment: 120 target opportunities per condition across three repeats.*

| Target outcome | CSV | Paper |
| --- | --- | --- |
| Supported | 13 | 19 |
| Partial | 32 | 28 |
| Omitted | 55 | 47 |
| Incorrect | 19 | 24 |
| Ambiguous | 1 | 2 |
| Total | 120 | 120 |

Paper enrichment increases fully supported targets from 13/120 to 19/120, but explicit contradictions also rise from 19/120 to 24/120 (Table 2). Six of 30 paired descriptions gain a supported target; 24 tie. Eight target judgments become incorrect, while 16 contradictions persist. The result is a small coverage gain without demonstrated improvement in targeted accuracy. Per-repeat support changes are 4→6, 4→6 and 5→7; incorrect counts change 6→8, 7→7 and 6→9.

Common failures include treating childhood commuting zones as cities, income quartiles as quarters, and inventor shares as counts. County life-expectancy descriptions often omit the unadjusted family; two paper repeats additionally call standard-error fields standard deviations. These errors survive relevant article retrieval, illustrating the distinction between study context and released-field interpretation.

### 7.2 Local codebook and semantic-profile comparison

*Table 3. Local experiment: 40 targets per condition. S: supported; P: partial; O: omitted; I: incorrect; A: ambiguous.*

| Local condition | S | P | O | I | A |
| --- | --- | --- | --- | --- | --- |
| CSV | 10 | 4 | 9 | 16 | 1 |
| Paper | 7 | 9 | 14 | 10 | 0 |
| Paper + codebook | 22 | 10 | 6 | 2 | 0 |
| Codebook, no guesses | 23 | 10 | 4 | 3 | 0 |

![Local target results](figures/local_targets.png)

Figure 1. Local source-target results on ten known tables. The codebook conditions include paper context; “No semantics” removes the saved semantic guesses. Remaining label categories appear in Table 3.

Within the local model, adding codebooks to paper context raises full support from 7/40 to 22/40 and reduces contradictions from 10/40 to 2/40 (Table 3; Figure 1). Relative to the local CSV baseline, support rises from 10/40 to 22/40 and contradictions fall from 16/40 to 2/40. Eight tables gain supported targets and two tie; seven have fewer contradictions, two tie and one worsens. This is evidence of improved selected definitions on known cases, not a direct improvement of the original GPT-based generator.

For CZ income, the codebook condition correctly identifies commuting zones, child household and individual income ranks, parent-percentile conditioning and Census-2000 population counts: all four targets are supported. County-outcomes text links child household-income rank to parents at national percentile 25 and identifies race/gender groupings, but omits the incarceration date. Mortality descriptions add both income-lag age regimes while still omitting the population denominator.

Removing tentative semantics yields 23/40 supported targets but 3/40 contradictions. Three tables gain support, two lose it and five tie. The county-outcomes output loses parent-p25 conditioning, and college mobility is incorrectly grouped by commuting zone. Semantic-profile removal is therefore not a uniformly beneficial policy.

### 7.3 Static-code ablation

*Table 4. Static-code ablation on the same six tables: 24 target opportunities per condition.*

| Six-table condition | S | P | O | I | A |
| --- | --- | --- | --- | --- | --- |
| Codebook, no guesses | 17 | 5 | 1 | 1 | 0 |
| Same + static code | 13 | 4 | 4 | 2 | 1 |

On the same six eligible cases, adding code reduces support from 17/24 to 13/24 and increases contradictions from 1/24 to 2/24 (Table 4). One table gains support, three lose it and two tie. The mortality output drops income-lag detail, and the CZ income output weakens its field definitions. Source availability and source use are distinct: additional technically relevant code does not ensure that a small generator preserves the most useful facts.

In one county life-expectancy output, code context produces a claim that bottom-quartile longevity increased by about 15/10 years for men/women during 2001–2014. The article reports rich–poor gaps of 14.6/10.1 years, not those changes [3]. This uncounted error illustrates why target scores do not establish overall accuracy.

### 7.4 Utility, similarity and instruction following

For the original experiment, mean description-only Hit@1 rises from 0.400 to 0.450 and MRR from 0.544 to 0.628. With titles, Hit@1 rises from 0.675 to 0.783. Paper context loses Hit@1 in repeat 2. Mean ROUGE-1 F1 changes 0.331→0.347 and BERTScore F1 0.579→0.589. These modest gains do not overturn the contradictory source-based findings.

*Table 5. Local discovery and reference similarity.*

| Local condition | H@1 | R1 F1 | RL F1 |
| --- | --- | --- | --- |
| CSV | 0.550 | 0.298 | 0.171 |
| Paper | 0.500 | 0.310 | 0.157 |
| Paper + codebook | 0.725 | 0.395 | 0.220 |
| Codebook, no guesses | 0.725 | 0.396 | 0.224 |

In the local follow-up, codebook assistance improves description-only Hit@1 from 0.500 to 0.725 relative to paper-only; title-plus-description Hit@1 is 0.825, equal to the local CSV baseline. ROUGE also rises (Table 5), but references and development queries were informed by documentation. These are source-consistency and discoverability results, not independent validation of correctness.

Actual mean lengths are 110.3 words (CSV), 108.8 (paper), 112.2 (codebook), 118.7 (no semantics) and 120.5 (six-table code). Only 16/46 outputs meet the requested 100–120-word interval, and none includes a valid requested evidence-ID citation. No final output is clipped or rewritten. Citation and length instructions alone did not enforce the contract; actual length variation may contribute to coverage gains.

## 8 Discussion and limitations

The most consistent local gain comes from supplying the released table’s definitions. Paper passages can explain the study but compete with those definitions, encouraging the generator to report findings or variables absent from the selected release. Code can expose a formula while also adding macros, intermediate variables and distant analysis context. Our results favor evaluating source selection and table applicability, rather than assuming that more context is always better.

The codebook result remains limited. Some descriptions still invent field contents, such as education/employment outcomes in the simple county table, or map a working-hours field to an income rank. The two targeted contradictions in the codebook condition are not an exhaustive error count. Explicit claim verification, applicability checks and faithful fact retention are plausible next steps, but their effectiveness is not established by this experiment.

The dataset collection is small and related: ten known tables from five papers. The same assistant developed and rated the pipeline, targets are selective, and no independent rater or unseen-table test is included. Documentation-assisted generation receives the sources used for factual assessment. Similarity references are assistant-reviewed, actual lengths vary, and different generators prevent a causal comparison across the two experiments. No general accuracy estimate, significance claim or large-collection scalability result follows.

The implementation fulfills the chosen external-source project direction but narrows some proposal details: BM25 replaces a suggested vector database, transparent assistant source review replaces a fresh hosted judge, and static construction/assembly evidence covers six tables rather than every variable in all ten. We did not execute Stata or reproduce restricted microdata. These boundaries are part of the result rather than completed capabilities.

## 9 Reproducibility

The repository [11] contains pinned input/model identities, exact frozen requests, unedited outputs, protocols, source excerpts, source-based ratings, per-table metrics and artifact builders. The original request audit covers all 30 matched pairs; hashes verify all 46 final local outputs. The static-code inventory and lexical lineage records rebuild identically. The full software suite passes 125 tests, which assess execution and provenance rather than truth of the annotations.

Saved-result summaries and figures were regenerated successfully from an isolated export of tracked files using the existing Python environment, without raw source folders, local model weights or new inference. This is not a fresh dependency installation test. Exact provider reproduction is not guaranteed; local greedy outputs may also vary across hardware. Preserved outputs and fixed annotations permit reproduction of the reported evaluation.

From the repository root, summarize_rag_audit.py rebuilds the original target counts; summarize_completion.py rebuilds the local counts; build_completion_artifacts.py recreates tables, figures and secondary metrics. REPRODUCE.md provides dependency installation, model download and frozen-request replay commands. Original PDFs must be acquired separately to repeat quotation verification. All new follow-up generation and evaluation used local resources without paid API calls.

Repository: https://github.com/eduzeu/big-data-project. Results and this manuscript are on feature/local-rag-completion. The protocols, raw candidate review and proposal-alignment record identify exploratory work and source-access limitations explicitly.

## 10 Conclusion

Paper retrieval alone does not reliably improve selected factual definitions in the original AutoDDG experiment. A controlled local follow-up shows that exact table codebooks substantially improve target coverage and reduce contradictions, while semantic-profile removal and static-code addition have mixed or negative effects. The study demonstrates a working external-source extension and reproducible evidence about its limits. The central finding is that source relevance must be resolved at the released-table level: additional context is useful only when the generator applies the right definition to the right data. Broader factual accuracy and generalization remain unproven.

## 11 Team contributions and AI assistance

Individual contribution credits are deferred for team confirmation and must be finalized before submission. Planned assignments are not treated as completed work. Codex assisted implementation, debugging, source inspection, evaluation scripts, development annotations and manuscript preparation. The source ratings reported here are assistant assessments, not independent human judgments or a review attributed to a named student.

## References

[1] [Bell, A., et al. Who Becomes an Inventor in America? The Importance of Exposure to Innovation. Author-hosted manuscript, November 2018; associated table codebooks.](https://opportunityinsights.org/paper/losteinsteins/)

[2] [Chetty, R., et al. The Opportunity Atlas: Mapping the Childhood Roots of Social Mobility. Selected author-hosted January 2025 manuscript; county codebooks.](https://opportunityinsights.org/paper/the-opportunity-atlas/)

[3] [Chetty, R., et al. The Association Between Income and Life Expectancy in the United States, 2001–2014. JAMA, 2016; Online Tables 11 and 15 documentation.](https://opportunityinsights.org/paper/lifeexpectancy/)

[4] [Chetty, R., et al. Race and Economic Opportunity in the United States: An Intergenerational Perspective. Selected December 2019 manuscript; Tables 1 and 4 codebooks.](https://opportunityinsights.org/paper/race/)

[5] [Chetty, R., et al. Income Segregation and Intergenerational Mobility Across Colleges in the United States. Selected February 2020 manuscript; Mobility Report Cards codebooks.](https://opportunityinsights.org/paper/undermatching/)

[6] [VIDA-NYU. AutoDDG implementation. Source commit f286ac697bdb0a199eac1ce0778401f30341b4bb.](https://github.com/VIDA-NYU/AutoDDG/tree/f286ac697bdb0a199eac1ce0778401f30341b4bb)

[7] [Zhang, H., Liu, Y., Santos, A., Hung, W.-L., and Freire, J. AutoDDG: Automated Dataset Description Generation using Large Language Models. arXiv:2502.01050, 2025.](https://arxiv.org/abs/2502.01050)

[8] [Lewis, P., et al. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. NeurIPS, 2020.](https://arxiv.org/abs/2005.11401)

[9] [Lin, C.-Y. ROUGE: A Package for Automatic Evaluation of Summaries. Text Summarization Branches Out, 74–81, 2004.](https://aclanthology.org/W04-1013/)

[10] [Zhang, T., et al. BERTScore: Evaluating Text Generation with BERT. ICLR, 2020.](https://arxiv.org/abs/1904.09675)

[11] [Team ILuvData. Research-oriented dataset descriptions: source code, frozen experiments and evaluation. Branch feature/local-rag-completion.](https://github.com/eduzeu/big-data-project/tree/feature/local-rag-completion)

[12] [Health Inequality Project. Replication code, commit ea86c0d2f8762c8738d1ee8ca506c21d5a1c4ef7.](https://github.com/michaelstepner/healthinequality-code/tree/ea86c0d2f8762c8738d1ee8ca506c21d5a1c4ef7)

[13] [Robertson, S., and Zaragoza, H. The Probabilistic Relevance Framework: BM25 and Beyond. 2009. doi:10.1561/1500000019.](https://doi.org/10.1561/1500000019)

[14] [Qwen Team. Qwen2.5 Technical Report. arXiv:2412.15115, 2024. Model: Qwen2.5-3B-Instruct; revision recorded in the repository.](https://arxiv.org/abs/2412.15115)

[15] [Opportunity Insights. Race and Economic Opportunity replication source, commit 12423add9e45c8683b49f81b5d10fb40fda95ac3.](https://github.com/OpportunityInsights/race-and-economic-opportunity/tree/12423add9e45c8683b49f81b5d10fb40fda95ac3)

[16] [Opportunity Insights. Inventors in America: replication code and data. Source ZIP; checksum and selected lines recorded in the audit.](https://opportunityinsights.org/wp-content/uploads/2018/11/patents_paper_code_and_data.zip)

[17] [Opportunity Insights. College Mobility Report Cards: exhibit replication package. Source ZIP; checksum recorded in the audit.](https://opportunityinsights.org/wp-content/uploads/2018/03/replicate.zip)

