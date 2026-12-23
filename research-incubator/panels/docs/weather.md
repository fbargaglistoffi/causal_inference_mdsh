# Annual weather and exposure timing

*Source-method snapshot for M235. The distributed course panels are the files in [the panel index](../README.md). References to original source audits describe the upstream build; those raw archives and rebuild scripts are not required or distributed.*

[County weather and PM₂.₅](../data/processed/county_weather_pm25.csv.gz) · Raw county aggregates (original source audit) · Input hashes (original source audit) · [Annual coverage](../reports/weather_coverage.csv) · Missing values (original source audit)

The [gridMET project](https://www.climatologylab.org/gridmet.html) provides daily weather estimates on a grid of approximately 4 km over the contiguous United States. The series here covers 1999–2024. The source script (original source audit) uses 2019 Census county boundaries and the University of Idaho [NetCDF archive](https://www.northwestknowledge.net/metdata/data/).

| Field | Summary across the calendar year | Unit |
| --- | --- | --- |
| `tmin_c` | Mean of daily minimum temperatures | °C |
| `tmax_c` | Mean of daily maximum temperatures | °C |
| `specific_humidity_g_kg` | Mean daily specific humidity | g/kg |
| `tmmn_cells`, `tmmx_cells`, `sph_cells` | Complete grid-cell series contributing to each mean | Cells |

Each year has 365 or 366 daily records. The script checks dates, averages each complete grid-cell series, then gives equal weight to valid centers within the county. This weights grid cells equally regardless of population. `weather_complete` requires all three measures. Of 80,808 county-years, 80,730 have all three. Virginia's Covington (51580), Falls Church (51610) and Lexington (51678) have no assigned centers. Their weather stays missing.

For a health outcome in year *t*, `baseline_` weather comes from *t* − 3. Weather with a `lag0_`, `lag1_` or `lag2_` prefix is contemporaneous with the corresponding PM₂.₅ year. Use `*_weather_year` to inspect the exact dates. Contemporaneous meteorology and baseline county characteristics serve different roles. The fixed NSAPH 2010 series uses different definitions and units.


Please cite Abatzoglou JT (2013), [Development of gridded surface meteorological data for ecological applications and modelling](https://doi.org/10.1002/joc.3413).
