# Healthcare access and preventable hospitalization

**Decision context:** A health planner is considering investments in primary-care capacity. Do counties with lower primary-care provider density experience a higher burden of admissions for ambulatory-care-sensitive conditions, and what evidence would justify an access intervention?

## Literature starting points

- [County Health Rankings & Roadmaps: preventable hospital stays](https://www.countyhealthrankings.org/health-data/community-conditions/health-infrastructure/clinical-care/preventable-hospital-stays): understand this measure of inpatient use and its limitations.
- [County Health Rankings source definitions](https://www.countyhealthrankings.org/health-data/methodology-and-sources/data-documentation).
- Find at least three peer-reviewed studies on primary-care supply, access and ambulatory-care-sensitive admissions. Compare designs and assess whether supply is a valid proxy for access.

## Data

- [Research CSV](research.csv.gz): 3,108 contiguous-US county records; reported provider density and outcome missing where unavailable.
- [No-code CSV](no_code.csv): 2,891 complete records for the example contrast and all nine candidate covariates; 1,855 low-density and 1,036 higher-density counties.
- [Validation and provenance](validation.json).

`primary_care_per_100k` is the County Health Rankings trend measure of primary-care providers per 100,000 county residents in **2016**. `primary_care_lt60` is 1 when this density is below 60 and 0 otherwise; this cutoff is illustrative and not an official shortage-area designation. `preventable_stays_per_100k` is the reported annual number of hospital stays for ambulatory-care-sensitive conditions per 100,000 eligible fee-for-service Medicare enrollees in 2019. Baseline variables end by **2015**, before the 2016 exposure. `uninsured_under65_pct` measures uninsured residents under 65; `unemployment_pct` is the share unemployed in the labor force. Other variables follow the [county dictionary](../README.md#county-covariates). Missing access or outcome measures remain blank, never zero.

## Develop the study

- Define an intervention. Increasing primary-care provider density is not the same thing as improving access, appointment availability or quality. The binary contrast has multiple possible versions.
- Construct a DAG for historic deprivation, population demographics, insurance, urbanicity, morbidity, and differences in healthcare supply and demand. Consider unmeasured baseline health need and distance to care. Avoid treating the existing candidate set as sufficient without argument.
- Specify the target population and a county-level estimand. Use the two exposure groups only for app-based feasibility; consider continuous access measures and alternative geographic constructs for research.
- Assess positivity (low supply may be concentrated in rural areas), missingness and sensitivity. Prespecify one baseline modifier. A provider can serve residents in other counties, so interference and geographic mismatch matter.
- In the [Causal Inference app](https://causalapp.streamlit.app/), upload the no-code CSV, choose `primary_care_lt60` and `preventable_stays_per_100k`, and select DAG-motivated covariates. Interpret ordinary app uncertainty cautiously for spatial data.
- Write a decision report or manuscript distinguishing what the evidence supports from what would need a stronger design (e.g., a natural experiment or randomized intervention).

## Attribution

UW Population Health Institute [County Health Rankings & Roadmaps](https://www.countyhealthrankings.org/) (educational, nonprofit research use; [terms](https://www.countyhealthrankings.org/terms-use)), CMS underlying Medicare measures, Census SAIPE/ACS. Retain source attributions. [Upstream methods and periods](https://github.com/fbargaglistoffi/discoverHTE-applications/blob/33787203e2315cc9321078261b5e819243c23181/docs/county_health_rankings.md).
