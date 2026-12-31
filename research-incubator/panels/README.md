# Full longitudinal datasets

These are local copies of the relevant public-use county-level research panels. No access to a separate research repository, no authentication and no original build are needed. Download each file from the course repository. Compressed CSV files can be extracted with standard archive tools. For the no-code app, start with the compact per-track CSVs in the [incubator](../README.md).

| File | Content | Rows | Years | Methods |
| --- | --- | ---: | --- | --- |
| [national_county_year.csv.gz](data/processed/national_county_year.csv.gz) | National linked health, care, PM₂.₅ and covariates | 40,404 | 2012–2024 | [Medicare](docs/medicare.md), [respiratory](docs/respiratory.md), [county characteristics](docs/county_health_rankings.md) |
| [climate_extremes_county_year.csv.gz](data/processed/climate_extremes_county_year.csv.gz) | Wildfire and extreme heat exposures | 77,700 | 1999–2023 | [Climate extremes](docs/climate_extremes.md) |
| [births_annual_pm25.csv.gz](data/processed/births_annual_pm25.csv.gz) | Annual birth outcomes and maternal characteristics | 5,166 | 2016–2024 | [Birth outcomes](docs/births.md) |
| [county_chr_trends.csv.gz](data/processed/county_chr_trends.csv.gz) | Annual care and county health trends | 68,376 | 2002–2023 | [County characteristics](docs/county_health_rankings.md) |
| [pm25_gl03_county_year.csv.gz](data/processed/pm25_gl03_county_year.csv.gz) | PM₂.₅, county-average GL03 | 80,808 | 1999–2024 | [Exposure methods](docs/discoverHTE_inputs.md) |
| [pm25_na01_centroid_county_year.csv.gz](data/processed/pm25_na01_centroid_county_year.csv.gz) | PM₂.₅, centroid-based alternative NA01 | 21,756 | 2017–2023 | [Exposure methods](docs/discoverHTE_inputs.md) |
| [county_weather_pm25.csv.gz](data/processed/county_weather_pm25.csv.gz) | Annual weather and pollution | 80,808 | multiple source periods | [Weather](docs/weather.md) |
| [county_ses_2000_2024.csv.gz](data/processed/county_ses_2000_2024.csv.gz) | Annual socioeconomic measures | 77,700 | 2000–2024 | [Socioeconomic measures](docs/socioeconomic.md) |
| [county_chr_baseline.csv.gz](data/processed/county_chr_baseline.csv.gz) | Baseline county health and demographic covariates | 40,404 | 2012–2024 | [County characteristics](docs/county_health_rankings.md) |
| [county_chr_periods.csv.gz](data/processed/county_chr_periods.csv.gz) | County measures and source-period metadata | 497,280 | multiple source periods | [County characteristics](docs/county_health_rankings.md) |
| [ca_asthma_extended.csv](data/processed/ca_asthma_extended.csv) | California asthma ED, all ages | 522 | 2015–2023 | [California asthma](docs/ca_asthma.md) |

## Use and interpretation

Use five-digit county FIPS strings and explicit measurement years. County-year observations are aggregate units; they do not identify individual effects. Do not treat repeated county observations as independent, convert missing values to zero, reconstruct suppressed counts, or assume that all recorded covariates precede exposure. Choose the exposure contrast, estimand, DAG and identification assumptions first. See the individual study briefs for practical no-code designs.

## Provenance and rights

The [manifest](manifest.json) records the pinned source revision, original Git blob and SHA-256, distributed SHA-256, dimensions, date range and any omitted off-topic fields. All retained data values and rows were checked against the source; nine files are byte-identical and two omit one off-topic field each. The source repository is not a dependency. The [source-method snapshots](docs/) include public source citations and measurement definitions. The [coverage reports](reports/) are selected original-build summary audits.

Childs et al. smoke data and adapted climate-exposure fields are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); retain attribution and license for adapted smoke data. County Health Rankings & Roadmaps requires adherence to [terms of use](https://www.countyhealthrankings.org/terms-use) and attribution to UW Population Health Institute; these copies are for educational/nonprofit research. Maternal data derive from publicly reported CDC WONDER aggregates; obey [CDC WONDER data-use restrictions](https://wonder.cdc.gov/datause.html) and retain the [source MIT notice](../04-maternal-health/UPSTREAM_LICENSE.txt). CDPH asthma source is Creative Commons Attribution (see the asthma documentation). Other sources and measurement methods are cited in the linked methods. No individual Medicare, birth or other restricted records are included.

## Rebuilding the teaching extracts

From the course repository root, with Python and pandas/numpy installed:

```sh
python3 research-incubator/scripts/build_county_projects.py --tracks 01-air-pollution 02-wildfire-smoke 03-extreme-heat 04-maternal-health 05-healthcare-access
python3 research-incubator/scripts/validate_projects.py
```

The builder also reads [mortality and urbanicity](../01-air-pollution/sources/) and [daily San Francisco data](../02-wildfire-smoke/sources/) from the course repository. The annual wildfire panel remains available for separate research questions. The full panels are intended for broader research designs; verify temporal order, overlap, missingness and dependence before performing additional analyses.
