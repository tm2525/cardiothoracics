import sys,re,json,io,contextlib
sys.path.insert(0,'/tmp/w')
with contextlib.redirect_stdout(io.StringIO()): import res
h=res.h;h2=json.load(open('/tmp/w/hl_titles.json')) if 0 else {}
L=dict(l.strip().split(' ',1) for l in open('/tmp/w/lab.txt'))
NAME=json.load(open('/tmp/w/pagenames.json'))
def short(i):
    p=i.split('--')[0]
    if i.endswith('--top'): return NAME[p]
    t=h[i]
    t=re.sub(r'\s*\((TSRA|added|FRCS)[^)]*\)','',t); t=re.sub(r'^\d+\. ','',t)
    part=re.search(r'\bpart (\d+)\b',t,re.I); 
    for sep in (': ',' (',', '):
        if len(t)>44 and sep in t[12:]: t=t[:t.index(sep,12)]
    if len(t)>52: t=t[:52].rsplit(' ',1)[0]
    t=re.sub(r'(\s+(and|of|the|for|in|with|to|after|on|a|from|by|versus|or))+$','',t).rstrip(',:;( ')
    if part and 'part' not in t.lower(): t+=' part '+part[1]
    return t.replace('[','').replace(']','').replace('|','')
OV={'k21--gaps-filled':'Femoral access and the femoral triangle','k1--top':'Echo and valve numbers'}
def nm(i):
    for a,b in OV.items():
        if i.startswith(a): return b
    t=short(i); return t if len(t)>15 or i.endswith('--top') else f"{t} ({NAME[i.split('--')[0]]})"
def lk(i): return f"[{nm(i)}](#{i.split('--')[0]})" if i.endswith('--top') else f"[{nm(i)}](#{i.split('--')[0]}/{i})"
def P(s):
    p,x=s.split('/'); 
    if x=='*': return lk(p+'--top')
    c=[i for i in h if i.startswith(p+'--'+x)]; assert c,s; return lk(c[0])
def dom(k,x,s):
    f=x[0]
    if s=='Congenital heart disease' and k>=459: return 'T'
    if s.startswith('Critical') and k<497: return 'K'
    if s.startswith('Critical') and k>=503: return 'T'
    if s.startswith('Cardiothoracic trauma') and k>=524: return 'T'
    return f[0]
HD={'K':'To know','C':'To manage','T':'To do'}
SH={'Cardiopulmonary bypass':1,'Myocardial protection':1,'Circulatory support':1,'Ischaemic heart disease':1,'Heart valve disease':2,'Aorta vascular disease':2,'Miscellaneous cardiac conditions':2,'General management of a patient undergoing thoracic surgery':3,'Neoplasms of the lung':3,'Disorders of the pleura':3,'Disorders of the chest wall':4,'Disorders of the diaphragm':4,'Emphysema and bullae':4,'Disorders of the pericardium':4,'Disorders of the mediastinum':4,'Disorders of the airway':4,'Intrathoracic transplantation and surgery for heart failure':5,'Congenital heart disease':5,'Critical care and post-operative management':6,'Cardiothoracic trauma':6}
TITLE={'Aorta vascular disease':'Aortic disease','Miscellaneous cardiac conditions':'Other heart conditions','General management of a patient undergoing thoracic surgery':'Thoracic surgery: general care','Intrathoracic transplantation and surgery for heart failure':'Transplant and heart failure','Critical care and post-operative management':'Critical care and care after surgery'}
SRC='https://www.iscp.ac.uk/media/1457/cardiothoracic-syllabus-appendix-2-v2-august-2026.pdf'
CUR='https://www.iscp.ac.uk/media/1448/cardiothoracic-surgery-curriculum-version-2-august2026.pdf'
A2A='https://www.iscp.ac.uk/media/1458/cardiothoracic-appendix-2a-v2-august-2026.pdf'
A3='https://www.iscp.ac.uk/media/1490/appendix-3-critical-conditions-and-key-topics-aug-2026.pdf'
A4='https://www.iscp.ac.uk/media/1491/appendix-4-index-procedures-v3-aug-2026.pdf'
groups=[l.split(' ',1)[0].split(',') for l in open('/tmp/w/map.txt') if l.strip()]
by={}
for g in groups:
    seen={}
    for k in g:
        s,x=res.rows[int(k)]; seen.setdefault(s,[]).append(int(k))
    for s,ks in seen.items():
        lab=next((L[str(q)] for q in ks if str(q) in L),next(L[q] for q in g if q in L))
        by.setdefault(s,[]).append((ks,lab))
