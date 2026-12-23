# Air pollution and healthcare utilization

**Decision context:** A health system or health department wants evidence on whether lowering long-term ambient fine particulate matter could reduce demand on healthcare services and which counties should receive prevention resources.

## Literature starting points

- [Exposure-response associations between chronic exposure to fine particulate matter and risks of hospital admission for major cardiovascular diseases](https://doi.org/10.1136/bmj-2023-076939) (BMJ, 2024). Compare individual Medicare cohort and disease-specific outcomes with this county-level dataset.
- [Atmospheric Composition Analysis Group PM₂.₅ data](https://sites.wustl.edu/acag/datasets/surface-pm2-5/). Review modeled exposure measurement.
- Find at least three additional studies; compare populations, estimands, design, confounding control, dose-response assumptions and limitations before proposing your question.

## Data

- [Research CSV](research.csv.gz): 3,108 contiguous-US county rows, continuous PM₂.₅, checked emergency and inpatient outcomes with missing values retained, and baseline candidates.
- [No-code CSV](no_code.csv): 3,102 complete rows, 1,301 above and 1,801 at/below the example cutoff.
- [Validation and provenance](validation.json).

Exposure: 2018 GL03 annual county mean PM₂.₅, `pm25_lag1_ug_m3` (µg/m³). Baseline covariates end by 2016. Outcome: 2019 Original Medicare emergency department visits per 1,000 beneficiaries (`ed_visits_per_1000`, including repeat visits), or inpatient stays per 1,000 (`inpatient_stays_per_1000`). `om_beneficiaries` is the Medicare denominator; it is not the whole county population. Rates failing the upstream endpoint checks are blank. `pm25_mean_gt7` indicates annual county mean above 7 µg/m³. This cutoff is an illustrative teaching contrast, neither a regulatory threshold nor a safe-vs-unsafe distinction. The [common dictionary](../README.md#county-covariates) describes nine adjustable baseline candidates.

## Develop the study

- Define a unit, population, intervention or exposure regime, follow-up, and outcome. Equal-county and beneficiary-weighted estimands differ.
- Draw a DAG using evidence on socioeconomic context, geography, meteorology, smoking and healthcare access. Define consistency, unconfoundedness, positivity, and any assumptions about interference. Do not automatically include the treatment-defining concentration or outcome denominator as an adjustment variable.
- Examine overlap and unmeasured confounding. Estimate crude and adjusted contrasts, then explore one justified baseline modifier. Consider the continuous exposure-response and prespecified alternative cutoffs with suitable methods. County-level results cannot establish each individual's causal risk.
- For the [Causal Inference app](https://causalapp.streamlit.app/), upload the no-code CSV, choose `pm25_mean_gt7` and `ed_visits_per_1000` and select only DAG-motivated covariates. App intervals do not address spatial dependence. Report complete-case restriction and sensitivity.
- Provide a manuscript or decision report. Do not equate annual modeled exposure with a particular emission-reduction policy without defining and defending that intervention.

## Sources

[ACAG PM₂.₅](https://sites.wustl.edu/acag/datasets/surface-pm2-5/); [CMS Geographic Variation](https://data.cms.gov/summary-statistics-on-use-and-payments/medicare-geographic-comparisons/medicare-geographic-variation-by-national-state-county); US Census SAIPE/ACS, UW Population Health Institute County Health Rankings & Roadmaps, and gridMET. [Upstream methods and full panels](https://github.com/fbargaglistoffi/discoverHTE-applications/tree/33787203e2315cc9321078261b5e819243c23181/docs). Public aggregated data for education and research; retain all source attributions.
