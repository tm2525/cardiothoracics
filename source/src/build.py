#!/usr/bin/env python3
"""Join the four build kits into one app.

  python3 build.py KITS HILUM OUT

KITS   folder holding st4-build-kit, angio-build-kit, cardiac-suite-build-kit (each already built with its own make.py)
HILUM  the finished Hilum app (github.com/tm2525/hilum): the 3D models are not in the Hilum kit
OUT    folder to write. Nothing in KITS or HILUM is changed.
"""
import collections, html, json, os, re, shutil, subprocess, sys, tempfile
from bs4 import BeautifulSoup
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
KITS, HILUM, OUT = map(os.path.abspath, sys.argv[1:4])
ST, AN, CC = (os.path.join(KITS, k) for k in ('st4-build-kit', 'angio-build-kit', 'cardiac-suite-build-kit'))
rd = lambda *p: open(os.path.join(*p), encoding='utf-8').read()
def wr(text, *p):
    f = os.path.join(OUT, *p); os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w', encoding='utf-8').write(text)
def js(o, *p): wr(json.dumps(o, ensure_ascii=False, separators=(',', ':')), *p)
def cp(src, *p):
    f = os.path.join(OUT, *p); os.makedirs(os.path.dirname(f), exist_ok=True); (shutil.copytree if os.path.isdir(src) else shutil.copy)(src, f)
def rep(s, a, b, n=1):
    assert s.count(a) == n, f'expected {n} of, found {s.count(a)}: {a[:90]!r}'
    return s.replace(a, b)
def link(s, app, up='../', wait=False):
    """put suite/link.js first in the head"""
    return re.sub(r'(<head[^>]*>)', lambda m: m[1] + f'\n<script src="{up}suite/link.js" data-app="{app}"{" data-wait=1" if wait else ""}></script>', s, count=1)
SW = re.compile(r"if\s*\('serviceWorker' in navigator[^\n]*\n(else off[^\n]*\n)?")
txt = lambda e: re.sub(r'\s+', ' ', e.get_text(' ' if e.name == 'section' else '')).strip()
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
IX = []       # search index: [app, address, title, where]
add = lambda a, h, t, w='': IX.append([a, h, t, w])

# ---------------------------------------------------------------- notes: one 42 MB page becomes a small page plus one file per topic
page = rd(ST, 'st4', 'index.html')
i = page.index('<section id="tab-home"'); j = page.index('</div></main>')
parts = re.split(r'(?=<section id="tab-)', page[i:j])[1:]
shells, heads, search, NOTES = [], {}, [], {}
TITLE = {}
for p in parts:
    m = re.match(r'<section id="tab-([^"]+)"([^>]*)>', p); slug = m[1]; body = p[m.end():p.rindex('</section>')]
    title = html.unescape(re.search(r'data-title="([^"]*)"', m[2])[1]); grp = re.search(r'data-g="([^"]*)"', m[2])[1]; TITLE[slug] = title
    if slug == 'home': shells.append(m[0].replace('<section ', '<section data-got="1" ') + body + '</section>'); continue
    shells.append(m[0] + '</section>'); js(body, 'st4', 'p', slug + '.json'); NOTES[slug] = set(re.findall(r'\bid="([^"]+)"', body))
    if slug in ('trials', 'viva', 'figures', 'flagged'): add('st4', slug, title, 'Notes'); continue
    soup = BeautifulSoup(re.sub(r'<svg\b.*?</svg>', '', body, flags=re.S), 'lxml'); add('st4', slug, title, 'Notes · ' + grp.capitalize())
    rows, cur = [], None
    for el in soup.find_all(['h1', 'h2', 'h3', 'h4', 'p', 'li', 'tr', 'figcaption']):
        if el.find_parent(class_=['phead', 'chips']): continue
        if el.name[0] == 'h':
            cur = [el.get('id', ''), el.get_text(), []]; rows.append(cur)
            if el.name == 'h2' and el.get('id') and txt(el).lower() not in ('references', 'viva points', title.lower()):
                heads[el['id']] = txt(el); add('st4', f'{slug}/{el["id"]}', txt(el), title)
            elif el.name == 'h2' and el.get('id'): heads[el['id']] = txt(el)
            continue
        if el.name == 'p' and el.find_parent(['li', 'td', 'th', 'figcaption']): continue
        if el.name == 'li' and el.find('li'): continue
        t = ' | '.join(c.get_text() for c in el.find_all(recursive=False)) if el.name == 'tr' else el.get_text()
        if t.strip():
            if cur is None: cur = ['', '', []]; rows.append(cur)
            cur[2].append(re.sub(r'\s+', ' ', t).strip())
    search.append([slug, title, grp, rows])
