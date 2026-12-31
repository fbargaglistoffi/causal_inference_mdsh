"""Build small, de-identified teaching extracts from the two CC0 trial replication releases.

Supply the original public Dataverse analysis_claims.dta and the CARES replication ZIP.
No original record identifiers, exact dates, locations below study wave, or free text
are written to the teaching CSVs. Source and output hashes are recorded.
"""
import argparse, hashlib, json, pathlib, zipfile, io
import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
CAMDEN_DOI = 'https://doi.org/10.7910/DVN/ZJVVQZ'
CARES_DOI = 'https://doi.org/10.7910/DVN/28273'
CAMDEN_SOURCE_MD5 = '9ae3e6f7ce8dfceb02f6f8d423da01da'
CARES_ZIP_MD5 = '45fc8838820080e9543ef8c09d9a675b'

def digest(path, algo='sha256'):
    h = hashlib.new(algo)
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1024*1024), b''):
            h.update(b)
    return h.hexdigest()

def binary(v, scale=1):
    assert set(v.dropna().unique()) <= {0, scale}, v.name
    return (v / scale).astype('Int64')

def count(v):
    return {str(int(k)): int(n) for k,n in v.value_counts().items()}

def emit(track, d, eligible, treatment, outcome, cv, extra):
    assert d.unit_id.is_unique and eligible.index.equals(d.index)
    assert not d.unit_id.isna().any()
    model = d.loc[eligible, ['unit_id',treatment,outcome,*cv]].dropna()
    assert set(model[treatment]) == {0,1} and set(model[outcome]) == {0,1}
    assert model.unit_id.is_unique and 20<=len(model)<=5000
    assert np.isfinite(model.select_dtypes('number').to_numpy(dtype=float)).all()
    assert all(pd.api.types.is_numeric_dtype(model[c]) for c in model.columns[1:])
    path = ROOT / track
    path.mkdir(parents=True, exist_ok=True)
    d.to_csv(path/'research.csv.gz', index=False, compression={'method':'gzip','mtime':0})
    model.to_csv(path/'no_code.csv', index=False)
    raw = pd.read_csv(path/'research.csv.gz', float_precision='round_trip')
    no = pd.read_csv(path/'no_code.csv', float_precision='round_trip')
    expected = raw.loc[eligible, list(no.columns)].dropna()
    pd.testing.assert_frame_equal(no.reset_index(drop=True), expected.reset_index(drop=True),
                                  check_dtype=False, check_exact=False, rtol=1e-12, atol=1e-12)
    assert not no.isna().any().any()
    report = dict(**extra, research_rows=len(d), no_code_rows=len(model),
                  no_code_eligible_rows=int(eligible.sum()),
                  no_code_excluded_design=int((~eligible).sum()),
                  no_code_excluded_missing=int(eligible.sum()-len(model)),
                  treatment=treatment, outcome=outcome, candidate_covariates=cv,
                  treatment_counts_no_code=count(model[treatment]),
                  event_counts_no_code=count(model[outcome]),
                  event_counts_by_arm_no_code={
                      str(int(w)): {'n':len(g), 'events':int(g[outcome].sum())}
                      for w,g in model.groupby(treatment)},
                  missing_by_field_research={c:int(v) for c,v in d.isna().sum().items()},
                  file_sha256={f:digest(path/f) for f in ['research.csv.gz','no_code.csv']})
    (path/'validation.json').write_text(json.dumps(report,indent=2)+'\n')
    print(track, len(d), len(no), report['treatment_counts_no_code'], report['event_counts_by_arm_no_code'])

