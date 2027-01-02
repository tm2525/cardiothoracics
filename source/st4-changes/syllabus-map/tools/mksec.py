import json,re,glob,html,os,sys
out={};src=sys.argv[1] if len(sys.argv)>1 else '/home/user/cardiothoracics/st4/p'
for f in sorted(glob.glob(src+'/*.json')):
    s=os.path.basename(f)[:-5]
    if s.startswith('_') or s in('figures','congfigs'):continue
    d=json.load(open(f))
    if not isinstance(d,str):continue
    cur=s+'--top'
    for p in re.split(r'(?=<h[1-4] id=")',d):
        m=re.match(r'<h([1-4]) id="([^"]+)"',p)
        if m and m.group(1) in '12': cur=m.group(2)
        p=re.sub(r'<svg.*?</svg>',' ',p,flags=re.S)
        out[cur]=(out.get(cur,'')+' '+html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',p)))).strip()
json.dump(out,open('/tmp/w/sec.json','w'),ensure_ascii=False); print(len(out))
