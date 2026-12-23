# Medicare emergency visits and inpatient care

*Source-method snapshot for M235. The distributed course panels are the files in [the panel index](../README.md). References to original source audits describe the upstream build; those raw archives and rebuild scripts are not required or distributed.*

[Linked county-years](../data/processed/national_county_year.csv.gz) · [Coverage by year](../reports/medicare_years.csv) · Source exclusions (original source audit) · Download record (original source audit)

The [CMS Geographic Variation public use file](https://data.cms.gov/summary-statistics-on-use-and-payments/medicare-geographic-comparisons/medicare-geographic-variation-by-national-state-county) reports use by Original Medicare beneficiaries. The [CMS dictionary](https://data.cms.gov/sites/default/files/2026-05/267755af-8e26-4bcd-a3ea-fef41c96b7fc/2014-2024%20Original%20Medicare%20Geographic%20Variation%20Data%20Dictionary.pdf) defines the fields. Use the all-age county rows. These include eligible people younger than 65 and exclude Medicare Advantage utilization.

## Reading the table

The utilization component covers 3,108 counties and years 2014–2024 within the broader 2012–2024 national panel. Of 34,188 possible county-years, 34,153 match CMS. There are 34,132 checked emergency rates, 34,094 inpatient rates with a denominator and user count, and 34,091 county-years with both checks and all three socioeconomic measures. The check for one endpoint does not require the other.

| Field | Meaning |
| --- | --- |
| `cms_present`, `source_fips`, `cms_area` | Whether CMS supplied a matched row, the source county code and its label |
| `om_beneficiaries` | Original Medicare beneficiaries, the denominator for the two utilization rates |
| `ed_visits`, `ed_visits_per_1000` | Emergency visits, including repeat visits, and visits per 1,000 beneficiaries |
| `inpatient_users` | Distinct beneficiaries with at least one covered inpatient stay |
| `inpatient_stays_per_1000`, `inpatient_days_per_1000` | Covered inpatient stays and days per 1,000 beneficiaries. CMS does not supply an exact stay count here |
| `ed_check` | Published rate agrees with 1,000 × visits / beneficiaries within 0.01. Maximum observed discrepancy was 0.00005 |
| `inpatient_check` | Stay rate, positive beneficiary denominator and inpatient user count are available. The number of distinct users cannot reproduce the stay rate |
| `*_suppressed` | CMS marked the field with an asterisk. Missing source rows have no suppression flag. Keep suppressed values missing |
| `ses_complete`, `both_rates_and_ses` | The first requires the three Census measures. The second also requires both utilization checks |
| `pqi05_per_100000_*` | Age-specific combined COPD or asthma admissions. All county values in this file are unavailable. Use a separate respiratory source |
| `pqi05_pre_icd10_transition`, `pandemic_2020_2021` | Flags for 2014–2015, including the ICD transition year, and 2020–2021. These do not impose any exclusion |

## Timing and geography

For an outcome in year *t*, GL03 exposures are annual averages for *t*, *t* − 1 and *t* − 2. The [covariates](socioeconomic.md) end at *t* − 3. For 2019 the PM₂.₅ years are 2019, 2018 and 2017, income and poverty refer to 2016, and education covers 2012–2016. Same-year exposure can include time after a visit. Use the previous-year column to order exposure before the outcome year.

Shannon County is linked to Oglala Lakota. Washington, DC has no county row in this source. The eight old Connecticut counties do not map one-to-one to planning regions starting in 2022. The exclusion file retains 993 source records, including unknown county codes and areas outside the pollution panel. The linked table also retains pollution keys with no CMS match. No missing observation was converted to zero.

The archived source extract (original source audit) retains all 35,146 county rows and the original suppression codes. Same-year CMS demographics and enrollment fields are included there for reference. They were excluded from the baseline adjustment set. No individual records are used.

