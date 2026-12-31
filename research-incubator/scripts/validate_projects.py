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
def check(p,app,manifest):
    j=json.loads((p/'validation.json').read_text())
    for f,h in j.get('input_sha256',{}).items():
        assert manifest[f]['sha256']==h,(p,f)
    for f,h in j['file_sha256'].items():
        assert hashlib.sha256((p/f).read_bytes()).hexdigest()==h,(p,f)
    raw=pd.read_csv(p/'research.csv.gz',dtype={'county_fips':str},float_precision='round_trip')
    no=pd.read_csv(p/'no_code.csv',float_precision='round_trip')
    tx,y,cv=j['treatment'],j['outcome'],j['candidate_covariates']
    assert len(raw)==j['research_rows'] and len(no)==j['no_code_rows']
    assert list(no.columns)==['unit_id',tx,y,*cv]
    assert no.unit_id.is_unique and not no.isna().any().any()
    assert set(no[tx])=={0,1} and 20<=len(no)<=5000
    assert np.isfinite(no.select_dtypes('number')).all().all()
    assert {str(k):int(v) for k,v in no[tx].value_counts().items()}==j['treatment_counts_no_code']
    if 'county_fips' in raw:
        assert raw.county_fips.str.fullmatch(r'\d{5}').all() and raw.county_fips.is_unique
        raw['unit_id']='county_'+raw.county_fips
        raw['saipe_median_household_income_kusd']=raw.saipe_median_household_income_usd/1000
        if p.name=='02-wildfire-smoke':
            prior='baseline_asthma_discharges_per_1000'
            assert prior in cv and prior in j['research_candidate_covariates']
            assert (tx,y)==('smoke_mean_ge_0_5','asthma_discharges_per_1000')
            assert raw.baseline_year.eq(2016).all() and raw.exposure_year.eq(2018).all() and raw.year.eq(2019).all()
            panel=pd.read_csv(ROOT/'panels/data/processed/national_county_year.csv.gz',
                              usecols=['county_fips','year',y],dtype={'county_fips':str})
            for year,col in [(2016,prior),(2019,y)]:
                source=panel.loc[panel.year.eq(year)].set_index('county_fips')[y].sort_index()
                actual=raw.set_index('county_fips')[col].sort_index()
                pd.testing.assert_series_equal(actual,source,check_names=False,check_exact=True)
                assert actual.isna().sum()==j['missing_by_field_research'][col]
        comparators={'smoke_mean_ge_0_5':('wildfire_pm25_mean_ug_m3',lambda s:s>=.5),
                     'heat_rel95_ge15':('heat_tmax_rel95_days',lambda s:s>=15),
                     'pm25_mean_gt9':('pm25_lag1_ug_m3',lambda s:s>9),
                     'primary_care_lt60':('primary_care_per_100k',lambda s:s<60)}
        v,cmp=comparators[tx]
        z=raw[v].notna();assert raw.loc[z,tx].eq(cmp(raw.loc[z,v]).astype(int)).all()
        assert raw.loc[~z,tx].isna().all()
    elif p.name == '08-personalized-medicine':
        assert raw.unit_id.is_unique and no.age.ge(65).all()
        assert 'ptid' not in raw and not any('dte' in c for c in raw.columns)
        raw=raw.loc[raw.age.ge(65)]
    elif p.name == '06-camden-hotspotting':
        assert raw.unit_id.is_unique and len(raw)==782
        assert j['no_code_filter']=='all_research_rows'
        assert 'RCT_ID_TV2' not in raw and set(raw[y])=={0,1}
        assert raw.groupby(tx)[y].sum().to_dict()=={0:240,1:245}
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
        assert wave3.groupby('assignment_arm')[y].mean().round(3).to_dict()=={'CARES':.115,'control':.085,'cue_cards':.097}
        raw=wave3.loc[wave3[tx].notna()]
        assert len(raw)==1046
    else:
        raise AssertionError(f'Unknown non-county track {p.name}')
    expected=raw[['unit_id',tx,y,*cv]].dropna()
    if 'no_code_eligible_rows' in j:
        assert len(raw)==j['no_code_eligible_rows']
        assert len(raw)-len(expected)==j['no_code_excluded_missing']
        assert {str(int(k)):int(v) for k,v in no[y].value_counts().items()}==j['event_counts_no_code']
        assert {str(int(w)):{'n':len(g),'events':int(g[y].sum())} for w,g in no.groupby(tx)}==j['event_counts_by_arm_no_code']

    pd.testing.assert_frame_equal(no.reset_index(drop=True),expected.reset_index(drop=True),check_dtype=False,check_exact=False,rtol=1e-12,atol=1e-12)
    if app:
        # Test only numerical compatibility, not validity of identification assumptions.
        from sklearn.exceptions import ConvergenceWarning
        from estimators import estimate_propensity, regression
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter('always')
            ps=estimate_propensity(no,tx,cv)
            fit=regression(no,y,tx,cv,n_boot=3)
            assert np.isfinite(ps).all() and np.isfinite(fit.ate) and np.isfinite(fit.se)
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
