#!/usr/bin/env python3
"""Turns the question and station text files in this folder into ../exam.json for the Exam tab.
Run:  python3 source/src/exam/make_exam.py            (no network unless a reference is new: new ones are looked up in PubMed and kept in refs.json)
Question blocks (q*.txt, blank line between):  S: stem   X: exhibit (optional)   + right   - wrong (four)   E: why   R: refs   K: words to find the notes section   H: section id (optional, wins over K)
Station blocks (s*.txt):  T: title   P: what the candidate is told   X:   Q: question / A: points split by ' | ' (pairs)   R:   K:   H:
Refs, split by ' ; ':  'PMID 123'  or  'Author 2020 title words'  or  'https://... | name'"""
import glob, hashlib, html, json, math, os, random, re, sys, base64, time, collections, urllib.parse, urllib.request
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(D, '..', '..', '..')); sys.path.insert(0, D)
from exhibits import X
rd = lambda *p: open(os.path.join(ROOT, *p), encoding='utf8').read()
HEADS = json.loads(rd('st4', 'p', '_heads.json')); CARDS = json.loads(rd('cards', 'st4cards', 'cards.json'))['cards']; TOPICS = {t['id']: t['t'] for t in json.loads(rd('suite', 'topics.json'))}
# topic heading in the text files -> group, topic pages to read
TOP = json.load(open(os.path.join(D, 'topics.json')))

# ---- references
RF = os.path.join(D, 'refs.json'); REFS = json.load(open(RF))
def g(u):
    for i in range(5):
        try: time.sleep(.5); return json.load(urllib.request.urlopen('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/' + u, timeout=30))
        except Exception: time.sleep(2 + i)
    return {}
def look(r):
    if r.startswith('PMID '): ids = [r[5:].strip()]
    else:
        au, y, t = re.match(r'(.+?) (\d{4}) (.+)', r).groups(); stop = set('the of and in for with to on a or versus after from by at an during is no its not does it be can'.split())
        w = [x for x in re.findall(r'[\w-]+', t) if x.lower() not in stop]; ids = []
        for term in (f'{au}[au] AND {y}[dp] AND ' + ' AND '.join(x + '[ti]' for x in w), f'{au}[au] AND {int(y) - 1}:{int(y) + 1}[dp] AND ' + ' AND '.join(x + '[tiab]' for x in w[:5])):
            ids = g('esearch.fcgi?db=pubmed&retmode=json&sort=relevance&retmax=1&term=' + urllib.parse.quote(term)).get('esearchresult', {}).get('idlist', [])
            if ids: break
    assert ids, 'no paper found for: ' + r
    s = g('esummary.fcgi?db=pubmed&retmode=json&id=' + ids[0])['result'][ids[0]]
    return dict(id=ids[0], t=s['title'], a=s['authors'][0]['name'] if s['authors'] else '', j=s['source'], y=s['pubdate'][:4], v=s['volume'], p=s['pages'] or s['elocationid'])
def refs(s):
    out = []
    for r in (x.strip() for x in s.split(' ; ')):
        if r.startswith('http'): u, n = r.split(' | '); out.append([n.strip(), u.strip()]); continue
        if not REFS.get(r): REFS[r] = look(r); json.dump(REFS, open(RF, 'w'), ensure_ascii=False, indent=0, sort_keys=True)
        x = REFS[r]; out.append([f"{x['a']}. {html.unescape(re.sub('<[^>]+>', '', x['t']))} {x['j']} {x['y']}", f"https://pubmed.ncbi.nlm.nih.gov/{x['id']}/"])
    return out

# ---- the notes section that fits best, found through the flashcards (each card names its section)
words = lambda s: [re.sub(r'(ies|es|s|ing|ed)$', '', w) for w in re.findall(r'[a-z0-9.-]+', s.lower()) if w not in STOP and len(w) > 1]
STOP = set('the a of and in for with to on is are what how when which do does after before by from at or an that as it be his her not you'.split())
full = lambda h: h if h in HEADS else next((x for x in HEADS if h.startswith(x) and len(x) > 60), None)  # heading ids are cut at 70 characters
C = [c for c in CARDS if c[3] and full(c[3]) and c[7] != 'picture' and not c[3].startswith(('t10-', 'c12-', 'c13-'))]; B = [(set(words(c[4] + ' ' + c[2])), set(words(c[5] + ' ' + c[6]))) for c in C]
DF = collections.Counter(w for a, b in B for w in a | b)
def notes(b):
    if b.get('H'): h = b['H']; assert h in HEADS, h
    else:
        q = set(words(b['K'])); best = max(range(len(B)), key=lambda i: sum(math.log(len(B) / DF[w]) * (1.4 if w in B[i][0] else 1) for w in q if w in B[i][0] or w in B[i][1]) / (1 + .004 * len(B[i][0] | B[i][1]))); h = full(C[best][3])
    assert h in HEADS, h
    return [h.split('--')[0] + '/' + h, HEADS[h]]

