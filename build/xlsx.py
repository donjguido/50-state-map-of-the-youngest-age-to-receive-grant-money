import json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter
import os
HERE=os.path.dirname(os.path.abspath(__file__))
rows=json.load(open(os.path.join(HERE,'rows.json')))
def j(x): return x or ''
def exc(d): return '\n'.join(f"• {e.get('what','')} ({e.get('cite','')}; {e.get('confidence','')})" for e in (d.get('contract_exceptions') or []))
def amd(d): return '\n'.join(f"• {a.get('proposal','')} [{a.get('cite','')}]" for a in (d.get('amendable') or []))
def amdurls(d): return '\n'.join(a.get('url') or '' for a in (d.get('amendable') or []) if a.get('url'))
def excurls(d): return '\n'.join(e.get('url') or '' for e in (d.get('contract_exceptions') or []) if e.get('url'))
cols=[
('Rank',lambda r:r['rank']),('State',lambda r:r['state']),('Abbr',lambda r:r['abbr']),('Welcome score (0–100)',lambda r:r['score']),
('Overall confidence',lambda r:r['conf']),
('Paid to a parent or UTMA custodian for the young person',lambda r:'Any age'),
('Youngest age to sign a grant agreement they cannot undo',lambda r:r['bind']),('How (route)',lambda r:r['route']),
('Deposit into own bank account',lambda r:r['bank']),('UTMA money handed over at (default)',lambda r:r['utma']),
('Nonprofit director age floor',lambda r:r['np_dir']),('Nonprofit incorporator age floor',lambda r:r['np_inc']),
('Age of majority',lambda r:r['aom']),('Age of majority: note',lambda r:j(r['src']['age_of_majority'].get('note'))),
('Age of majority: cite',lambda r:j(r['src']['age_of_majority'].get('cite'))),('Age of majority: link',lambda r:j(r['src']['age_of_majority'].get('url'))),('Age of majority: confidence',lambda r:j(r['src']['age_of_majority'].get('confidence'))),
('Contracts (general rule)',lambda r:j(r['src']['contracts'].get('note'))),('Contracts: cite',lambda r:j(r['src']['contracts'].get('cite'))),('Contracts: link',lambda r:j(r['src']['contracts'].get('url'))),('Contracts: confidence',lambda r:j(r['src']['contracts'].get('confidence'))),
('Contracts minors cannot undo (exceptions)',lambda r:exc(r['src'])),('Exceptions: links',lambda r:excurls(r['src'])),
('Bank account: note',lambda r:j(r['src']['bank_account'].get('note'))),('Bank: cite',lambda r:j(r['src']['bank_account'].get('cite'))),('Bank: link',lambda r:j(r['src']['bank_account'].get('url'))),('Bank: confidence',lambda r:j(r['src']['bank_account'].get('confidence'))),
('UTMA: note',lambda r:j(r['src']['utma'].get('termination_range'))),('UTMA: cite',lambda r:j(r['src']['utma'].get('cite'))),('UTMA: link',lambda r:j(r['src']['utma'].get('url'))),('UTMA: confidence',lambda r:j(r['src']['utma'].get('confidence'))),
('Emancipation: note',lambda r:j(r['src']['emancipation'].get('note'))),('Emancipation: minimum age',lambda r:r['src']['emancipation'].get('min_age') if r['src']['emancipation'].get('min_age') is not None else ('no floor stated' if r['src']['emancipation'].get('statute') else 'no statute')),('Emancipation: cite',lambda r:j(r['src']['emancipation'].get('cite'))),('Emancipation: link',lambda r:j(r['src']['emancipation'].get('url'))),('Emancipation: confidence',lambda r:j(r['src']['emancipation'].get('confidence'))),
('Nonprofit: note',lambda r:j(r['src']['nonprofit_directors'].get('note'))),('Nonprofit: cite',lambda r:j(r['src']['nonprofit_directors'].get('cite'))),('Nonprofit: link',lambda r:j(r['src']['nonprofit_directors'].get('url'))),('Nonprofit: confidence',lambda r:j(r['src']['nonprofit_directors'].get('confidence'))),
('LLC: note',lambda r:j(r['src']['llc'].get('note'))),('LLC: confidence',lambda r:j(r['src']['llc'].get('confidence'))),
('Statutes that could be amended',lambda r:amd(r['src'])),('Amendment links',lambda r:amdurls(r['src'])),
('Distinctive points',lambda r:j(r['src'].get('notes'))),('Assessment',lambda r:j(r['src'].get('welcome_points'))),
]
wb=Workbook()
H=Font(bold=True,color='FFFFFF'); HF=PatternFill('solid',fgColor='0B1433'); W=Alignment(wrap_text=True,vertical='top')
# Profile sheet
p=wb.active; p.title='State profile'
t=wb.create_sheet('Table')
for c,(h,_) in enumerate(cols,1):
    x=t.cell(1,c,h); x.font=H; x.fill=HF; x.alignment=W
