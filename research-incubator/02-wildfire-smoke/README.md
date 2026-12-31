# Wildfire smoke and respiratory health

Where might a state health department prioritize respiratory care after a year of heavy wildfire smoke?

## Data

[Research CSV](research.csv.gz) · [No-code CSV](no_code.csv) · [Validation, checksums and missingness](validation.json)

Group counties by their 2018 wildfire smoke exposure. How did asthma discharge rates compare in 2019? Was there already a difference in 2016?

The [Causal Inference app](https://causalapp.streamlit.app/) uses 3,104 complete cases (1,325 higher and 1,779 lower) and offers [ten baseline covariates](../README.md#county-covariates) measured by 2016. The research file retains all 3,108 counties and missing values. The no-code file prefixes each five-digit county FIPS code with `county_`.

| Variable | Definition |
| --- | --- |
| `baseline_asthma_discharges_per_1000` | 2016 asthma discharges per 1,000 eligible fee-for-service Medicare beneficiaries (baseline covariate) |
| `wildfire_pm25_mean_ug_m3` | Mean modeled outdoor smoke PM₂.₅ over all calendar days in 2018, in µg/m³ |
| `wildfire_pm25_max_daily_ug_m3` | Highest daily smoke PM₂.₅ in 2018, in µg/m³ |
| `wildfire_days_ge5`, `wildfire_days_ge10` | Days with modeled smoke PM₂.₅ ≥5 or ≥10 µg/m³, respectively |
| `wildfire_positive_days` | Days with a positive predicted concentration |
| `wildfire_modeled_smoke_days` | Days with a source smoke-day record, including recorded zeros |
| `smoke_mean_ge_0_5` | 1 for annual mean smoke PM₂.₅ ≥0.5 µg/m³, 0 below 0.5 µg/m³ |
| `asthma_discharges_per_1000`, `copd_discharges_per_1000` | 2019 inpatient discharges per 1,000 eligible fee-for-service Medicare beneficiaries. Asthma is the primary outcome. COPD is available in the research file. |
| `*_denom_group` | CMS beneficiary counts by group. 1 = 11–499, 2 = 500–999, 3 = 1,000–4,999, 4 = 5,000–9,999, 5 = 10,000+ |

## Study design

- **Timing.** The 0.5 µg/m³ cutoff is a classroom choice. Annual county rates cannot isolate the immediate effects of smoke episodes or individual risks.
- **Comparability.** Check overlap in baseline asthma rates, weather and demographics. If you match or weight counties, check balance afterward. Smoke crosses county borders, while the app assumes independent counties.
- **Measurement.** CMS rounds rates and reports denominator groups. A zero can conceal events. Unweighted averages count each county equally. Asthma and COPD rates are [highly correlated](../panels/reports/respiratory_discharge_checks.csv), so treat COPD as a related outcome.

## Readings

- Childs et al. (2022), [Daily local-level estimates of ambient wildfire smoke PM₂.₅ for the contiguous US](https://doi.org/10.1021/acs.est.2c02934). Review how the authors modeled smoke.
- [Wildfire Smoke Exposure and Cause-Specific Hospitalization in Older Adults](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2833326) (2025). Compare the daily lag structure with this annual design.

## Sources and use

Childs et al., [Harvard Dataverse V1](https://doi.org/10.7910/DVN/DJVMTV), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The adapted wildfire fields and files containing them are distributed under CC BY-SA 4.0. Retain the source attribution.
See the [2006–2020 smoke panel](../panels/docs/climate_extremes.md), [CMS Mapping Medicare Disparities](https://data.cms.gov/mmd-population/map.html) and [respiratory measures](../panels/docs/respiratory.md).
These public county aggregates contain no Medicare patient records.
