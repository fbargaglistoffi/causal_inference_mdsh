# Annual air pollution and exposure timing

ACAG (Atmospheric Composition Analysis Group): [surface PM2.5 data](https://sites.wustl.edu/acag/datasets/surface-pm2-5/). The [V6GL03 file](../data/processed/pm25_gl03_county_year.csv.gz) contains 80,808 county-year rows (3,108 counties, 1999–2024) and uses the arithmetic mean of valid 0.01-degree grid-cell centers inside 2019 county boundaries. This is an area-based grid average, not population weighted. `grid_cells` counts valid cells. Alaska and Hawaii are outside this panel.

The [V6NA01 alternative](../data/processed/pm25_na01_centroid_county_year.csv.gz) is a separate centroid-based exposure for 2017–2023. Do not splice products across years. County codes should be five-character FIPS strings; names-only changes are normalized, but mergers and Connecticut planning regions are not one-to-one renamings.

For outcome year t, `pm25_lag0_ug_m3`, `pm25_lag1_ug_m3`, and `pm25_lag2_ug_m3` mean exposures in t, t−1 and t−2. Check explicit exposure and baseline years. No exposure is forecast or imputed. A same-year exposure can partly follow an outcome; previous-year exposure establishes calendar ordering but not automatically unconfoundedness or a causal effect.

The course includes public-use aggregate pollution estimates, not the original exposure grids or individual mortality records.
