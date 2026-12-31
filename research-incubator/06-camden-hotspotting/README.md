# Targeting healthcare interventions — Camden hotspotting

**Decision context:** A health system has limited capacity for intensive care coordination. Can trial evidence help decide whether to offer the program, and whether it benefits some eligible patients more than others? This is a methodological evaluation of a historical trial, not advice for individual patients.

## Literature starting points

- Finkelstein, Zhou, Taubman and Doyle (2020), [Health Care Hotspotting — A Randomized, Controlled Trial](https://doi.org/10.1056/NEJMsa1906848).
- Finkelstein et al. (2024), [The Camden Coalition Care Management Program Improved Intermediate Care Coordination](https://doi.org/10.1377/hlthaff.2023.01151).
- [Original public-use replication data, Harvard Dataverse, version 2.0](https://doi.org/10.7910/DVN/ZJVVQZ).
- Find at least three related studies. Compare eligibility, assignment, outcomes, follow-up and transportability.

## Data

- [Research CSV](research.csv.gz): 782 participants in the published primary-endpoint analysis (393 assigned to the intervention, 389 assigned to usual care). The trial randomized 800 people; the distributed replication file is the 782-person analysis sample, not a reconstruction of the other 18 records.
- [No-code CSV](no_code.csv): the same 782 participants, with the binary assigned treatment, primary endpoint and selected baseline covariates. The current file has no missing values in these columns.
- [Validation and provenance](validation.json). The original file is [analysis_claims.dta](https://dataverse.harvard.edu/file.xhtml?fileId=6319548&version=2.0), not restricted underlying claims. The extracted primary endpoint reproduces the published Table 4 proportions (240/389 controls and 245/393 treatment participants).
- [Rebuild script](../scripts/build_trial_projects.py). Original file hashes are in the validation record.

| Field | Definition / source |
| --- | --- |
| `unit_id` | Synthetic row label, not the original patient ID |
| `hotspotting_offer` | 1 = randomized assignment to the care-transition program; 0 = usual care (`Itreatment`) |
| `readmission_180d` | 1 = at least one inpatient readmission within 180 days of index discharge; 0 = none (`Ipost_ie_admit_180_IP_100` divided by 100) |
| `male` | Recorded male indicator (`Imale_100` divided by 100) |
| `age_45_64`, `age_65_plus` | Age at index event, 45–64 and ≥65; ≤44 is reference (`Iagebucket4564_100`, `Iagebucket65_100`) |
| `prior_admissions_0_180d`, `prior_admissions_181_365d` | Admissions in the indicated periods before the index admission |
| `has_primary_care_provider` | Primary care provider reported before enrollment |
| `usual_care_ed_or_urgent` | ED or urgent care reported as usual source of care in baseline survey |
| `high_school_graduate`, `self_rated_poor_health`, `mobility_needs_help` | Baseline survey indicators for high school graduation, poor self-rated health and need for help with mobility/being confined to bed |
| `medicaid_at_index`, `index_asthma`, `index_heart_failure`, `index_diabetes`, `index_copd_emphysema` | Payer and recorded diagnoses during index admission (research file only; review timing relative to assignment before adjustment) |
| `readmission_30d`, `readmission_90d`, `readmission_365d` | Alternative binary readmission windows; 365-day outcome is missing for 89 participants outside that analysis sample |
| `readmission_count_180d`, `multiple_readmissions_180d`, `hospital_days_180d` | Secondary 180-day outcomes (research file only); not adjustment variables |

Source 0/100 indicators were converted to 0/1 and original missingness indicators were respected. Direct source record IDs, exact dates and detailed claims were not distributed.

## Develop the study

1. Define eligibility, assignment, time zero, follow-up, and the intention-to-treat (ITT) contrast. Distinguish the 800 randomized from the 782 analyzed and consider the implications.
2. Draw a DAG with randomized assignment, program participation, care coordination, baseline prognosis, and readmission. Discuss adherence, attrition, interference and regression to the mean.
3. Open the [Causal Inference app](https://causalapp.streamlit.app/) with the no-code CSV. Select `hotspotting_offer` and `readmission_180d`. Explain the unadjusted randomized comparison first; explore prespecified baseline modifiers and uncertainty. Do not adjust for program participation or post-assignment outcomes.
4. A null or uncertain average effect is not proof of meaningful heterogeneity. Discuss uncertainty, replication, costs and the evidence needed for a targeting decision.

## Attribution

Finkelstein, Amy; Zhou, Annetta; Taubman, Sarah; Doyle, Joseph, 2020, “Replication Data for: Health Care Hotspotting — A Randomized, Controlled Trial”, Harvard Dataverse V2, [doi:10.7910/DVN/ZJVVQZ](https://doi.org/10.7910/DVN/ZJVVQZ), [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Use the published citation and do not attempt reidentification.
