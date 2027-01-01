"""Validate published teaching files one track at a time; optionally smoke-test app estimators.

No effect estimates are printed or saved.
"""
import argparse, csv, gzip, hashlib, json, pathlib, sys, warnings
import numpy as np
import pandas as pd
ROOT=pathlib.Path(__file__).resolve().parents[1]
def digest(path):
    with path.open('rb') as f:
        h=hashlib.sha256()
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
def check_panels():
    base=ROOT/'panels'
    manifest=json.loads((base/'manifest.json').read_text())['files']
    for name,info in manifest.items():
        path=base/'data'/'processed'/name
        assert path.stat().st_size==info['bytes'] and digest(path)==info['sha256'],name
        op=gzip.open if name.endswith('.gz') else open
        with op(path,'rt',newline='') as f:
            reader=csv.reader(f);head=next(reader)
            assert len(head)==info['columns'],name
            n=0
            for row in reader:
                assert len(row)==len(head),name
                n+=1
            assert n==info['rows'],name
        print(f'{name}: verified {n} rows and checksum',flush=True)
    return manifest
def check_applications(p, j, raw, no):
    for name, expected in j['local_sources_sha256'].items():
        assert digest(p / 'sources' / name) == expected
    assert raw.unit_id.is_unique
    assert raw.isna().sum().to_dict() == j['missing_by_field_research']
    w, y = j['treatment'], j['outcome']
    if p.name == '01-air-pollution':
        assert (w, y) == ('pm25_mean_gt9', 'mortality65_per_1000')
        assert raw.county_fips.str.fullmatch(r'\d{5}').all()
        assert raw.unit_id.eq('county_' + raw.county_fips).all()
        assert raw.loc[raw.stable_boundary.eq(0), 'county_fips'].tolist() == ['51019']
        assert raw[['northeast','midwest','south','west']].sum(axis=1).eq(1).all()
        assert raw.ses_reference_year.eq(2009).all() and raw.baseline_weather_year.eq(2009).all()
        assert raw.acs5_end_year.dropna().eq(2009).all()
        d = raw.set_index('county_fips')
        pm = pd.read_csv(ROOT/'panels/data/processed/pm25_gl03_county_year.csv.gz',
                         dtype={'county_fips':str}).pivot(index='county_fips',
                         columns='exposure_year', values='pm25_gl03_ug_m3').loc[d.index]
        for year in [2010,2011,2012]:
            np.testing.assert_allclose(pm[year], d[f'pm25_{year}'])
        mean = (pm[2010]+pm[2011]+pm[2012])/3
        np.testing.assert_allclose(mean, d.pm25_mean_2010_12)
        assert d[w].eq(mean.gt(9)).all()
        rates = pd.read_csv(p/'sources/mortality65.csv',dtype={'county_fips':str}).pivot(
            index='county_fips',columns='year',values='mortality65_age_adjusted_per_100k').loc[d.index]
        for field, years in [('baseline_mortality65_per_1000',[2006,2007,2008]),
                             ('check_mortality65_2009_per_1000',[2009]),(y,[2013,2014,2015])]:
            np.testing.assert_allclose(d[field], rates[years].mean(axis=1,skipna=False)/100, equal_nan=True)
        eligible = raw.loc[raw.stable_boundary.eq(1)]
        check = raw[raw.unit_id.isin(no.unit_id)].copy()
        check[y] = check.check_mortality65_2009_per_1000
        check = check[no.columns].dropna().rename(columns={y:'check_mortality65_2009_per_1000'})
        assert len(check)==2934 and len(no)==2940
    else:
        assert (w, y) == ('smoke_8d_ge_0_5','respiratory_encounters')
        src = pd.read_csv(p/'sources/data_case_study_11to18.csv', float_precision='round_trip')
        dates = pd.to_datetime(src.date)
        assert pd.DatetimeIndex(dates).equals(pd.date_range('2011-01-01','2018-12-31'))
        assert raw.unit_id.eq('sf_'+src.date).all() and raw.date.eq(src.date).all()
        assert raw[y].eq(src.respiratory).all() and raw[y].ge(0).all()
        for field, col in [('smoke_8d','PM25_smk'),('temp_8d_c','Tmean'),('humidity_8d_pct','RH')]:
            windows = np.lib.stride_tricks.sliding_window_view(src[col].to_numpy(),8)
            assert raw[field].iloc[:7].isna().all()
            np.testing.assert_allclose(raw[field].iloc[7:],windows.mean(axis=1),atol=1e-12)
        assert raw[w].iloc[:7].isna().all() and raw[w].iloc[7:].eq(raw.smoke_8d.iloc[7:].ge(.5)).all()
        assert raw.weekday.eq(dates.dt.weekday+1).all()
        assert raw.camp_fire_window.eq(1).equals(dates.between('2018-11-09','2018-11-27'))
        for c in j['candidate_covariates']:
            if c.startswith(('year_', 'month_', 'weekday_')):
                field, v = c.split('_')
                assert raw[c].eq(raw[field].eq(int(v))).all()
        assert raw.in_season.eq(dates.dt.month.between(7,11)).all()
        eligible = raw.loc[raw.in_season.eq(1)]
        check = eligible.loc[eligible.camp_fire_window.eq(0),no.columns]
        assert len(check)==1205 and len(no)==1224
    assert len(eligible)==j['eligible_rows']
    pd.testing.assert_frame_equal(pd.read_csv(p/'check.csv'),check.reset_index(drop=True),
                                  check_dtype=False,check_exact=False,rtol=1e-12,atol=1e-12)
    return eligible


