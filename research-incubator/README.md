# M235 Causal Research Incubator

Choose a track, identify a decision and compare 3–4 relevant studies. Use your team’s evidence review to define a question the data can address.

## Assignment 1 reading pool

Rank two [individual appraisal papers](peer-review-studies/) by the end of Week 2. Timothy will confirm one. Your team chooses its own studies separately.

## Research tracks

| Study brief and files | Design |
| --- | --- |
| 1. [Air pollution and healthcare utilization](01-air-pollution/) | County study |
| 2. [Wildfire smoke and respiratory health](02-wildfire-smoke/) | County study |
| 3. [Extreme heat and health disparities](03-extreme-heat/) | County study |
| 4. [Environmental exposures and maternal health](04-maternal-health/) | County study |
| 5. [Healthcare access and preventable hospitalizations](05-healthcare-access/) | County study |
| 6. [Targeting healthcare interventions — Camden hotspotting](06-camden-hotspotting/) | Randomized offer |
| 7. [Behavioral incentives and smoking cessation — CARES](07-smoking-cessation/) | Randomized offer |
| 8. [Personalized medicine — SUPPORT](08-personalized-medicine/) | Observational cohort |

## Working with data

| File | Use |
| --- | --- |
| `no_code.csv` | Complete cases for the [Causal Inference app](https://causalapp.streamlit.app/). Choose **Download raw file**. Columns start with `unit_id`, binary treatment, outcome and baseline variables. |
| `research.csv.gz` | Full research sample with additional fields and missing values. Check the track’s eligibility rules before defining your population. |
| `validation.json` | File checksums, sample sizes and treatment counts. |

Define your comparison, outcome and adjustment set before analysis. Check exclusions and overlap. For trials, distinguish assignment from uptake. The app assumes independent observations. Address shared exposures, spillovers and clustering where relevant. The [longitudinal panels](panels/) include repeated observations per county.

**PM₂.₅.** Tracks 1 and 4 code modeled 2018 total PM₂.₅ above 9 µg/m³ as 1 and at or below 9 as 0 (`pm25_mean_gt9`). The [EPA annual standard](https://www.epa.gov/criteria-air-pollutants/naaqs-table) averages three years. A single modeled year establishes neither attainment nor safety. Track 2 compares wildfire PM₂.₅ at or above 0.5 µg/m³ with levels below 0.5.

## County covariates

Select baseline covariates using your causal diagram. Percentages run from 0 to 100. See [Census measures](panels/docs/socioeconomic.md), [County Health Rankings](panels/docs/county_health_rankings.md) and [gridMET](panels/docs/weather.md) for definitions and timing.

| Variable | Definition |
| --- | --- |
| `saipe_median_household_income_usd` (research), `saipe_median_household_income_kusd` (no-code) | Median household income in dollars (research) or thousands of dollars (app) |
| `saipe_poverty_pct_all_ages` | Percent of all ages living in poverty |
| `acs5_bachelors_plus_pct_25plus` | ACS five-year estimate of percent aged 25+ with bachelor's degree or higher |
| `age65plus_pct` | Percent of county population aged 65+ |
| `smoking_pct` | Estimated percent adult smokers |
| `nh_black_pct`, `hispanic_pct` | County population non-Hispanic Black and Hispanic percentages (county context only) |
| `female_pct` | Percent female in county population |
| `uninsured_under65_pct` | Percent residents under 65 without insurance |
| `unemployment_pct` | Percent unemployed in the labor force |
| `baseline_tmax_c` | Annual average daily maximum temperature in °C, baseline year |
| `baseline_specific_humidity_g_kg` | Annual average specific humidity (g/kg), baseline year |
| `baseline_asthma_discharges_per_1000` | [Track 2](02-wildfire-smoke/) only. Asthma discharges per 1,000 eligible fee-for-service Medicare beneficiaries in 2016, before the 2018 smoke exposure |

Check the year columns against the baseline cutoff. Avoid automatic adjustment for IDs, constant years, treatment-defining exposures, other outcomes and outcome denominators.

Credit UW Population Health Institute County Health Rankings & Roadmaps and follow [their terms](https://www.countyhealthrankings.org/terms-use) for educational, nonprofit research. Respect each track’s license. Share only public aggregates and approved public-use data.

## Reproducibility

<details>
<summary>Rebuild and validate the course files</summary>

Use the [county builder](scripts/build_county_projects.py) with local course panels, pandas and NumPy. To build selected tracks, run

```sh
python3 research-incubator/scripts/build_county_projects.py --tracks 02-wildfire-smoke 03-extreme-heat
```

The [SUPPORT builder](scripts/build_support_project.py) uses the public RHC file. The [trial builder](scripts/build_trial_projects.py) uses CC0 Dataverse downloads. Pass `--camden path/to/analysis_claims.dta` or `--cares path/to/original.zip`.

Run `python3 research-incubator/scripts/validate_projects.py` to check SHA-256 hashes, samples and binary coding. Add `--app /path/to/causal_app` for numerical checks of propensity scores and regression (tested with `69f6e80d106f5b992652a3ef0cb2f470cd21ddbc`). These checks do not validate the interface or causal assumptions.

</details>
