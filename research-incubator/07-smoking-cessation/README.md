# Behavioral incentives and smoking cessation — CARES

**Decision context:** A health service is considering whether to offer a voluntary commitment savings product to support smoking cessation. Assess the evidence for an offer, not the effect of self-selected uptake.

## Literature starting points

- Giné, X., Karlan, D., and Zinman, J. (2010). [Put Your Money Where Your Butt Is: A Commitment Contract for Smoking Cessation](https://doi.org/10.1257/app.2.4.213). *American Economic Journal: Applied Economics*, 2(4), 213–235. Read the trial design and Tables 1, 2 and 5.
- [Public Harvard Dataverse replication data, version 2.3](https://doi.org/10.7910/DVN/28273).
- [Journal replication archive, openICPSR](https://doi.org/10.3886/E113767V1).
- [J-PAL study overview](https://www.povertyactionlab.org/evaluation/cares-commitment-savings-smoking-cessation-philippines).

## Data

- [Research CSV](research.csv.gz): 2,000 participants, including both CARES offer variants (781), cue cards (603) and control (616). Preserves all three recruitment waves, observed urine-test results and missingness, and selected baseline variables. The original four assignment arms are retained.
- [No-code CSV](no_code.csv): wave 3 (Ampayon) CARES offer vs control, excluding cue cards. All wave-3 CARES offers included deposit collection. Of 1,046 eligible participants (515 CARES, 531 control), 3 lack selected baseline measurements; the complete-case file has 1,043 (513 CARES, 530 control). This is a different, narrower target than the full trial. Wave 3 has one participant per original allocation cluster. The paper's Table 2 similarly shows wave-3 comparisons because allocation probabilities differed across waves.
- [Validation and provenance](validation.json), [rebuild script](../scripts/build_trial_projects.py). The source is the [complete original replication ZIP](https://dataverse.harvard.edu/file.xhtml?persistentId=doi:10.7910/DVN/28273/W0IJ5Z&version=2.3), specifically `cares1yr_preanalysis.dta` used by the authors for Tables 1–5. Original assignment counts, test missingness and the published wave-3 Table 2 outcome proportions are reproduced.

| Field | Definition / source |
| --- | --- |
| `unit_id` | Synthetic row label, not an original participant ID |
| `cares_offer` | 1 = assigned CARES offer; 0 = assigned original control; blank for cue-card participants (`treatment`, `cues`, `control`) |
| `verified_abstinence_12m` | 1 = documented passage of 12-month urine test; 0 = no documented passage, including non-testers. This matches the original authors' first outcome coding (`passedtest_a1` in the replication script); it does **not** establish that non-testers were smoking |
| `female`, `age`, `cigarettes_per_day` | Recorded baseline female indicator, age in years, sticks smoked per day (`female`, `age`, `perday`) |
| `tried_quit_past_year`, `wants_to_quit` | Baseline indicator for having tried to quit in past 12 months, and wanting to quit sometime in life (`tried_quit`, `want_quit`) |
| `assignment_arm`, `assignment_arm_detail` | Research-only labels for three analytic groups and four original assignment groups (CARES with collection, CARES without collection, cue cards, control) |
| `marketing_wave` | 1 = Butuan phase 1; 2 = Butuan phase 2; 3 = Ampayon |
| `allocation_cluster` | Synthetic label preserving grouping for variance estimation if using all waves; not the source cluster ID |
| `urine_test_pass_12m` | Observed 12-month test result (1 pass, 0 fail, blank when result missing); 839 missing overall |
| `found_12m`, `took_urine_test_12m` | Whether found and whether tested at 12-month follow-up; original missingness retained |
| `cares_takeup` | Post-assignment indicator for taking up CARES; research-only, not a baseline adjustment variable |

The no-code primary outcome is **documented test passage**, a composite that incorporates follow-up participation. An effect on actual long-term smoking behavior requires additional missing-outcome assumptions. Do not silently equate unobserved results with known smoking status. Full-trial analyses must account for different assignment probabilities across waves and grouped assignment where applicable; the app assumes independent units and does not implement design-specific weights or clustered inference.

## Develop the study

1. Specify the intention-to-treat effect of the randomized offer vs original control. Explain why receiving the product is not randomized and why conditioning on receipt could bias the total effect.
2. Draw the DAG and investigate baseline balance, test participation and missing results. Use the research CSV to contrast the documented-passage endpoint with observed-test-only analyses; the latter may induce selection bias.
3. Open the [Causal Inference app](https://causalapp.streamlit.app/) with the no-code CSV. Select `cares_offer` and `verified_abstinence_12m`. Choose one prespecified baseline modifier (e.g. baseline smoking intensity or desire to quit); report uncertainty.
4. Explain what would be required to interpret uptake as a mediator or to generalize to other countries, settings, and delivery models. Do not claim a direct or indirect causal effect from randomization of the offer alone.

## Attribution

Giné, Xavier; Karlan, Dean; Zinman, Jonathan, 2014, “Put Your Money Where your Butt Is: A Commitment Contract for Smoking Cessation”, Harvard Dataverse V2.3, [doi:10.7910/DVN/28273](https://doi.org/10.7910/DVN/28273), [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Only selected documented variables are distributed. Cite the original study and dataset; do not attempt reidentification.