def check_heat(p, j, raw, no):
    src = p / "sources" / "chicago_daily.csv"
    assert digest(src) == j["local_sources_sha256"][src.name]
    daily = pd.read_csv(src, parse_dates=["date"], float_precision="round_trip").set_index("date")
    dates = pd.date_range("1987-01-01", "2000-12-31")
    assert daily.index.equals(dates) and pd.DatetimeIndex(raw.date).equals(dates)
    for field, original in {"temp_c":"temp", "dew_point":"dptp", "deaths":"death", "cvd":"cvd", "resp":"resp"}.items():
        np.testing.assert_array_equal(raw[field], daily[original].to_numpy())
    assert raw.unit_id.tolist() == ("ch_" + dates.strftime("%Y-%m-%d")).tolist()
    assert pd.DatetimeIndex(raw.outcome_date[:-1]).equals(dates[1:])
    assert raw.iloc[-1][["outcome_date","deaths_next_day"]].isna().all()
    np.testing.assert_array_equal(raw.deaths_next_day[:-1], daily.death.to_numpy()[1:])
    season = dates.month.isin([5,6,7,8,9])
    np.testing.assert_array_equal(raw.in_season, season)
    cutoff = np.percentile(daily.temp[season], 95)
    assert np.isclose(cutoff, 27.763888888889) and cutoff == j["cutoff_c"]
    assert raw.loc[~season, "heat_gt_p95"].isna().all()
    exclude = (dates >= "1995-06-30") & (dates <= "1995-07-31")
    np.testing.assert_array_equal(raw.july_1995_window, exclude)
    eligible = raw.loc[season].copy()
    np.testing.assert_array_equal(eligible.heat_gt_p95, daily.temp[season] > cutoff)
    assert len(eligible) == 2142 and eligible.heat_gt_p95.sum() == 108
    assert eligible.groupby(eligible.date.str[:7]).heat_gt_p95.nunique().eq(2).sum() == 28
    for i in range(1, 7):
        eligible[f"weekday_{i}"] = ((dates[season].weekday + 2) % 7 == i).astype(int)
    for ym in dates[season].strftime("%Y_%m").unique()[1:]:
        eligible["ym_"+ym] = (dates[season].strftime("%Y_%m") == ym).astype(int)
    assert list(no.columns[3:]) == ["dew_point"] + list(eligible.columns[len(raw.columns):])
    check = pd.read_csv(p/"check.csv", float_precision="round_trip")
    alt = eligible.loc[~exclude[season], no.columns].drop(columns="ym_1995_07")
    assert len(check) == j["check_rows"] == 2110 and check.heat_gt_p95.sum() == 100
    pd.testing.assert_frame_equal(check, alt.reset_index(drop=True), check_dtype=False, check_exact=True)
    return eligible

