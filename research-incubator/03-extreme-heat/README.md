# Extreme heat and mortality in Chicago

Chicago is planning heat-response outreach. How did mortality on the day after extreme heat compare with mortality after other warm-season days?

[Classroom CSV](no_code.csv) · [July 1995 check](check.csv) · [Research data](research.csv.gz) · [Regression intervals](https://fbargaglistoffi.github.io/causal_inference_mdsh/study-intervals.html?track=3)

## Compare days

Each row represents one Chicago day in May–September, 1987–2000. Compare the citywide number of deaths the following day.

| In the [app](https://causalapp.streamlit.app/) | Definition |
| --- | --- |
| `heat_gt_p95` | Daily mean temperature above the pooled 95th percentile (about 27.76 °C, 108 days) versus at or below it (2,034 days) |
| `deaths_next_day` | Nonaccidental deaths across Chicago on the next calendar day |
| Adjustment variables | Same-day dew point, weekday of the outcome and a separate indicator for each month within each year, with reference categories omitted |

Use **linear regression** with all three adjustment groups. Only 28 of the 70 months contain both types of day, which limits matching. Use [regression intervals](https://fbargaglistoffi.github.io/causal_inference_mdsh/study-intervals.html?track=3) to account for correlation between nearby days.

**How much does the [July 1995 heat wave](https://doi.org/10.1056/NEJM199607113350203) influence the comparison?** The second file keeps the cutoff fixed and excludes pairs with either day in July 1995. Compare the two estimates and their uncertainty.

Heat often lasts several days. This association cannot isolate a single day’s effect or tell us how many deaths outreach would prevent.

<details>
<summary>Variables and timing</summary>

- `unit_id` gives the exposure date. For September 30, the outcome comes from October 1.
- `weekday_1`–`weekday_6` represent Monday through Saturday, with Sunday as the reference. The `ym_` columns represent exposure months, with May 1987 as the reference. The check omits `ym_1995_07`.
- The research file contains all 5,114 days. It includes mean temperature (`temp_c`), dew point in source units (`dew_point`), nonaccidental deaths (`deaths`), and cardiovascular and respiratory deaths (`cvd`, `resp`). These counts refer to the exposure date. The last date has no observed next day.
- `in_season` flags May–September. Only those dates receive a heat indicator. `july_1995_window` flags June 30 through July 31, 1995.

</details>

<details>
<summary>Source and reproducibility</summary>

The [daily extract](sources/chicago_daily.csv) comes from the National Morbidity, Mortality, and Air Pollution Study (NMMAPS), distributed as [chicagoNMMAPS](https://rdrr.io/cran/dlnm/man/chicagoNMMAPS.html) in Gasparrini and Armstrong’s [dlnm 2.4.10](https://doi.org/10.32614/CRAN.package.dlnm). The source is GPL-2 or later. The course extract and derived files are distributed under [GPL-3](UPSTREAM_LICENSE.txt).

To rebuild from the bundled extract, run the following from the repository root with Python, pandas and NumPy.

```sh
python3 research-incubator/scripts/build_county_projects.py --tracks 03-extreme-heat
python3 research-incubator/scripts/validate_projects.py
```

The [optional R script](../scripts/prepare_heat.R) recreates the extract from the [pinned source](https://github.com/cran/dlnm/blob/81ea8e8cc73d01bb43e0c5e4318348f15b0bdc01/data/chicagoNMMAPS.rda) and verifies its checksum. The [Python script](../scripts/build_heat.py) pairs dates before filtering and computes the percentile by linear interpolation (R type 7). See [file checksums and counts](validation.json).

</details>

[Check your estimates](../results.md) · [Reproduce the comparisons in R](../check_results.R)