def blocks(pat):
    for f in sorted(glob.glob(os.path.join(D, pat)), key=lambda f: int(re.search(r'[qs](\d+)', os.path.basename(f))[1])):
        head = None
        for b in re.split(r'\n\s*\n', open(f, encoding='utf8').read().strip()):
            if b.startswith('# '): head = b[2:].strip(); continue
            yield os.path.basename(f), head, [(l[0], l[1:].strip()) if l[0] in '+-' else (l[0], l[2:].strip()) for l in b.split('\n')]
use = {}
def ex(k):
    if k and k not in use:
        if k.startswith('ct-'):
            p = os.path.join(D, '..', '..', 'st4-changes', 'st4-src', 'ctimg', k[3:] + '.webp')
            use[k] = dict(i='data:image/webp;base64,' + base64.b64encode(open(p, 'rb').read()).decode(), c='Modified from a 3D Slicer sample CT. The case text is made up.')
        else: use[k] = X[k]
    return k
num = lambda o: re.match(r'^[<>]?\s?-?[\d.,]+', o)
Q = []
for f, head, L in blocks('q*.txt'):
    b = {k: v for k, v in L if k not in '+-'}; ok = [v for k, v in L if k == '+']; no = [v for k, v in L if k == '-']
    assert head in TOP and len(ok) == 1 and len(no) == 4 and len(set(ok + no)) == 5 and all(b.get(k) for k in 'SERK'), (f, L[0])
    i = hashlib.md5(b['S'].encode()).hexdigest()[:6]; o = ok + no
    if all(num(x) for x in o): o.sort(key=lambda x: float(re.sub(r'[^\d.]', '', num(x)[0].replace(',', ''))))
    else: random.Random(i).shuffle(o)
    q = dict(i=i, d=head, s=b['S'], o=o, a=o.index(ok[0]), e=b['E'], r=refs(b['R']), n=notes(b))
    if b.get('X'): q['x'] = ex(b['X'])
    Q.append(q)
assert len({q['i'] for q in Q}) == len(Q) == 240, len(Q)
papers = [[q['i'] for q in Q[k::2]] for k in (0, 1)]
for k, p in enumerate(papers): random.Random('paper%d' % k).shuffle(p)
S = []
for f, head, L in blocks('s*.txt'):
    b = {k: v for k, v in L if k not in 'QA'}; qa = []
    for k, v in L:
        if k == 'Q': qa.append([v, None])
        elif k == 'A': qa[-1][1] = [x.strip() for x in v.split(' | ')]
    assert qa and all(q[1] for q in qa) and all(b.get(k) for k in 'TPRK'), (f, L[0])
    s = dict(i=hashlib.md5(b['T'].encode()).hexdigest()[:6], k=head.split(' | ')[0], t=b['T'], p=b['P'], q=qa, r=refs(b['R']), n=notes(b))
    if b.get('X'): s['x'] = ex(b['X'])
    S.append(s)
assert len({s['i'] for s in S}) == len(S)
# sub-specialty oral: the viva cases already in the notes
viva = {k: [[h.split('--')[0] + '/' + h, re.sub(r'^Viva case: ', '', t)] for h, t in HEADS.items() if t.startswith('Viva case') and re.match(pat, h)] for k, pat in (('cardiac', r'c\d'), ('thoracic', r't\d'))}
for t in TOP.values(): assert all(x in TOPICS for x in t['l']), t
out = dict(q=Q, p=papers, s=S, v=viva, x=use, t=[[k, v['g'], [[x, TOPICS[x]] for x in v['l']]] for k, v in TOP.items()])
json.dump(out, open(os.path.join(D, '..', 'exam.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
pos = collections.Counter(q['a'] for q in Q); big = sum(len(q['o'][q['a']]) == max(map(len, q['o'])) for q in Q)
print(len(Q), 'questions', dict(collections.Counter(q['d'] for q in Q)), '| right answer at', dict(sorted(pos.items())), '| right answer is the longest in', big, '|', len(S), 'stations | viva cases', {k: len(v) for k, v in viva.items()}, '|', len(use), 'exhibits | unused', set(X) - set(use), '|', os.path.getsize(os.path.join(D, '..', 'exam.json')) // 1024, 'KB')
if '-v' in sys.argv:
    for q in Q: print(q['n'][1][:70], '<=', q['s'][:60], '=>', q['o'][q['a']][:50])
    for s in S: print(s['n'][1][:80], '<=', s['t'])