def check_maternal(p,j,raw):
    # The course panel calculator reads every row, including those beyond the
    # general-purpose app's 5,000-row cap. Validate its separate schema.
    version = j['file_sha256']['no_code.csv']
    assert version in (ROOT.parent/'study-intervals.Rhtml').read_text()
    assert 'no_code.csv?v='+version[:8] in (p/'panel.R').read_text()
    no = pd.read_csv(p/'no_code.csv', dtype={'county_fips':str}, float_precision='round_trip')
    keys = ['county_fips','year']
    assert raw.unit_id.is_unique and not raw.duplicated(keys).any()
    assert raw.county_fips.str.fullmatch(r'\d{5}').all()
    assert len(raw)==len(no)==j['research_rows']==j['no_code_rows']==5166
    assert raw.county_fips.nunique()==j['counties']==574
    assert raw.state.nunique()==j['clusters']==48 and raw.groupby('county_fips').state.nunique().eq(1).all()
    assert raw.groupby('year').size().to_dict()=={t:574 for t in range(2016,2025)}
    assert raw.isna().sum().to_dict()==j['missing_by_field_research']
    assert not no.isna().any().any() and np.isfinite(no.select_dtypes('number')).all().all()
    def panel(name):
        return pd.read_csv(ROOT/'panels/data/processed'/name,dtype={'county_fips':str},
                           float_precision='round_trip')
    births = panel('births_annual_pm25.csv.gz').sort_values(keys).reset_index(drop=True)
    assert births.pm25_lag1_exposure_year.eq(births.year-1).all()
    assert births.preterm_birth_pct.between(0,100).all() and births.preterm_birth_denom.gt(0).all()
    cols = list(raw.columns.intersection(births.columns))
    pd.testing.assert_frame_equal(raw[cols],births[cols],check_exact=True,check_dtype=False)
    k = ['county_fips','exposure_year']
    idx = pd.MultiIndex.from_arrays([births.county_fips,births.year-1],names=k)
    pm = panel('pm25_gl03_county_year.csv.gz').set_index(k).loc[idx,'pm25_gl03_ug_m3']
    np.testing.assert_array_equal(pm.to_numpy(),raw.pm25_lag1_ug_m3)
    heat = panel('climate_extremes_county_year.csv.gz').set_index(k).loc[idx]
    assert raw.exposure_year.eq(raw.year-1).all()
    for var in ['heat_tmax_rel95_days','heat_tmax_abs95f_days','heat_index_abs100f_days']:
        np.testing.assert_array_equal(heat[var].to_numpy(),raw[var])
    np.testing.assert_array_equal(raw.heat_rel95_ge15,raw.heat_tmax_rel95_days.ge(15))
    np.testing.assert_array_equal(raw.pm25_mean_gt9,pm.gt(9).to_numpy())
    assert raw.unit_id.eq('county_'+raw.county_fips+'_'+raw.year.astype(str)).all()
    fields = ['unit_id','pm25_mean_gt9','preterm_birth_pct','county_fips','state','year',
              'pm25_lag1_exposure_year','pm25_lag1_ug_m3','preterm_birth_denom']
    pd.testing.assert_frame_equal(no,raw[fields],check_exact=True,check_dtype=False)
    assert j['treatment_counts_no_code']=={'1':375,'0':4791}
    above = no.groupby('year').pm25_mean_gt9.sum()
    assert above.tolist()==[81,18,20,27,4,37,33,2,153]
    assert {str(k):int(v) for k,v in above.items()}==j['above_9_by_birth_year']
    assert no.groupby('county_fips').pm25_mean_gt9.nunique().eq(2).sum()==j['counties_in_both_groups']==205
    alt = no.loc[no.state.ne('CA')]
    assert len(alt)==4851 and alt.state.nunique()==47 and alt.pm25_mean_gt9.sum()==291
    print(f'{p.name}: verified 574 counties across nine birth years, full panel and California exclusion',flush=True)

