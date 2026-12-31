"""Rebuild the two M235 air applications from public aggregates shipped with the course."""
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
AIR, SMOKE = "01-air-pollution", "02-wildfire-smoke"
NATIONAL = "national_county_year.csv.gz"
PARTICLES = "pm25_gl03_county_year.csv.gz"
SF = "data_case_study_11to18.csv"
REGIONS = {
    "northeast": "09 23 25 33 44 50 34 36 42",
    "midwest": "17 18 26 39 55 19 20 27 29 31 38 46",
    "south": "10 11 12 13 24 37 45 51 54 01 21 28 47 05 22 40 48",
    "west": "04 08 16 30 32 35 49 56 06 41 53",
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return pd.read_csv(path, dtype={"county_fips": str}, float_precision="round_trip",
                       low_memory=False)


def save(slug, raw, use, w, y, x, design, inputs, panels, details):
    target = ROOT / slug
    assert raw.unit_id.is_unique and raw.unit_id.notna().all()
    assert raw[w].dropna().isin([0, 1]).all()
    app = raw.loc[use, ["unit_id", w, y] + x].dropna().copy()
    app[w] = app[w].astype(int)
    assert 20 <= len(app) <= 5000 and app[w].nunique() == 2
    assert np.isfinite(app.iloc[:, 1:].to_numpy(dtype=float)).all()
    raw.to_csv(target / "research.csv.gz", index=False, compression={"method":"gzip", "mtime":0})
    app.to_csv(target / "no_code.csv", index=False)
    if slug == AIR:
        check_y = "check_mortality65_2009_per_1000"
        check = raw.loc[raw.unit_id.isin(app.unit_id), ["unit_id",w,check_y]+x].dropna()
        details["check_design"] = "Same exposure groups with 2009 mortality where observed."
    else:
        check = raw.loc[use & raw.camp_fire_window.eq(0), app.columns].dropna()
        details["check_design"] = "Exclude every window touching November 9-20, 2018."
    details["check_rows"] = len(check)
    check.to_csv(target / "check.csv", index=False)
    info = dict(
        design=design, treatment=w, outcome=y, candidate_covariates=x,
        research_rows=len(raw), eligible_rows=int(use.sum()), no_code_rows=len(app),
        excluded_in_no_code=len(raw)-len(app), missing_among_eligible=int(use.sum())-len(app),
        treatment_counts_no_code={str(k):int(v) for k,v in app[w].value_counts().items()},
        missing_by_field_research={k:int(v) for k,v in raw.isna().sum().items()},
        input_sha256={p.name:sha(p) for p in panels},
        local_sources_sha256={p.name:sha(p) for p in inputs},
        file_sha256={f:sha(target / f) for f in ["research.csv.gz","no_code.csv","check.csv"]},
        **details)
    (target / "validation.json").write_text(json.dumps(info, indent=2) + "\n")
    print(slug, len(raw), len(app), info["treatment_counts_no_code"])


def air(source):
    base = ROOT / AIR / "sources"
    panels = source / "data/processed"
    income = "saipe_median_household_income_usd"
    ses = ["saipe_poverty_pct_all_ages", "acs5_bachelors_plus_pct_25plus"]
    weather = ["baseline_tmax_c", "baseline_specific_humidity_g_kg"]
    timing = ["ses_reference_year", "baseline_weather_year", "acs5_start_year", "acs5_end_year"]
    # This panel's 2012 row carries measurements ending in 2009. No health
    # outcome, contemporaneous behavior or post-exposure field enters from it.
    national = read(panels / NATIONAL)
    d = national.loc[national.year.eq(2012), ["county_fips", income]+ses+weather+timing]
    d = d.set_index("county_fips", verify_integrity=True).sort_index()
    assert len(d) == 3108 and d.loc[d.index != "51019", timing].eq([2009, 2009, 2005, 2009]).all().all()
    d["unit_id"] = "county_" + d.index
    d["saipe_median_household_income_kusd"] = d[income] / 1000
    urban = read(base / "urban_rural.csv").set_index("county_fips", verify_integrity=True)
    d["nchs_2006"] = urban.nchs_2006
    assert d.nchs_2006.isin(range(1, 7)).all()
    d["metro_2006"] = d.nchs_2006.le(4).astype(int)
    for label, states in REGIONS.items():
        d[label] = d.index.str[:2].isin(states.split()).astype(int)
    assert d[list(REGIONS)].sum(axis=1).eq(1).all()

    pm = read(panels / PARTICLES).pivot(index="county_fips", columns="exposure_year",
                                        values="pm25_gl03_ug_m3").reindex(d.index)
    assert pm.loc[:, 2006:2012].notna().all().all()
    d["prior_pm25_2006_08"] = pm[[2006,2007,2008]].mean(axis=1, skipna=False)
    for year in [2010,2011,2012]:
        d[f"pm25_{year}"] = pm[year]
    d["pm25_mean_2010_12"] = pm[[2010,2011,2012]].mean(axis=1, skipna=False)
    w = "pm25_mean_gt9"
    d[w] = d.pm25_mean_2010_12.gt(9).astype(int)

    rates = read(base / "mortality65.csv").pivot(index="county_fips", columns="year",
                       values="mortality65_age_adjusted_per_100k").reindex(d.index)
    y = "mortality65_per_1000"
    # Equal-year averages of age-adjusted annual rates. Never impute counts.
    d["baseline_mortality65_per_1000"] = rates[[2006,2007,2008]].mean(axis=1, skipna=False)/100
    d["check_mortality65_2009_per_1000"] = rates[2009]/100
    d[y] = rates[[2013,2014,2015]].mean(axis=1, skipna=False)/100
    d["stable_boundary"] = (d.index != "51019").astype(int)
    d = d.reset_index()
    x = ["baseline_mortality65_per_1000", "saipe_median_household_income_kusd"] + ses + weather
    x += ["metro_2006", "midwest", "south", "west"]
    save(AIR, d, d.stable_boundary.eq(1), w, y, x,
         "County mean total PM2.5 >9 vs <=9 ug/m3 in 2010-12. Outcome is mean annual "
         "age-adjusted all-cause mortality per 1,000 aged 65+ in 2013-15. Equal county weight.",
         [base / "mortality65.csv", base / "urban_rural.csv"], [panels / NATIONAL, panels / PARTICLES],
         dict(baseline_years=[2006,2007,2008], check_year=2009, exposure_years=[2010,2011,2012],
              outcome_years=[2013,2014,2015], boundary_exclusion="51019", region_reference="northeast",
              upstream_mortality_sha256="1cc3588858723df4f3de57277f419eb16bf001bbb87aae997cd3c653f3d968e0",
              upstream_urban_sha256="6a6bb9a4ccfcd195b1cb985343b4d1fa513cac5e33cd1b8f0fac20a3de8143f4"))


def smoke():
    src = ROOT / SMOKE / "sources" / SF
    assert sha(src) == "af99c882e9626ebe5e6616d111932b02c9a2be8c568d3f70a08d289b57d2cfad"
    d = read(src)
    t = pd.to_datetime(d.date)
    assert pd.DatetimeIndex(t).equals(pd.date_range("2011-01-01","2018-12-31"))
    assert not d.isna().any().any() and d.PM25_smk.ge(0).all()
    assert d.event.eq(t.between("2018-11-09","2018-11-20").astype(int)).all()
    d = d.rename(columns={"respiratory":"respiratory_encounters", "event":"camp_fire"})
    d["unit_id"] = "sf_" + d.date
    d["year"], d["month"], d["weekday"] = t.dt.year, t.dt.month, t.dt.weekday + 1
    d["in_season"] = d.month.between(7,11).astype(int)
    # Compute daily histories before selecting the season, including late June.
    for col, name in [("PM25_smk","smoke_8d"), ("Tmean","temp_8d_c"), ("RH","humidity_8d_pct")]:
        d[name] = d[col].rolling(8, min_periods=8).mean()
    w = "smoke_8d_ge_0_5"
    d[w] = d.smoke_8d.ge(.5).where(d.smoke_8d.notna()).astype("Int64")
    d["camp_fire_window"] = d.camp_fire.rolling(8).max().astype("Int64")
    x = ["temp_8d_c", "humidity_8d_pct"]
    for col, values in [("year",range(2012,2019)), ("month",range(8,12)), ("weekday",range(2,8))]:
        for v in values:
            name = f"{col}_{v}"
            d[name] = d[col].eq(v).astype(int)
            x.append(name)
    save(SMOKE, d, d.in_season.eq(1), w, "respiratory_encounters", x,
         "San Francisco County days, July-November 2011-18. Mean wildfire PM2.5 over "
         "days 0 through 7 before and including the outcome day, >=0.5 vs <0.5 ug/m3. "
         "Daily unscheduled respiratory encounters. Autocorrelated observations.",
         [src], [], dict(upstream_revision="db2100bd8b10704caffbc651a47f5fa4f84d592b",
                         reference_levels=["July","Monday","2011"], license="GPL-3.0",
                         overlapping_windows=True))
