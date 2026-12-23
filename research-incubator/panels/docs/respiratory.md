# Medicare asthma and COPD

*Source-method snapshot for M235. The distributed course panels are the files in [the panel index](../README.md). References to original source audits describe the upstream build; those raw archives and rebuild scripts are not required or distributed.*

[Linked county panel](../data/processed/national_county_year.csv.gz) · Annual counts, means, medians and zeros (original source audit) · Unmatched rows (original source audit) · Source queries (original source audit)

## Which time series is this?

CMS [Mapping Medicare Disparities](https://data.cms.gov/mmd-population/map.html) publishes county measures for Medicare fee-for-service beneficiaries. We selected all beneficiary strata and the unsmoothed actual rates. The twelve annual files for 2012–2023 yield 37,296 potential county-years on the GL03 geography. There are 37,284 reported values for each discharge series and 37,282 for each prevalence series.

| Fields | Interpretation |
| --- | --- |
| `asthma_discharges_per_1000`, `copd_discharges_per_1000` | Inpatient discharges with the specified principal diagnosis during the calendar year per 1,000 eligible beneficiaries |
| `asthma_prevalence_pct`, `copd_prevalence_pct` | Share of the eligible population with a claims-based diagnosis, in percentage points. The claims lookback can precede the reporting year |
| `*_denom_group` | CMS denominator category. Codes 1 through 5 correspond to 11–499, 500–999, 1,000–4,999, 5,000–9,999 and 10,000 or more beneficiaries |
| `all_four_reported`, `both_prevalence_and_ses` | Availability checks. They do not establish comparability |
| `respiratory_definition_review` | True for the entire series to flag the breaks below |

Use these rates at their published precision. A reported zero need not mean that no events occurred. The denominator groups cannot recover exact counts. Do not use Original Medicare Geographic Variation denominators to reverse-engineer these rates. The [CMS technical documentation](https://www.cms.gov/about-cms/agency-information/omh/downloads/mapping-technical-documentation.pdf) explains the distinct eligibility rules. Other conditions available from CMS include diabetes, hypertension, heart failure and chronic kidney disease. Only asthma and COPD were extracted here.

## Check before estimating effects

- The county mean asthma discharge rate jumps from 1.35 per 1,000 in 2014 to 3.24 in 2015 and 8.87 in 2016. ICD coding changed in October 2015. Across counties, the correlation between discharge rates is 0.29 in 2014 and 0.99 in 2016. See [paired checks](../reports/respiratory_discharge_checks.csv). Review the definitions and the county-level correlation before pooling years
- The mean asthma prevalence is 7.93% in 2015 versus 4.31% in 2014 and 4.40% in 2016. Both conditions show another shift between 2020 and 2021. These are unweighted county summaries. Do not interpret the jumps as population changes without further validation
- The [three exposure lags](discoverHTE_inputs.md) and [pre-exposure Census measures](socioeconomic.md) use the same timing as the other new applications. An annual prevalence measure can include diagnoses from before the exposure
