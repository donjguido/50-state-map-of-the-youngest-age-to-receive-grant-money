import json,glob,os
import os
HERE=os.path.dirname(os.path.abspath(__file__))
D=os.path.join(HERE,'..','research')
names={}
S={}
for f in sorted(glob.glob(D+'/*.json')):
    d=json.load(open(f)); S[d['abbr']]=d
# Youngest age a young person can sign a grant agreement they cannot later undo, by best available route
# code: value for sorting/colour; label; route
B={
'AK':(16,'16','Court removal of disabilities (16+)'),
'AL':(18,'18','Statute lets 18-year-olds contract though majority is 19'),
'AR':(16,'16','Circuit court removal of disability (16+)'),
'AZ':(16,'16','Court emancipation (16+)'),
'CA':(14,'14','Court emancipation (14+)'),
'CO':(18,'18','Age of majority; no emancipation statute'),
'CT':(16,'16','Court emancipation (16+)'),
'DC':(18,'18','Age of majority; no emancipation statute found'),
'DE':(18,'18','Age of majority; no emancipation statute found'),
'FL':(16,'16','Court removal of disabilities of nonage (16+)'),
'GA':(0,'Any age','Minor who does business as an adult with parent permission is bound (business statute); emancipation 16+'),
'HI':(16,'16','Court emancipation (16+)'),
'IA':(16,'16','Emancipation (16+); “engaged in business as an adult” bars disaffirmance'),
'ID':(18,'18','Age of majority; no emancipation statute found'),
'IL':(16,'16','Partial emancipation (16+)'),
'IN':(0,'Any age','Court may approve a specific transaction for a minor (protective order); partial emancipation'),
'KS':(0,'Any age','Court may confer adult contract rights (K.S.A. 38-108), no age floor in section; business-as-adult rule'),
'KY':(18,'18','Age of majority; no general emancipation statute'),
'LA':(0,'Any age','Contracts “for a purpose related to his business” cannot be rescinded; limited emancipation by parents at 16+'),
'MA':(18,'18','Age of majority; no emancipation statute'),
'MD':(18,'18','Age of majority; no emancipation statute found'),
'ME':(16,'16','16+ have capacity for scientific/literary education; emancipation 16+'),
'MI':(16,'16','Court emancipation (16+)'),
'MN':(18,'18','Age of majority; no emancipation statute'),
'MO':(18,'18','Age of majority; no emancipation statute found'),
'MS':(0,'Any age','Chancery court may remove minority for “some particular act”; 18–20 can contract over personal property'),
'MT':(16,'16','Limited emancipation (16+)'),
'NC':(16,'16','Court emancipation (16+)'),
'ND':(18,'18','Age of majority; no emancipation statute found'),
'NE':(16,'16','Court emancipation (16+); 18-year-olds can contract though majority is 19'),
'NH':(16,'16','Court emancipation, incl. limited (16+)'),
'NJ':(18,'18','Age of majority; no emancipation statute'),
'NM':(16,'16','Court emancipation (16+)'),
'NV':(16,'16','Court emancipation (16+)'),
'NY':(18,'18','Age of majority; no emancipation statute'),
'OH':(18,'18','Age of majority; no emancipation statute'),
'OK':(0,'Any age','District court may confer adult rights for specified acts; no age floor seen'),
'OR':(16,'16','Court emancipation (16+)'),
'PA':(18,'18','Age of majority; no emancipation statute'),
'RI':(18,'18','Age of majority; no emancipation statute'),
'SC':(18,'18','Age of majority; no emancipation statute'),
'SD':(16,'16','Emancipation (16+); contracts made at 16+ can be undone only by giving back the money'),
'TN':(0,'Any age','Chancery court may remove minority for a particular act or business, no floor seen'),
'TX':(16,'16','Court removal of disabilities of minority (16+)'),
'UT':(16,'16','Court emancipation (16+)'),
'VA':(16,'16','Court emancipation (16+); minor trading as a business bound to business creditors'),
'VT':(16,'16','Court emancipation (16+)'),
'WA':(16,'16','Court emancipation (16+)'),
'WI':(18,'18','Age of majority; no emancipation statute'),
'WV':(16,'16','Court emancipation (16+)'),
'WY':(17,'17','Court emancipation (17+)'),
}
BANK_JOINT={'KS','OK','SD','DC','WY'}
NP_DIR18={'FL':'18 (one 501(c)(3) director may be 15+)','GA':'18','NV':'18','NJ':'18','NY':'18 (16+ on some youth boards)','PA':'18 (16–17 on advisory committee only)','UT':'18'}
NP_INC18={'AK':'19','IL':'18','MA':'18','MD':'18','MN':'18','NH':'18','ND':'18','OR':'18','SD':'18','VT':'18'}
STAT_HOOK={'ID','MT','ND','OK','SD'}  # minor cannot disaffirm obligations under express statutory authority
COURT_MODEL={'CA','FL','IL','KS','NC','NY','TX'}  # court-approval regime for minors' creative/athletic contracts
BONUS={'ME':5,'SD':5,'VA':3,'IA':3,'UT':0}
rows=[]
for ab,d in S.items():
    code,lab,route=B[ab]
    bc=d['bank_account'].get('confidence')
    if ab in BANK_JOINT: bank='With an adult on the account'; bpts=3
    elif ab=='GA': bank='16+ on own'; bpts=12
    elif bc=='medium': bank='Any age (statute, medium confidence)'; bpts=10
    else: bank='Any age'; bpts=15
    ut=d['utma'].get('termination_age_default')
    upts={18:10,21:5}.get(ut,3)
    dirf=NP_DIR18.get(ab,'No age floor in statute'); incf=NP_INC18.get(ab,'No age floor stated')
    if ab in ('PA',): npts=2
    elif ab in ('FL','NY'): npts=6
    elif ab in NP_DIR18: npts=0
    elif ab in NP_INC18: npts=10
    else: npts=15
    kpts={0:28,14:25,16:20,17:12,18:5}[code]
    if ab in ('GA','LA'): kpts=30
    extra=BONUS.get(ab,0)+(3 if ab in STAT_HOOK else 0)+(3 if ab in COURT_MODEL else 0)
    aom=d['age_of_majority']['age']; pen={19:-2,21:-5}.get(aom,0)
    raw=kpts+bpts+upts+npts+extra+pen
    confs=[d[k].get('confidence') for k in ('age_of_majority','utma','emancipation','bank_account','nonprofit_directors')]
    overall='low' if 'low' in confs else ('medium' if 'medium' in confs else 'high')
    rows.append(dict(abbr=ab,state=d['state'],aom=aom,bind_code=code,bind=lab,route=route,bank=bank,utma=ut,
        np_dir=dirf,np_inc=incf,stat_hook=ab in STAT_HOOK,court_model=ab in COURT_MODEL,raw=raw,conf=overall,src=d))
mx=max(r['raw'] for r in rows); mn=min(r['raw'] for r in rows)
for r in rows: r['score']=round(100*(r['raw']-mn)/(mx-mn))
rows.sort(key=lambda r:(-r['score'],r['state']))
for i,r in enumerate(rows,1): r['rank']=i
json.dump(rows,open(os.path.join(HERE,'rows.json'),'w'),ensure_ascii=False,indent=0)
for r in rows: print(r['rank'],r['abbr'],r['score'],r['bind'],r['bank'][:12],r['utma'],r['np_dir'][:6],r['np_inc'][:6],r['conf'])
