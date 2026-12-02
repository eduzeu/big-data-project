# Updated scientific paper

The paper incorporates the completed original-model experiment and the final local source-grounding study:

- [Editable Word manuscript](Dataset_Description_Project_Report.docx)
- [PDF manuscript](Dataset_Description_Project_Report.pdf)
- [Markdown text](PROJECT_REPORT.md)

The verified rendering is six pages, with a full-width title and a native flowing two-column body, Times New Roman, black text and black reference hyperlinks. It contains five result/source tables, one grayscale scientific figure and 17 numbered references. The layout is conference-style, not an official ACM template; the course guidelines recommend but do not require that template.

## Content and findings

The original AutoDDG matched comparison includes 60 primary descriptions: support 13/120 → 19/120 but contradictions 19/120 → 24/120 with paper context. The separate local study includes 46 descriptions: paper → codebook support 7/40 → 22/40 and contradictions 10/40 → 2/40. Semantic removal has mixed effects; static code regresses on the same six eligible tables (17/24 → 13/24 supported). The paper keeps the two models separate and documents assistant ratings, known-case evaluation, residual errors and limited code lineage.

The selected Opportunity Insights external-information direction is explicit. Earlier extraction, review and fact-retention prototypes are described as exploratory and excluded from the main scores. The historical six secondary script generations are not pooled with the 60 primary outputs. Source limitations and reproducibility conditions remain explicit.

**Individual contribution credits remain pending at the user's request.** The paper states this rather than inventing completed assignments. Add verified member-by-member contributions before submission. Slides are a separate artifact and have not been updated by this manuscript task.

## Rebuild

From the repository root, in a Python environment with the dependencies below:

```bash
python -m pip install -r report/requirements.txt
python report/build_figure.py
python report/build_report.py
```

The builder reads `content.json` and populates tables directly from the original/local summaries and validated inventory. It checks all saved result hashes before writing. If results change, review the prose and update the expected hashes deliberately. `PROJECT_REPORT.md` and the Word version share the same content and tables.

The supplied PDF was exported using the bundled LibreOffice renderer and checked page by page. A fresh Word/LibreOffice PDF export should be inspected again because font substitution or pagination may differ on another machine. Render images are internal, not required for reproducing the manuscript text. `verification.json` records the checked output hashes, native two-column setting, black text, table/figure counts and reference checks.

See `../completion_experiment/REPRODUCE.md` for result reproduction; rebuilding the paper does not generate new descriptions or call a paid model.
