# Annual birth outcomes and maternal characteristics

*Source-method snapshot for M235. The distributed course panels are the files in [the panel index](../README.md). References to original source audits describe the upstream build; those raw archives and rebuild scripts are not required or distributed.*

[Linked table](../data/processed/births_annual_pm25.csv.gz) · Source rows (original source audit) · [Coverage by year](../reports/births_annual_coverage.csv) · Excluded counties (original source audit) · Provenance and checks (original source audit)

## Population and timing

The file follows 574 named counties in 2016–2024. Each row represents births to residents of one county in one birth year. All 5,166 rows have preterm birth and low birthweight percentages, the three PM₂.₅ lags and all three Census socioeconomic measures. Smaller counties pooled under unidentified areas are absent. Anchorage, Hawaii, Honolulu and Maui are outside GL03. Treat this as a large-county sample.

The underlying source is [NCHS CDC WONDER expanded natality](https://wonder.cdc.gov/natality-expanded-current.html). Direct access was unavailable during the build. The extract uses the observed annual series in Karan Tejpal’s [perinatal-ews county results](https://github.com/karantejpal12/perinatal-ews/tree/b0210066d1ed2cf91348e919f89a7d50f1f36c74/results/2024), with [indicator definitions](https://github.com/karantejpal12/perinatal-ews/blob/b0210066d1ed2cf91348e919f89a7d50f1f36c74/docs/indicators.md), [attribution](../../04-maternal-health/UPSTREAM_LICENSE.txt) and the precise revision recorded. No predictions, synthetic examples or smoothed estimates enter the file.

Use for statistical research only. Follow the [CDC WONDER restrictions](https://wonder.cdc.gov/datause.html). Never try to identify people or establishments or disclose small cells. The extraction skips missing and suppressed pairs. It also withholds estimates if the rounding interval could include a numerator below ten. Do not reconstruct counts from rounded rates.

## Variables

Each field below has a `_pct` suffix for the observed percentage and a `_denom` suffix for births with known status for that measure. Denominators can differ within a row. The public explorer rounds proportions to four decimals, so the percentages have 0.01 percentage-point precision. The download step verified 2024 denominators and rounded rates against the secondary source’s separate published counts for all 578 named counties for both main outcomes. These checks validate extraction, not independent replication from birth certificates.

| Field stem | What it measures |
| --- | --- |
| `preterm_birth` | Birth before 37 completed weeks, obstetric estimate |
| `low_birth_weight` | Birth weight under 2,500 grams |
| `late_no_prenatal_care` | Care began in month seven or later, or no care |
| `no_first_trimester_care` | Care did not begin in months one through three |
| `gestational_hypertension`, `gestational_diabetes` | Conditions recorded during this pregnancy |
| `prepregnancy_obesity`, `prepregnancy_overweight_obesity` | Maternal BMI at least 30 or at least 25 before pregnancy |
| `smoking_during_pregnancy` | Any cigarette smoking during pregnancy |
| `ntsv_cesarean` | Cesarean delivery among nulliparous, term, singleton, vertex births |

The maternal variables for the outcome year describe that year's birth cohort. They are not default baseline confounders. The three `prior_` measures of BMI categories and smoking describe different births in the same county three years earlier, available from outcome year 2019. The source does not provide mean maternal age or continuous BMI.

Annual PM₂.₅ represents county calendar-year conditions. Birth-year exposure can extend past delivery. Previous-year exposure may partly precede conception. Neither defines an individual gestational exposure. Keep this annual analysis separate from pooled multi-year estimates.

