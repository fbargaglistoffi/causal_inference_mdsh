"""Rebuild compact, auditable teaching extracts from local course panels."""
import argparse, hashlib, json, pathlib
import pandas as pd
import numpy as np
import build_air_smoke
import build_heat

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

def publish(source, slug, data, tx, outcome, covars, source_files, design, extra=None):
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
    # The existing app fits unscaled logistic regression. Express income in $1000
    # (same information, improved numerical conditioning); preserve dollars in
    # research data. The unit conversion is recorded explicitly.
    income='saipe_median_household_income_usd'
    new_income='saipe_median_household_income_kusd'
    assert income in model
    model[income]=model[income]/1000
    model=model.rename(columns={income:new_income})
    # Put the baseline rate on a similar numerical scale for propensity fits.
    # The outcome and both research rates stay per 100,000.
    prior='preventable_stays_2015_per_100k'
    new_prior='preventable_stays_2015_per_1000'
    model[prior]=model[prior]/100
    model=model.rename(columns={prior:new_prior})
    model_covars=list(model.columns[3:])
    assert 20<=len(model)<=5000 and model[tx].nunique()==2 and not model.isna().any().any()
    assert model.unit_id.is_unique and np.isfinite(model.select_dtypes('number')).all().all()
    model.to_csv(dest/'no_code.csv',index=False)
    reread=pd.read_csv(dest/'no_code.csv',float_precision='round_trip')
    assert reread.shape==model.shape and not reread.isna().any().any()
    assert reread[tx].value_counts().to_dict()==model[tx].value_counts().to_dict()
    result={'source_repository':'course-local panels/data/processed',
            'source_provenance_revision':SOURCE_COMMIT,'input_sha256':{f:digest(source/'data/processed'/f) for f in source_files},
            'design':design,'treatment':tx,'outcome':outcome,'candidate_covariates':model_covars,'research_candidate_covariates':covars,
            'no_code_unit_conversion':{'saipe_median_household_income_kusd':'saipe_median_household_income_usd / 1000',
                                       new_prior:prior+' / 100'},
            'research_rows':len(data),'no_code_rows':len(model),'excluded_in_no_code':int((~n).sum()),
            'treatment_counts_no_code':{str(k):int(v) for k,v in model[tx].value_counts().items()},
            'missing_by_field_research':{k:int(v) for k,v in data.isna().sum().items()},
            'file_sha256':{f:digest(dest/f) for f in ['research.csv.gz','no_code.csv']}}
    result.update(extra or {})
    (dest/'validation.json').write_text(json.dumps(result,indent=2)+'\n')
    print(slug,len(data),len(model),result['treatment_counts_no_code'],flush=True)

def maternal(source):
    """Retain the balanced birth panel. The general app would sample at 5,000."""
    dest = ROOT / '04-maternal-health'
    timing = ['year','pm25_lag1_exposure_year','ses_reference_year','baseline_year',
              'baseline_weather_year','maternal_reference_year']
    covars = SES + ['smoking_pct','nh_black_pct','hispanic_pct','female_pct'] + WEATHER
    outcomes = [v+s for v in ('preterm_birth','low_birth_weight','gestational_diabetes',
                               'gestational_hypertension') for s in ('_pct','_denom')]
    prior = ['prior_prepregnancy_obesity_pct','prior_prepregnancy_overweight_obesity_pct',
             'prior_smoking_during_pregnancy_pct']
    directory = source/'data/processed'
    keys = ['county_fips','year']
    w, y = 'pm25_mean_gt9', 'preterm_birth_pct'
    cols = ['county_fips','county_name','state','pm25_lag1_ug_m3']+timing+outcomes+covars+prior
    d = pd.read_csv(directory/BIRTHS, usecols=cols, dtype={'county_fips':str},
                    float_precision='round_trip').sort_values(keys).reset_index(drop=True)
    assert d.county_fips.str.fullmatch(r'\d{5}').all()
    assert not d.duplicated(keys).any() and d.county_fips.nunique()==574
    assert d.groupby('year').size().to_dict()=={year:574 for year in range(2016,2025)}
    assert d.pm25_lag1_exposure_year.eq(d.year-1).all()
    for v in ['baseline_year','ses_reference_year','baseline_weather_year']:
        assert d[v].eq(d.year-3).all()
    for field in timing:
        d[field] = d[field].astype('Int64')
    # Preserve secondary measures and their original missingness in the research file.
    heat = ['heat_tmax_rel95_days','heat_tmax_abs95f_days','heat_index_abs100f_days']
    h = pd.read_csv(directory/CLIMATE, usecols=['county_fips','exposure_year']+heat,
                    dtype={'county_fips':str}, float_precision='round_trip')
    d = d.merge(h, left_on=['county_fips','pm25_lag1_exposure_year'],
                right_on=['county_fips','exposure_year'], how='left', validate='one_to_one')
    assert d.exposure_year.eq(d.year-1).all()
    d.insert(0,'unit_id','county_'+d.county_fips+'_'+d.year.astype(str))
    d[w] = binary(d.pm25_lag1_ug_m3,lambda v:v>9)
    d['heat_rel95_ge15'] = binary(d.heat_tmax_rel95_days,lambda v:v>=15)
    classroom = d[['unit_id',w,y,'county_fips','state','year','pm25_lag1_exposure_year',
                   'pm25_lag1_ug_m3','preterm_birth_denom']]
    assert not classroom.isna().any().any() and classroom.unit_id.is_unique
    assert d[w].sum()==375 and d.groupby('county_fips')[w].nunique().eq(2).sum()==205
    d.to_csv(dest/'research.csv.gz', index=False, compression={'method':'gzip','mtime':0})
    classroom.to_csv(dest/'no_code.csv', index=False)
    info = dict(
        source_repository='course-local panels/data/processed',
        source_provenance_revision=SOURCE_COMMIT,
        input_sha256={f:digest(directory/f) for f in [BIRTHS,CLIMATE]},
        design='2016–2024 birth years. Previous calendar-year county mean PM2.5 >9 vs <=9 ug/m3. Each county-year has equal weight.',
        calculator='study-intervals.html?track=4', treatment=w, outcome=y,
        fixed_effects=['county_fips','year'], cluster='state', interval='CR1 with t(G-1)',
        sensitivity='Refit after excluding California, retaining every year.',
        research_rows=len(d), no_code_rows=len(classroom), excluded_in_no_code=0,
        counties=d.county_fips.nunique(), clusters=d.state.nunique(),
        counties_in_both_groups=int(d.groupby('county_fips')[w].nunique().eq(2).sum()),
        treatment_counts_no_code={str(k):int(v) for k,v in d[w].value_counts().items()},
        above_9_by_birth_year={str(k):int(v) for k,v in d.groupby('year')[w].sum().items()},
        missing_by_field_research={k:int(v) for k,v in d.isna().sum().items()},
        file_sha256={f:digest(dest/f) for f in ['research.csv.gz','no_code.csv']})
    (dest/'validation.json').write_text(json.dumps(info,indent=2,ensure_ascii=False)+'\n')
    print(dest.name,len(d),info['treatment_counts_no_code'],flush=True)

