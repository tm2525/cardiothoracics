"""grade.py points-file [--after]: with --after it scores the links as they stand (up to 5) and writes after-*.json.
 marks each syllabus line on exam points found in the notes it links to, then proposes better links.
Points file: '@ n' starts a line; then 'point | regex'. All-capital alternatives are case-sensitive."""
import json,re,sys,io,contextlib
sys.path.insert(0,'/tmp/w')
with contextlib.redirect_stdout(io.StringIO()): import res
S=json.load(open('/tmp/w/sec.json')); SK={k:v for k,v in S.items() if not re.match(r'(refs|guidecheck|flagged|start|k40|viva|trials|frcs|fc\d)--|.*--(references|viva-|sources|top$|guideline-updates)',k)}
L=dict(l.strip().split(' ',1) for l in open('/tmp/w/lab.txt'))
def alts(rx):
    o=[];d=0;c=''
    for ch in rx:
        if ch in '([': d+=1
        if ch in ')]': d-=1
        if ch=='|' and d==0: o.append(c);c=''
        else: c+=ch
    return o+[c]
CA={}
def cnt(rx,t):
    if rx not in CA: CA[rx]=[re.compile(a,0 if not re.search('[a-z]',re.sub(r'\\.','',a)) else re.I) for a in alts(rx)]
    return sum(len(c.findall(t)) for c in CA[rx])
def full(i): return ' '.join(v for k,v in S.items() if k.startswith(i[:-3])) if i.endswith('--top') else S.get(i,'')
AFT='--after' in sys.argv
G={};cur=None
for l in open(sys.argv[1]):
    l=l.strip()
    if not l: continue
    if l[0]=='@': cur=int(l[1:]); G[cur]=[]; continue
    p,rx=l.rsplit(' | ',1); G[cur].append((p,rx))
out={}
for n,P in G.items():
    tg=res.MAP[n][:7]; C=[{j for j,(p,rx) in enumerate(P) if cnt(rx,full(t))} for t in tg]; base=set().union(*C[:3]); got=set().union(*C)
    H={k:{j for j,(p,rx) in enumerate(P) if cnt(rx,t)} for k,t in SK.items()}
    add=[]
    while not AFT and len(tg)+len(add)<7:
        k=max(H,key=lambda k:(len(H[k]-got),len(H[k]),-len(SK[k])))
        if len(H[k]-got)<2: break
        add.append(k); got|=H[k]
    print(f"{n} {L.get(str(n),next((L[str(q)] for q in res.MAP if res.MAP[q] is res.MAP[n] and str(q) in L),''))[:42]}: {len(base)}->{len(got)}/{len(P)}")
    for k in add: print('    +',k)
    for j,(p,rx) in enumerate(P):
        if j not in got:
            h=sorted(((cnt(rx,t),k) for k,t in SK.items() if cnt(rx,t)),reverse=True)[:2]
            print('    -' if h else '    X',p[:70],'->',', '.join(f'{k[:55]}({c})' for c,k in h))
    out[n]=dict(points=len(P),before=len(base),after=len(got),add=add,left=[P[j][0] for j in range(len(P)) if j not in got])
json.dump(out,open(sys.argv[1].replace('.txt','.json').replace('points-','after-' if AFT else 'points-'),'w'),indent=0)
