# Wildfire smoke and extreme heat

*Source-method snapshot for M235. The distributed course panels are the files in [the panel index](../README.md). References to original source audits describe the upstream build; those raw archives and rebuild scripts are not required or distributed.*

The [county-year exposure table](../data/processed/climate_extremes_county_year.csv.gz) contains **77,700 rows** (3,108 contiguous-US counties/county equivalents, 1999–2023), keyed by five-digit `county_fips` and integer `exposure_year`. The published smoke release covers 2006–2020 only (46,620 rows). Values outside the smoke release are missing, not zero. All three CDC heat metrics are reported in all 77,700 county-years. This is a separate exposure table: the original outcome panels and exposures are unchanged.

## Sources and definitions

**Wildfire smoke:** Childs et al. (2022), [Environmental Science & Technology](https://doi.org/10.1021/acs.est.2c02934); [Harvard Dataverse V1](https://doi.org/10.7910/DVN/DJVMTV), [source code and data instructions](https://github.com/echolab-stanford/daily-10km-smokePM). The daily county product uses population and intersection-area weights. The source provides predictions for modeled smoke days only; the accompanying 2019 county domain confirms coverage. Within that domain and release dates, omitted county-days are zero by construction. The annual mean divides the sum of daily predicted smoke PM2.5 by all calendar days (365 or 366), not by smoke days. A recorded zero prediction may still fall on a modeled smoke day. The data are modeled outdoor concentrations, not personal exposure. The original dataset and derived wildfire extract/fields are attributed to Childs et al. under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

**Extreme heat:** CDC National Environmental Public Health Tracking Network, historical temperature and heat index ([indicator and access](https://www.cdc.gov/environmental-health-tracking/php/data-research/heat-heat-related-illness.html)). Measure 423, Annual Number of Extreme Heat Days from May to September; historical population-weighted NLDAS temperature/heat index. Selected 1999–2023 from available 1979–2023. Relative thresholds use the CDC source's local climatological definition rather than a percentile recalculated from the analysis panel. Absolute thresholds use Fahrenheit. These are annual counts over May–September (maximum 153 days), not counts of consecutive multi-day heatwaves. The source API provides flags for suppression or missingness; no flagged observations occurred in the selected series.

| Field | Definition |
| --- | --- |
| wildfire_pm25_mean_ug_m3 | Annual mean daily smoke-attributable PM2.5 (µg/m³) |
| wildfire_pm25_max_daily_ug_m3 | Maximum modeled daily smoke PM2.5 (µg/m³) within calendar year |
| wildfire_modeled_smoke_days | Number of daily rows in source (including source predictions of zero) |
| wildfire_positive_days | Days with predicted smoke PM2.5 greater than zero |
| wildfire_days_ge5 | Days with predicted smoke PM2.5 at least 5 µg/m³ |
| wildfire_days_ge10 | Days with predicted smoke PM2.5 at least 10 µg/m³ |
| heat_tmax_rel95_days | Days with daily maximum temperature above the source's relative 95th-percentile threshold |
| heat_tmax_abs95f_days | Days with daily maximum temperature above the source's 95°F threshold |
| heat_index_abs100f_days | Days with daily maximum heat index above the source's 100°F threshold |

## Linkage and validation

Use the exposure year to link the exposure to the outcome year and preserve the county identifier as text. The [annual coverage report](../reports/climate_extremes_coverage.csv) includes observed/zero counts and ranges. The linkage report (original source audit) reports usable outcome and exposure pairs at lags 0, 1 and 2, and pairs with the three baseline Census socioeconomic measures; these are feasibility counts, not a recommended DAG adjustment set. Medicare ED and inpatient rates must pass the existing outcome checks. The California asthma 2015 coding transition still applies.

The [heat study](../../03-extreme-heat/) and [wildfire study](../../02-wildfire-smoke/) use separate daily series for Chicago and San Francisco, respectively. Source smoke aggregation checks confirmed unique county-days, nonnegative finite predictions and exact county domain. The smoke annual aggregate uses all calendar days. The heat API metadata records historical NLDAS measure 423.
