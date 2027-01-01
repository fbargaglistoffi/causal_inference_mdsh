# Air pollution and mortality at ages 65+

Should a public health department prioritize counties with higher long-term PM₂.₅ exposure for pollution reduction?

[Classroom CSV](no_code.csv) · [2009 check](check.csv) · [Research data](research.csv.gz) · [Regression intervals](https://fbargaglistoffi.github.io/causal_inference_mdsh/study-intervals.html?track=1)

## Compare counties

| Period | Measure |
| --- | --- |
| 2006–2009 | Earlier mortality, county characteristics and weather |
| 2010–2012 | Mean total PM₂.₅ above 9 µg/m³ (1,334 counties) versus at or below 9 (1,606) |
| 2013–2015 | Mean annual age-adjusted deaths from all causes per 1,000 residents aged 65+ |

In the [app](https://causalapp.streamlit.app/), select `pm25_mean_gt9` and `mortality65_per_1000`. Each county gets equal weight. Check where both exposure groups are represented.

**Was there already a gap?** Repeat your analysis with the 2009 check and the same adjustment set. The check uses mortality measured before 2010. Consider earlier pollution and other persistent county differences when interpreting the comparison.

For regression, use the interval tool above with your chosen covariates. It accounts for clustering within states. The last two rows compare the same 2,934 counties in both periods.

<details>
<summary>Variables and sample</summary>

- `pm25_mean_2010_12` averages three [modeled county means](../panels/docs/discoverHTE_inputs.md). The cutoff uses the [EPA annual level](https://www.epa.gov/criteria-air-pollutants/naaqs-table) as a benchmark. These historical estimates cannot establish regulatory attainment or a safe exposure level.
- `baseline_mortality65_per_1000` averages 2006–2008 rates. `check_mortality65_2009_per_1000` is reserved for the earlier outcome check. `prior_pm25_2006_08` is available in the research file.
- [Income, poverty, education and weather](../README.md#county-covariates) end in 2009. `metro_2006` indicates a metropolitan county. Region indicators use the Northeast as reference.
- Of 3,108 counties, one changed boundaries and 167 more lack a required value. The classroom file has 2,940 counties. Six lack a 2009 rate, leaving 2,934 for the check. The research file retains missing values. County comparisons cannot establish individual risk.

</details>

## Reading and data

[Di et al. (2017), *Air Pollution and Mortality in the Medicare Population*](https://doi.org/10.1056/NEJMoa1702747) · [Source notes and use restrictions](sources/) · [Validation](validation.json)

Use these aggregate rates only for health statistical reporting and analysis. Follow [CDC WONDER restrictions](https://wonder.cdc.gov/datause.html).

[Check your estimates](../results.md) · [Reproduce the comparisons in R](../check_results.R)
