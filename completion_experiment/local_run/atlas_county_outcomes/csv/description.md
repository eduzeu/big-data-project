### Dataset Description

#### Table Profile
- **Rows:** 3219
- **Columns:** 64
- **Data Type:** 
  - `state`: Integer
  - `county`: Integer
  - `cz`: Integer
  - `czname`: Text
  - `kfr_pooled_pooled_p25`, `kfr_pooled_pooled_p25_se`: Float
  - `jail_pooled_pooled_p25`, `jail_pooled_pooled_p25_se`: Float
  - `pooled_pooled_count`: Float
  - Other columns represent various demographic and crime-related statistics.

#### Key Fields and Their Descriptions
- **`state`**: Location identifier, represents state-level data.
- **`county`**: Location identifier, represents county-level data.
- **`cz`**: Location identifier, represents city-level data.
- **`czname`**: Location name, provides specific city names.
- **`kfr_pooled_pooled_p25`, `kfr_pooled_pooled_p25_se`**: Pooled pooled rate at 25th percentile, representing demographic characteristics like race and gender.
- **`jail_pooled_pooled_p25`, `jail_pooled_pooled_p25_se`**: Pooled pooled rate at 25th percentile, representing incarceration rates by race and gender.
- **`pooled_pooled_count`**: Total number of individuals represented by the pooled rates.
- **Other columns**: Represent various
