# Healthcare access and preventable hospitalization

Would increasing primary-care capacity in counties with fewer providers reduce hospital stays for conditions that outpatient care can help manage?

## Data

[Research CSV](research.csv.gz) · [No-code CSV](no_code.csv) · [Validation and provenance](validation.json)

The research file covers 3,108 counties in the contiguous US.
Blank provider or outcome values indicate missing data, never zero.
The no-code file includes 2,891 counties with complete exposure, outcome and all nine candidate covariates.

| Period | Field | Meaning |
| --- | --- | --- |
| Through 2015 | `uninsured_under65_pct` | Percentage of residents under 65 without health insurance |
| Through 2015 | `unemployment_pct` | Percentage of the labor force unemployed |
| 2016 | `primary_care_per_100k` | Primary-care providers per 100,000 county residents, from the County Health Rankings trend series |
| 2016 | `primary_care_lt60` | 1 below 60 providers per 100,000 (1,855 counties), 0 at or above 60 (1,036 counties) |
| 2019 | `preventable_stays_per_100k` | Annual hospital stays for ambulatory-care-sensitive conditions per 100,000 eligible fee-for-service Medicare enrollees |

The [Causal Inference app](https://causalapp.streamlit.app/) example pairs `primary_care_lt60` with `preventable_stays_per_100k`.
The cutoff illustrates a comparison and has no official shortage-area status.
See the [county dictionary](../README.md#county-covariates) for other baseline measures.

## Study design

- **Intervention.** Define what would change for county residents. More providers may leave appointment availability, travel time and care quality unchanged. Consider whether continuous provider density better fits the decision.
- **Comparison.** Check overlap in rural areas and in your chosen baseline subgroup. Which counties drop out of the complete records? Consider deprivation, demographics, insurance, baseline health needs and local demand for care. The available variables may leave confounding.
- **Geography.** Providers serve patients across county lines. Consider spillovers and alternative service areas. The app’s uncertainty estimates may miss spatial dependence. What stronger evidence, such as a natural experiment or randomized intervention, would justify investment?

## Readings

- [County Health Rankings & Roadmaps: preventable hospital stays](https://www.countyhealthrankings.org/health-data/community-conditions/health-infrastructure/clinical-care/preventable-hospital-stays)
- [County Health Rankings source definitions](https://www.countyhealthrankings.org/health-data/methodology-and-sources/data-documentation)

## Sources and use

Retain attribution to the University of Wisconsin Population Health Institute’s [County Health Rankings & Roadmaps](https://www.countyhealthrankings.org/), CMS for Medicare measures and Census SAIPE/ACS.
See the [terms for educational and nonprofit research use](https://www.countyhealthrankings.org/terms-use) and [upstream methods and periods](../panels/docs/county_health_rankings.md).
