# Personalized medicine — SUPPORT right-heart catheterization

**Decision context:** A clinical evidence team needs to evaluate historical evidence about right-heart catheterization (RHC) for critically ill adults, including which patient groups may benefit or be harmed. The project is a methodological exercise on observational treatment selection and heterogeneity, not clinical guidance for contemporary patients.

## Literature starting points

- Connors et al. (1996), [The effectiveness of right heart catheterization in the initial care of critically ill patients](https://doi.org/10.1001/jama.276.11.889). Read the eligibility criteria, treatment timing, observational design and analysis.
- [SUPPORT RHC dataset and variable documentation](https://hbiostat.org/data/repo/rhc). Compare the source's treatment and time-zero definition with your proposed estimand.
- Find at least three additional studies on RHC, confounding by indication or heterogeneous treatment effects. Look especially for randomized evidence and discuss transportability to present-day care.

## Data

- [Research CSV](research.csv.gz): all 5,735 patients from the publicly released RHC subset of SUPPORT, with a selected set of variables. This is not the generic 9,105-row SUPPORT2 prognostic dataset.
- [No-code CSV](no_code.csv): prespecified older-adult example (recorded age ≥65), 2,737 participants, 990 treated and 1,747 controls; 1,010 observed 30-day deaths. The clinical population restriction avoids the app's automatic >5,000-row subsampling and defines a different target from the full cohort.
- [Validation and provenance](validation.json).

| Field | Definition |
| --- | --- |
| `rhc_day1` | 1 if RHC was received on first qualifying study day; 0 if not |
| `death_30d` | 1 if death by 30 days, 0 otherwise |
| `age`, `male` | Age in years; original recorded male sex indicator |
| `cardiohx`, `chfhx`, `dementhx`, `chrpulhx` | Recorded history of cardiovascular disease, heart failure, dementia and chronic pulmonary disease |
| `renalhx`, `liverhx`, `malighx` | Recorded history of renal disease, liver disease and malignancy |
| `dx_*` | Indicators for initial disease categories, with acute respiratory failure as reference. In the example file the rare cancer categories and multisystem organ failure with malignancy are combined as `dx_malignancy_related`; disaggregated categories remain in research file |
| `cat1`, `cat2`, `edu` | Primary and secondary disease category and years of education; research file only |
| `aps1`, `scoma1`, `meanbp1` | Day-1 physiology score, coma score and mean blood pressure; timing relative to RHC must be reviewed before use |
| `unit_id` | Synthetic row label; not an original patient ID |

The data contain no original patient identifiers or exact hospitalization dates. Source variables were coded without imputing values; cohort and event counts were validated against the public source. The example covariate list deliberately omits day-1 severity measures because their temporal ordering relative to treatment requires investigation. Omitting severity may leave substantial confounding by indication.

## Develop the study

1. Specify eligibility, treatment strategies, time zero, outcome and 30-day estimand. Is the effect among older adults, all eligible critically ill patients, or a particular disease group? Consider defining a target trial.
2. Develop a DAG including disease severity, indication, comorbidity and clinical practice. Assess unconfoundedness, consistency and positivity. Explicitly consider measurement timing and immortal-time or selection bias.
3. For the [Causal Inference app](https://causalapp.streamlit.app/), choose `rhc_day1` and `death_30d`. Choose a DAG-motivated adjustment set. Investigate overlap (rare disease groups are a concern), compare crude and adjusted estimates, and prespecify one clinically meaningful baseline modifier.
4. Do not claim that estimated individual effects are directly observed or that estimated subgroup effects provide individualized treatment recommendations. The older-adult restriction, historical treatment practices, residual confounding and uncertainty all matter.
5. Produce a manuscript or clinical evidence appraisal/decision report; explain what randomized or contemporary evidence would be necessary to change practice.

## Attribution

SUPPORT Investigators and Connors et al.; [HBiostat public research dataset and documentation](https://hbiostat.org/data/repo/rhc). The source is the instructor's existing publicly hosted [Causal Inference app RHC extract](https://github.com/fbargaglistoffi/causal_app/blob/69f6e80d106f5b992652a3ef0cb2f470cd21ddbc/data/rhc.csv) at a verified Git blob revision. The teaching extract does not copy the original record identifiers or date columns. Use only for research and education; do not attempt reidentification.
