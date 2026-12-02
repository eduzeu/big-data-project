# Local codebook prototype test

The local prototype runs without any language model, API key or paid API calls.
It adds source-based context to a conservative CSV-only description, but the tests
show that it is not yet a complete description generator. The final frozen version
correctly applied all five excerpts it selected on two additional test tables,
while fully covering only three of eight prespecified semantic targets.

## Design

Development began with the original ten tables from five research projects.
Version 1 was frozen in commit `ad238d4` before acquiring four additional tables
from three other projects: credit access (two tables sharing a codebook), selective
college admissions, and childhood gender gaps. Sixteen source-based semantic
checks were fixed in commit `d043578` before first test generation.

That test exposed genuine parsing failures. The four tables then became development
examples for version 2. Version 2 was frozen in commit `3c18474` before acquiring
two further tables, from HOPE VI and Changing Opportunity. Eight new checks were
fixed in commit `f3e3d96` before generating those outputs. The first four tables are
not counted as unseen tests for version 2. These projects differ from the original
five, but all tables still come from Opportunity Insights.

Both versions share a 120-word ceiling with a local schema-only comparator. The
comparator reports observed row/column counts and field names; it makes no semantic
guesses. It is not AutoDDG, and no new AutoDDG API baseline was generated. Thus the
new test does not establish superiority over AutoDDG on these datasets.

The code reads CSV dimensions, matches column names to documentary field patterns,
ranks complete context/definition excerpts and retains PDF-page references and
hashes. Version 2 rejects unanchored multi-line definitions and visibly truncated
fragments rather than joining neighboring rows. No dataset-specific answers,
manual revised descriptions, golden reference text or evaluation labels are read
by the generator. The scorer totals the explicitly manual annotations; it does
not make automatic semantic judgments.

## Results

| Frozen test | Tables | Fully supported targets | Partial | Omitted | Schema-only fully supported |
| --- | ---: | ---: | ---: | ---: | ---: |
| Version 1, first new projects | 4 | 6 / 16 | 2 | 8 | 0 / 16 |
| Version 2, two further projects | 2 | 3 / 8 | 1 | 4 | 0 / 8 |

| Excerpt-level source review | Supported | Contradicted | Unsupported | Ambiguous |
| --- | ---: | ---: | ---: | ---: |
| Version 1 | 6 | 2 | 2 | 2 |
| Version 2 | 5 | 0 | 0 | 0 |

The comparator explains none of the prespecified semantics; raw variable names
alone receive no definition credit. Its observed dimensions are correct, and it
has no substantive semantic claims to grade. Consequently this comparison shows
added information and its risks, not an increase in factual accuracy over a
hallucinating model baseline. These versions also use different test tables, so
their support rates are not a controlled estimate of a version-to-version gain.

Version 2 produced 36 and 69 words on its two test tables, versus 21 and 22 words
for the schema-only comparator. A shared maximum is not a matched realized
length. Five supported excerpts are far too few to claim a general 100% accuracy
rate, and three of eight targets show substantial remaining incompleteness.

## Failures and what was learned

In the first gender-gap test, vertically centered PDF table labels caused an
expected-income-rank field to inherit its neighbor's causal-effect definition.
A population-count field also inherited child-outcome text. Every word came from
the PDF, but the bindings were wrong. This demonstrates why exact quotation is
insufficient evidence of accuracy. Another excerpt was only a bibliographic
fragment, and a selective-college definition was truncated.

The first credit codebook rendered underscores as spaces and used one document
for both county and CZ files. Version 1 missed field definitions and copied an
ambiguous county-or-CZ row-unit sentence. Version 2 handles typed rows with spaced
identifiers and withholds suspect wrapped definitions. This fixes the diagnosed
mechanisms on development examples, but withholding definitions reduces coverage.

On the two further test tables, version 2 correctly described Census-tract row
units and neighborhood selection, and national birth-cohort units and parental-
income conditioning. It omitted the HOPE VI poverty measurement period and mobility
rank definition, and the Changing Opportunity income-rank and employment-age
definitions. The 2010 tract identifier was also unexplained, leaving that target
only partial. Full field-family and multi-line table parsing remain unfinished.

## Verification and limits

All generation runs succeeded with outbound sockets disabled. Both frozen versions
were replayed from the same pinned inputs and reproduced every generator JSON
output identically. Source file hashes, PDF-page text hashes, exact contiguous
excerpts, CSV disjointness and word budgets were checked. The test suite passed
60 tests, including nine local-prototype tests. No OpenAI credentials are read by
these local scripts, and zero paid/model calls were made.

The same assistant developed the rules, chose source-based checks after freezing
the code and reviewed the outputs. This is not blind or independent evaluation.
The small related collection and two-table second test do not establish broad
generalization. Documentation is an input to generation and the evaluation source:
these measurements concern faithful use of that documentation, not held-out
knowledge. Missing facts, parser abstentions and all failed first-round cases are
retained in the reports.

The next useful improvement is structural PDF-table extraction with explicit row
boundaries and field-family handling, followed by another fresh test set. The
current prototype is suitable for producing inspectable draft excerpts, not
publishing unattended descriptions as verified facts.

## Artifacts

- [Every output and review judgment](OUTPUTS_AND_REVIEW.md)
- [Machine-readable summary](summary.json)
- [Manual annotations](review.json)
- [Version-1 code freeze](freeze.json) and [target freeze](evaluation_freeze.json)
- [Version-2 code freeze](freeze_v2.json) and [target freeze](evaluation_freeze_v2.json)
- [First source manifest](test_sources.json) and [second source manifest](test_sources_v2.json)

Sources are the [official Opportunity Insights data registry](https://opportunityinsights.org/data/),
[Credit Access codebook](https://opportunityinsights.org/wp-content/uploads/2025/07/CreditAccess_ReadMe.pdf),
[selective-college codebook](https://opportunityinsights.org/wp-content/uploads/2023/07/CollegeAdmissions_Codebook.pdf),
[gender-gap codebook](https://opportunityinsights.org/wp-content/uploads/2018/04/gender_cz_readme.pdf),
[HOPE VI codebook](https://opportunityinsights.org/wp-content/uploads/2026/01/HOPEVI_Candidate_Neighborhoods_For_Connection_Based_Revitalization_Codebook.pdf),
and [Changing Opportunity codebook](https://opportunityinsights.org/wp-content/uploads/2024/07/ChangingOpportunity_Codebook_Table_5_National_Estimates_by_Cohort_Primary.pdf).
