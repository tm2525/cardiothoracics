import sys
m=open('/tmp/w/map.txt').read().split('\n'); A={}
for l in open(sys.argv[1]):
    a=l.split()
    if a: A[a[0]]=a[1:]
done=set()
for i,l in enumerate(m):
    if not l.strip(): continue
    h,r=l.split(' ',1); body,_,rx=r.partition('~'); cur=body.split()
    for n in h.split(','):
        if n in A:
            done.add(n); new=[x for x in A[n] if x!='=']
            cur=new if '=' in A[n] else cur+[x for x in new if x not in cur]
            if len(cur)>7: print('OVER5',n,cur)
    m[i]=h+' '+' '.join(cur)+(' ~'+rx if rx else '')
print('missing',set(A)-done); open('/tmp/w/map.txt','w').write('\n'.join(m))
