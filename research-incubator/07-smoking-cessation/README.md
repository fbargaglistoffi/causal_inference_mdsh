# Behavioral incentives and smoking cessation — CARES

**Status: verified public replication source and published study; teaching CSV pending retrieval and validation.** Harvard Dataverse and the journal's archive blocked automated download at the time of preparation. No participant data, column names, treatment counts or analysis sample size have been invented.

## The study and sources

- Giné, X., Karlan, D., and Zinman, J. (2010). [Put Your Money Where Your Butt Is: A Commitment Contract for Smoking Cessation](https://doi.org/10.1257/app.2.4.213). *American Economic Journal: Applied Economics*, 2(4), 213–235.
- [Harvard Dataverse replication dataset, DOI 10.7910/DVN/28273](https://doi.org/10.7910/DVN/28273), DataCite metadata version 2.3, [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- [Journal replication archive, openICPSR](https://doi.org/10.3886/E113767V1), including Stata analysis files and scripts.
- [J-PAL study overview](https://www.povertyactionlab.org/evaluation/cares-commitment-savings-smoking-cessation-philippines).

Approximately 2,000 smokers in the Philippines were randomized to offers of a commitment savings product, informational cue cards, or control. People offered the commitment product could choose whether to participate. Smoking cessation was assessed with biochemical testing at follow-up (six and twelve months). Exact allocation codes, participant eligibility, sample sizes and handling of missing tests must be confirmed using the original replication documentation.

## Decision and causal research questions

A health service wants to know whether offering a voluntary commitment product helps adults quit smoking. Should it be included in a tobacco cessation program? Is the effect different for people who already intend to quit or who smoke more heavily, if baseline measurements support those questions?

- Primary estimand: intention-to-treat effect of **randomized offer** of the commitment product vs the original control on a prespecified cessation outcome; retain the randomized assignment irrespective of participation.
- Secondary comparative question: offer of cue cards vs control, or commitment offer vs cue-card offer. Keep comparisons and multiplicity transparent.
- The actual participation effect is not automatically identified by randomization of the offer; uptake is a post-assignment decision. Draw the DAG and explain why adjusting for participation could introduce bias.
- Effect modification: select a genuinely pre-assignment variable from the codebook, define subgroup effects and discuss uncertainty.
- Conceptual mediation: think about whether uptake or changes in motivation mediate the offer effect. Do not claim an identified direct or indirect effect from randomization alone.
- Examine missing follow-up testing and the authors' treatment of missing outcomes. Do not silently equate a missing test with smoking cessation or failure.

## Dataset preparation

1. Retrieve the public replication ZIP and verify file/version, license, hashes and accompanying code.
2. Inspect the Stata data and original scripts (including the files named `cares1yr_preanalysis.dta`, `cares6m.combined3_preanalysis.dta`, and `cares6m.combined4_preanalysis.dta`) to map participant identifier, assigned group, outcome, follow-up status and baseline characteristics. Determine which file represents the original analysis population.
3. Preserve original coding and missingness in a research CSV and build an explicitly documented two-arm binary-treatment no-code CSV. Check uniqueness, arm counts, outcomes, attrition and baseline balance; do not substitute self-selected participation for assignment.
4. Verify reproduction of the published comparison before distributing the derived CSVs here. Students should not need access to another private repository.

A final project may be a manuscript or a professional evidence-based program recommendation. A different country, time period or delivery model requires a separate transportability argument.