def camden(source):
    assert digest(source,'md5') == CAMDEN_SOURCE_MD5, 'Unexpected Camden source version'
    # Published analysis data are already the 782-patient sample, not the 800 randomized.
    # Restore any missingness marked by the original authors' missingness indicators.
    fields = {
        'male': ('Imale_100','Imale_100_miss',100),
        'age_45_64': ('Iagebucket4564_100','Imissing_age_claims',100),
        'age_65_plus': ('Iagebucket65_100','Imissing_age_claims',100),
        'has_primary_care_provider': ('Ihas_pcp_100','Ihas_pcp_100_miss',100),
        'usual_care_ed_or_urgent': ('Iusual_ed_100','Iusual_ed_100_miss',100),
        'high_school_graduate': ('Ihs_graduate_100','Ihs_graduate_100_miss',100),
        'self_rated_poor_health': ('Iself_health_poor_100','Iself_health_poor_100_miss',100),
        'mobility_needs_help': ('Imobility_needshelp_100','Imobility_needshelp_100_miss',100),
        'medicaid_at_index': ('Imedicaid_100','Imedicaid_100_miss',100),
        'index_asthma': ('Iasthma_100','Iasthma_100_miss',100),
        'index_heart_failure': ('Ichf_100','Ichf_100_miss',100),
        'index_diabetes': ('Idiabetes_100','Idiabetes_100_miss',100),
        'index_copd_emphysema': ('Icopd_emph_100','Icopd_emph_100_miss',100),
    }
    prior = {'prior_admissions_0_180d':('pre_ie_admit_cnt_180_IP','pre_ie_admit_cnt_180_IP_miss'),
             'prior_admissions_181_365d':('preie_admit_cnt_181t365_IP','preie_admit_cnt_181t365_IP_miss')}
    outcomes={'readmission_30d':('Ipost_ie_admit_30_IP_100','Isample_30'),
              'readmission_90d':('Ipost_ie_admit_90_IP_100','Isample_90'),
              'readmission_365d':('Ipost_ie_admit_365_IP_100','Isample_365')}
    cols=['RCT_ID_TV2','Iconsented','Itreatment','Icontrol','Isample_180','Ipost_ie_admit_180_IP_100',
          'Iagebucket44_100','post_ie_admit_cnt_180_IP','Ireadmit2_180_100',
          'post_ie_days_cnt_180_IP']
    cols += [c for v in fields.values() for c in v[:2]]
    cols += [c for v in prior.values() for c in v]
    cols += [c for v in outcomes.values() for c in v]
    t=pd.read_stata(source,columns=list(dict.fromkeys(cols)),convert_categoricals=False)
    assert len(t)==782 and t.RCT_ID_TV2.is_unique and t.RCT_ID_TV2.notna().all()
    assert t.Iconsented.eq(1).all() and t.Isample_180.eq(1).all()
    assert (t.Itreatment+t.Icontrol).eq(1).all()
    assert count(t.Itreatment)=={'1':393,'0':389}
    d=pd.DataFrame({'unit_id':[f'public_row_{i:04d}' for i in range(1,len(t)+1)],
                    'hotspotting_offer':binary(t.Itreatment),
                    'readmission_180d':binary(t.Ipost_ie_admit_180_IP_100,100)})
    assert d.groupby('hotspotting_offer').readmission_180d.sum().to_dict()=={0:240,1:245}
    for name,(src,miss,scale) in fields.items():
        assert set(t[miss].dropna().unique()) <= {0,1}
        d[name]=binary(t[src].mask(t[miss].ne(0)),scale)
    assert (t.Iagebucket44_100+t.Iagebucket4564_100+t.Iagebucket65_100).eq(100).all()
    for name,(src,miss) in prior.items():
        d[name]=t[src].mask(t[miss].ne(0)).astype('Int64')
        assert d[name].dropna().ge(0).all()
    # These endpoints are research-only; sample availability differs at 365 days.
    for name,(src,sample) in outcomes.items():
        d[name]=binary(t[src].mask(t[sample].ne(1)),100)
    d['readmission_count_180d']=t.post_ie_admit_cnt_180_IP.astype('Int64')
    d['multiple_readmissions_180d']=binary(t.Ireadmit2_180_100,100)
    d['hospital_days_180d']=t.post_ie_days_cnt_180_IP.astype('Int64')
    cv=['male','age_45_64','age_65_plus',*prior,'has_primary_care_provider','usual_care_ed_or_urgent',
        'high_school_graduate','self_rated_poor_health','mobility_needs_help']
    eligible=pd.Series(True,index=d.index)
    # Put the default model columns first, as in the no-code format.
    head=['unit_id','hotspotting_offer','readmission_180d',*cv]
    d=d[head+[c for c in d if c not in head]]
    emit('06-camden-hotspotting',d,eligible,'hotspotting_offer','readmission_180d',cv,dict(
        source=CAMDEN_DOI,source_version='2.0',source_file='analysis_claims.dta',
        source_file_url='https://dataverse.harvard.edu/file.xhtml?fileId=6319548&version=2.0',
        license='CC0 1.0',source_md5=digest(source,'md5'),source_sha256=digest(source),
        design='RCT assignment to care coordination vs usual care; any inpatient readmission within 180 days of index discharge. Published analysis sample (782 of 800 randomized).',
        no_code_filter='all_research_rows',published_check='NEJM Table 4: control 61.70%, treatment 62.34%; 240/389 and 245/393 exactly reproduce rates.',
        original_randomized_n=800,
        source_row_identifier_check='782 unique nonmissing original random IDs; replaced by synthetic row labels',
        source_assignment_counts=count(t.Itreatment)))

