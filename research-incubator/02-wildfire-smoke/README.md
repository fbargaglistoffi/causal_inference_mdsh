# Wildfire smoke and respiratory care

How much additional respiratory care should San Francisco plan for during smoky periods?

[Classroom CSV](no_code.csv) · [Camp Fire check](check.csv) · [Research data](research.csv.gz) · [Regression intervals](https://fbargaglistoffi.github.io/causal_inference_mdsh/study-intervals.html?track=2)

## Compare days

Each row represents one San Francisco County day in July–November, 2011–2018.

| In the [app](https://causalapp.streamlit.app/) | Definition |
| --- | --- |
| `smoke_8d_ge_0_5` | Mean wildfire PM₂.₅ on that day and the previous seven days, at least 0.5 µg/m³ (308 days) versus below 0.5 (916 days) |
| `respiratory_encounters` | Daily count of unscheduled respiratory care encounters, including emergency visits and inpatient admissions |
| Adjustment variables | Year, month, weekday, mean temperature and relative humidity |

The 0.5 µg/m³ cutoff defines a classroom comparison. Some same-day exposure can occur after a visit. Consider what a comparison based only on earlier days would measure.

**Does one event drive the estimate?** Repeat your analysis with the Camp Fire check. It removes all 19 days whose exposure window includes any part of November 9–20, 2018.

For regression, use the interval tool above with the same adjustment set. Nearby days share smoke exposure. Treating these days as independent can understate uncertainty.

<details>
<summary>Variables and timing</summary>

- The [research file](research.csv.gz) contains all 2,922 consecutive dates. The classroom file includes 1,224 days and the check includes 1,205. Rolling averages use all calendar days before the seasonal restriction. The first seven dates lack a full window.
- `PM25_smk`, `PM25_nonsmk` and `PM25_total` are daily wildfire, other and total PM₂.₅ in µg/m³. `smoke_8d` defines the exposure group. Avoid adjusting for the exposure itself.
- `temp_8d_c` and `humidity_8d_pct` average temperature (°C) and relative humidity (%) over the same eight days. Explain whether weather during the window belongs in your adjustment set.
- Calendar indicators use 2011, July and Monday as references. `weekday` runs from Monday (1) to Sunday (7). The original `dow` uses Sunday (1). `camp_fire_window` flags windows overlapping the workshop event dates.
- Check for higher and lower exposure days within each month and year. Several consecutive high days may come from a single smoke episode.

</details>

## Reading and data

[Dey et al. (2025), *Two-stage interrupted time series analysis with machine learning*](https://doi.org/10.1093/aje/kwaf147) · [Source CSV](sources/data_case_study_11to18.csv) · [Validation](validation.json)

Adapted December 31, 2026 from Tarik Benmarhnia and Yiqun Ma’s [ISEE workshop](https://github.com/benmarhnia-lab/ISEE_ITS_workshop/tree/db2100bd8b10704caffbc651a47f5fa4f84d592b). The [course builder](../scripts/build_air_smoke.py) adds rolling measures, calendar indicators and sample restrictions. The source and adapted data retain the [GNU GPL v3 license](UPSTREAM_LICENSE.txt).

[Check your estimates](../results.md) · [Reproduce the comparisons in R](../check_results.R)
