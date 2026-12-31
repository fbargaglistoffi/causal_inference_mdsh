# M235 Causal Research Incubator
## Causal Inference for Evidence-Based Decision Making in Health

Choose a real health question. Review existing evidence, develop a study design and DAG, define a causal estimand and its identification assumptions, assess data and overlap, analyze, critique, and communicate results. Your final product may be a scientific manuscript or a professional decision report. The datasets below support research and practical evidence assessment; they do not prescribe an answer, guarantee unconfoundedness, or guarantee a publishable finding.

## Assignment 1 reading pool

[Choose one of six studies for the individual critical appraisal](peer-review-studies/). Full article texts and formatted reading links are included.

## Research tracks

| Track | Materials |
| --- | --- |
| 1. [Air pollution and healthcare utilization](01-air-pollution/) | Validated research and no-code files |
| 2. [Wildfire smoke and respiratory health](02-wildfire-smoke/) | Validated research and no-code files |
| 3. [Extreme heat and health disparities](03-extreme-heat/) | Validated research and no-code files |
| 4. [Environmental exposures and maternal health](04-maternal-health/) | Validated research and no-code files |
| 5. [Healthcare access and preventable hospitalizations](05-healthcare-access/) | Validated research and no-code files |
| 6. [Targeting healthcare interventions — Camden hotspotting](06-camden-hotspotting/) | Validated research and no-code files |
| 7. [Behavioral incentives and smoking cessation — CARES](07-smoking-cessation/) | Validated research and no-code files |
| 8. [Personalized medicine — SUPPORT](08-personalized-medicine/) | Validated research and no-code files |

## Working with data

Each of the eight tracks provides a compressed research CSV with the complete target cross-section (missing items remain blank), a small plain CSV for the [Causal Inference app](https://causalapp.streamlit.app/) and a validation record. Download the raw file rather than pasting the GitHub preview into the app. The no-code version is complete-case for its defined example outcome and candidate covariates and has one unit per row. Each no-code CSV begins with `unit_id`, a numeric 0/1 treatment, a numeric outcome, and then numeric candidate baseline covariates. The two randomized trial tracks have participant-level data; see their briefs for the original analysis population, design restrictions and outcome coding. It is not automatically the population for a causal claim. The app currently requires binary treatment; illustrative exposure contrasts are provided where appropriate and continuous exposures remain in the research file.

**Annual PM₂.₅.** Tracks 1 and 4 use 2018 annual mean total PM₂.₅. `pm25_mean_gt9` equals 1 above 9 µg/m³ and 0 at or below 9 µg/m³. The [EPA primary annual PM₂.₅ standard](https://www.epa.gov/criteria-air-pollutants/naaqs-table) sets a level of 9.0 µg/m³ and uses an average of three annual means. The course uses that level to group modeled 2018 county means. A single modeled year cannot establish regulatory attainment or a safe exposure level. The separate wildfire-smoke contrast in Track 2 uses smoke-specific PM₂.₅ and compares concentrations at or above 0.5 µg/m³ with those below 0.5 µg/m³.

Choose and justify treatment, outcome, and adjustment set before analyzing; you may choose different definitions using research data. App estimates assume independent units; county dependence and spillovers require explicit discussion and more suitable inference for a manuscript. Full annual panels and source-level methods are available in [the course’s full longitudinal datasets](panels/); do not pool repeated county records as independent observations.

## County covariates

These are candidate baseline variables, not a prescribed adjustment set. County-year sources use periods ending by the stated baseline cutoff. Percentages are on a 0–100 scale. Income is in dollars. More detail: [Census socioeconomic variables](panels/docs/socioeconomic.md), [County Health Rankings](panels/docs/county_health_rankings.md), [gridMET](panels/docs/weather.md).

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

Use [the builder](scripts/build_county_projects.py) with the local course panels and pandas/numpy. No separate repository is needed. Run only a selected batch, for example:

```sh
python3 research-incubator/scripts/build_county_projects.py --tracks 02-wildfire-smoke 03-extreme-heat
```

The [SUPPORT builder](scripts/build_support_project.py) reproduces the clinical extract from the verified public Causal Inference app RHC file. The [trial builder](scripts/build_trial_projects.py) reproduces the Camden and CARES CSVs from the original public CC0 Dataverse downloads. Supply `--camden path/to/analysis_claims.dta` or `--cares path/to/original.zip` to build one track at a time. Each brief describes the restricted no-code target, original treatment assignment, outcome coding and sample validation.

Per-track validation JSON records input and output SHA-256 and treatment counts. Run `python3 research-incubator/scripts/validate_projects.py` to check the distributed data, sample derivations and binary mappings. Optional `--app /path/to/causal_app` runs small numerical propensity-score and regression smoke tests with the existing app estimators (tested against app revision `69f6e80d106f5b992652a3ef0cb2f470cd21ddbc`). This is not a validation of the web UI, all modeling methods or causal identification. Source rights remain as documented within each track. Only public county aggregates and verified public-use participant datasets are to be shared; do not upload restricted records.
