# Wildfire smoke and respiratory health

Where might a state health department prioritize respiratory care after a year of heavy wildfire smoke?

## Data

[Research CSV](research.csv.gz) · [No-code CSV](no_code.csv) · [Validation, checksums and missingness](validation.json)

The research file retains missing values for 3,108 counties, six smoke measures and two respiratory outcomes.
Each row uses a five-digit county FIPS code. The no-code file adds the prefix `county_`.
The [nine baseline covariates](../README.md#county-covariates) end by 2016.

The [Causal Inference app](https://causalapp.streamlit.app/) compares 2018 smoke and 2019 asthma discharges across 3,104 complete cases.
The no-code groups include 1,325 higher-exposure and 1,779 lower-exposure counties.

| Variable | Definition |
| --- | --- |
| `wildfire_pm25_mean_ug_m3` | Mean modeled outdoor smoke PM₂.₅ over all calendar days in 2018, in µg/m³ |
| `wildfire_pm25_max_daily_ug_m3` | Highest daily smoke PM₂.₅ in 2018, in µg/m³ |
| `wildfire_days_ge5`, `wildfire_days_ge10` | Days with modeled smoke PM₂.₅ ≥5 or ≥10 µg/m³, respectively |
| `wildfire_positive_days` | Days with a positive predicted concentration |
| `wildfire_modeled_smoke_days` | Days with a source smoke-day record, including recorded zeros |
| `smoke_mean_ge_0_5` | 1 for annual mean smoke PM₂.₅ ≥0.5 µg/m³, 0 below 0.5 µg/m³ |
| `asthma_discharges_per_1000`, `copd_discharges_per_1000` | 2019 inpatient discharges with asthma or COPD, respectively, as principal diagnosis per 1,000 eligible fee-for-service Medicare beneficiaries |
| `*_denom_group` | CMS beneficiary counts by group. 1 = 11–499, 2 = 500–999, 3 = 1,000–4,999, 4 = 5,000–9,999, 5 = 10,000+ |

## Study design

- **What counts as heavy smoke?** The 0.5 µg/m³ split serves as a classroom example only. It sets no health standard.
  Annual means can hide short peaks. Consider peak or day counts too.
  Annual county data cannot identify acute events, individual effects or the effect of a specific policy.
- **Which counties are comparable?** Check overlap in income, geography, weather, smoking, age and other emissions.
  Consider unmeasured differences and smoke crossing county lines. App intervals assume independent counties.
- **What do the rates capture?** Check missingness separately for asthma and COPD. CMS rounds rates, so zero may conceal events.
  CMS Mapping Medicare Disparities (MMD) gives only denominator groups. Exact beneficiary weights are unavailable. An equal-county mean weights small and large counties alike.

## Readings

- Childs et al. (2022), [Daily local-level estimates of ambient wildfire smoke PM₂.₅ for the contiguous US](https://doi.org/10.1021/acs.est.2c02934). Review how the authors modeled smoke.
- [Wildfire Smoke Exposure and Cause-Specific Hospitalization in Older Adults](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2833326) (2025). Compare the daily lag structure with this annual design.

## Sources and use

Childs et al., [Harvard Dataverse V1](https://doi.org/10.7910/DVN/DJVMTV), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The adapted wildfire fields and files containing them are distributed under CC BY-SA 4.0. Retain the source attribution.
See the [2006–2020 smoke panel](../panels/docs/climate_extremes.md), [CMS Mapping Medicare Disparities](https://data.cms.gov/mmd-population/map.html) and [baseline sources and methods](../panels/).
These public county aggregates contain no Medicare patient records.
