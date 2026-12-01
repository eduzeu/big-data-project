# Unseen-study acquisition log

The parser and selector were frozen in commit `75f5d5f` before opening these test documents. The two studies were chosen from the official Opportunity Insights data library after the freeze; they are separate from the eleven studies used by the original ten tables and the later six development tables. Here “unseen” refers to this project's implementation/evaluation history, not to possible model pretraining exposure.

The initial county Excel acquisition produced presentation labels (`Online Data Table II`, `Unnamed: ...`) rather than machine-readable variables. Inspection found title/notes rows and multi-level headers. That conversion was rejected before either description was generated. The published Stata release was substituted and converted with pandas, preserving actual variable names without hand-mapping columns. The initial acquisition hashes and dimensions remain in `initial_excel_sources.json`. No candidate was dropped after seeing generation quality.

The state mobility workbook had ordinary variable names and was converted directly from its first sheet. Final source URLs, hashes, dimensions and conversion settings are in `test_sources.json`. Conversion of the state workbook emitted an openpyxl unsupported-extension warning; the raw workbook remains unchanged and the tabular values were read. The rejected county workbook and its initial CSV remain in the workspace acquisition folder.

Source discovery:
- https://opportunityinsights.org/data/ (Fading American Dream: absolute mobility by state and cohort; Neighborhoods: preferred county causal place estimates)
- https://opportunityinsights.org/wp-content/uploads/2018/04/Online-Table-2-Readme.pdf
- https://opportunityinsights.org/wp-content/uploads/2018/04/online_table2-2.pdf

Neither test source appears in the original project validation-source folder or the earlier six-table source manifests. The final test tables contain 246 rows × 4 fields and 2,873 rows × 26 fields. These are observed file dimensions, not a completeness claim about the population.
