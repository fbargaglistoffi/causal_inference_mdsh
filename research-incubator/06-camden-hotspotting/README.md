# Targeting healthcare interventions — Camden hotspotting

**Status: public replication source identified; teaching CSV pending retrieval and validation.** The Dataverse server returned HTTP 403 / browser verification during the course build. No data file, variable mapping, or sample count from a downloaded file has been fabricated.

## Public source and evidence

- Finkelstein, Zhou, Taubman and Doyle (2020), [Health Care Hotspotting — A Randomized, Controlled Trial](https://doi.org/10.1056/NEJMsa1906848). The published study randomized 800 hospitalized patients with complex medical and social needs to a care-transition program or usual care.
- [Harvard Dataverse public, de-identified replication package](https://doi.org/10.7910/DVN/ZJVVQZ) ([NLM catalog](https://datasetcatalog.nlm.nih.gov/dataset?q=0000101823), CC0 1.0).
- Finkelstein et al. (2024), [The Camden Coalition Care Management Program Improved Intermediate Care Coordination](https://doi.org/10.1377/hlthaff.2023.01151).
- [J-PAL background and research transparency](https://www.povertyactionlab.org/blog/6-14-22/newly-published-data-health-care-hotspotting-study-underscores-importance-research).

## Project question and decision

A health system has limited capacity for intensive care coordination. Can the trial identify which eligible patients would benefit from an offer of the program, and how should a decision maker weigh uncertainty, costs and the original trial's findings?

Review the study protocol and three additional related studies. Define eligibility, assignment, time zero, follow-up and the intent-to-treat (ITT) contrast for the published readmission endpoint. Draw a DAG with randomized assignment, program participation, care coordination, baseline prognosis and readmission. Discuss regression to the mean, adherence, attrition, interference, effect modification and external validity. Do not condition on post-randomization program participation or downstream measures for the total ITT effect. A null or uncertain overall effect is not evidence of clinically meaningful heterogeneity.

## Required data preparation

1. Download the public-use replication ZIP and accompanying README/codebook from the Dataverse DOI; record the file/version, license, checksums and original citation.
2. Inspect the replication scripts to identify the analysis file, treatment *assignment* (not program receipt), published readmission endpoint and relevant baseline covariates. Check uniqueness of participants, randomization groups, eligibility and missing outcome/covariate patterns; reconcile with the paper's 800 randomized patients and endpoint-specific analyzed counts.
3. Preserve missingness and publish a selected public-use research file. Create a no-code CSV with one row per participant, numeric binary assignment, one outcome and baseline candidate covariates; verify treatment counts and documented sample restrictions. Do not seek restricted underlying administrative records.
4. After validation, choose one prespecified modifier and write a scientific manuscript or decision report assessing whether the evidence supports targeting. Avoid claiming post-hoc subgroup estimates are validated policy rules.

Until files are retrieved, use the published paper for evidence appraisal only, not the analyzed-data component.
