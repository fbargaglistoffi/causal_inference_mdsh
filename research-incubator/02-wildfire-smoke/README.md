# Wildfire smoke and respiratory health

**Decision context:** A state health department must identify communities where additional smoke-response and respiratory-care resources may be most useful. A research team might ask whether differences in wildfire pollution are associated with different subsequent respiratory hospitalization burdens, and whether those differences vary with socioeconomic conditions.

## Start with the evidence

- Childs et al. (2022), [Daily local-level estimates of ambient wildfire smoke PM₂.₅ for the contiguous US](https://doi.org/10.1021/acs.est.2c02934): learn how exposure is measured.
- [Wildfire Smoke Exposure and Cause-Specific Hospitalization in Older Adults](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2833326) (2025): compare daily, distributed-lag outcomes with the annual data here.
- Find at least three additional papers yourself. Summarize study population, treatment contrast, outcome, time window, design, adjustment set, key limitation and what remains unanswered.

## Download the data

- [Research CSV (compressed)](research.csv.gz): all 3,108 county records, with missing values retained, six smoke measurements and two respiratory outcomes.
- [No-code CSV](no_code.csv): 3,104 records complete for the example contrast, asthma discharge rate and nine candidate covariates; 1,325 high-exposure and 1,779 lower-exposure counties.
- [Validation and provenance](validation.json): source checksums, missingness and sample counts.

Identifier: five-digit county FIPS in the research file; no-code file prefixes it with `county_` so the analysis app will not interpret the identifier as numeric. Unit of analysis is a county, not an individual patient. Exposure is 2018; the outcome is 2019; baseline covariate periods end no later than 2016. This pre-pandemic single-year design avoids duplicate county rows. The full published smoke source spans 2006–2020; broader designs can use the [linked upstream panel](https://github.com/fbargaglistoffi/discoverHTE-applications/blob/33787203e2315cc9321078261b5e819243c23181/docs/climate_extremes.md).

| Variable | Definition |
| --- | --- |
| `wildfire_pm25_mean_ug_m3` | Mean of daily modeled outdoor smoke-specific PM₂.₅ across every calendar day, µg/m³ |
| `wildfire_pm25_max_daily_ug_m3` | Maximum daily smoke PM₂.₅ in exposure year |
| `wildfire_days_ge5`, `wildfire_days_ge10` | Days with modeled daily smoke PM₂.₅ at least 5 or 10 µg/m³ |
| `wildfire_positive_days`, `wildfire_modeled_smoke_days` | Days with positive prediction; days with a source smoke-day record including observed zeros |
| `smoke_mean_ge_0_5` | Example high burden: annual mean ≥0.5 µg/m³; 0 below this threshold. Illustrative only, not a health standard |
| `asthma_discharges_per_1000`, `copd_discharges_per_1000` | CMS inpatient discharges with respective principal diagnosis per 1,000 eligible fee-for-service Medicare beneficiaries |
| `*_denom_group` | CMS size category: 1=11–499, 2=500–999, 3=1,000–4,999, 4=5,000–9,999, 5=10,000+ beneficiaries |

The [common covariate dictionary](../README.md#county-covariates) explains baseline variables. Published respiratory rates are rounded; zeros do not establish absence of events. No exact MMD denominator is available. Keep the asthma and COPD endpoint definitions distinct.

## Develop your study, rather than reproduce a predetermined answer

1. Define a decision maker and target population. Decide whether a continuous exposure-response or high/low exposure contrast makes sense. The supplied binary contrast is for initial app-based practice, not a validated intervention threshold. If you propose an alternative, motivate it before examining results.
2. Define the potential outcomes, estimand (e.g., equally weighted county-level ATE under specified high/low exposure regimes), assumptions of consistency, unconfoundedness, positivity and interference restrictions. Binary exposure groups hide different exposure versions; distinguish a descriptive adjusted difference from a causal intervention.
3. Draw your own DAG using substantive evidence. Candidate factors: baseline socioeconomic circumstances, geography, meteorology, smoking and age composition. Discuss other emissions, spatial dependence and spillovers. The CSV does not supply a guaranteed sufficient adjustment set.
4. Investigate overlap and outcome-specific missingness; then compare crude and adjusted estimates. Explore one *prespecified* baseline effect modifier. Report uncertainty and sensitivity to unmeasured confounding, exposure definitions and sample selection.
5. Translate findings into a decision report or manuscript. The county-year outcome cannot identify acute smoke-related events or individual causal effects. Specify how population-level and equal-county estimands differ. Avoid interpreting an adjusted association as a policy effect without adequate support.

For the [Causal Inference app](https://causalapp.streamlit.app/), upload the no-code CSV, choose `smoke_mean_ge_0_5` and `asthma_discharges_per_1000`, and deselect candidate covariates not justified by your DAG. The app estimates binary contrasts; the continuous variables remain in the research CSV for alternative methods. Report the complete-case restriction and app limitations (ordinary independent-unit uncertainty is not spatially robust).

## Attribution and permitted use

Wildfire data: Childs et al., [Harvard Dataverse V1](https://doi.org/10.7910/DVN/DJVMTV), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); these adapted wildfire fields and files containing them are distributed under CC BY-SA 4.0, with the source attribution retained. Respiratory outcomes: [CMS Mapping Medicare Disparities](https://data.cms.gov/mmd-population/map.html). Baseline sources and methods are linked in the [upstream documentation](https://github.com/fbargaglistoffi/discoverHTE-applications/tree/33787203e2315cc9321078261b5e819243c23181/docs). Data are public aggregate observations, not Medicare patient microdata.
