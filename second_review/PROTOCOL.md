# Second-pass source review protocol

This is an assistant-led follow-up requested by the user, not a review performed by the user or an independent human. The reviewer has seen the implementation and prior annotations. There is no blinding, independent rater or unseen-data claim. No models or paid calls are used by the scripts.

The saved original AutoDDG descriptions and the ten review-gated drafts are frozen; this review will not edit them. Read the complete source PDFs and inspect actual CSV schemas and relevant summary statistics. Assess full sentences, including claims outside the old forty targets. Do not transfer earlier target labels to whole sentences.

Sentence labels: supported_as_documented (including directly observed CSV values); mixed (some supported clauses plus a contradicted, ambiguous or unverified clause); contradicted; unclear_or_unverified; not_empirically_established (utility/purpose claims with no direct empirical test). Units are sentences, with different sentence boundaries/lengths across conditions; do not turn raw counts into comparable overall accuracy percentages.

Separately identify correct original information removed from the draft and whether the loss is substantive (measure, time/sample coverage, data completeness or summary), minor (naming/detail) or absent. Verify numeric claims against the full CSV; unweighted means over stored aggregate cells are not population-weighted individual statistics. Missingness is not automatically a data-quality defect: disclosure rules may produce it.

Record remaining source-important omissions in both conditions rather than assuming the supplied fact bank is exhaustive. Distinguish documented semantics from truth established through independent empirical evidence. Flag duplicate wording separately from factual errors. Preserve the before/after artifacts and provide a future independent-review packet with method labels hidden.
