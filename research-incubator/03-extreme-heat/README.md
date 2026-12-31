# Extreme heat and health disparities

Which counties should a public health agency prioritize for heat preparedness, outreach and healthcare capacity?

## Data

[Research CSV](research.csv.gz) · [No-code CSV](no_code.csv) · [Validation, checksums and missingness](validation.json)

The research file retains missing outcomes across 3,108 counties identified by five-digit FIPS.
The [nine baseline covariates](../README.md#county-covariates) end by 2016.
Heat counts cover May–September 2018. Both healthcare rates cover 2019 and appear only where source checks passed.

The [Causal Inference app](https://causalapp.streamlit.app/) compares inpatient stays across heat groups.
The no-code file uses a text `unit_id` and includes 3,099 complete cases, with 516 higher-burden and 2,583 lower-burden counties.

| Variable | Definition |
| --- | --- |
| `heat_tmax_rel95_days` | Days when maximum temperature exceeded the CDC local 95th percentile |
| `heat_tmax_abs95f_days` | Days when maximum temperature exceeded 95°F |
| `heat_index_abs100f_days` | Days when the maximum heat index exceeded 100°F |
| `heat_rel95_ge15` | 1 for at least 15 days above the local 95th percentile, 0 for fewer days |
| `inpatient_stays_per_1000` | Covered inpatient stays per 1,000 Original Medicare beneficiaries |
| `ed_visits_per_1000` | Emergency department visits per 1,000 Original Medicare beneficiaries, including repeat visits |
| `om_beneficiaries` | Original Medicare beneficiaries in the county, a subset of all residents |

## Study design

- **Local or absolute heat?** Choose a measure that fits the decision before comparing results.
  The 15-day split serves only as a classroom example. It sets no clinical threshold. Modeled outdoor counts measure neither personal exposure nor consecutive heat-wave days.
- **Which counties are comparable?** Check overlap in climate, geography, socioeconomic conditions, demographics and healthcare access.
  Air conditioning, occupational exposure and migration are unmeasured. Could county poverty modify the effect?
- **What can the timing show?** Next-year county rates cannot establish acute heat-wave effects or individual risks.
  Consider missing records, equal county weighting and cross-county spillovers. App intervals ignore spatial dependence.

## Readings

- Bobb, Obermeyer, Wang and Dominici (2014), [Cause-specific risk of hospital admission related to extreme heat in older adults](https://doi.org/10.1001/jama.2014.15715). Compare their daily matched design and heat-wave definition with these seasonal counts.
- [CDC Environmental Public Health Tracking on heat and heat-related illness](https://www.cdc.gov/environmental-health-tracking/php/data-research/heat-heat-related-illness.html). Review how CDC measures extreme heat.

## Sources and use

CDC National Environmental Public Health Tracking Network, historical NLDAS-based heat indicator 423, and [CMS Geographic Variation public use data](https://data.cms.gov/summary-statistics-on-use-and-payments/medicare-geographic-comparisons/medicare-geographic-variation-by-national-state-county).
See the [1999–2023 heat series](../panels/docs/climate_extremes.md) and [source definitions](../panels/).
These files contain no individual health records.