def check_access(p,j,raw,no):
    raw=raw.copy()
    assert raw.county_fips.str.fullmatch(r'\d{5}').all() and raw.county_fips.is_unique
    assert len(raw)==3108 and len(no)==3059
    assert raw.isna().sum().to_dict()==j['missing_by_field_research']
    for col,year in [('year',2019),('exposure_year',2016),('prior_stays_year',2015),
                     ('baseline_year',2015),('ses_reference_year',2015)]:
        assert raw[col].eq(year).all()
    zeros=p/'sources'/'physician_zeros_2016.csv'
    assert digest(zeros)==j['local_sources_sha256'][zeros.name]
    for version in [digest(zeros),j['file_sha256']['no_code.csv']]:
        assert version in (ROOT.parent/'study-intervals.Rhtml').read_text()
        assert version[:8] in (p/'access.R').read_text()
    z=pd.read_csv(zeros,dtype={'county_fips':str})
    assert len(z)==z.county_fips.nunique()==j['documented_zero_research']==199
    assert z.physicians.eq(0).all() and z.population.gt(0).all() and z.year.eq(2016).all()
    assert set(z.county_fips)==set(raw.loc[raw.primary_care_per_100k.eq(0),'county_fips'])
    t=pd.read_csv(ROOT/'panels/data/processed/county_chr_trends.csv.gz',
                  dtype={'county_fips':str},float_precision='round_trip')
    def series(year,field):
        return t[t.year.eq(year)].set_index('county_fips').loc[raw.county_fips,field].to_numpy()
    x=series(2016,'primary_care_per_100k').copy()
    known=raw.county_fips.isin(z.county_fips).to_numpy()
    assert np.isnan(x[known]).all()
    x[known]=0
    np.testing.assert_array_equal(raw.primary_care_per_100k,x)
    np.testing.assert_array_equal(raw.primary_care_lt60,np.where(np.isnan(x),np.nan,x<60))
    np.testing.assert_array_equal(raw.primary_care_zero_reported,np.where(np.isnan(x),np.nan,x==0))
    y='preventable_stays_per_100k'
    np.testing.assert_array_equal(raw[y],series(2019,y))
    np.testing.assert_array_equal(raw.preventable_stays_2015_per_100k,series(2015,y))
    assert np.isnan(x).sum()==10 and raw[y].isna().sum()==46
    assert raw.loc[~np.isnan(x),y].isna().sum()==38
    raw['unit_id']='county_'+raw.county_fips
    raw['saipe_median_household_income_kusd']=raw.saipe_median_household_income_usd/1000
    raw['preventable_stays_2015_per_1000']=raw.preventable_stays_2015_per_100k/100
    assert no.primary_care_lt60.sum()==2023 and no.unit_id.str[7:9].nunique()==48
    assert no.preventable_stays_2015_per_1000.eq(0).sum()==9
    included=no.unit_id.isin(raw.loc[known,'unit_id'])
    assert included.sum()==j['documented_zero_no_code']==168 and no.loc[included,'primary_care_lt60'].eq(1).all()
    return raw