srt=sorted(rows,key=lambda r:r['state'])
for i,r in enumerate(srt,2):
    for c,(h,f) in enumerate(cols,1):
        v=f(r); x=t.cell(i,c,v); x.alignment=W
        if h.endswith('link') and v: x.hyperlink=v; x.font=Font(color='1757AC',underline='single')
for c in range(1,len(cols)+1): t.column_dimensions[get_column_letter(c)].width=14 if c<6 else 36
t.freeze_panes='C2'; t.auto_filter.ref=f"A1:{get_column_letter(len(cols))}{len(rows)+1}"
n=len(rows)+1
p['A1']='Minors receiving grant money: state profile'; p['A1'].font=Font(bold=True,size=16)
p['A2']='Pick a state in B3 (drop-down). Everything below fills in from the Table sheet. Links open the statute page that was read.'
p['A3']='State'; p['A3'].font=Font(bold=True); p['B3']='California'
p['B3'].fill=PatternFill('solid',fgColor='F7E463'); p['B3'].font=Font(bold=True,size=13)
dv=DataValidation(type='list',formula1=f"=Table!$B$2:$B${n}",allow_blank=False); p.add_data_validation(dv); dv.add('B3')
r0=5
for k,(h,_) in enumerate(cols):
    if h in ('State',): continue
    row=r0+k
    col=get_column_letter(k+1)
    p.cell(row,1,h).font=Font(bold=True); p.cell(row,1).alignment=W
    f=f'=INDEX(Table!${col}$2:${col}${n},MATCH($B$3,Table!$B$2:$B${n},0))'
    if h.endswith('link'):
        f=f'=IF({f[1:]}&""="","(none read)",HYPERLINK({f[1:]}))'
    else:
        f=f+'&""'
    p.cell(row,2,f).alignment=W
p.column_dimensions['A'].width=44; p.column_dimensions['B'].width=110
# Ranking
rk=wb.create_sheet('Ranking')
hd=['Rank','State','Welcome score','Youngest age, binding agreement','Own bank account','UTMA handed over at','Nonprofit director floor','Confidence']
for c,h in enumerate(hd,1): x=rk.cell(1,c,h); x.font=H; x.fill=HF
for i,r in enumerate(rows,2):
    for c,v in enumerate([r['rank'],r['state'],r['score'],r['bind'],r['bank'],r['utma'],r['np_dir'],r['conf']],1): rk.cell(i,c,v)
for c,w in enumerate([7,18,14,28,30,18,36,12],1): rk.column_dimensions[get_column_letter(c)].width=w
# Counts
ct=wb.create_sheet('Counts')
from collections import Counter
def put(title,cnt,start):
    ct.cell(start,1,title).font=Font(bold=True)
    for i,(k,v) in enumerate(cnt,1): ct.cell(start+i,1,str(k)); ct.cell(start+i,2,v)
    return start+len(cnt)+2
s=1
s=put('Youngest age to sign a grant agreement they cannot undo (states)',sorted(Counter(r['bind'] for r in rows).items(),key=lambda kv:(kv[0]!='Any age',kv[0])),s)
s=put('Deposit into own bank account (states)',Counter(r['bank'].split(' (')[0] for r in rows).most_common(),s)
s=put('UTMA handed over at, default (states)',sorted(Counter(r['utma'] for r in rows).items()),s)
s=put('Nonprofit director floor (states)',Counter('18+' if r['np_dir']!='No age floor in statute' else 'No floor' for r in rows).most_common(),s)
s=put('Nonprofit incorporator floor (states)',Counter('18+ (AK 19+)' if r['np_inc']!='No age floor stated' else 'No floor stated' for r in rows).most_common(),s)
ct.column_dimensions['A'].width=60
# Federal
fd=wb.create_sheet('Federal overlays')
fed=json.load(open(os.path.join(HERE,'federal.json')))
for c,h in enumerate(['Rule','What it means for youth grants','Link'],1): x=fd.cell(1,c,h); x.font=H; x.fill=HF
for i,f in enumerate(fed,2):
    fd.cell(i,1,f['rule']); fd.cell(i,2,f['text']).alignment=W; x=fd.cell(i,3,f['url']); x.hyperlink=f['url']; x.font=Font(color='1757AC',underline='single')
fd.column_dimensions['A'].width=34; fd.column_dimensions['B'].width=100; fd.column_dimensions['C'].width=50
# Method
m=wb.create_sheet('Method and caveats')
for i,l in enumerate(open(os.path.join(HERE,'method.txt')).read().split('\n'),1): m.cell(i,1,l).alignment=Alignment(wrap_text=True)
m.column_dimensions['A'].width=140
wb.save(os.path.join(HERE,'..','Youth-grant-age-map-50-states.xlsx'))
print('saved')
