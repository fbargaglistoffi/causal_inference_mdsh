"""Rebuild compact, auditable teaching extracts from discoverHTE-applications."""
import argparse, hashlib, json, pathlib
import pandas as pd
import numpy as np

ROOT=pathlib.Path(__file__).resolve().parents[1]
SOURCE_COMMIT='33787203e2315cc9321078261b5e819243c23181'
SES=['saipe_median_household_income_usd','saipe_poverty_pct_all_ages','acs5_bachelors_plus_pct_25plus']
DEM=['age65plus_pct','smoking_pct','nh_black_pct','hispanic_pct']
WEATHER=['baseline_tmax_c','baseline_specific_humidity_g_kg']
CANDIDATES=SES+DEM+WEATHER
NATIONAL='national_county_year.csv.gz'
CLIMATE='climate_extremes_county_year.csv.gz'
BIRTHS='births_annual_pm25.csv.gz'
TRENDS='county_chr_trends.csv.gz'

def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()

def read(source, file, cols, year, yearcol='year'):
    # Read only required columns; process one source and one cross-section at a time.
    d=pd.read_csv(source/'data/processed'/file,usecols=list(dict.fromkeys(cols+[yearcol,'county_fips'])),
                  dtype={'county_fips':str},low_memory=False,float_precision='round_trip')
    d=d.loc[d[yearcol].eq(year)].copy()
    assert not d.county_fips.duplicated().any() and d.county_fips.str.fullmatch(r'\d{5}').all()
    return d

def binary(s, cmp):
    a=pd.Series(pd.NA,index=s.index,dtype='Int64')
    ok=s.notna();a.loc[ok]=cmp(s.loc[ok]).astype(int)
    return a

def publish(source, slug, data, tx, outcome, covars, source_files, design):
    dest=ROOT/slug;dest.mkdir(exist_ok=True)
    assert len(data) and data.county_fips.str.fullmatch(r'\d{5}').all()
    assert not data.county_fips.duplicated().any()
    data=data.sort_values('county_fips').reset_index(drop=True)
    assert data[tx].dropna().isin([0,1]).all()
    # Keep source missingness in the research file. Do not impute.
    data.to_csv(dest/'research.csv.gz',index=False,compression={'method':'gzip','mtime':0})
    n=data[[tx,outcome,*covars]].notna().all(axis=1)
    model=data.loc[n,['county_fips',tx,outcome,*covars]].copy()
    model['county_fips']='county_'+model.county_fips
    model=model.rename(columns={'county_fips':'unit_id'})
    model[tx]=model[tx].astype(int)
    assert 20<=len(model)<=5000 and model[tx].nunique()==2 and not model.isna().any().any()
    assert model.unit_id.is_unique and np.isfinite(model.select_dtypes('number')).all().all()
    model.to_csv(dest/'no_code.csv',index=False)
    reread=pd.read_csv(dest/'no_code.csv',float_precision='round_trip')
    assert reread.shape==model.shape and not reread.isna().any().any()
    assert reread[tx].value_counts().to_dict()==model[tx].value_counts().to_dict()
    result={'source_repository':'https://github.com/fbargaglistoffi/discoverHTE-applications',
            'source_commit':SOURCE_COMMIT,'input_sha256':{f:digest(source/'data/processed'/f) for f in source_files},
            'design':design,'treatment':tx,'outcome':outcome,'candidate_covariates':covars,
            'research_rows':len(data),'no_code_rows':len(model),'excluded_in_no_code':int((~n).sum()),
            'treatment_counts_no_code':{str(k):int(v) for k,v in model[tx].value_counts().items()},
            'missing_by_field_research':{k:int(v) for k,v in data.isna().sum().items()},
            'file_sha256':{f:digest(dest/f) for f in ['research.csv.gz','no_code.csv']}}
    (dest/'validation.json').write_text(json.dumps(result,indent=2)+'\n')
    print(slug,len(data),len(model),result['treatment_counts_no_code'],flush=True)

def climate(source, slug):
    common=['year','pm25_lag1_exposure_year','ses_reference_year','baseline_year','baseline_weather_year']+CANDIDATES
    if slug=='02-wildfire-smoke':
        exp=['wildfire_pm25_mean_ug_m3','wildfire_pm25_max_daily_ug_m3','wildfire_days_ge5','wildfire_days_ge10','wildfire_positive_days','wildfire_modeled_smoke_days']
        outcomes=['asthma_discharges_per_1000','asthma_discharges_per_1000_denom_group','copd_discharges_per_1000','copd_discharges_per_1000_denom_group']
        d=read(source,NATIONAL,common+outcomes,2019)
        t=read(source,CLIMATE,exp,2018,'exposure_year')
        tx='smoke_mean_ge_0_5';outcome=outcomes[0]
        threshold=lambda d:binary(d[exp[0]],lambda v:v>=0.5)
    else:
        exp=['heat_tmax_rel95_days','heat_tmax_abs95f_days','heat_index_abs100f_days']
        outcomes=['ed_visits_per_1000','inpatient_stays_per_1000','om_beneficiaries','ed_check','inpatient_check']
        d=read(source,NATIONAL,common+outcomes,2019)
        d.loc[~d.ed_check.eq(True),outcomes[0]]=np.nan
        d.loc[~d.inpatient_check.eq(True),outcomes[1]]=np.nan
        t=read(source,CLIMATE,exp,2018,'exposure_year')
        tx='heat_rel95_ge15';outcome=outcomes[1]
        threshold=lambda d:binary(d[exp[0]],lambda v:v>=15)
    assert d.pm25_lag1_exposure_year.eq(2018).all() and d[['ses_reference_year','baseline_year','baseline_weather_year']].eq(2016).all().all()
    d=d.merge(t,on='county_fips',validate='one_to_one',how='left')
    assert len(d)==3108 and d[exp].notna().all().all()
    d[tx]=threshold(d)
    publish(source,slug,d,tx,outcome,CANDIDATES,[NATIONAL,CLIMATE],
        'US contiguous counties: baseline ends by 2016, exposure 2018, outcome 2019. Equal unit weight; threshold is an illustrative binary comparison, not a health standard.')

def main():
    p=argparse.ArgumentParser();p.add_argument('--source',type=pathlib.Path,required=True)
    p.add_argument('--tracks',nargs='+',choices=['02-wildfire-smoke','03-extreme-heat'],required=True)
    a=p.parse_args()
    for slug in a.tracks: climate(a.source,slug)
if __name__=='__main__':main()
