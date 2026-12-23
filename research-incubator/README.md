# M235 Causal Research Incubator
## Causal Inference for Evidence-Based Decision Making in Health

Choose a real health question. Review existing evidence, develop a study design and DAG, define a causal estimand and its identification assumptions, assess data and overlap, analyze, critique, and communicate results. Your final product may be a scientific manuscript or a professional decision report. The datasets below support research and practical evidence assessment; they do not prescribe an answer, guarantee unconfoundedness, or guarantee a publishable finding.

## Research tracks

| Track | Materials |
| --- | --- |
| 1. [Air pollution and healthcare utilization](01-air-pollution/) | Validated research and no-code files |
| 2. [Wildfire smoke and respiratory health](02-wildfire-smoke/) | Validated research and no-code files |
| 3. [Extreme heat and health disparities](03-extreme-heat/) | Validated research and no-code files |
| 4. [Environmental exposures and maternal health](04-maternal-health/) | Validated research and no-code files |
| 5. [Healthcare access and preventable hospitalizations](05-healthcare-access/) | Validated research and no-code files |
| 6. [Targeting healthcare interventions — Camden hotspotting](06-camden-hotspotting/) | Brief and source link; CSV pending Dataverse access |
| 7. [Health communication and behavioral interventions — Czech vaccine information](07-vaccine-communication/) | Brief and source link; CSV pending Dataverse access |
| 8. [Personalized medicine — SUPPORT](08-personalized-medicine/) | Validated research and no-code files |

## Working with data

Each completed county track provides a compressed research CSV with the complete target cross-section (missing items remain blank), a small plain CSV for the [Causal Inference app](https://causalapp.streamlit.app/) and a validation record. Download the raw file rather than pasting the GitHub preview into the app. The no-code version is complete-case for its example outcome and candidate covariates and has one unit per row. It is not automatically the population for a causal claim. The app currently requires binary treatment; illustrative exposure contrasts are provided where appropriate and continuous exposures remain in the research file. Do not treat illustrative cutoffs as medical or regulatory thresholds. Choose and justify treatment, outcome, and adjustment set before analyzing; you may choose different definitions using research data. App estimates assume independent units; county dependence and spillovers require explicit discussion and more suitable inference for a manuscript. Full annual panels and source-level methods are available in [discoverHTE-applications](https://github.com/fbargaglistoffi/discoverHTE-applications); do not pool repeated county records as independent observations.

## County covariates

These are candidate baseline variables, not a prescribed adjustment set. County-year sources use periods ending by the stated baseline cutoff. Percentages are on a 0–100 scale. Income is in dollars. More detail: [Census socioeconomic variables](https://github.com/fbargaglistoffi/discoverHTE-applications/blob/33787203e2315cc9321078261b5e819243c23181/docs/socioeconomic.md), [County Health Rankings](https://github.com/fbargaglistoffi/discoverHTE-applications/blob/33787203e2315cc9321078261b5e819243c23181/docs/county_health_rankings.md), [gridMET](https://github.com/fbargaglistoffi/discoverHTE-applications/blob/33787203e2315cc9321078261b5e819243c23181/docs/weather.md).

| Variable | Definition |
| --- | --- |
| `saipe_median_household_income_usd` (research), `saipe_median_household_income_kusd` (no-code) | Census SAIPE median household income, in dollars or thousands of dollars respectively; equivalent information, rescaled for numerical conditioning |
| `saipe_poverty_pct_all_ages` | Percent of all ages living in poverty |
| `acs5_bachelors_plus_pct_25plus` | ACS five-year estimate of percent aged 25+ with bachelor's degree or higher |
| `age65plus_pct` | Percent of county population aged 65+ |
| `smoking_pct` | Estimated percent adult smokers |
| `nh_black_pct`, `hispanic_pct` | County population non-Hispanic Black and Hispanic percentages; county-level context, not individual race/ethnicity |
| `female_pct` | Percent female in county population |
| `uninsured_under65_pct` | Percent residents under 65 without insurance |
| `unemployment_pct` | Percent unemployed in the labor force |
| `baseline_tmax_c` | Annual average daily maximum temperature in °C, baseline year |
| `baseline_specific_humidity_g_kg` | Annual average specific humidity (g/kg), baseline year |

The research files retain notes on measurement timing in year columns. Do not include identifiers, constant year labels, treatment-defining exposures, other outcomes or outcome denominators as automatic adjustment variables.

Baseline county characteristics from UW Population Health Institute County Health Rankings & Roadmaps are provided for educational, non-profit research use with source attribution; see [their terms](https://www.countyhealthrankings.org/terms-use).

## Reproducibility

Use [the builder](scripts/build_county_projects.py) with a local checkout of the pinned discoverHTE-applications revision `33787203e2315cc9321078261b5e819243c23181` and pandas/numpy. Run only a selected batch, for example:

```sh
python3 research-incubator/scripts/build_county_projects.py --source /path/to/discoverHTE-applications --tracks 02-wildfire-smoke 03-extreme-heat
```

The [SUPPORT builder](scripts/build_support_project.py) reproduces the clinical extract from the verified public Causal Inference app RHC file. The two Dataverse trial CSVs remain pending; their briefs explicitly document the retrieval blocker.

Per-track validation JSON records input and output SHA-256 and treatment counts. Run `python3 research-incubator/scripts/validate_projects.py` to check the distributed data, sample derivations and binary mappings. Optional `--app /path/to/causal_app` runs small numerical propensity-score and regression smoke tests with the existing app estimators (tested against app revision `69f6e80d106f5b992652a3ef0cb2f470cd21ddbc`). This is not a validation of the web UI, all modeling methods or causal identification. Source rights remain as documented within each track. Only public county aggregates and verified public-use participant datasets are to be shared; do not upload restricted records.