js(heads, 'st4', 'p', '_heads.json'); js(search, 'st4', 'p', '_search.json')
page = page[:i] + '\n'.join(shells) + page[j:]
page = rep(page, "secs.forEach(function(x){x.hidden=x!==s});prep(s);", "secs.forEach(function(x){x.hidden=x!==s});want=slug+'/'+(hid||'');if(s.dataset.got)prep(s);else fill(s,slug,hid);")
page = rep(page, "function show(slug,hid){", r"""var want='',heads=null;
// each topic is its own file, fetched when it is first opened
function fill(s,slug,hid){var me=slug+'/'+(hid||'');s.innerHTML='<p class="lead">Loading '+esc(s.dataset.title)+'…</p>';
 var f=$('#tab-figures');if(slug!=='figures'&&f&&f.dataset.got){f.innerHTML='';delete f.dataset.got;delete f.dataset.ready}
 fetch('p/'+slug+'.json').then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(h){s.innerHTML=h;s.dataset.got=1;delete s.dataset.ready;paintRev();if(want===me)show(slug,hid)})
 .catch(function(){s.innerHTML='<p class="lead">This page did not load. Check your signal.</p><button class="fbtn">Try again</button>';$('.fbtn',s).onclick=function(){fill(s,slug,hid)}})}
function show(slug,hid){""")
page = rep(page, "h=document.getElementById(p[1]);return", "h=heads&&heads[p[1]];return")
page = rep(page, "esc(h?h.textContent:p[1])", "esc(h||p[1])")
page = rep(page, "function flagPage(){var L=$('#flaglist');if(!L)return;", "function flagPage(){var L=$('#flaglist');if(!L)return;if(!heads){fetch('p/_heads.json').then(function(r){return r.json()}).then(function(j){heads=j;flagPage()}).catch(function(){heads={};flagPage()})}")
a = page.index("function build(){idx=[];"); b = page.index("function esc(s)", a)
page = page[:a] + r"""var idxWait=null;
function build(){if(!idxWait)idxWait=fetch('p/_search.json').then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(D){idx=[];
 D.forEach(function(d){d[3].forEach(function(h){if(h[1])idx.push({slug:d[0],tab:d[1],g:d[2],hid:h[0],head:h[1],text:h[1],w:3});h[2].forEach(function(t){idx.push({slug:d[0],tab:d[1],g:d[2],hid:h[0],head:h[1],text:t,w:1})})})});
 idx.forEach(function(e){e.low=e.text.toLowerCase()})}).catch(function(){idxWait=null;throw 0});return idxWait}
""" + page[b:]
page = rep(page, " if(!idx)build();", """ if(!idx){R.innerHTML='<h1>Search</h1><p>Loading the search index…</p>';B.classList.add('searching');build().then(search,function(){R.innerHTML='<h1>Search</h1><p>The search index did not load. Check your signal and type again.</p>'});return}""")
page = rep(page, "function route(){var h=decodeURIComponent(location.hash.slice(1))", "window.suiteGo=function(h){if(h[0]==='?'){q.value=h.slice(1);search();return}if(decodeURIComponent(location.hash.slice(1))===h){q.value='';route()}else location.hash=h};\nfunction route(){var h=decodeURIComponent(location.hash.slice(1))")
page = rep(page, "B.classList.remove('searching');show(p[0],p[1]);", "B.classList.remove('searching');show(p[0],p[1]);window.suiteAt(p.join('/'),(function(){var s=$('#tab-'+p[0]);return s?s.dataset.title:''})());")
page, n = SW.subn('', page); assert n == 1
page = page.replace('<link rel="manifest" href="manifest.webmanifest">', '')
wr(link(page, 'st4', wait=True), 'st4', 'index.html'); cp(os.path.join(ST, 'st4', 'img'), 'st4', 'img')
for f in ('icon-192.png', 'apple-touch-icon.png'): cp(os.path.join(ST, 'st4', f), 'st4', f)
print('notes', len(parts), 'pages, start page', len(page) // 1024, 'KB')

# ---------------------------------------------------------------- the two flashcard decks built on the same page
DECK = {}
def deck(app, src):
    s = rd(src, app, 'index.html')
    s = re.sub(r"(cards|figs)\.json\?v=[^']*'", r"\1.json'", s)
    s, n = SW.subn("off.textContent='';\n", s); assert n == 1, n
    s = s.replace('<link rel="manifest" href="manifest.webmanifest">', '')
    s = rep(s, "$('#go-all').onclick=", """window.suiteGo=function(h){var m=h.match(/^(card|page|sec|q):(.*)$/s);if(!m){show(h==='viva'&&$('#v-viva')?'viva':'home',false);return}
 var v=m[2],i;if(m[1]==='card')return start(function(c){return c[0]===v},'cram','One card','');
 if(m[1]==='q'){show('search',false);$('#sq').value=v;doSearch();return}
 if(m[1]==='sec')return start(function(c){return c[3]===v},'cram','This section','');
 for(i=0;i<P.length;i++)if(P[i].s===v)return start(function(c){return c[1]===i},'page',P[i].t,P[i].g)};
$('#go-all').onclick=""")
    s = rep(s, "var p=P[cur[1]];document.body.dataset.g=p.g;", "var p=P[cur[1]];document.body.dataset.g=p.g;window.suiteAt('page:'+p.s,p.t+' '+cur[2]);")
    wr(link(s, app, wait=True), app, 'index.html')
    for f in ('cards.json', 'figs.json', 'icon-192.png', 'apple-touch-icon.png'): cp(os.path.join(src, app, f), app, f)
    d = json.loads(rd(src, app, 'cards.json')); DECK[app] = {p['s'] for p in d['pages']}
    return d
d1 = deck('st4cards', ST); d2 = deck('angiocards', AN)
js({'pages': [p['t'] for p in d1['pages']] + [p['t'] for p in d2['pages']], 'cards': [[0, c[0], c[4], c[1]] for c in d1['cards']] + [[1, c[0], c[4], c[1] + len(d1['pages'])] for c in d2['cards']]}, 'suite', 'cards.json')
for v in d2['viva']: add('angiocards', 'viva', v['t'], 'Angiogram viva case')

# ---------------------------------------------------------------- angiogram: the version that can ask Claude, with links inside the suite
s = rd(AN, 'claude-copy', 'angio-reading-system.html')
s = re.sub(r'<meta name="claude:[^>]*>\s*', '', s).replace('https://tm2525.github.io/Claude-apps/', '../')
s = rep(s, 'cards=!window.claude?.use', 'cards=true')
s = rep(s, '</style>\n</head>', 'html:not(.in-claude) :is(#keys,.check,#read,#ai-msg,#challenge,#lockC){display:none!important}html.in-claude .b.pr{display:none}\n</style>\n</head>')
s = rep(s, "NAV.page(p);return sec}", "NAV.page(p);window.suiteAt(sec?sec.id:p,sec?(sec.querySelector('h2')||sec).textContent:(document.querySelector('.tabs a[href=\"#'+p+'\"]')||{}).textContent);return sec}")
wr(link(s, 'angio'), 'angio', 'index.html')
for f in ('icon-192.png', 'apple-touch-icon.png'): cp(os.path.join(AN, 'angio', f), 'angio', f)
soup = BeautifulSoup(s, 'lxml'); ANG = set()
for a in soup.select('nav.tabs a[href^="#"]'): add('angio', a['href'][1:], txt(a), 'Angiogram'); ANG.add(a['href'][1:])
for sec in soup.select('#anatomy>section[id],#method>section[id],#advanced>section[id]'):
    ANG.add(sec['id']); add('angio', sec['id'], txt(sec.h2), 'Angiogram')

# ---------------------------------------------------------------- critical care suite
s = rd(CC, 'app', 'index.html'); soup = BeautifulSoup(s, 'lxml'); ICU = {}
for b in soup.select('#nav button'):
    k = b['data-m']; num = b.select_one('.k').extract().get_text(); lab = txt(b); mod = soup.find(id='m-' + k); hs = mod.select('h3'); ICU[k] = []
    add('icu', k, lab, 'Critical care ' + num)
    for h in hs:
        no = h.select_one('.secnum'); no = no.extract() if no else None
        for x in h.select('.tag,.pill'): x.extract()
        t = txt(h); ICU[k].append(t)
        if no: add('icu', f'{k}/{len(ICU[k])}', t, lab)
s, n = SW.subn('', s); assert n == 1
s = rep(s, "  setTimeout(navState,350);\n  sumSync();\n}", """  setTimeout(navState,350);
  sumSync(); window.suiteAt(m,(b&&b.textContent.replace(/^\\d+/,''))||'');
}
window.suiteGo=function(h){const p=h.split('/'); if(!document.getElementById('m-'+p[0]))return; showModule(p[0]); if(!p[1])return;
  setTimeout(function(){const x=document.querySelectorAll('#m-'+p[0]+' h3')[p[1]-1]; if(!x)return; const g=x.closest('.panel')||x; g.classList.remove('collapsed'); g.scrollIntoView({block:'start'});},420);};""")
s = re.sub(r'<link rel="manifest"[^>]*>', '', s)
wr(link(s, 'icu', wait=True), 'icu', 'index.html')
s = re.sub(r'<link rel="manifest"[^>]*>', '', rd(CC, 'app', 'flashcards.html')); wr(link(s, 'icucards'), 'icu', 'flashcards.html')
s = rd(CC, 'app', 'pacing', 'index.html'); wr(link(s, 'pacing', '../../'), 'icu', 'pacing', 'index.html')
s = rd(CC, 'app', 'pacing', 'reference.html'); wr(link(s, 'pacingref', '../../'), 'icu', 'pacing', 'reference.html')
for f in ('apple-touch-icon.png', 'favicon-32.png', 'icon-192.png', 'LICENSE'): cp(os.path.join(CC, 'app', f), 'icu', f + ('.txt' if f == 'LICENSE' else ''))
add('icucards', '', 'Critical care flashcards', '134 cards'); add('pacing', '', 'Epicardial pacing flashcards', 'Pacing deck'); add('pacingref', '', 'Epicardial pacing reference', 'Critical care')

# ---------------------------------------------------------------- Hilum
shutil.copytree(HILUM, os.path.join(OUT, 'hilum'), ignore=shutil.ignore_patterns('.git*', 'README.md'))
FIN = 'suite: open a tour' in rd(HILUM, 'app.js')  # HILUM may also be hilum/ from this repository, which is already finished
a = rd(HILUM, 'app.js')
if not FIN: a = rep(a, 'window.__h={probe,', 'window.__h={renderTab,get tour(){return tour},get sel(){return sel},get N(){return N},probe,')
if not FIN: a += r"""
// ---- suite: open a tour, a structure or a part of the app, and say what is on screen
{const ready=f=>{const go=()=>Object.keys(by).length&&$('#load').hidden?f():setTimeout(go,150);go()};
window.suiteGo=h=>{const k=h.slice(0,2),v=h.slice(2);if(k=='t:')ready(()=>{const i=tours.findIndex(t=>t.n==v);if(i<0)return;find.hidden=true;endQuiz();setTab('study');tour={t:tours[i],i:0};runStep()});else if(k=='s:')ready(()=>{if(!by[v])return;find.hidden=true;endQuiz();tour=null;piece='';focusOn(v);renderTab()});else if(k=='c:')ready(async()=>{await LN.load();lvStart(+v)});else if(location.hash=='#'+h)goHash();else location.hash=h};
let was='';setInterval(()=>{if(document.hidden)return;const x=tour?['t:'+tour.t.n,tour.t.n]:sel&&by[sel]?['s:'+sel,by[sel].n]:['',''];if(x[0]!=was){was=x[0];window.suiteAt?.(...x)}},700)}
"""
wr(a, 'hilum', 'app.js')
if not FIN:
    h = rd(HILUM, 'index.html'); cfg = json.loads(re.search(r'window\.HILUM=(\{.*?\})</script>', h, re.S)[1]); cfg['other'] = ''
    h = re.sub(r'<meta name="claude:search"[^>]*>\s*', '', h)
    setcfg = lambda c: re.sub(r'window\.HILUM=\{.*?\}</script>', lambda m: 'window.HILUM=' + json.dumps(c) + '</script>', h, count=1, flags=re.S)
    wr(link(setcfg(cfg), 'hilum', wait=True), 'hilum', 'index.html')
    # phone: same app, lighter models from data-phone/ where they exist, else the full ones
    light = json.loads(rd(HERE, 'phone-sizes.json')); c2 = dict(cfg, tier='phone', bytes={k: light.get(k, v) for k, v in cfg['bytes'].items()})
    ph = setcfg(c2).replace('<head>', '<head>\n<script>{const L=new Set(' + json.dumps(sorted(light)) + '),f=window.fetch;window.fetch=(u,o)=>{const m=typeof u=="string"&&u.match(/^\\.\\/data\\/(\\w+)\\.json$/);return m&&L.has(m[1])?f(`./data-phone/${m[1]}.json`,o).then(r=>r.ok?r:f(u,o),()=>f(u,o)):f(u,o)}}</script>', 1)
    wr(link(ph, 'hilum', wait=True), 'hilum', 'phone.html')
# six extra tours for the emergency and lung ultrasound pages: text only, every model is Hilum's own
MARK = '// ---- suite: six tours'
wr(rd(HILUM, 'scenes.js').split(MARK)[0].rstrip() + '\n' + rd(HERE, 'tours-add.js'), 'hilum', 'scenes.js')
od = json.loads(rd(HILUM, 'data', 'opd.json')); od.update(json.loads(rd(HERE, 'tours-add-sources.json'))); js(od, 'hilum', 'data', 'opd.json')
with tempfile.TemporaryDirectory() as t:
    shutil.copy(os.path.join(OUT, 'hilum', 'scenes.js'), t + '/s.mjs'); open(t + '/r.mjs', 'w').write("import{tours}from'./s.mjs';console.log(JSON.stringify(tours.map(t=>[t.n,t.d,t.h||''])))")
    T = json.loads(subprocess.run(['node', t + '/r.mjs'], capture_output=True, text=True, check=True).stdout)
TOURS = {t[0] for t in T}
for n, d, hh in T: add('hilum', 't:' + n, n, '3D step by step' + (' · ' + hh if hh else ''))
NODES = json.loads(rd(HILUM, 'data', 'nodes.json'))['nodes']; NM = {n['id']: n['n'] for n in NODES}
for n in NODES: add('hilum', 's:' + n['id'], n['n'], '3D structure' + (' · ' + NM[n['p']] if n.get('p') in NM else ''))
for k, c in enumerate(json.loads(rd(HILUM, 'data', 'cases.json'))): add('hilum', f'c:{k}', c['n'], '3D viva case · ' + c['h'])

# ---------------------------------------------------------------- the lab: modules ported from the owner's Ostium app, kept in lab/ of this repository (they read the models in hilum/data)
LABD = os.path.abspath(os.path.join(HERE, '..', '..', 'lab')); cp(LABD, 'lab')
if '--web' not in sys.argv:  # a Claude app holds at most 512 files: the lab's pictures go in one file, and go.js puts them back
    import base64, glob
    pics = sorted(glob.glob(OUT + '/lab/*/*.webp')); js({os.path.relpath(f, OUT + '/lab'): base64.b64encode(open(f, 'rb').read()).decode() for f in pics}, 'lab', 'img.json')
    for d in ('spot', 'stages'): shutil.rmtree(f'{OUT}/lab/{d}')
    for f in glob.glob(OUT + '/lab/plates/*.webp'): os.remove(f)
    ent = ['lab', 'anatomy', 'field', 'reconstruction', 'round', 'skills', 'solid-worker']  # the modules are joined too (needs: npm i esbuild, and ESBUILD set to its path)
    subprocess.run([os.environ.get('ESBUILD', 'esbuild'), *[f'{LABD}/{e}.mjs' for e in ent], '--bundle', '--splitting', '--format=esm', '--minify', '--charset=utf8', '--out-extension:.js=.mjs', '--log-level=error', '--outdir=' + OUT + '/lab', '--allow-overwrite'], check=True)
    for f in glob.glob(OUT + '/lab/*.mjs') + [OUT + '/lab/ct.js', OUT + '/lab/states.js']:
        b = os.path.basename(f)
        if os.path.exists(os.path.join(LABD, b)) and b[:-4] not in ent: os.remove(f)
    dat = [f for f in glob.glob(OUT + '/lab/*.json') if not f.endswith('img.json')] + [OUT + '/lab/plates/index.json']
    js({os.path.relpath(f, OUT + '/lab'): json.load(open(f, encoding='utf-8')) for f in dat}, 'lab', 'data.json')
    for f in dat: os.remove(f)
    os.rmdir(OUT + '/lab/plates')
    wr(rd(LABD, 'go.js') + """

{const f=window.fetch;let D;window.fetch=(u,o)=>{const k=String(u?.url||u).replace(/^\\.\\//,'');return/^[\\w/-]+\\.json$/.test(k)&&k!=='img.json'&&k!=='data.json'?(D=D||f('data.json').then(r=>r.json())).then(d=>k in d?new Response(JSON.stringify(d[k]),{headers:{'Content-Type':'application/json'}}):f(u,o)):f(u,o)}}
{let J;const put=i=>{const k=i.getAttribute('src');if(/^(plates|spot|stages)\\//.test(k||''))(J=J||fetch('img.json').then(r=>r.json())).then(d=>{if(d[k]&&i.getAttribute('src')===k)i.src='data:image/webp;base64,'+d[k]})};
new MutationObserver(L=>{for(const m of L){if(m.type==='attributes')put(m.target);else for(const n of m.addedNodes)if(n.nodeType===1){if(n.tagName==='IMG')put(n);n.querySelectorAll('img').forEach(put)}}}).observe(document,{childList:true,subtree:true,attributes:true,attributeFilter:['src']})}
""", 'lab', 'go.js')
LAB = json.loads(re.search(r'^const LAB=(.*?\]\]\]\]);$', rd(HERE, 'shell.js'), re.M | re.S)[1]); LABS = {}
def lab(h, t, w): LABS[h] = t; add('lab', h, t, w)
for g, l in LAB:
    for _, h, t, w in l: lab(h, t, 'Lab · ' + w)
for k, x in enumerate(json.loads(rd(LABD, 'toe.json'))): lab(f'skills.html#echo/{k}', 'TOE view: ' + x['name'], 'Lab · ' + x['level'])
lab('reconstruction.html#mitral', 'Mitral valve reconstruction', 'Lab · Valve and root reconstruction'); lab('reconstruction.html#repair', 'Incisions, patches and sutures, step by step', 'Lab · Valve and root reconstruction')
for k, n in enumerate(re.findall(r"^ \['([^']+)'", rd(LABD, 'diseases.mjs'), re.M)): lab(f'skills.html#pathology/{k}', 'Compare: ' + n, 'Lab · disease models')
FLD = json.loads(subprocess.run(['node', '--input-type=module', '-e', f"const{{fields}}=await import('file://{LABD}/fields.mjs');console.log(JSON.stringify(fields.map(f=>f.n)))"], capture_output=True, text=True, check=True).stdout)
for k, n in enumerate(FLD + [x['title'] for x in json.loads(rd(LABD, 'operative.json'))]): LABS.pop(f'dissect.html#field/{k}', 0); lab(f'dissect.html#field/{k}', n, 'Lab · focused dissection')

# ---------------------------------------------------------------- topics
topics, cur, bad = [], None, []
for ln in rd(HERE, 'topics.txt').splitlines():
    if not ln.strip() or ln.startswith('#'): continue
    if ln[0] != ' ':
        i_, t, g = [x.strip() for x in ln.split('|')]; cur = {'id': i_, 't': t, 'g': g, 'l': []}; topics.append(cur); continue
    k, v = ln.strip().split(':', 1); L = []
    for x in [y.strip() for y in v.split(';' if k in 'al' else ',')]:
        app = {'n': 'st4', 'x': 'st4', 'c': 'st4cards', 'k': 'angiocards', 'a': 'hilum', 'i': 'icu', 'g': 'angio', 'l': 'lab'}[k]
        if k in 'nx':
            sl = x.split('--')[0]; ok = sl in NOTES and ('--' not in x or x in NOTES[sl]); a_, t = (f'{sl}/{x}', heads.get(x, x)) if '--' in x else (x, TITLE.get(x, x))
        elif k in 'ck': ok = x in DECK[app]; a_ = 'page:' + x; t = next((p['t'] for p in (d1 if k == 'c' else d2)['pages'] if p['s'] == x), x)
        elif k == 'a': ok = x in TOURS; a_ = 't:' + x; t = x
        elif k == 'l': ok = x in LABS; a_ = x; t = LABS.get(x, x)
        elif k == 'i':
            m_, _, n_ = x.partition('/'); ok = m_ in ICU and (not n_ or 0 < int(n_) <= len(ICU[m_])); a_ = x; t = (ICU[m_][int(n_) - 1] if n_ else next(r[2] for r in IX if r[0] == 'icu' and r[1] == m_)) if ok else x
        else: ok = x in ANG; a_ = x; t = next((r[2] for r in IX if r[0] == 'angio' and r[1] == x), x)
        if not ok: bad.append((cur['id'], k, x))
        L.append([a_, t])
    cur['l'].append([k, app, L])
assert not bad, bad
CARDS = ('st4cards', 'angiocards', 'icucards', 'pacing')
# the Exam tab: src/exam/make_exam.py writes exam.json. Its stations join the search, and each topic page links to the questions on it
EXAM = json.loads(rd(HERE, 'exam.json'))
for s in EXAM['s']: add('exam', 'exam-s-' + s['i'], s['t'], 'Section 2 station')
for s in EXAM['q'] + EXAM['s']: assert s['n'][0].split('/')[1] in NOTES[s['n'][0].split('/')[0]], s['n']
for k in EXAM['v'].values():
    for h, _ in k: assert h.split('/')[1] in NOTES[h.split('/')[0]], h
for i, (t, _, l) in enumerate(EXAM['t']):
    for h, _ in l:
        x = next(y for y in topics if y['id'] == h); x.setdefault('q', [i, sum(q['d'] == t for q in EXAM['q'])])
js(topics, 'suite', 'topics.json'); js([r for r in IX if r[0] not in CARDS], 'suite', 'index.json')
for t in topics: assert t['g'] in ('Cardiac', 'ICU', 'Thoracic', 'Congenital')

# ---------------------------------------------------------------- shell
for f in ('shell.js', 'shell.css', 'link.js', 'papers.js', 'papers.json', 'exam.js', 'exam.json'): cp(os.path.join(HERE, f), 'suite', f)
for f in ('heart.webp', 'icon-192.png', 'icon-512.png', 'apple-touch-icon.png'): cp(os.path.join(HERE, f), 'suite', f)
URLS = {'main': '../', 'cards': 'cards/'} if '--web' in sys.argv else json.loads(rd(HERE, 'urls.json')); wr(rep(rd(HERE, 'index.html'), 'CARDS_URL', URLS['cards']), 'index.html'); cp(os.path.join(HERE, 'sw.js'), 'sw.js'); cp(os.path.join(HERE, 'manifest.webmanifest'), 'manifest.webmanifest')
if '--web' not in sys.argv:  # the 512-file limit again: exam.js rides at the end of papers.js, and the private page loads one script fewer
    wr(rd(HERE, 'papers.js') + '\n;' + rd(HERE, 'exam.js'), 'suite', 'papers.js'); os.remove(OUT + '/suite/exam.js')
    h = rd(OUT, 'index.html'); t = '<script src="suite/exam.js"></script>\n'; assert h.count(t) == 1; wr(h.replace(t, ''), 'index.html')
# ---------------------------------------------------------------- the Emergency tab: every emergency section of the notes, by page
EM = [[t, [[r[1], re.sub(r'^\d+\. ', '', r[2])] for r in IX if r[0] == 'st4' and r[1].startswith(k + '/') and not re.search('Sources and what|Gaps filled|Guideline updates', r[2])]] for k, t in (('em3', 'Heart, aorta and bypass'), ('em1', 'Airway'), ('em2', 'Chest'))]
EM.append(['Children', [[r[1], r[2]] for r in IX if r[0] == 'st4' and r[1].startswith('g13/') and re.match('(?i)cardiac arrest after paed|neonatal cardiac emerg', r[2])]])
assert [len(l) for _, l in EM] == [18, 19, 18, 2], [len(l) for _, l in EM]
assert sum(r[0] == 'st4' and "'" + r[1] + "'" in rd(HERE, 'shell.js') for r in IX if r[1].startswith('em4/')) == 5  # the five em4 buttons point at real sections
open(OUT + '/suite/emergency.json', 'w').write(json.dumps(EM, ensure_ascii=False, separators=(',', ':')))
# ---------------------------------------------------------------- the flashcards app, in its own folder next to OUT
OC = OUT + '-cards'; shutil.rmtree(OC, ignore_errors=True); os.makedirs(OC + '/suite'); os.makedirs(OC + '/icu')
for d in ('st4cards', 'angiocards'): shutil.move(os.path.join(OUT, d), os.path.join(OC, d))
shutil.move(OUT + '/icu/flashcards.html', OC + '/icu/flashcards.html'); shutil.move(OUT + '/suite/cards.json', OC + '/suite/cards.json')
os.makedirs(OC + '/icu/pacing'); shutil.move(OUT + '/icu/pacing/index.html', OC + '/icu/pacing/index.html')
for f in ('apple-touch-icon.png', 'favicon-32.png', 'LICENSE.txt'): shutil.copy(OUT + '/icu/' + f, OC + '/icu/' + f)
for f in ('shell.js', 'shell.css', 'link.js', 'icon-192.png', 'icon-512.png', 'apple-touch-icon.png'): shutil.copy(OUT + '/suite/' + f, OC + '/suite/' + f)
shutil.copy(OUT + '/hilum/LICENSE-3DSlicer-sample-scan.txt', OC + '/LICENSE-3DSlicer-sample-scan.txt')  # the label-the-picture cards use slices of these scans
open(OC + '/suite/index.json', 'w').write(json.dumps([r for r in IX if r[0] in CARDS], ensure_ascii=False))
open(OC + '/index.html', 'w').write(rep(rd(HERE, 'cards.html'), 'MAIN_URL', URLS['main'])); shutil.copy(OUT + '/sw.js', OC + '/sw.js')
open(OC + '/manifest.webmanifest', 'w').write(rd(HERE, 'manifest.webmanifest').replace('Cardiothoracics', 'CT flashcards'))
print('topics', len(topics), 'links', sum(len(x[2]) for t in topics for x in t['l']), '| index', len(IX), collections.Counter(r[0] for r in IX))
tot = [(os.path.getsize(os.path.join(r, f)), os.path.relpath(os.path.join(r, f), OUT)) for r, _, fs in os.walk(OUT) for f in fs]
print('files', len(tot), 'MB', sum(t[0] for t in tot) // 1000000, 'largest', max(tot))
