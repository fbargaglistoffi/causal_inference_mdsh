# Behavioral incentives and smoking cessation — CARES

Does offering a commitment savings account increase the chance of a documented pass on the 12-month smoking test?

[Compare groups](https://fbargaglistoffi.github.io/causal_inference_mdsh/study-intervals.html?track=7)

## Data

[Research CSV](research.csv.gz) · [No-code CSV](no_code.csv) · [Validation and provenance](validation.json)

| Sample | Participants | Scope |
| --- | ---: | --- |
| Research | 2,000 | All three waves and four arms. Both CARES variants together account for 781 participants, cue cards for 603 and control for 616 |
| Wave 3 eligible | 1,046 | Ampayon, excluding cue cards. All 515 CARES offers included deposit collection. The other 531 participants were controls |
| No-code | 1,043 | 513 CARES and 530 controls after excluding 3 people with missing baseline measurements |

In the [Causal Inference app](https://causalapp.streamlit.app/), compare `verified_abstinence_12m` by `cares_offer`.
A missing test counts as **no documented pass**. It does not establish smoking status.

| Field | Meaning |
| --- | --- |
| `unit_id` | Synthetic row label |
| `cares_offer` | 1 = assigned offer, 0 = original control, blank = cue cards. Source fields are `treatment`, `cues`, `control` |
| `verified_abstinence_12m` | 1 = documented pass on the 12-month urine test, 0 = otherwise, including non-testers. Matches the authors’ first coding (`passedtest_a1`) |
| `female`, `age`, `cigarettes_per_day` | Baseline female indicator, age in years and cigarettes per day (`female`, `age`, `perday`) |
| `tried_quit_past_year`, `wants_to_quit` | At baseline, tried to quit in the past 12 months and wanted to quit someday (`tried_quit`, `want_quit`) |
| `assignment_arm`, `assignment_arm_detail` | Research only. Three analytic groups and four original arms (CARES with or without collection, cue cards, control) |
| `marketing_wave` | 1 = Butuan phase 1, 2 = Butuan phase 2, 3 = Ampayon |
| `allocation_cluster` | Synthetic label preserving assignment groups for variance estimation |
| `urine_test_pass_12m` | Observed 12-month result. 1 = pass, 0 = fail, blank = missing (839 overall) |
| `found_12m`, `took_urine_test_12m` | Found and tested at 12 months, with original missingness retained |
| `cares_takeup` | Research only. Uptake after assignment. Exclude from baseline adjustment |

## Study design

1. Compare the randomized offer with original control by intention to treat. Uptake was voluntary. Conditioning on it can bias the total effect. Estimating mediation requires additional assumptions.
2. Check baseline balance and test participation by arm. The endpoint includes follow-up participation. Restricting to tested participants can introduce selection bias. Inference about actual abstinence requires assumptions about missing tests.
3. Wave 3 has one person per original allocation cluster and a narrower target population. Assignment probabilities changed across waves. For the full trial, Table 5, column 1 includes wave and cue-card indicators and clusters standard errors by allocation group. Columns 3–6 also use sampling weights. Use the research file for those models.

For subgroup comparisons, consider baseline smoking intensity or desire to quit and report uncertainty.
Would the findings transfer to other countries or delivery models?

## Readings

- Giné, Karlan and Zinman (2010). [Put Your Money Where Your Butt Is: A Commitment Contract for Smoking Cessation](https://doi.org/10.1257/app.2.4.213). *American Economic Journal: Applied Economics*, 2(4), 213–235. See the trial design and Tables 1, 2 and 5.
- [J-PAL study overview](https://www.povertyactionlab.org/evaluation/cares-commitment-savings-smoking-cessation-philippines).

## Sources and use

Cite the study and Xavier Giné, Dean Karlan and Jonathan Zinman (2014).
[Put Your Money Where your Butt Is: A Commitment Contract for Smoking Cessation](https://doi.org/10.7910/DVN/28273).
Harvard Dataverse V2.3, [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
[Journal replication archive at openICPSR](https://doi.org/10.3886/E113767V1).

The [rebuild script](../scripts/build_trial_projects.py) extracts selected documented variables from `cares1yr_preanalysis.dta` in the [original replication ZIP](https://dataverse.harvard.edu/file.xhtml?persistentId=doi:10.7910/DVN/28273/W0IJ5Z&version=2.3).
The authors used this file for Tables 1–5. Validation reproduces assignment counts, test missingness and wave-3 Table 2 outcome proportions.
Participant and cluster identifiers are synthetic. Do not attempt reidentification.

[Check your estimates](../results.md) · [Reproduce the comparisons in R](../check_results.R)
