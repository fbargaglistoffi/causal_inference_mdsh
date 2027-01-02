# Air pollution and preterm birth

Within the same county, how did preterm birth rates differ after years with higher PM₂.₅?

[Run the panel regression](https://fbargaglistoffi.github.io/causal_inference_mdsh/study-intervals.html?track=4) · [Panel CSV](no_code.csv) · [Research data](research.csv.gz) · [File version](validation.json)

## Compare years within counties

The panel follows 574 counties for nine birth years (2016–2024). Each row represents births to residents of one county in one year.

| Measure | Definition |
| --- | --- |
| Exposure | County mean PM₂.₅ in the previous calendar year, above 9 µg/m³ versus at or below 9 µg/m³ |
| Outcome | Percentage of births before 37 completed weeks among births with known gestational age |
| Regression | County and birth-year fixed effects. Each of the 5,166 county-years has equal weight. |

Select Track 4 in the [Causal Inference app](https://causalapp.streamlit.app/). Regression uses the full panel. Matching, IPW and AIPW use only counties that crossed the cutoff. Their propensity model conditions on the number of high-exposure years in each county. Matches stay within the county.

County indicators account for stable differences between places. Birth-year indicators account for shifts shared across counties. Report the difference in **percentage points** and its 95% interval, clustered by state. Check how often counties cross the cutoff and how the result changes when California is excluded.

**Interpretation.** The prior year can include months before conception. County averages cannot establish individual pregnancy exposure. Local changes in care or population may also affect birth outcomes.

<details>
<summary>Data and timing</summary>

- `county_fips` and `year` identify the county and birth year. For example, 2015 pollution is paired with 2016 births.
- `pm25_lag1_ug_m3` is the modeled annual mean. `pm25_mean_gt9` is 1 only above 9. The [EPA annual standard](https://www.epa.gov/criteria-air-pollutants/naaqs-table) uses a three-year average. A single modeled year cannot determine attainment.
- `preterm_birth_pct` uses the obstetric estimate. `preterm_birth_denom` counts births with known gestational age. The model gives larger and smaller counties the same weight.
- The research file retains other birth outcomes, their denominators, baseline characteristics and prior-year heat measures. Earlier maternal characteristics refer to a separate cohort three years before the birth year and are available from 2019 onward. Missing secondary fields do not exclude rows from the main analysis.

</details>

<details>
<summary>Optional R programming</summary>

[Download the R example](https://raw.githubusercontent.com/fbargaglistoffi/causal_inference_mdsh/main/research-incubator/04-maternal-health/panel.R) to plot how many counties fall in each exposure group by year. Identify counties that cross the cutoff during follow-up.

</details>

## Reading and sources

- [Bekkar et al. (2020)](https://doi.org/10.1001/jamanetworkopen.2020.8243) review air pollution, heat and birth outcomes in the US.
- [Birth data](../panels/docs/births.md) use observed CDC WONDER aggregates from Karan Tejpal’s [perinatal-ews](https://github.com/karantejpal12/perinatal-ews/tree/b0210066d1ed2cf91348e919f89a7d50f1f36c74/results/2024) ([MIT notice](UPSTREAM_LICENSE.txt)). The sample favors larger counties. Follow [CDC restrictions](https://wonder.cdc.gov/datause.html). Use these data only for statistical research. Never identify individuals or reconstruct counts from rounded rates.
- [ACAG GL03](../panels/docs/discoverHTE_inputs.md) supplies annual PM₂.₅. See [panel documentation](../panels/) for heat, Census, gridMET and UW Population Health Institute County Health Rankings & Roadmaps measures and terms.
