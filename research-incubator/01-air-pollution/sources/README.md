# Track 1 data sources

## Mortality

[Annual county rates](mortality65.csv) come from CDC/NCHS, National Vital Statistics System, Mortality 1999–2020, [CDC WONDER Multiple Cause of Death](https://wonder.cdc.gov/mcd-icd10.html), released in 2021. The exports were accessed November 21, 2025. They include all causes, both sexes and all races and ethnicities combined. The age groups are 65–74, 75–84 and 85+. CDC directly standardized the rates to the [2000 US standard population](https://wonder.cdc.gov/wonder/help/mcd.html).

The file keeps only county, year and reliable age-adjusted rates per 100,000. The teaching files divide by 100 for rates per 1,000 and take an arithmetic mean over the three annual rates in each period. A missing year leaves the average missing. No counts, populations or suppressed rates are supplied or reconstructed.

Use the statistics only for health statistical reporting and analysis. Follow [CDC WONDER data-use restrictions](https://wonder.cdc.gov/datause.html) and the [mortality agreement](https://wonder.cdc.gov/mcd-icd10.html). Do not publish counts of nine or fewer or rates based on them. Do not attempt to identify people or establishments or assess disclosure controls. Follow the CDC notification rules for inadvertent discovery.

## Geography and covariates

- [NCHS urban–rural classification](https://www.cdc.gov/nchs/data-analysis-tools/urban-rural.html). The [county extract](urban_rural.csv) keeps the 2006 classification from the [historical workbook](https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/OAE/urbanrural/NCHSURCodes2013-Past-Version.xlsx). Codes 1–4 are metropolitan and 5–6 are nonmetropolitan.
- County identifiers follow the [GL03 panel](../../panels/docs/discoverHTE_inputs.md). The Shannon County name change maps 46113 to 46102. The two NCHS entries agree. Bedford County, Virginia (51019) changed boundaries in 2013. Its rates are left blank throughout.
- [US Census SAIPE and ACS](../../panels/docs/socioeconomic.md) supply 2009 income and poverty and 2005–2009 education. [gridMET](../../panels/docs/weather.md) supplies 2009 temperature and specific humidity. The national panel stores these baseline measures on its 2012 row. ACAG V6.GL.03 supplies PM₂.₅.

## Reproduction

The [builder](../../scripts/build_air_smoke.py) reads the two distributed files here and the local course panels. The [optional preparation script](../../scripts/prepare_mortality.R) documents the original rate and classification extracts. The [manifest](../validation.json) records source checksums.
