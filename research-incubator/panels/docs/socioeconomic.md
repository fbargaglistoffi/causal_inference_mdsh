# Income, poverty and education

*Source-method snapshot for M235. The distributed course panels are the files in [the panel index](../README.md). References to original source audits describe the upstream build; those raw archives and rebuild scripts are not required or distributed.*

## Which file to use

| File | What it contains |
| --- | --- |
| [California asthma, all ages](../data/processed/ca_asthma_extended.csv) | 522 county-years, 2015–2023. All 58 counties have the three measures every year |
| California asthma, by subgroup (original source audit) | 6,844 records with the same county-level measures repeated across groups. These are county characteristics, not estimates for the subgroup |
| [National socioeconomic panel](../data/processed/county_ses_2000_2024.csv.gz) | 3,108 counties on the PM₂.₅ geography, 2000–2024. Join by five-character county_fips and the desired covariate year |
| Original mortality study gaps (original source audit) | All 5,573 keys absent from the original mortality study export. The historical source provides the three fields for 5,454 of them |

## Timing for California

For outcome year *t*, the linked files use income and poverty for *t − 3* and the education window from *t − 7* through *t − 3*. This keeps the same covariates for all three PM₂.₅ comparisons and ends their measurement period before the earliest exposure year. It is a design choice for this export. The full panel allows other choices.

| Outcome | Income and poverty | Education survey years | PM₂.₅ years |
| --- | --- | --- | --- |
| 2016 | 2013 | 2009–2013 | 2014, 2015, 2016 |
| 2023 | 2020 | 2016–2020 | 2021, 2022, 2023 |

Every outcome year (original source audit) · [Asthma coding and missing outcomes](ca_asthma.md)

The dates describe the measurement period. They do not establish when estimates were publicly available. Adjacent education estimates share four survey years. Treat them as overlapping period estimates. See [Census guidance on comparisons](https://www.census.gov/programs-surveys/acs/guidance/comparing-acs-data.html). Earlier pollution exposures may still affect these covariates. A temporal ordering rule alone cannot establish exchangeability.

All linked rows pass the timing checks. The original asthma values and missingness were preserved. During the consistent 2016–2023 coding period, 456 of 464 county-years have counts and 453 have rates. The flag `ses_complete` refers to the three new fields. The existing `mortality_covariates_complete` flag refers only to the nine original variables.

## Measures

| Variable | Definition and units |
| --- | --- |
| `saipe_median_household_income_usd` | Annual model-based median household income in that year's dollars. Adjust for inflation before interpreting changes in purchasing power |
| `saipe_poverty_pct_all_ages` | Annual model-based percentage below poverty, all ages, on a 0–100 scale |
| `acs5_bachelors_plus_pct_25plus` | 100 × residents aged 25+ with a bachelor's or higher degree divided by all residents aged 25+. The numerator and denominator are retained |
| `saipe_year`, `acs5_start_year`, `acs5_end_year` | Reference year for income and poverty and the inclusive education window. In the national panel, year is the reference year. In linked files, year is the outcome year |
| `saipe_income_lo90`, `saipe_income_hi90`, `saipe_poverty_lo90`, `saipe_poverty_hi90` | Published 90% intervals, available in the 2009–2024 extracts. The earlier extract contains only the point estimates |

The [Small Area Income and Poverty Estimates program](https://www.census.gov/programs-surveys/saipe.html) supplies annual estimates. The American Community Survey provides five-year education estimates ending in 2009–2024. For 2009–2011, sum cells 015–018 and 032–035 from [B15002](https://api.census.gov/data/2009/acs/acs5/groups/B15002.html). For 2012–2024, sum cells 022–025 from [B15003](https://api.census.gov/data/2024/acs/acs5/groups/B15003.html). The denominator is cell 001 of the corresponding table. No annual education values were extrapolated before 2009.

## Coverage and checks

- Annual income and poverty are available in 77,657 of 77,700 panel rows. All three measures are present in 49,699 of 49,728 rows during 2009–2024
- The panel preserves unmatched rows. The 43 gaps cover the five affected Colorado counties in 2000, Bedford County in Virginia through 2013 and the eight former Connecticut counties from 2022. The source uses planning regions for Connecticut from 2022. No rates or medians were averaged across incompatible units
- Shannon County, South Dakota (46113), is mapped to Oglala Lakota County (46102). See [Census county changes](https://www.census.gov/programs-surveys/geography/technical-documentation/county-changes.html)
- The two SAIPE sources agree on all reported income and poverty values over 28,283 common county-year keys in 2009–2017. Nine keys lack estimates in both sources
- Both education counts matched a separate [ACS DP02 archive](https://github.com/SinhaM101/mobility-credit/tree/e39a13b2f5f6be9bd3fbc37958c9f101a3eff6db/data/acs_merged/social) in all 46,627 contiguous U.S. county-year records checked for 2009–2023. The 2024 vintage passed the internal range, key and coverage checks. It was outside that comparison

Coverage by year (original source audit) · Geography exceptions (original source audit) · Validation totals (original source audit)

## Historical mortality study recovery

The 2000–2019 extract (original source audit) comes from the archived mortality_pm25_demographics.fst matching the original checksum (original source audit). It contains only county identifiers, year and the three historical measures. They reproduce the 53,479 shared mortality study county-years within rounding tolerance. The extract also contains all 58 California counties in every year. Six Virginia cities and five years of Oglala Lakota County account for the remaining 119 keys.

The historical fields retain their original year labels and transformations. Exact underlying survey windows and the higher education definition could not be confirmed from that file. Use the historical series for continuity checks. The linked asthma files use the independently defined Census measures above. The original study data and mortality sample are unchanged.
