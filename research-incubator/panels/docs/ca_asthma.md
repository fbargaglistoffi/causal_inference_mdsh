# California asthma emergency visits

*Source-method snapshot for M235. The distributed course panels are the files in [the panel index](../README.md). References to original source audits describe the upstream build; those raw archives and rebuild scripts are not required or distributed.*

## What the measure captures

The California Department of Public Health (CDPH), California Breathing Asthma Program, reports emergency department visits for asthma as the primary discharge diagnosis. A person can contribute more than one visit. The rate is per 10,000 residents. The source column is labelled age-adjusted. We retain the published rates, including the age-specific rows, without computing denominators from rounded rates.

The [CDPH dataset](https://data.ca.gov/%40california-department-of-public-health/asthma-emergency-department-visit-rates) describes the October 2015 switch from ICD-9-CM to ICD-10-CM. Analyze **2016–2023** as one coding period. Keep 2015 separately for description.

## Source and audit

- [Original county CSV](https://data.chhs.ca.gov/dataset/34f3464e-b2eb-4f74-9ef9-f378711aa0f5/resource/94d84508-8046-40a7-b8d9-0ed73b13b697/download/asthma-emergency-department-visit-rates-by-county-2015_2023.csv) downloaded December 12, 2026 (Pacific), via [California Open Data](https://data.ca.gov/%40california-department-of-public-health/asthma-emergency-department-visit-rates/r/016a2c75-5b85-47e2-93cc-9fee9653e861). The portal specifies Creative Commons Attribution. Source data come from California's Department of Health Care Access and Information
- Archived CSV (original source audit) contains the original Windows-1252 bytes under lossless gzip compression. SHA-256 after decompression is `f311f392dc42dca0a2806afff4b47065a1739a774de8b9d30586c76939154197`

There are 6,844 county rows and 118 statewide rows. Each year and published stratum includes all 58 counties and one California total. The all-ages series has 522 county-years. Counts are available for 514 and rates for 510. From 2016 through 2023, 456 of 464 county-years have counts and 453 have rates.

| County row status across all strata | Rows | Interpretation |
| --- | ---: | --- |
| reported | 5,648 | Count and rate available. Reported zeros remain zero |
| suppressed | 1,133 | CDPH withheld both for confidentiality |
| unstable_rate | 53 | The count is available. CDPH withheld the rate due to instability |
| unexplained_missing | 10 | Both fields and the comment are blank in 2020. The reason is unknown |

Use the source comment for suppression. No threshold was inferred. Leave missing cells blank. Do not reconstruct suppressed values from other groups or state totals.

## Selecting rows

Use the **Total population** stratum for one row per county and year. All other strata overlap with it. Never sum across the different breakdowns.

- Child versus adult covers ages 0–17 and 18+
- Detailed ages are 0–4, 5–17, 18–64 and 65+
- Race and ethnicity categories include White, Black, Hispanic, Asian/PI and AI/AN. NHPI and Multi-race appear from 2019. Check category comparability before comparing across 2019

The cleaning script assigns All ages to the 116 county totals in 2022–2023 where the stratum name is empty and the age group explicitly says All ages. It standardizes Multi-Race to Multi-race and keeps the original label in stratum_source. It checks uniqueness before and after these edits.

## Linked files

Start with [all ages by county and year](../data/processed/ca_asthma_extended.csv). It includes 522 unique county-years and no state totals. Only the all-ages panel is distributed here; source strata are available through the public CDPH source. Read county_fips as a five-character string.

For outcome year t, pm25_lag0_ug_m3, pm25_lag1_ug_m3 and pm25_lag2_ug_m3 measure annual GL03 PM₂.₅ in t, t−1 and t−2, respectively. All 58 county names matched the 2019 Census crosswalk (original source audit) exactly. All rows matched the three exposure years. See coverage by year and stratum (original source audit) and the unmatched records (original source audit).

**Income, poverty and education.** The distributed all-ages file preserves all outcome rows and reporting flags. All three county measures are available for every row (`ses_complete`). They end three years before the outcome, before the earliest PM₂.₅ exposure year. See [definitions and timing](socioeconomic.md).

Do not filter on any original-study mortality covariate availability flag for this application. No 2017 covariates were carried across years. The linkage alone does not establish a causal effect.