def access(source):
    slug='05-healthcare-access'
    prior='preventable_stays_2015_per_100k'
    y='preventable_stays_per_100k'
    x='primary_care_per_100k'
    covars=SES+DEM+['uninsured_under65_pct','unemployment_pct',prior]
    # The 2018 national panel row holds baseline covariates ending by 2015.
    timing=['ses_reference_year','baseline_year']
    b=read(source,NATIONAL,timing+covars[:-1],2018).drop(columns='year')
    assert b[timing].eq(2015).all().all()
    early=read(source,TRENDS,[y],2015).rename(columns={y:prior,'year':'prior_stays_year'})
    physicians=read(source,TRENDS,[x],2016).rename(columns={'year':'exposure_year'})
    outcome=read(source,NATIONAL,[y],2019)
    d=outcome
    for part in [physicians,b,early]:
        d=d.merge(part,on='county_fips',how='left',validate='one_to_one')
    assert len(d)==3108 and d.exposure_year.eq(2016).all() and d.prior_stays_year.eq(2015).all()
    assert d[x].notna().sum()==2899

    # A blank residents-per-physician ratio can coexist with an explicit zero
    # count. Only the latter with a positive population establishes zero density.
    evidence=ROOT/slug/'sources/physician_zeros_2016.csv'
    zeros=pd.read_csv(evidence,dtype={'county_fips':str})
    assert zeros.county_fips.nunique()==len(zeros)==199 and zeros.year.eq(2016).all()
    assert zeros.physicians.eq(0).all() and zeros.population.gt(0).all()
    known=d.county_fips.isin(zeros.county_fips)
    assert known.sum()==199 and d.loc[known,x].isna().all()
    d.loc[known,x]=0
    d['primary_care_zero_reported']=binary(d[x],lambda v:v==0)
    d['primary_care_lt60']=binary(d[x],lambda v:v<60)
    use=d[[x,y,*covars]].notna().all(axis=1)
    assert d[x].isna().sum()==10 and use.sum()==3059 and (known & use).sum()==168
    publish(source,slug,d,'primary_care_lt60',y,covars,[NATIONAL,TRENDS],
        '2016 primary-care physicians per 100,000 residents, below 60 versus at least 60. Compare 2019 age-adjusted preventable stays with 2015 rates in the same counties.',
        extra={'local_sources_sha256':{evidence.name:digest(evidence)},
               'documented_zero_research':int(known.sum()),'documented_zero_no_code':int((known & use).sum()),
               'prior_outcome':prior,'cluster':'state FIPS from unit_id','calculator':'study-intervals.html?track=5'})

def main():
    p=argparse.ArgumentParser();p.add_argument('--source',type=pathlib.Path,default=ROOT/'panels')
    p.add_argument('--tracks',nargs='+',choices=['01-air-pollution','02-wildfire-smoke','03-extreme-heat','04-maternal-health','05-healthcare-access'],required=True)
    a=p.parse_args()
    for slug in a.tracks:
        if slug=='01-air-pollution': build_air_smoke.air(a.source)
        elif slug=='02-wildfire-smoke': build_air_smoke.smoke()
        elif slug=='03-extreme-heat': build_heat.heat()
        elif slug=='04-maternal-health': maternal(a.source)
        elif slug=='05-healthcare-access': access(a.source)
if __name__=='__main__':main()
