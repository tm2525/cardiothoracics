"""mk3.py src.md [...]: renders new sections into <slug>zadd.md and cards from a base copied once per release (/tmp/w/rel).
Source: 'R> key | pmid | how read' ; '@@ slug'; '## title'; [@key]; 'C> q || a || src'. Date line from D>."""
import re,json,sys,os,shutil,urllib.request
import xml.etree.ElementTree as E
KT='/tmp/kit/st4-build-kit/'; K=KT+'st4-src/md/'; CK=KT+'st4cards-src/cards/'
B='/tmp/w/rel/'; C='/tmp/w/meta3.json'; M=json.load(open(C)) if os.path.exists(C) else {}
src='\n'.join(open(f).read() for f in sys.argv[1:])
HOW={'A':'abstract','F':'open full text, searched for the points used','T':'title only, no abstract available'}
R={}
for l in re.findall(r'^R> (.*)$',src,flags=re.M):
    k,p,h=[x.strip() for x in l.split('|')]; assert R.get(k,(p,))[0]==p,k; R[k]=(p,HOW[h])
D=re.search(r'^D> (.*)$',src,flags=re.M).group(1)
need=[k for k in R if M.get(k,{}).get('pm')!=R[k][0]]
for i in range(0,len(need),150):
    x=urllib.request.urlopen('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id='+','.join(R[k][0] for k in need[i:i+150]),timeout=90).read(); by={}
    for a in E.fromstring(x):
        t=lambda p:re.sub(r'\s+',' ',''.join(a.find(p).itertext())) if a.find(p) is not None else ''
        d=[j.text for j in a.find('.//PubmedData/ArticleIdList') if j.get('IdType')=='doi'] if a.find('.//PubmedData/ArticleIdList') is not None else []
        au=[(n.findtext('LastName') or n.findtext('CollectiveName') or '')+' '+(n.findtext('Initials') or '') for n in a.iter('Author')]
        by[t('.//PMID')]=dict(au=(au[0].strip() if au else 'No author listed')+(', et al' if len(au)>1 else ''),ti=(t('.//ArticleTitle') or t('.//BookTitle')).rstrip('.'),j=t('.//ISOAbbreviation') or t('.//MedlineTA') or t('.//PublisherName'),y=t('.//PubDate/Year') or t('.//PubDate/MedlineDate')[:4],v=t('.//Volume'),p=t('.//MedlinePgn'),doi=d[0] if d else '',pm=t('.//PMID'))
    for k in need[i:i+150]:
        if R[k][0] not in by: print('NOT FETCHED',k); continue
        M[k]=by[R[k][0]]
json.dump(M,open(C,'w'),ensure_ascii=False,indent=0)
url=lambda k:'https://doi.org/'+M[k]['doi'].replace('(','%28').replace(')','%29') if M[k]['doi'] else f"https://pubmed.ncbi.nlm.nih.gov/{M[k]['pm']}/"
slugify=lambda t:re.sub(r'[^a-z0-9]+','-',t.lower()).strip('-')
used=set(); out={}; cards={}; secs=[]
for part in re.split(r'^@@ ',src,flags=re.M)[1:]:
    slug,body=part.split('\n',1); slug=slug.strip()
    for sec in re.split(r'^(?=## )',body,flags=re.M)[1:]:
        sec=re.split(r'^(?:R>|D>)',sec,flags=re.M)[0]
        title=sec.split('\n',1)[0][3:].strip()
        for c in re.findall(r'^C> (.*)$',sec,flags=re.M):
            q,a,s=[x.strip() for x in c.split(' || ')]; cards.setdefault(slug,[]).append(dict(q=q,a=a.replace('\\n','\n'),sec=title,src=s,tag='advanced'))
        sec=re.sub(r'^C> .*\n?','',sec,flags=re.M).rstrip(); ks=[]
        def f(m):
            k=m.group(1); assert k in R,k; used.add(k)
            if k not in ks: ks.append(k)
            return f'([{k}]({url(k)}))'
        sec=re.sub(r'\[@([^\]]+)\]',f,sec); sec=re.sub(r'\n{3,}','\n\n',sec)
        if re.search('[—–→]',sec): print('DASH',title)
        if not ks: print('NOREF',title)
        else:
            sec+='\n\n**References for this section**\n\n'
            for k in sorted(ks,key=str.lower):
                m=M[k]; sec+=f"- **{k}.** {m['au']}. {m['ti']}{'' if m['ti'][-1:] in '?!' else '.'} {m['j']} {m['y']}{';'+m['v'] if m['v'] else ''}{':'+m['p'] if m['p'] else ''}. [Open]({url(k)}). Read: {R[k][1]}.\n"
                y=re.search(r'\d{4}',k).group()
                if m['y']!=y: print('YEAR',k,m['y'])
                if m['au'].split(',')[0].split()[0] not in k: print('AUTH',k,m['au'])
        sec+=f'\nAdded {D}. "Standard teaching" means usual practice that we did not trace to a paper. "Abstract" means the full paper was not opened. Not checked by a consultant.\n'
        out.setdefault(slug,[]).append(sec); secs.append((slug,title))
def base(src,name):
    b=B+name
    if not os.path.exists(b):
        os.makedirs(B,exist_ok=True)
        if os.path.exists(src): shutil.copy(src,b)
        else: open(b,'w').write('' if name.endswith('.md') else '[]')
    return open(b).read()
for s,l in out.items():
    t=base(K+s+'zadd.md',s+'zadd.md').rstrip(); open(K+s+'zadd.md','w').write((t+'\n\n' if t else '')+'\n'.join(l))
for s,l in cards.items():
    d=json.loads(base(CK+s+'.json',s+'.json')); json.dump(d+l,open(CK+s+'.json','w'),ensure_ascii=False,indent=1)
json.dump(secs,open('/tmp/w/newsecs3.json','w'),ensure_ascii=False,indent=0)
print(len(secs),'sections',sum(map(len,cards.values())),'cards; unused',[k for k in R if k not in used])
