# Acquisition and evaluation ordering

The extractor, selector and four-condition runner were frozen in commit `0101d28` before discovering, downloading or inspecting these new study documents. The former county-causal and state-mobility test tables were explicitly moved into development before this freeze.

The official Opportunity Insights data library links to two new study families used here:

- Social Capital I/II, county-level social-capital CSV with shared documentation hosted by the Humanitarian Data Exchange.
- The Radius of Economic Opportunity, aggregate migration CSV `od_pooled.csv` with a shared data dictionary.

The browser fetcher could not follow HDX's signed redirects and could not display the migration CSV's binary content type. The local downloader successfully fetched both public CSV/PDF pairs through their stable published links. No candidate was replaced after generation quality was observed. No input conversion, row sampling or manual column mapping was used. Raw files and hashes were retained. The shared-document scope and different PDF layouts remain part of the test rather than being removed through hand editing.

Shapes: social-capital counties 3,089 rows × 26 columns; pooled migration 549,081 rows × 12 columns. These are file dimensions, not a population-coverage statement.

The source-based checks were written before generating any of the four conditions. Module hashes, input hashes and check hashes are recorded separately. Any post-test algorithm fix would require a new version and new test studies.

Source discovery: https://opportunityinsights.org/data/
