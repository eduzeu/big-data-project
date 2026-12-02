### Dataset Description

#### Overview
This dataset provides national mortality rates by gender, age, year, and household income percentile. It includes demographic and socioeconomic variables such as age at death, household income, and lagged income.

#### Key Fields and Their Descriptions
1. **`gnd`** - Person identifier (Enumeration)
2. **`pctile`** - Ranking/scoring function (Integer)
3. **`age_at_d`** - Age at death (Integer)
4. **`yod`** - Year of death (Integer)
5. **`lag`** - Lags between income and mortality (Integer)
6. **`mortrate`** - Mortality rate (Float)
7. **`count`** - Number of deaths (Integer)
8. **`hh_inc`** - Household income (Float)

#### Sample Data
```plaintext
gnd,pctile,age_at_d,yod,lag,mortrate,count,hh_inc
F,67,45,2009,2,0.0009018416555914,21068,88246.179238
F,93,62,2004,2,0.0026324448831853,12156,164461.50544
M,11,48,200
