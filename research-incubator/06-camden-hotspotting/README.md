# Targeting healthcare interventions — Camden hotspotting

Did offering intensive care coordination reduce 180-day readmissions? What evidence would justify targeting the offer?

[Compare groups](https://fbargaglistoffi.github.io/causal_inference_mdsh/study-intervals.html?track=6)

## Data

[Research CSV](research.csv.gz) · [No-code CSV](no_code.csv) · [Validation and provenance](validation.json)

The trial randomized 800 people. Both files contain the 782 participants in the published primary analysis.
The investigators could not link the index discharge for 6 of 399 assigned to the offer and 12 of 401 assigned to usual care.
The no-code file has complete data for assignment, the primary outcome and selected baseline variables.

| Assignment | Participants | Readmitted within 180 days of index discharge |
| --- | ---: | ---: |
| Program offer | 393 | 245/393 |
| Usual care | 389 | 240/389 |

These proportions reproduce Table 4. In the [Causal Inference app](https://causalapp.streamlit.app/), compare `readmission_180d` by `hotspotting_offer`.

| Field | Meaning |
| --- | --- |
| `unit_id` | Synthetic row label |
| `hotspotting_offer` | Random assignment (`Itreatment`). 1 = program offer, 0 = usual care |
| `readmission_180d` | 1 = any inpatient readmission within 180 days of discharge, 0 = none (`Ipost_ie_admit_180_IP_100` divided by 100) |
| `male` | Recorded male indicator (`Imale_100` divided by 100) |
| `age_45_64`, `age_65_plus` | Age at index event in years. 45–64 and ≥65, reference ≤44 (`Iagebucket4564_100`, `Iagebucket65_100`) |
| `prior_admissions_0_180d`, `prior_admissions_181_365d` | Admission counts 0–180 and 181–365 days before index admission |
| `has_primary_care_provider`, `usual_care_ed_or_urgent` | Reported primary care provider before enrollment and usual use of emergency or urgent care at baseline |
| `high_school_graduate`, `self_rated_poor_health`, `mobility_needs_help` | Baseline survey indicators for high school graduation, poor self-rated health and needing mobility help or being confined to bed |
| `medicaid_at_index`, `index_asthma`, `index_heart_failure`, `index_diabetes`, `index_copd_emphysema` | Research only. Payer and diagnoses at index admission. Verify timing before adjustment |
| `readmission_30d`, `readmission_90d`, `readmission_365d` | Other binary readmission windows. The 365-day analysis excludes 89 participants whose outcomes are missing |
| `readmission_count_180d`, `multiple_readmissions_180d`, `hospital_days_180d` | Research only. Secondary 180-day outcomes. Exclude from adjustment |

## Study design

1. Start with the unadjusted intention-to-treat comparison by offer. Check eligibility, time zero and how excluding 18 people could affect the estimate.
2. Map baseline prognosis, assignment, participation, coordination and readmission. Consider adherence, attrition, spillovers and regression to the mean. Keep participation and post-assignment outcomes out of the adjustment set.
3. An uncertain average effect cannot establish subgroup differences. For a targeting decision, weigh prespecified baseline modifiers, uncertainty, replication, costs and whether the historical findings apply today.

## Readings

- Finkelstein, Zhou, Taubman and Doyle (2020). [Health Care Hotspotting — A Randomized, Controlled Trial](https://doi.org/10.1056/NEJMsa1906848).
- Finkelstein et al. (2024). [The Camden Coalition Care Management Program Improved Intermediate Care Coordination](https://doi.org/10.1377/hlthaff.2023.01151).

## Sources and use

Cite Amy Finkelstein, Annetta Zhou, Sarah Taubman and Joseph Doyle (2020).
[Replication Data for: Health Care Hotspotting — A Randomized, Controlled Trial](https://doi.org/10.7910/DVN/ZJVVQZ).
Harvard Dataverse V2.0, [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).

The [rebuild script](../scripts/build_trial_projects.py) uses public [analysis_claims.dta](https://dataverse.harvard.edu/file.xhtml?fileId=6319548&version=2.0).
It converts 0/100 indicators to 0/1 and preserves source missingness.
The validation record includes source file hashes.
The files omit original IDs, exact dates and restricted claim details.
Do not attempt reidentification. This historical trial exercise provides no individual clinical guidance.

[Check your estimates](../results.md) · [Reproduce the comparisons in R](../check_results.R)
