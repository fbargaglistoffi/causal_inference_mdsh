# M235 Causal Research Incubator

Choose a track, identify a decision and compare 3–4 relevant studies. Use your team’s evidence review to define a question the data can address.

## Homework 1 · Week 3

Rank two [individual appraisal papers](peer-review-studies/) by the end of Week 2. Timothy will confirm one. Submit your individual appraisal in 400 words or fewer. Your team chooses its own studies for the research proposal (up to two pages, excluding references).

## Research tracks

| Study brief and files | Design |
| --- | --- |
| 1. [Air pollution and mortality at ages 65+](01-air-pollution/) | County study |
| 2. [Wildfire smoke and respiratory health](02-wildfire-smoke/) | Daily time series in San Francisco |
| 3. [Extreme heat and mortality](03-extreme-heat/) | Daily time series in Chicago |
| 4. [Air pollution and preterm birth](04-maternal-health/) | County panel, 2016–2024 |
| 5. [Primary care and preventable hospital stays](05-healthcare-access/) | County study with a 2015 baseline |
| 6. [Targeting healthcare interventions — Camden hotspotting](06-camden-hotspotting/) | Randomized offer |
| 7. [Behavioral incentives and smoking cessation — CARES](07-smoking-cessation/) | Randomized offer |
| 8. [Personalized medicine — SUPPORT](08-personalized-medicine/) | Observational cohort |

[Open the Causal Inference app](https://causalapp.streamlit.app/) · [Track calculators](https://fbargaglistoffi.github.io/causal_inference_mdsh/research-incubator.html#tracks)

## Working with data

**Homework 2 · Week 6.** Choose your study under **M235 research track**. Use **Balance** to assess baseline balance and overlap, or **Panel design** for Track 4. Include descriptive checks in your team protocol (up to three pages, excluding references) with the causal diagram, assumptions, adjustment plan and one additional baseline variable to consider. Individually, discuss the main threat to identification and how to address it.

**Final project · Week 10.** Estimate the effect after submitting your protocol. For Camden and CARES, use **Group comparison → Compare groups** to compare randomized offers. In **Adjusted comparison → Estimator**, choose regression adjustment, propensity score matching, inverse probability weighting (IPW) or doubly robust estimation (AIPW). Select your covariates and click **Estimate**. Use **Download analysis report** to save the data version, sample sizes, covariates, method, estimate, 95% confidence interval and plots in one PDF. Add it to your private team repository.

| File | Use |
| --- | --- |
| `no_code.csv` | The app and track calculator load this file automatically. |
| `research.csv.gz` | Full research sample with additional fields and missing values. Check the track’s eligibility rules before defining your population. |
| `check.csv` | Repeat the analysis with an earlier outcome (Track 1), without the Camp Fire period (Track 2) or excluding July 1995 (Track 3). |
| `validation.json` | File checksums, sample sizes and treatment counts. |

The app reports a 95% interval when the data support it. Matching intervals hold the matches fixed and account for reused controls. The calculators check regressions and randomized offer comparisons only. The [longitudinal panels](panels/) include repeated observations per county.

## Final project

Use one practiced method. Explain the uncertainty and discuss effect modification and mediation conceptually. Justify your adjustment set using your diagram and the literature. Revisit your proposed baseline variable. In observational studies, compare estimates with and without it using the same sample and method if appropriate and available. Otherwise discuss the consequences of omitting it. In Camden and CARES, keep the randomized offer comparison primary and discuss potential gains in precision. Adjustment is optional for these trials.

**Optional extra credit.** Add a baseline variable from beyond the classroom CSV, document its source, timing and linkage, and interpret any change. See the [file format](https://fbargaglistoffi.github.io/causal_inference_mdsh/setup.html#external-variables) and [final project requirements](https://fbargaglistoffi.github.io/causal_inference_mdsh/assignments.html#symposium). Never identify participants or link personal records.

## County covariates

Use the variables available in your track. Track 1 also includes earlier mortality, metropolitan status and region. Track 5 includes the 2015 stay rate per 1,000 as a covariate. Its 2019 outcome is per 100,000. See the daily measures for [San Francisco](02-wildfire-smoke/) and [Chicago](03-extreme-heat/). Percentages run from 0 to 100. See [Census measures](panels/docs/socioeconomic.md), [County Health Rankings](panels/docs/county_health_rankings.md) and [gridMET](panels/docs/weather.md) for definitions and timing.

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

Check the year columns against the baseline cutoff. Avoid automatic adjustment for IDs, constant years, treatment-defining exposures, other outcomes and outcome denominators.

Credit UW Population Health Institute County Health Rankings & Roadmaps and follow [their terms](https://www.countyhealthrankings.org/terms-use) for educational, nonprofit research. Respect each track’s license. Share only public aggregates and approved public-use data.

## Reproducibility

<details>
<summary>Rebuild and validate the course files</summary>

Use the [study builder](scripts/build_county_projects.py) with the course panels, the source files in Tracks 1–3 and 5, pandas and NumPy. To build selected tracks, run

```sh
python3 research-incubator/scripts/build_county_projects.py --tracks 01-air-pollution 02-wildfire-smoke 03-extreme-heat 04-maternal-health 05-healthcare-access
```

The [SUPPORT builder](scripts/build_support_project.py) uses the public RHC file. The [trial builder](scripts/build_trial_projects.py) uses CC0 Dataverse downloads. Pass `--camden path/to/analysis_claims.dta` or `--cares path/to/original.zip`.

Run `python3 research-incubator/scripts/validate_projects.py` to check SHA-256 hashes, samples and binary coding. Add `--app /path/to/causal_app` for numerical checks of propensity scores and regression in the general app tracks (tested with `69f6e80d106f5b992652a3ef0cb2f470cd21ddbc`). These checks do not validate the interface or causal assumptions.

</details>
