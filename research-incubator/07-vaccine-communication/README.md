# Health communication and behavioral interventions — Czech vaccine information

**Status: public main-study replication source identified; teaching CSV pending retrieval and validation.** The Dataverse server returned HTTP 403 / browser verification during the course build. No data file, variable mapping or observed sample count has been fabricated.

## Public source and evidence

- Bartoš, Bauer, Cahlíková and Chytilová (2022), [Communicating doctors' consensus persistently increases COVID-19 vaccinations](https://doi.org/10.1038/s41586-022-04805-y), Nature 606, 542–549.
- [Harvard Dataverse main-study replication package](https://doi.org/10.7910/DVN/RH0T6R).
- [Preregistered experiment AEARCTR-0007396](https://www.socialscienceregistry.org/trials/7396).
- The paper explicitly distinguishes public main-experiment data from the supplemental physician survey, which requires separate approval. Do not obtain or republish the restricted physician records.

## Project question and decision

A public health communication team needs to decide whether to convey evidence of medical consensus to improve uptake of a preventive health intervention. Does randomized information exposure change later vaccine uptake or intentions? Is the effect different by baseline beliefs or vaccination intentions?

- Read the trial, the preregistration and at least three additional communication/behavioral intervention studies. Compare outcomes, randomization and follow-up.
- Define an ITT estimand comparing baseline randomized message assignment with control at a **prespecified** later survey wave. Distinguish reported uptake, intention and changes in beliefs. Draw a DAG with assignment, baseline beliefs, post-message beliefs, uptake and survey response.
- Investigate attrition and missing repeated-wave data; conditioning on complete follow-up could undermine randomization. Avoid treating repeated responses from the same participant as independent observations. Baseline beliefs may be modifiers; post-message beliefs may be mediators. Total-effect identification by randomization does not identify mediation without additional assumptions.
- Translate findings into a decision report: target population, implementation feasibility, uncertainty and transfer to a different health decision or country.

## Required data preparation

1. Download public replication files and documentation from the Dataverse DOI; record source rights, version and checksums. Exclude any restricted supplementary physician survey.
2. Read the Stata replication scripts and codebook to identify the original randomization variable, respondent key, baseline measures, wave definitions, vaccine-uptake/intent outcomes and response indicators.
3. Reconcile randomization groups and respondent counts with the publication and preregistration. Preserve missing follow-up outcomes and separate outcomes for different waves.
4. Publish a selected research CSV and one independently justified no-code cross-section, containing one row per randomized respondent and original binary assignment. If follow-up is missing, document complete-case selection and design sensitivity. Do not invent or impute outcomes simply for app compatibility.

Pending successful retrieval, use published study evidence for critical appraisal rather than claiming to have analyzed the replication data.
