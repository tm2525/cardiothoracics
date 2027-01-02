import json,re,sys,collections
sys.path.insert(0,'/tmp/w')
n=json.load(open('/tmp/w/notes.json'));h=json.load(open('/home/user/cardiothoracics/st4/p/_heads.json'))
import glob
n={k:v for k,v in n.items()}
for p in sorted({a for a,_ in json.load(open('/tmp/w/newsecs.json'))}):
    for a,hd in json.load(open('/tmp/w/newsecs.json')):
        if a==p:
            t=open(f'/tmp/kit/st4-build-kit/st4-src/md/{p}zadd.md').read(); i=p+'--'+re.sub(r'[^a-z0-9]+','-',hd.lower()).strip('-')[:70]; n[i]=hd+' '+t.split('## '+hd,1)[1].split('\n## ')[0]; h[i]=hd
for p in('k44','k45'):
    t=open(f'/tmp/kit/st4-build-kit/st4-src/md/{p}.md').read()
    for s in re.split(r'\n## ',t)[1:]:
        hd,b=s.split('\n',1); i=p+'--'+re.sub(r'[^a-z0-9]+','-',hd.lower()).strip('-')[:70]; n[i]=hd+' '+b;h[i]=hd
R=json.load(open('/tmp/w/rows.json'));rows={};num=0;order=collections.OrderedDict()
for s,x in R:
    if x[0] in('Domain','Level') or s.startswith('How'): continue
    num+=1; rows[num]=(s,x)
def txt(i): return ' '.join(v for k,v in n.items() if k==i or k.startswith(i+'-'))
MAP={};bad=0
for l in open('/tmp/w/map.txt'):
    l=l.strip()
    if not l: continue
    a,rest=l.split(' ',1); rest,_,rx=rest.partition('~'); tg=[]
    for r in rest.split():
        if r=='!': continue
        p,s=r.split('/')
        c=[p+'--top'] if s=='*' else [i for i in h if i.startswith(p+'--'+s)]
        if s=='*' and not any(i.startswith(p+'--') for i in h): c=[]
        if not c: print('NO TARGET',a,r);bad+=1;continue
        if s!='*': tg.append(c[0])
        else: tg.append(p+'--top')
    al=' '.join(txt(i) if not i.endswith('--top') else ' '.join(v for k,v in n.items() if k.startswith(i[:-3])) for i in tg)
    if rx and not re.search(rx,al,re.I): print('NO TERM',a,rx,tg);bad+=1
    if tg and rx and not tg[0].endswith('--top') and not re.search(rx,txt(tg[0]),re.I): print('  first lacks',a,rx,tg[0][:60])
    for k in a.split(','): assert int(k) not in MAP,k; MAP[int(k)]=tg
if __name__=='__main__':
    miss=[k for k in rows if k not in MAP];print('unmapped',[(k,rows[k][1][0][:30],rows[k][1][1][:25]) for k in miss]);print(bad,len(MAP))
