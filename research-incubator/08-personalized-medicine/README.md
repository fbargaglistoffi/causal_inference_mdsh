# Personalized medicine — SUPPORT right-heart catheterization

Can observational data reliably identify which critically ill patients benefit from early right-heart catheterization (RHC)?

[Compare groups](https://fbargaglistoffi.github.io/causal_inference_mdsh/study-intervals.html?track=8)

## Data

[Research CSV](research.csv.gz) · [No-code CSV](no_code.csv) · [Validation and provenance](validation.json)

| File | Patients | Scope |
| --- | ---: | --- |
| Research | 5,735 | Selected variables for everyone in the public SUPPORT RHC cohort. The separate SUPPORT2 prognostic dataset has 9,105 rows |
| No-code | 2,737 | Recorded age ≥65 years. 990 received RHC and 1,747 did not. There were 1,010 observed deaths by 30 days |

In the [Causal Inference app](https://causalapp.streamlit.app/), compare `death_30d` by `rhc_day1`.
The classroom comparison applies to patients aged 65 or older. The research file includes younger adults.

| Field | Meaning |
| --- | --- |
| `unit_id` | Synthetic row label |
| `rhc_day1` | 1 = RHC within 24 hours of study entry, 0 = no RHC in that window. Later catheterization was possible |
| `death_30d` | 1 = death by 30 days, 0 = otherwise |
| `age`, `male` | Age in years and recorded male sex indicator |
| `cardiohx`, `chfhx`, `chrpulhx` | History of cardiovascular disease, heart failure and chronic pulmonary disease |
| `dementhx` | History of dementia, stroke or cerebral infarction, or Parkinson’s disease |
| `renalhx`, `liverhx`, `malighx` | History of renal disease, liver disease and malignancy |
| `dx_*` | Initial disease indicators. Acute respiratory failure is the reference. The no-code file groups rare cancers and multisystem organ failure with malignancy as `dx_malignancy_related`. The research file keeps them separate |
| `cat1`, `cat2`, `edu` | Research only. Primary and secondary disease categories and years of education |
| `aps1`, `scoma1`, `meanbp1` | Day-1 physiology score, coma score and mean blood pressure. The measurement window overlaps the RHC window |

## Study design

1. Define the target trial for older adults, all eligible patients or one disease group. Align eligibility, treatment strategies and follow-up start. Could selection or immortal time distort the 30-day comparison?
2. Map severity, indication, comorbidity and clinical practice on a DAG. The no-code file omits day-1 severity measures because their timing relative to RHC is unclear. Substantial confounding by indication may remain. Assess consistency, unconfoundedness and overlap, especially for rare diagnoses.
3. Compare crude and adjusted estimates. For a prespecified baseline modifier, report uncertainty. Subgroup estimates cannot reveal individual effects or establish how to treat patients today. If you fit two prediction models, check whether the estimated direction changes across training samples. What evidence would justify a treatment recommendation?

## Readings

- Connors et al. (1996). [The effectiveness of right heart catheterization in the initial care of critically ill patients](https://doi.org/10.1001/jama.276.11.889). Check eligibility, timing and the observational comparison.
- [SUPPORT RHC dataset and variable documentation](https://hbiostat.org/data/repo/rhc). Compare the source definition of time zero with yours.
- [Cochrane review of randomized trials](https://doi.org/10.1002/14651858.CD003408.pub3). Compare settings, follow-up and treatment strategies.

## Sources and use

Credit the SUPPORT Investigators and Connors et al.
The teaching files use the instructor’s public [Causal Inference app RHC extract](https://github.com/fbargaglistoffi/causal_app/blob/69f6e80d106f5b992652a3ef0cb2f470cd21ddbc/data/rhc.csv) at a verified revision.
Cohort and event counts match the public source.
The teaching files omit original IDs and dates. The course conversion preserves source values. The original study treated some missing physiological measures as normal.
For research and education only. Do not attempt reidentification.

[Check your estimates](../results.md) · [Reproduce the comparisons in R](../check_results.R)