def cares(archive):
    assert digest(archive,'md5')==CARES_ZIP_MD5, 'Unexpected CARES archive version'
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        member=[m for m in z.namelist() if m.endswith('/cares1yr_preanalysis.dta')]
        assert len(member)==1
        payload=z.read(member[0])
    source_hash=hashlib.sha256(payload).hexdigest()
    cols=['treatment','cues','control','finalgroup','group2','butuan1','butuan2','ampayon',
          'passedtest_1yr','found_1yr','tooktest_1yr','female','age','perday','tried_quit',
          'want_quit','clgroup','takeup']
    # Original source has no documented unique participant ID in analysis file; only a
    # public allocation cluster code. Check exact duplicate rows separately in validation.
    full=pd.read_stata(io.BytesIO(payload),convert_categoricals=False)
    assert len(full)==2000 and not full.duplicated().any()
    t=full[cols].copy(); del full,payload
    assert (t.treatment+t.cues+t.control).eq(1).all()
    assert count(t.group2)=={'1':781,'2':603,'0':616}
    assert (t.treatment.eq(1)==t.group2.eq(1)).all()
    assert (t.cues.eq(1)==t.group2.eq(2)).all()
    assert (t.control.eq(1)==t.group2.eq(0)).all()
    assert (t.butuan1+t.butuan2+t.ampayon).eq(1).all()
    assert t.clgroup.notna().all()
    for src in ['passedtest_1yr','found_1yr','tooktest_1yr']:
        assert set(t[src].dropna().unique()) <= {0,1}
    assert t.loc[t.passedtest_1yr.notna(),'tooktest_1yr'].eq(1).all()
    assert t.passedtest_1yr.notna().sum()==1161 and t.passedtest_1yr.sum()==197
    # Original Table 2/5 assumption 1: non-testers coded as no observed passage.
    # This is documented passage, not an observation that a non-tester smoked.
    tx=binary(t.treatment).mask(t.cues.eq(1))
    d=pd.DataFrame({'unit_id':[f'public_row_{i:04d}' for i in range(1,len(t)+1)],
                    'cares_offer':tx,'verified_abstinence_12m':t.passedtest_1yr.eq(1).astype('Int64'),
                    'female':binary(t.female),'age':t.age,
                    'cigarettes_per_day':t.perday,
                    'tried_quit_past_year':binary(t.tried_quit),
                    'wants_to_quit':binary(t.want_quit),
                    'assignment_arm':t.group2.map({0:'control',1:'CARES',2:'cue_cards'}),
                    'assignment_arm_detail':t.finalgroup.map({1:'CARES_deposit_collection',2:'CARES_no_collection',3:'cue_cards',4:'control'}),
                    'marketing_wave':(t.butuan1+2*t.butuan2+3*t.ampayon).astype('Int64'),
                    'allocation_cluster':[f'cluster_{i+1:04d}' for i in pd.factorize(t.clgroup,sort=False)[0]],
                    'urine_test_pass_12m':binary(t.passedtest_1yr),
                    'found_12m':binary(t.found_1yr),'took_urine_test_12m':binary(t.tooktest_1yr),
                    'cares_takeup':binary(t.takeup)})
    assert d.assignment_arm_detail.notna().all()
    assert d.loc[d.assignment_arm_detail.str.startswith('CARES'),'assignment_arm'].eq('CARES').all()
    assert d.loc[d.marketing_wave.eq(3)&d.cares_offer.eq(1),'assignment_arm_detail'].eq('CARES_deposit_collection').all()
    assert d.loc[d.marketing_wave.eq(3),'allocation_cluster'].is_unique
    # Published Table 2 uses wave 3 separately because assignment probabilities varied by wave.
    wave3=d.loc[d.marketing_wave.eq(3)]
    assert wave3.assignment_arm.value_counts().to_dict()=={'cue_cards':536,'control':531,'CARES':515}
    rates=wave3.groupby('assignment_arm').verified_abstinence_12m.mean()
    assert rates.round(3).to_dict()=={'CARES':.115,'control':.085,'cue_cards':.097}
    cv=['female','age','cigarettes_per_day','tried_quit_past_year','wants_to_quit']
    eligible=d.marketing_wave.eq(3)&d.cares_offer.notna()
    emit('07-smoking-cessation',d,eligible,'cares_offer','verified_abstinence_12m',cv,dict(
        source=CARES_DOI,source_version='2.3',source_archive='Karlan - Smoking Cessation Dataverse files.zip',
        source_archive_file_url='https://dataverse.harvard.edu/file.xhtml?persistentId=doi:10.7910/DVN/28273/W0IJ5Z&version=2.3',
        source_member=member[0],license='CC0 1.0',source_archive_md5=digest(archive,'md5'),
        source_archive_sha256=digest(archive),source_sha256=source_hash,
        design='CARES randomized offer vs usual control; no-code restricts to marketing wave 3 (Ampayon), excludes cue-card arm, and uses documented 12-month urine-test passage (non-testers coded 0; actual smoking status unknown).',
        no_code_filter='cares_wave3_two_arm',published_check='Table 2 wave 3: 515 CARES, 536 cue cards, 531 control; documented passage rates 0.115, 0.097, 0.085, reproduced from original code assumption 1.',
        source_arm_counts={'CARES':781,'cue_cards':603,'control':616},
        source_row_identifier_check='2000 rows, no exact duplicate source rows; no documented unique participant ID; synthetic row labels and synthetic allocation cluster labels',
        research_observed_urine_results=1161,research_missing_urine_results=839))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--camden',type=pathlib.Path)
    p.add_argument('--cares',type=pathlib.Path)
    a=p.parse_args()
    if not (a.camden or a.cares): p.error('provide at least one source')
    if a.camden: camden(a.camden)
    if a.cares: cares(a.cares)
