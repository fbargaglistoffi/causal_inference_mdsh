# Primary care and preventable hospital stays

Would expanding primary care help counties with higher hospitalization rates? First check whether the gap was already visible in 2015.

[Compare rates](https://fbargaglistoffi.github.io/causal_inference_mdsh/study-intervals.html?track=5) · [Classroom CSV](no_code.csv) · [Research data](research.csv.gz) · [File version](validation.json)

## Compare the same counties in both years

Group **3,059 counties** by the number of primary-care physicians per 100,000 residents in 2016. The cutoff is a classroom choice and carries no official shortage designation.

| Measure | Definition |
| --- | --- |
| Physician supply | Fewer than 60 (2,023 counties) versus at least 60 (1,036 counties) |
| Hospital stays | Age-adjusted discharges for ambulatory-care-sensitive conditions per 100,000 eligible fee-for-service Medicare enrollees |
| Timing | Compare 2015 and 2019 rates using the same 2016 groups |

1. Compare the unadjusted gaps. Physician supply may already have differed in 2015.
2. For 2019, adjust for nine county characteristics, then add the 2015 stay rate. What changes when you also compare counties within states?
3. Repeat without the 168 counties reporting zero physicians. How much does their inclusion matter?

The calculator weights counties equally and clusters uncertainty by state. Consider differences in health needs, travel across county lines and appointment availability before drawing conclusions about adding physicians.

<details>
<summary>Classroom app and units</summary>

In the [Causal Inference app](https://causalapp.streamlit.app/), use linear regression with `primary_care_lt60` and `preventable_stays_per_100k`. The nine [baseline measures](../README.md#county-covariates) cover income, poverty, education, age, smoking, race and ethnicity, insurance and unemployment through 2015.

Select all ten covariates to include the earlier stay rate. The app input `preventable_stays_2015_per_1000` uses **per 1,000** for numerical stability. The research file and calculator report both years **per 100,000**. The app clusters regression intervals by state. Use the calculator to check the model with state indicators.

</details>

<details>
<summary>Which counties are included?</summary>

The research file covers 3,108 counties. The [2016 count extract](sources/physician_zeros_2016.csv) identifies 199 counties where the source explicitly records zero physicians and a positive population. Their residents-per-physician ratio is blank. Of these, 168 have all required data.

The classroom file excludes 10 counties without usable counts and populations, 38 more without a 2019 rate, and one more with incomplete baseline measures. Unavailable densities stay blank. The [preparation script](../scripts/prepare_access.py) checks the [2025 trends download](https://www.countyhealthrankings.org/sites/default/files/media/document/chr_trends_csv_2025.csv) before extracting documented zeros.

</details>

<details>
<summary>Optional R programming</summary>

[Download the R example](https://raw.githubusercontent.com/fbargaglistoffi/causal_inference_mdsh/main/research-incubator/05-healthcare-access/access.R) to reproduce the comparisons and plot 95% intervals. Install `sandwich` once if needed. Set `include_zero` to `FALSE` to repeat the sensitivity check.

</details>

## Sources and reading

- UW Population Health Institute, County Health Rankings & Roadmaps. [Primary care physicians](https://www.countyhealthrankings.org/health-data/community-conditions/health-infrastructure/clinical-care/primary-care-physicians) and [preventable hospital stays](https://www.countyhealthrankings.org/health-data/community-conditions/health-infrastructure/clinical-care/preventable-hospital-stays).
- [Trends guide, pp. 8 and 10](https://www.countyhealthrankings.org/sites/default/files/media/document/Trends%20documentation%202025.pdf). The count covers practicing nonfederal primary-care MDs and DOs under 75 (HRSA Area Health Resources Files and AMA). Hospital rates come from CMS Mapping Medicare Disparities.
- [County measures and periods](../panels/docs/county_health_rankings.md) · [Census SAIPE and ACS](../panels/docs/socioeconomic.md) · [Educational and nonprofit research terms](https://www.countyhealthrankings.org/terms-use)

[Check your estimates](../results.md) · [Reproduce the comparisons in R](../check_results.R)