n=len(res.MAP); gaps=[k for k,t in res.MAP.items() if t[0].split('--')[0] in('k44','k45')]
anyg=[k for k,t in res.MAP.items() if any(i.split('--')[0] in('k44','k45') for i in t)]
assert all(res.MAP.values())
new=sum('†' in res.rows[k][1][-1] for k in res.MAP)
print(n,len(gaps),len(anyg),new,len(by))
NS={p+'--'+re.sub(r'[^a-z0-9]+','-',x.lower()).strip('-')[:70] for p,x in json.load(open('/tmp/w/newsecs.json'))+[['k44','Acid and base, the harder questions'],['k44','Closing capacity and the chemoreceptors']]}
DONE=open("/tmp/w/done.txt").read().strip()
o=[f"""# UK syllabus, line by line

The UK cardiothoracic surgery syllabus, version 2, August 2026, set against this app on 1 January 2027. All {n} lines across {len(by)} topics were compared, and each now links to the notes that cover it. The line names here are our own short wording; the official text is linked at the end of each section.

- **A link means there is a section on it**, not that it is enough to pass on. No consultant has checked this match.
- **Added now** marks lines that had nothing proper before this check. They are on two new pages: [basic science](#k44/k44--top) and [at the bedside](#k45/k45--top).
- **Every line has been graded for consultant depth, in groups of ten.** For each one we listed about 8 points an FRCS examiner could ask, searched the linked notes for them, then added better links or wrote what was missing. {DONE} That is our own check, by key words and reading, not an exam board's.
- **Deeper** marks lines that link to one of the {len(NS)} sections written or rewritten this way.
- **New 2026** marks lines the syllabus itself marks as new or changed in this version.
- **Critical** and **index** mark the critical conditions and index procedures.
- To know, to manage and to do follow the syllabus split into knowledge, clinical skills and technical skills. The level needed at each phase is on the syllabus map linked under each topic.

Sources: [ISCP curriculum, version 2, August 2026]({CUR}); [syllabus, appendix 2]({SRC}).

## What the check found

- **Coverage was already broad.** Most gaps were basic science and plain clinical skills, not operations.
- **{len(anyg)} of the {n} lines now link to a new section**, and for {len(gaps)} of them it is the main one. Examples: why atrial fibrillation starts, the blood supply of the spinal cord, control of breathing, ventilator modes, antibiotic resistance, examining a heart or chest patient, grading myasthenia, and reading an aortic MRI.
- **The August 2026 additions are covered:** {P('c20/minimally-invasive')}, {P('k2/dissection-classification')}, {P('k37/aorta-arch')}, {P('c6/endoleak')}, {P('c7/af-surgery-2024')} and {P('k44/why-atrial')}.
- **A page cannot teach the hands.** Lines under "To do" link to the steps and pitfalls. [Danger anatomy](#k38/k38--top), the 3D operations and the Lab tab help, but the skill is learned in theatre.

Sources: [ISCP curriculum, version 2, August 2026]({CUR}); [syllabus, appendix 2]({SRC})."""]
for s,items in by.items():
    o.append('\n## '+TITLE.get(s,s)+'\n')
    for d in 'KCT':
        it=[(ks,lab) for ks,lab in items if dom(ks[0],res.rows[ks[0]][1],s)==d]
        if not it: continue
        o.append(f'### {TITLE.get(s,s)}: {HD[d].lower()}\n')
        for ks,lab in sorted(it):
            fl=' '.join(res.rows[k][1][-1] for k in ks if len(res.rows[k][1])>6)
            tags=[]
            tg=res.MAP[ks[0]]
            if tg[0][:3] in('k44','k45'): tags.append('added now')
            if any(t in NS for t in tg[:7]): tags.append('deeper')
            if '†' in fl: tags.append('new 2026')
            if 'CC' in fl: tags.append('critical')
            if 'Index' in fl: tags.append('index')
            u=list(dict.fromkeys(lk(i) for i in tg))[:7]
            o.append(f"- **{lab}**"+(f" ({', '.join(tags)})" if tags else '')+': '+'; '.join(u))
        o.append('')
    m=[i for i in h if i.startswith(f'frcs--syllabus-map-part-{SH[s]}')][0]
    o.append(f'Levels needed: [syllabus map part {SH[s]}](#frcs/{m}).\n\nSource: [ISCP syllabus, appendix 2, August 2026]({SRC}).')
def sec(t,intro,rows,src):
    o.append(f'\n## {t}\n\n{intro}\n')
    for a,b in rows: o.append(f'- **{a}**: '+'; '.join(P(x) for x in b.split()))
    o.append(f'\n{src}')
