# Personalized medicine — SUPPORT right-heart catheterization

How might right-heart catheterization (RHC) on the first qualifying study day affect 30-day mortality in critically ill adults, and for whom?

## Data

[Research CSV](research.csv.gz) · [No-code CSV](no_code.csv) · [Validation and provenance](validation.json)

| File | Patients | Scope |
| --- | ---: | --- |
| Research | 5,735 | Selected variables for everyone in the public SUPPORT RHC cohort. The separate SUPPORT2 prognostic dataset has 9,105 rows |
| No-code | 2,737 | Recorded age ≥65 years. 990 received RHC and 1,747 did not. There were 1,010 observed deaths by 30 days |

In the [Causal Inference app](https://causalapp.streamlit.app/), compare `death_30d` by `rhc_day1`.
The prespecified age restriction changes the target population and avoids automatic subsampling above 5,000 rows.

| Field | Meaning |
| --- | --- |
| `unit_id` | Synthetic row label |
| `rhc_day1` | 1 = RHC on the first qualifying study day, 0 = no RHC that day |
| `death_30d` | 1 = death by 30 days, 0 = otherwise |
| `age`, `male` | Age in years and recorded male sex indicator |
| `cardiohx`, `chfhx`, `dementhx`, `chrpulhx` | History of cardiovascular disease, heart failure, dementia and chronic pulmonary disease |
| `renalhx`, `liverhx`, `malighx` | History of renal disease, liver disease and malignancy |
| `dx_*` | Initial disease indicators. Acute respiratory failure is the reference. The no-code file groups rare cancers and multisystem organ failure with malignancy as `dx_malignancy_related`. The research file keeps them separate |
| `cat1`, `cat2`, `edu` | Research only. Primary and secondary disease categories and years of education |
| `aps1`, `scoma1`, `meanbp1` | Day-1 physiology score, coma score and mean blood pressure. Verify measurement timing relative to RHC |

## Study design

1. Define the target trial for older adults, all eligible patients or one disease group. Align eligibility, treatment strategies and follow-up start. Could selection or immortal time distort the 30-day comparison?
2. Map severity, indication, comorbidity and clinical practice on a DAG. The no-code file omits day-1 severity measures because their timing relative to RHC is unclear. Substantial confounding by indication may remain. Assess consistency, unconfoundedness and overlap, especially for rare diagnoses.
3. Compare crude and adjusted estimates. For a prespecified baseline modifier, report uncertainty. Subgroup estimates cannot reveal individual effects or establish how to treat patients today. What randomized or contemporary evidence would change the decision?

## Readings

- Connors et al. (1996). [The effectiveness of right heart catheterization in the initial care of critically ill patients](https://doi.org/10.1001/jama.276.11.889). Check eligibility, timing and the observational comparison.
- [SUPPORT RHC dataset and variable documentation](https://hbiostat.org/data/repo/rhc). Compare the source definition of time zero with yours.

## Sources and use

Credit the SUPPORT Investigators and Connors et al.
The teaching files use the instructor’s public [Causal Inference app RHC extract](https://github.com/fbargaglistoffi/causal_app/blob/69f6e80d106f5b992652a3ef0cb2f470cd21ddbc/data/rhc.csv) at a verified revision.
Cohort and event counts match the public source.
The files preserve missing values without imputation and omit original patient IDs and exact hospitalization dates.
For research and education only. Do not attempt reidentification.
