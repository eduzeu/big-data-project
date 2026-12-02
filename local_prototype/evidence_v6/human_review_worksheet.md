# Independent source-review worksheet

This worksheet has not been independently rated. For each check, read the source PDF and label each description supported, partial, omitted, contradicted or ambiguous. Record page evidence and any additional incorrect or irrelevant claims. The labels below hide the method names; this is a preparation aid, not a completed blinded experiment.

## atlas_income_crosswalk

Source: https://opportunityinsights.org/wp-content/uploads/2019/07/Codebook-for-Table-8.pdf

Checks:

- crosswalk_scope: Maps child and parent income/wage percentile ranks to dollar values.

- price_base: Monetary variables are in 2015 dollars with CPI-U inflation adjustment.

- income_concepts: Distinguishes child household, child individual and parent household income fields.

- hourly_wages: kid_wageflex is child hourly wages in 2015 dollars.

- age26_subset: The age26 variants refer specifically to child household and individual income at age 26, rather than making age 26 the definition of every column.

### Description A

This dataset contains 101 rows and 7 columns.

This table provides a crosswalk between parent and child income and wage percentile ranks and dollar values.

percentile: Child or parent income percentile rank

kid_hh_income: Mean child household income in 2015 dollars

kid_indiv_income: Mean child individual income in 2015 dollars

kid_wageflex: Mean child hourly wages in 2015 dollars

kid_hh_income_age26: Mean child household income at age 26 in 2015 dollars

kid_indiv_income_age26: Mean child individual income at age 26 in 2015 dollars

parent_hh_income: Mean parent household income in 2015 dollars

### Description B

This dataset contains 101 rows and 7 columns.

This table provides a crosswalk between parent and child income and wage percentile ranks and dollar values.

percentile: Child or parent income percentile rank

kid_hh_income: Mean child household income in 2015 dollars

kid_indiv_income: Mean child individual income in 2015 dollars

kid_wageflex: Mean child hourly wages in 2015 dollars

kid_hh_income_age26: Mean child household income at age 26 in 2015 dollars

parent_hh_income: Mean parent household income in 2015 dollars

Review notes:

- A:

- B:

- Additional unsupported claims or unresolved source conflicts:

## race_education_transitions

Source: https://opportunityinsights.org/wp-content/uploads/2019/08/Table7.pdf

Checks:

- table_scope: Intergenerational child/parent educational transition matrices and marginal distributions by race and gender.

- sample_sources_and_ages: Education observed in Census 2000 long form or 2005–2015 ACS; survey ages of both parents and children are at least 25.

- mother_priority: Parent education prioritizes the mother's educational attainment.

- education_categories: Four coded categories are less than high school, high school, some college/associate degree, and bachelor's degree or higher.

- conditional_denominator: kid_edu[k]_cond_par_edu[p] is the fraction with child education k among children whose parents have education p.

- gender_pooled_code: Gender codes F, M and P mean female, male and pooled/all children.

### Description A

This dataset contains 15 rows and 27 columns.

This table reports intergenerational transition matrices and marginal distributions of child and parent educational attainment by race and gender.

The sample consists of children in the analysis sample whose own and parental educational attainment is observed in the Census 2000 long form or the 2005-2015 American Community Surveys.

We require the survey age for both children and parents to be at least 25.

kid_edu[k]: The fraction of children whose educational attainment is k (see categories above).

par_edu[p]: The fraction of children whose parental educational attainment is p (see categories above).

kid_edu[k]_cond_par_edu[p]: The fraction of children with parental educational attainment p whose own educational attainment is k (see categories above).

### Description B

This dataset contains 15 rows and 27 columns.

This table reports intergenerational transition matrices and marginal distributions of child and parent educational attainment by race and gender.

The sample consists of children in the analysis sample whose own and parental educational attainment is observed in the Census 2000 long form or the 2005-2015 American Community Surveys.

We require the survey age for both children and parents to be at least 25.

kid_edu[k]: The fraction of children whose educational attainment is k (see categories above).

par_edu[p]: The fraction of children whose parental educational attainment is p (see categories above).

kid_edu[k]_cond_par_edu[p]: The fraction of children with parental educational attainment p whose own educational attainment is k (see categories above).

Review notes:

- A:

- B:

- Additional unsupported claims or unresolved source conflicts:
