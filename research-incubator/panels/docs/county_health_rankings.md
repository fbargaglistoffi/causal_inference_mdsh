# County Health Rankings measures

*Source-method snapshot for M235. The distributed course panels are the files in [the panel index](../README.md). References to original source audits describe the upstream build; those raw archives and rebuild scripts are not required or distributed.*

[County Health Rankings & Roadmaps](https://www.countyhealthrankings.org/health-data/methodology-and-sources/data-documentation) at the University of Wisconsin Population Health Institute supplies two different kinds of data. The [2025 trends file](https://www.countyhealthrankings.org/sites/default/files/media/document/Trends%20documentation%202025.pdf) labels observations with their measurement years. Annual release tables combine estimates from multiple reference periods. Their publication year cannot serve as the outcome or covariate year.

## County characteristics

The [baseline file](../data/processed/county_chr_baseline.csv.gz) contains 21 candidate covariates for 3,108 counties and 13 outcome years. Use `county_fips` and `year` to join it. All percentage columns use a 0–100 scale. The choices below describe timing only. Selecting covariates for a causal analysis still requires an outcome-specific design.

| Fields | Interpretation |
| --- | --- |
| `uninsured_under65_pct`, `uninsured_adults_pct`, `uninsured_children_pct` | Residents without insurance among people under 65, adults 18–64 and children under 18 |
| `unemployment_pct`, `children_poverty_pct` | Percentage unemployed in the labor force and percentage of children in poverty |
| `primary_care_per_100k`, `dentists_per_100k` | Providers per 100,000 people calculated from the reported numerator and population when the source estimate is available |
| `under18_pct`, `age65plus_pct`, `female_pct` | Age and sex composition of the county population |
| `nh_black_pct`, `nh_white_pct`, `hispanic_pct` | Non-Hispanic Black, non-Hispanic White and Hispanic shares of the population |
| `housing_problems_pct`, `high_housing_cost_pct` | Households with a severe housing problem and households with a severe housing cost burden |
| `food_insecure_pct` | Residents with inadequate access to food |
| `smoking_pct`, `obesity_pct`, `inactive_pct`, `excess_drinking_pct`, `short_sleep_pct` | Adult smoking, obesity, physical inactivity, excessive drinking and insufficient sleep estimates. The populations, survey methods and age adjustment can change between releases |

**For an outcome in year t**, annual trends use exactly *t* − 3. For the other measures, choose the most recent period ending from *t* − 6 through *t* − 3, using the latest release to break a tie. The choice is the same for every county for that variable and year. Missing or flagged values stay missing. The [timing table](../reports/chr_baseline_timing.csv) is the lookup for start, end and release year. This retrospective design uses measurement dates. A historically available prediction model must also enforce publication dates.

For older obesity and inactivity estimates from the diabetes surveillance system, the build conservatively reserves a year on either side of the central year for pooled survey data. The period dictionary (original source audit) retains both the printed dates and the window used. A release can repeat the same measurement period. Geographic mismatches, the Bedford merger and source changes require attention. The archived trend rows (original source audit) preserve trend-break warnings. Some percentages are rounded in the published trends.

National availability (original source audit) · California availability (original source audit) · Release coverage (original source audit) · Trend coverage (original source audit)

## Which measures can I use together?

The joint coverage report (original source audit) counts rows by panel and outcome year. `matched` means a county and year linked to the baseline table. A matching row can still lack a particular measure. The three completeness columns describe data availability only.

- `complete_10` requires three insurance percentages, six demographic percentages and severe housing problems
- `complete_11` adds severe housing cost burden
- `complete_21` requires all 21 county measures. It differs from the separate 14-field example in the dataset guide

| Panel and outcome years | Rows | With 10 measures | With 11 measures |
| --- | ---: | ---: | ---: |
| California asthma, all county-years, 2016–2023 | 464 | 464 | 232 |
| California asthma, reported rates, 2016–2023 | 453 | 453 | 227 |
| Original Medicare, checked ED rates, 2016–2019 | 12,422 | 12,384 | 0 |

**The two housing measures have different time coverage.** The severe housing problems measure includes crowding, high housing costs and missing kitchen or plumbing facilities. Severe housing cost burden measures the share of households spending at least half their income on housing. Its earliest archived window is 2013–2017, so the first eligible outcome year is 2020. Requiring this field would remove all pre-2020 observations. The 2015 asthma coding transition is separate from this timing issue.

**Geographic gaps.** The 38 checked Medicare ED rows missing at least one of the ten measures in 2016–2019 comprise 32 in Connecticut, four in Bedford County, Virginia and two in Oglala Lakota County, South Dakota. The insurance trends omit the eight Connecticut counties. Some Bedford measurement windows cross its boundary change. In the 2017 release the Oglala Lakota record lacks values and another record lacks a county identifier. The build leaves that record unassigned.


## Preventable hospitalizations

The [annual trends file](../data/processed/county_chr_trends.csv.gz) includes preventable stays for ambulatory care-sensitive conditions per 100,000 fee-for-service Medicare enrollees and primary-care physician availability. See the trends documentation for eligibility, definition changes and rounding; use the measurement year for comparisons.

[Track 5](../../05-healthcare-access/) supplements the unchanged panel with [documented 2016 zero counts](../../05-healthcare-access/sources/physician_zeros_2016.csv). A county with zero physicians and a positive population has zero physicians per 100,000 residents even though its residents-per-physician ratio is undefined. Other missing counts remain missing.
