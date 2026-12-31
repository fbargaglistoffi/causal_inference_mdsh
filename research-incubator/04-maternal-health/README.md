# Environmental exposures and maternal health

Should a maternal-health program prioritize outreach in counties with higher annual PM₂.₅ or more extreme-heat days?

## Data

[Research CSV](research.csv.gz) · [No-code CSV](no_code.csv) · [Validation and provenance](validation.json)

Both files cover 574 named counties. Baseline measures end by 2016.
The research file links 2018 exposures to 2019 birth outcomes.
All 574 counties have complete data for the [Causal Inference app](https://causalapp.streamlit.app/) example, `pm25_mean_gt9` and `preterm_birth_pct`.

| Field | Meaning |
| --- | --- |
| `pm25_lag1_ug_m3` | GL03 modeled annual mean total PM₂.₅ in 2018 (µg/m³) |
| `pm25_mean_gt9` | 1 above 9 µg/m³ (27 counties), 0 at or below 9 µg/m³ (547 counties) |
| `heat_tmax_rel95_days` | Days above the local CDC 95th percentile for maximum temperature |
| `heat_rel95_ge15` | At least 15 such days versus fewer than 15 |
| `heat_tmax_abs95f_days` | Days with maximum temperature above 95°F |
| `heat_index_abs100f_days` | Days with maximum heat index above 100°F |
| `preterm_birth_pct` | Births before 37 completed weeks (%) |
| `low_birth_weight_pct` | Births weighing less than 2,500 g (%) |
| `gestational_diabetes_pct`, `gestational_hypertension_pct` | Births with each reported condition (%) |

Each outcome has its own `_denom` counting births with known status.
The `prior_*` BMI and smoking fields describe a different birth cohort three years earlier.
`female_pct` is the percentage of county residents who are female. See the [common dictionary](../README.md#county-covariates).

The [EPA primary annual PM₂.₅ standard](https://www.epa.gov/criteria-air-pollutants/naaqs-table) uses 9.0 µg/m³ averaged over three years.
One modeled year cannot establish regulatory attainment or a safe exposure level.

## Study design

- **Timing.** The 2018 exposure can precede conception. Annual county data cannot identify personal exposure by trimester or delivery day, or individual maternal risk.
- **Population.** The sample favors larger counties. Decide whether to weight counties equally or by births. With only 27 counties above the cutoff, check overlap within your chosen baseline subgroup.
- **Comparison.** Define the exposure change. Consider deprivation, weather, demographics, access to care and spillovers across counties. For a total effect, avoid adjusting for complications caused by exposure. Continuous exposures and spatial dependence need suitable methods.

## Readings

- Bekkar et al. (2020), [Association of air pollution and heat exposure with preterm birth, low birth weight, and stillbirth in the US: a systematic review](https://doi.org/10.1001/jamanetworkopen.2020.8243).
- [CDC WONDER Natality](https://wonder.cdc.gov/natality-expanded-current.html) covers definitions, geography and suppression.

## Sources and use

Observed CDC WONDER aggregates come from Karan Tejpal’s [pinned perinatal-ews county files](https://github.com/karantejpal12/perinatal-ews/tree/b0210066d1ed2cf91348e919f89a7d50f1f36c74/results/2024) ([MIT notice](UPSTREAM_LICENSE.txt)).
The course used neither predictions nor a separate birth-certificate query.
Exposure and baseline sources include ACAG, CDC Environmental Public Health Tracking, Census, County Health Rankings & Roadmaps and gridMET.
See the [upstream data documentation](../panels/docs/births.md).

[CDC WONDER restrictions](https://wonder.cdc.gov/datause.html) allow statistical research only.
Keep suppressed values missing. Never identify individuals or reconstruct small counts from rounded rates.
