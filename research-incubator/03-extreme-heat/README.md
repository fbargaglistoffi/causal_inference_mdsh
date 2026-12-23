# Extreme heat and health disparities

**Decision context:** A public health agency is planning heat-preparedness resources, outreach and healthcare capacity. Which communities may benefit from more protection, and what is the strength of the evidence?

## Start with the evidence

- Bobb, Obermeyer, Wang and Dominici (2014), [Cause-specific risk of hospital admission related to extreme heat in older adults](https://doi.org/10.1001/jama.2014.15715). Examine their daily matched design and heat-wave definition versus the annual count here.
- [CDC Environmental Public Health Tracking — heat and heat-related illness](https://www.cdc.gov/environmental-health-tracking/php/data-research/heat-heat-related-illness.html). Understand the measurement and interpretation of extremes.
- Find at least three more relevant studies. For each, identify population, exposure, outcome, design, adjustment, results, limitations and unanswered questions.

## Download the data

- [Research CSV (compressed)](research.csv.gz): 3,108 county records including alternative heat metrics, emergency and inpatient outcomes, and baseline covariates; missing outcomes are preserved.
- [No-code CSV](no_code.csv): 3,099 records complete for the example contrast, inpatient utilization and nine candidate covariates; 516 high-burden and 2,583 lower-burden counties.
- [Validation and provenance](validation.json): source checksums, missingness and sample counts.

Unit of analysis: county. Five-digit FIPS in the research data; a string `unit_id` in the no-code file. Exposure is measured during May–September 2018, outcomes in 2019, baseline covariates end by 2016. The full upstream heat series for 1999–2023 is available [here](https://github.com/fbargaglistoffi/discoverHTE-applications/blob/33787203e2315cc9321078261b5e819243c23181/docs/climate_extremes.md).

| Variable | Definition |
| --- | --- |
| `heat_tmax_rel95_days` | Days in May–September above CDC local 95th-percentile maximum-temperature threshold |
| `heat_tmax_abs95f_days` | Days above the CDC absolute 95°F maximum-temperature threshold |
| `heat_index_abs100f_days` | Days above the CDC absolute 100°F maximum heat-index threshold |
| `heat_rel95_ge15` | Example high burden: at least 15 days above the relative threshold, compared with fewer days. Illustrative, not a clinical threshold |
| `inpatient_stays_per_1000` | Covered inpatient stays per 1,000 Original Medicare beneficiaries, only where upstream check passes |
| `ed_visits_per_1000` | ED visits per 1,000 beneficiaries, including repeat visits, only where upstream check passes |
| `om_beneficiaries` | County Original Medicare denominator (not total county population) |

The [common covariate dictionary](../README.md#county-covariates) describes baseline fields. The three annual extreme-day counts are not measures of consecutive-day heatwaves. They refer to modeled environmental conditions, not personal exposures.

## Develop a research question

1. Define who decides what and the target population: e.g., planning next-year service capacity across counties. Compare relative and absolute extremes conceptually; the choice should follow the decision and literature.
2. Specify potential outcomes and an estimand. An equal-county high/low burden comparison is not an individual risk difference. Think about consistency and multiple versions of exposure, unconfoundedness, positivity, and spatial interference.
3. Draw a DAG before fitting a model. Consider long-run climate, geography, socioeconomic conditions, demographics and healthcare access. Air conditioning, occupational exposure and migration are important but not directly measured. Discuss whether a factor is a confounder, modifier or mediator; do not adjust for a mediator of the total effect by default.
4. Check overlap, missingness and sensitivity. Prespecify one effect modifier (e.g., county poverty) and interpret variation at county level. Compare absolute and relative heat definitions without choosing a definition based on the most significant effect.
5. Write the manuscript or decision report. The annual lagged design does not estimate acute heat-wave effects or establish the individual causal effect of extreme heat. The purpose is to examine and challenge evidence that could guide resource allocation.

For the [Causal Inference app](https://causalapp.streamlit.app/), select `heat_rel95_ge15` as treatment and `inpatient_stays_per_1000` as outcome. Select your DAG-motivated candidate covariates, not every variable automatically. The binary example allows current app use; for continuous exposure-response work use research data and appropriate methods. The app does not explicitly account for spatial correlation, and a complete-case analysis could select a different target population.

## Attribution

CDC [National Environmental Public Health Tracking Network](https://www.cdc.gov/environmental-health-tracking/php/data-research/heat-heat-related-illness.html), historical NLDAS-based heat indicator 423; [CMS Geographic Variation public use data](https://data.cms.gov/summary-statistics-on-use-and-payments/medicare-geographic-comparisons/medicare-geographic-variation-by-national-state-county). [Upstream sources and definitions](https://github.com/fbargaglistoffi/discoverHTE-applications/tree/33787203e2315cc9321078261b5e819243c23181/docs). No individual health records are included.