def check(p,app,manifest):
    j=json.loads((p/'validation.json').read_text())
    for f,h in j.get('input_sha256',{}).items():
        assert manifest[f]['sha256']==h,(p,f)
    for f,h in j['file_sha256'].items():
        assert hashlib.sha256((p/f).read_bytes()).hexdigest()==h,(p,f)
    raw=pd.read_csv(p/'research.csv.gz',dtype={'county_fips':str},float_precision='round_trip')
    if p.name=='04-maternal-health':
        return check_maternal(p,j,raw)
    no=pd.read_csv(p/'no_code.csv',float_precision='round_trip')
    tx,y,cv=j['treatment'],j['outcome'],j['candidate_covariates']
    assert len(raw)==j['research_rows'] and len(no)==j['no_code_rows']
    assert list(no.columns)==['unit_id',tx,y,*cv]
    assert no.unit_id.is_unique and not no.isna().any().any()
    assert set(no[tx])=={0,1} and 20<=len(no)<=5000
    assert np.isfinite(no.select_dtypes('number')).all().all()
    assert {str(k):int(v) for k,v in no[tx].value_counts().items()}==j['treatment_counts_no_code']
    if p.name in ('01-air-pollution','02-wildfire-smoke'):
        raw=check_applications(p,j,raw,no)
    elif p.name=='03-extreme-heat':
        raw=check_heat(p,j,raw,no)
    elif p.name=='05-healthcare-access':
        raw=check_access(p,j,raw,no)
    elif p.name == '08-personalized-medicine':
        assert raw.unit_id.is_unique and no.age.ge(65).all()
        assert 'ptid' not in raw and not any('dte' in c for c in raw.columns)
        raw=raw.loc[raw.age.ge(65)]
    elif p.name == '06-camden-hotspotting':
        assert raw.unit_id.is_unique and len(raw)==782
        assert j['no_code_filter']=='all_research_rows'
        assert 'RCT_ID_TV2' not in raw and set(raw[y])=={0,1}
        assert raw.groupby(tx).size().to_dict()=={0:389,1:393}
    elif p.name == '07-smoking-cessation':
        assert raw.unit_id.is_unique and len(raw)==2000
        assert j['no_code_filter']=='cares_wave3_two_arm'
        assert raw.assignment_arm.value_counts().to_dict()=={'CARES':781,'control':616,'cue_cards':603}
        assert raw.loc[raw.assignment_arm.eq('cue_cards'),tx].isna().all()
        assert raw.loc[raw.assignment_arm.eq('CARES'),tx].eq(1).all()
        assert raw.loc[raw.assignment_arm.eq('control'),tx].eq(0).all()
        assert raw[y].eq(raw.urine_test_pass_12m.eq(1).astype(int)).all()
        assert raw.urine_test_pass_12m.isna().sum()==839
        wave3=raw.loc[raw.marketing_wave.eq(3)]
        assert wave3.allocation_cluster.is_unique
        assert wave3.assignment_arm.value_counts().to_dict()=={'cue_cards':536,'control':531,'CARES':515}
        raw=wave3.loc[wave3[tx].notna()]
        assert len(raw)==1046
    else:
        raise AssertionError(f'Unknown non-county track {p.name}')
    expected=raw[['unit_id',tx,y,*cv]].dropna()
    if 'no_code_eligible_rows' in j:
        assert len(raw)==j['no_code_eligible_rows']
        assert len(raw)-len(expected)==j['no_code_excluded_missing']
    if p.name.startswith(('06-', '07-', '08-')):
        assert set(no[y]) == {0, 1}
        # Verify outcome coding and row inclusion against the full source sample.
        pd.testing.assert_series_equal(no[y].reset_index(drop=True), expected[y].reset_index(drop=True), check_dtype=False)
        assert not {'event_counts_by_arm_no_code', 'event_counts_no_code', 'published_check'}.intersection(j)

    pd.testing.assert_frame_equal(no.reset_index(drop=True),expected.reset_index(drop=True),check_dtype=False,check_exact=False,rtol=1e-12,atol=1e-12)
    if app:
        # Test only numerical compatibility, not validity of identification assumptions.
        from sklearn.exceptions import ConvergenceWarning
        from estimators import estimate_propensity, regression
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter('always')
            ps=estimate_propensity(no,tx,cv)
            # Exercise the bootstrap with three draws only as a software check.
            # The revised app deliberately withholds inference for so few draws.
            fit=regression(no,y,tx,cv,n_boot=3)
            assert np.isfinite(ps).all() and np.isfinite(fit.ate)
            if "n_boot_valid" in fit.diagnostics:
                assert fit.diagnostics["n_boot_valid"] == 3 and fit.diagnostics["n_boot_failed"] == 0
                assert np.isnan(fit.se) and np.isnan(fit.ci_low) and np.isnan(fit.ci_high)
            else:
                assert np.isfinite(fit.se)
            assert not any(isinstance(v.message,ConvergenceWarning) for v in w),p
    print(f'{p.name}: verified {j["research_rows"]} research rows, {len(no)} no-code rows'+('; propensity and regression smoke test passed' if app else ''),flush=True)
def main():
    p=argparse.ArgumentParser();p.add_argument('--app',type=pathlib.Path,help='Optional local causal_app checkout; requires its dependencies')
    a=p.parse_args()
    if a.app:sys.path.insert(0,str(a.app.resolve()))
    manifest=check_panels()
    for p in sorted(ROOT.glob('0*')):
        if (p/'validation.json').exists():check(p,a.app,manifest)
if __name__=='__main__':main()
