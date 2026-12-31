# Environmental exposures and maternal health

**Decision context:** A maternal-health program wants to understand whether environmental pollution and extreme temperature are useful evidence for prioritizing prevention, outreach and resources.

## Literature starting points

- Bekkar et al. (2020), [Association of air pollution and heat exposure with preterm birth, low birth weight, and stillbirth in the US: a systematic review](https://doi.org/10.1001/jamanetworkopen.2020.8243).
- [CDC WONDER Natality](https://wonder.cdc.gov/natality-expanded-current.html): understand definitions, geographic coverage and suppression.
- Find three additional studies; compare pregnancy-specific exposure windows with annual county data and identify a defensible question or evidence gap.

## Data

- [Research CSV](research.csv.gz): 574 named counties in the source, 2018 total PM₂.₅ and extreme heat, 2019 reported birth outcomes, denominators and baseline candidates.
- [No-code CSV](no_code.csv): 574 complete rows for the example PM₂.₅ contrast and preterm birth percentage (27 above 9 µg/m³, 547 at or below).
- [Validation and provenance](validation.json).

Exposure fields: `pm25_lag1_ug_m3` (annual GL03 modeled concentration); extreme-heat days above the CDC local relative 95th percentile, maximum temperature 95°F or heat index 100°F (`heat_tmax_rel95_days`, `heat_tmax_abs95f_days`, `heat_index_abs100f_days`). `pm25_mean_gt9` equals 1 above 9 µg/m³ and 0 at or below 9 µg/m³.

The [EPA primary annual PM₂.₅ standard](https://www.epa.gov/criteria-air-pollutants/naaqs-table) sets a level of 9.0 µg/m³ and uses an average of three annual means. The course uses that level to group modeled 2018 county means. A single modeled year cannot establish regulatory attainment or a safe exposure level.

Only 27 counties in the classroom file exceed 9 µg/m³. Check overlap before comparing groups. A large comparison group cannot compensate for missing high-exposure counties within a subgroup.

`heat_rel95_ge15` is a second illustrative contrast for alternative research. Outcomes: `preterm_birth_pct` (<37 completed weeks), `low_birth_weight_pct` (<2,500g), `gestational_diabetes_pct` and `gestational_hypertension_pct`. Each outcome has a distinct `_denom` (births with known status). Baseline candidates end by 2016; `prior_*` BMI and smoking variables describe a different county birth cohort three years earlier, not mothers in the outcome cohort. `female_pct` measures percent female in the county population; other baseline variables are in the [common dictionary](../README.md#county-covariates).

## Develop the study

- Decide whether the scientific question concerns prior-year county exposure or personal pregnancy exposure. The latter is not identifiable from these data: the 2018 exposure may precede conception, and annual data cannot identify trimester or delivery-day exposure.
- Define county-level potential outcomes, target population and intervention/contrast. Distinguish equally weighted counties from births-weighted effects. Consider selection of larger counties and different denominators.
- Design a DAG using evidence on deprivation, weather, background county demographic composition and healthcare access. Examine unconfoundedness, positivity, consistency and spatial interference. Avoid controlling for same-pregnancy complications when estimating a total effect if they may be downstream of exposure.
- For the [Causal Inference app](https://causalapp.streamlit.app/), upload the no-code CSV, choose `pm25_mean_gt9` and `preterm_birth_pct`, and choose DAG-motivated candidates. Raw alternative heat and outcome fields are available for separate research designs; use appropriate methods for continuous exposures and spatial inference. Prespecify one baseline effect modifier.
- Communicate implications cautiously; county associations are not individual maternal risk estimates. Do not reconstruct small event counts from rounded rates or attempt reidentification.

## Attribution and terms

Observed public natality aggregates are from CDC WONDER via Karan Tejpal's [pinned perinatal-ews county files](https://github.com/karantejpal12/perinatal-ews/tree/b0210066d1ed2cf91348e919f89a7d50f1f36c74/results/2024), **not** predictions or an independently queried birth-certificate dataset. The secondary source's [MIT notice](UPSTREAM_LICENSE.txt) is included. Follow [CDC WONDER data-use restrictions](https://wonder.cdc.gov/datause.html), including statistical research only and no efforts to identify individuals or reconstruct small cells; keep suppressed data missing. Exposure and baseline sources: ACAG, CDC Environmental Public Health Tracking, Census, County Health Rankings & Roadmaps, gridMET. [Upstream data documentation](../panels/docs/births.md).