sec('Oesophagus for everyone','Appendix 2a is the short oesophageal list for trainees who are not oesophageal specialists.',[
 ('Anatomy and physiology','t18/oesophageal-anatomy'),('Function tests and contrast studies','t18/oesophageal-motility k8/achalasia'),
 ('Injury','em2/oesophageal t18/oesophageal-perforation k8/oesophageal-perforation'),('Repairing an injury','t15/oesophageal k18/oesophageal'),
 ('Fistula between airway and oesophagus','em1/tracheo-oesophageal k8/oesophageal-perforation'),('Surgery and endoscopy for fistula','em1/tracheo-oesophageal t18/oesophageal-stenting')],f'Source: [ISCP appendix 2a, August 2026]({A2A}).')
sec('Critical conditions','The nine conditions where a mistake can cost a life. Each has a two-minute card and an emergency page.',[
 ('Aortic dissection','k20/1- em3/6-'),('Stridor','k20/2- em1/acute-stridor'),('Secondary or tension pneumothorax','k20/3- em2/tension'),('Tamponade','k20/4- em3/2-'),('Acute haemothorax','k20/5- em2/massive'),('Low output after cardiac surgery','k20/6- em3/9-'),('Endocarditis','k20/7- k15/*'),('Respiratory failure after thoracic surgery','k20/8- em2/respiratory'),('Ischaemia or infarction after cardiac surgery','k20/9- em3/12-')],f'Source: [ISCP appendix 3, August 2026]({A3}).')
sec('Index procedures','Four cardiac and four thoracic operations. The cards give the steps, complications and figures to know.',[
 ('First-time coronary surgery','k21/1-isolated-first-time-cabg-indications k21/1-isolated-first-time-cabg-complications'),('Aortic valve replacement','k21/2-'),('Aortic valve replacement with grafts','k21/3-'),('Mitral valve replacement','k21/4-'),('Anatomical lung resection','k21/5-'),('Empyema: washout or decortication','k21/6-'),('Pneumothorax surgery','k21/7-'),('Mediastinal resection','k21/8-')],f'Source: [ISCP appendix 4, August 2026]({A4}).')
sec('The seven things a consultant does','The curriculum judges you on seven broad jobs, called capabilities in practice. Notes can support them, but only work shows them.',[
 ('Clinic','k45/examining-a-heart k45/examining-a-chest k5/guideline'),('Emergency take','k20/the-list em3/6- k18/immediately'),('Ward rounds','c17/the-first-hours k45/going-home k45/when-a'),('Operating list','k21/the-list k12/theatre-safety k37/how-to'),('MDT meetings','k6/tnm-9-stage k10/coronary-which t1/nice-ng122-diagnosis-and-staging'),('Critical care','k3/output-resistance k44/ventilator k28/separation'),('Outcomes','k12/model-performance k45/audit frcs/risk-adjusted')],f'Source: [ISCP curriculum, version 2, August 2026]({CUR}).')
sec('Professional topics and new themes','The general part of the curriculum, including the new paragraphs on genomics, clinical informatics and sustainability.',[
 ('Consent, capacity and children','k12/consent-law k12/capacity'),('Candour and complaints','k12/duty k45/bad-news'),('Breaking bad news and interpreters','k45/bad-news'),('Death, the coroner and the medical examiner','k45/when-a'),('Human factors','k39/human frcs/professional-practice-non-technical'),('Research and statistics','k12/diagnostic k12/effect k39/statistics'),('Audit, improvement and feedback','k45/audit k12/model-performance'),('Genomics','frcs/professional-practice-outcomes k2/heritable'),('Clinical informatics and AI','k45/computers frcs/uk-gdpr'),('Sustainability','k45/computers')],f'Source: [ISCP curriculum, version 2, August 2026]({CUR}).')
o.append(f"""
## Sources for this page

- ISCP, [Cardiothoracic Surgery Curriculum, version 2, August 2026]({CUR})
- ISCP, [Appendix 2, syllabus]({SRC})
- ISCP, [Appendix 2a, oesophageal syllabus]({A2A})
- ISCP, [Appendix 3, critical conditions]({A3})
- ISCP, [Appendix 4, index procedures]({A4})

The clinical references are on the linked pages. The curriculum changes, so check the ISCP site for a newer version before an exam.
""")
t=re.sub(r'\n{3,}','\n\n','\n'.join(o)).strip()+'\n'
open('/tmp/kit/st4-build-kit/st4-src/md/k40.md','w').write(t);print(len(t),t.count('](#'))
