"""Rebuild selected public-use SUPPORT RHC variables from the pinned causal_app data."""
import argparse,hashlib,json,pathlib
import pandas as pd,numpy as np
ROOT=pathlib.Path(__file__).resolve().parents[1]
PIN='69f6e80d106f5b992652a3ef0cb2f470cd21ddbc'
BLOB='c579c42f9be60290ad653eac1fe17ea299a35883'
HX=['cardiohx','chfhx','dementhx','chrpulhx','renalhx','liverhx','malighx']
# Source includes exact hospitalization dates and ID columns; never read or copy them.
COLS=['age','sex','swang1','dth30','cat1','cat2','aps1','scoma1','meanbp1','edu',*HX]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def build(path):
    raw=path.read_bytes()
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\x00'+raw).hexdigest()==BLOB
    del raw
    t=pd.read_csv(path,usecols=COLS)
    assert len(t)==5735 and set(t.swang1)=={'RHC','No RHC'} and set(t.dth30)=={'Yes','No'} and set(t.sex)=={'Female','Male'}
    t.insert(0,'unit_id',[f'public_row_{i:04d}' for i in range(1,len(t)+1)])
    t['rhc_day1']=t.swang1.map({'RHC':1,'No RHC':0})
    t['death_30d']=t.dth30.map({'Yes':1,'No':0})
    t['male']=t.sex.map({'Male':1,'Female':0})
    assert t.rhc_day1.sum()==2184 and t.death_30d.sum()==1918
    d=t.drop(columns=['swang1','dth30','sex'])
    # Include diagnosis dummies with acute respiratory failure as reference (not every category).
    diag={'CHF':'dx_chf','COPD':'dx_copd','Cirrhosis':'dx_cirrhosis','Coma':'dx_coma','Colon Cancer':'dx_colon_cancer','Lung Cancer':'dx_lung_cancer','MOSF w/Malignancy':'dx_mosf_malignancy','MOSF w/Sepsis':'dx_mosf_sepsis'}
    assert set(d.cat1)==set(diag)|{'ARF'}
    for v,k in diag.items():d[k]=(d.cat1==v).astype(int)
    # Pre-analysis support check: three malignancy-related primary categories are
    # very small separately among older patients. Coarsen these for the demonstration;
    # keep full categories in research data for alternative design.
    malignancy=['dx_colon_cancer','dx_lung_cancer','dx_mosf_malignancy']
    d['dx_malignancy_related']=d[malignancy].sum(axis=1)
    cv=['age','male',*HX,*[v for v in diag.values() if v not in malignancy],'dx_malignancy_related']
    # Prespecified teaching population: older adults. Clinical severity measures recorded
    # during day 1 remain available in research data but are not assumed pre-treatment.
    eligible=d.age.ge(65)
    model=d.loc[eligible,['unit_id','rhc_day1','death_30d',*cv]].dropna()
    assert len(model)==2737 and model.rhc_day1.nunique()==2 and model.death_30d.nunique()==2
    assert model.unit_id.is_unique and np.isfinite(model.select_dtypes('number')).all().all()
    p=ROOT/'08-personalized-medicine';p.mkdir(exist_ok=True)
    d.to_csv(p/'research.csv.gz',index=False,compression={'method':'gzip','mtime':0})
    model.to_csv(p/'no_code.csv',index=False)
    reread=pd.read_csv(p/'no_code.csv')
    assert len(reread)==len(model) and not reread.isna().any().any()
    out=dict(source='https://hbiostat.org/data/repo/rhc',mirror=f'https://github.com/fbargaglistoffi/causal_app/blob/{PIN}/data/rhc.csv',
             mirror_git_blob_sha=BLOB,source_sha256=sha(path),research_rows=len(d),no_code_rows=len(model),
             design='Observational SUPPORT RHC cohort; day-1 RHC vs no RHC; 30-day mortality. No-code target is recorded age >=65.',
             no_code_excluded_age_lt65=int((~eligible).sum()),no_code_excluded_missing=int(eligible.sum()-len(model)),
             treatment='rhc_day1',outcome='death_30d',candidate_covariates=cv,
             treatment_counts_no_code={str(k):int(v) for k,v in model.rhc_day1.value_counts().items()},
             event_counts_no_code={str(k):int(v) for k,v in model.death_30d.value_counts().items()},
             missing_by_field_research={c:int(v) for c,v in d.isna().sum().items()},
             file_sha256={f:sha(p/f) for f in ['research.csv.gz','no_code.csv']})
    (p/'validation.json').write_text(json.dumps(out,indent=2)+'\n')
    print('RHC',len(d),len(model),out['treatment_counts_no_code'],out['event_counts_no_code'])
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=pathlib.Path,required=True)
    build(p.parse_args().source)
