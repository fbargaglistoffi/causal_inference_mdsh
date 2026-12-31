# Air pollution and healthcare utilization

Which counties might see fewer Medicare emergency visits if long-term fine particle pollution fell?

## Data

[Research CSV](research.csv.gz) · [No-code CSV](no_code.csv) · [Validation and provenance](validation.json)

The research file retains missing values across 3,108 contiguous US counties.
The [nine baseline covariates](../README.md#county-covariates) end by 2016.
The [Causal Inference app](https://causalapp.streamlit.app/) compares 2018 PM₂.₅ and 2019 emergency visits across 3,102 complete cases.

| Variable | Definition |
| --- | --- |
| `pm25_lag1_ug_m3` | GL03 modeled annual county mean PM₂.₅ in 2018, in µg/m³ |
| `pm25_mean_gt9` | No-code groups are 1 for >9 µg/m³ (51 counties) and 0 for ≤9 µg/m³ (3,051 counties) |
| `ed_visits_per_1000` | 2019 emergency department visits per 1,000 Original Medicare beneficiaries, including repeat visits |
| `inpatient_stays_per_1000` | 2019 inpatient stays per 1,000 Original Medicare beneficiaries |
| `om_beneficiaries` | Original Medicare beneficiaries in the county, a subset of all residents |

Rates are blank where the source checks failed.

## Study design

- **What does the cutoff mean?** The [EPA primary annual PM₂.₅ standard](https://www.epa.gov/criteria-air-pollutants/naaqs-table) compares the average of three annual means with 9.0 µg/m³.
  One modeled year establishes neither compliance nor safety. A policy effect requires a specific intervention.
- **Where do groups overlap?** With only 51 higher-exposure counties, check overlap in geography, socioeconomic conditions, weather, smoking and healthcare access.
  Consider unmeasured confounding, missing rates and sensitivity to alternative cutoffs or continuous exposure.
- **Whose experience counts?** Weighting counties equally and weighting by beneficiaries answer different questions. County rates cannot establish individual risks.
  Avoid automatic adjustment for concentration or denominator. Consider cross-county spillovers. App intervals ignore spatial dependence.

## Readings

- [Chronic exposure to fine particles and cardiovascular hospital admissions](https://doi.org/10.1136/bmj-2023-076939) (*BMJ*, 2024). Compare the individual Medicare cohort and its disease-specific outcomes with these county rates.
- [Atmospheric Composition Analysis Group (ACAG) PM₂.₅ data](https://sites.wustl.edu/acag/datasets/surface-pm2-5/). How does ACAG model exposure?

## Sources and use

ACAG, [CMS Geographic Variation](https://data.cms.gov/summary-statistics-on-use-and-payments/medicare-geographic-comparisons/medicare-geographic-variation-by-national-state-county), US Census SAIPE/ACS, UW Population Health Institute County Health Rankings & Roadmaps and gridMET.
See [methods and full panels](../panels/). Retain all source attributions when using these public aggregates for education and research.
