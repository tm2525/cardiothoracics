// The shell: one bar, one search, topic pages, and a frame for each app. Each app reports where it is through suite/link.js.
{
// two apps share this file: the main app for learning, and the practice app (exam questions and flashcards). index.html says which one this is and where the other lives
const DECKS=window.SUITE.app==='cards',OTHER=window.SUITE.other,NAME=DECKS?'CT practice':'Cardiothoracics';
const $=s=>document.querySelector(s),esc=s=>String(s??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const store=(k,v)=>{try{if(v===undefined)return JSON.parse(localStorage.getItem(k)||'null');localStorage.setItem(k,JSON.stringify(v))}catch{return null}};
const CLAUDE=!!window.claude?.use,PHONE=matchMedia('(pointer:coarse)').matches&&Math.min(screen.width,screen.height)<600,LIVE=PHONE?3:9;
if(!CLAUDE){const l=document.createElement('link');l.rel='manifest';l.href='manifest.webmanifest';document.head.append(l);if('serviceWorker'in navigator&&location.protocol==='https:')navigator.serviceWorker.register('sw.js').catch(()=>{})}

// app: page to load, tab it sits under, name, address in the bar
const APPS={
 st4:{src:'st4/index.html',tab:'notes',n:'Notes'},
 icu:{src:'icu/index.html',tab:'icu',n:'Critical care'},
 hilum:{src:PHONE?'hilum/phone.html':'hilum/index.html',tab:'anatomy',n:'3D anatomy and operations'},
 angio:{src:'angio/index.html',tab:'angio',n:'Angiogram and ECG'},
 lab:{src:'lab/skills.html',tab:'lab',n:'Lab'},
 st4cards:{src:'st4cards/index.html',tab:'cards',at:'cards-notes',n:'ST4 and FRCS flashcards'},
 angiocards:{src:'angiocards/index.html',tab:'cards',at:'cards-angio',n:'Angiogram and ECG flashcards, vivas'},
 icucards:{src:'icu/flashcards.html',tab:'cards',at:'cards-icu',n:'Critical care flashcards'},
 pacing:{src:'icu/pacing/index.html',tab:'cards',at:'cards-pacing',n:'Epicardial pacing flashcards'},
 pacingref:{src:'icu/pacing/reference.html',tab:'icu',at:'pacing-reference',n:'Epicardial pacing reference'}};
for(const k in APPS)if((APPS[k].tab==='cards')!==DECKS)delete APPS[k];
const TAB=DECKS?{}:{notes:'st4',icu:'icu',anatomy:'hilum',angio:'angio'},BYAT=Object.fromEntries(Object.entries(APPS).filter(x=>x[1].at).map(([k,a])=>[a.at,k]));
const DIR={st4:'st4',st4cards:'st4cards',angiocards:'angiocards',angio:'angio',hilum:'hilum',lab:'lab'};
const appOf=p=>/^icu\/flashcards/.test(p)?'icucards':/^icu\/pacing\/ref/.test(p)?'pacingref':/^icu\/pacing/.test(p)?'pacing':/^icu\//.test(p)?'icu':DIR[p.split('/')[0]]||null;

// the lab: [group, [[key for the bar, page with its hash, name, what it does]]]. build.py reads this list for the search index, so keep it plain JSON
const LAB=[["Echo and imaging",[["toe","skills.html#echo","TOE views, moving","28 standard views: turn the probe, hide the labels, name the structures"],["heart","lab.html#heart","Heart CT","Scroll a real scan in three planes and tap to name what you see"],["lungs","lab.html#lung","Chest CT","The same for the lungs, airways and lymph node stations"],["ct","lab.html#volume","CT to 3D model","Outline a structure on a scan, turn it in 3D, save it as an STL file"],["coronary","lab.html#coronary","Coronary projections","Change the angle and see which vessel opens up"],["scope","lab.html#scope","Bronchoscopy","Drive down the airway tree and name each segment"]]],
["Operative anatomy",[["dissect","dissect.html#field/0","Focused dissections","69 close-ups: what lies next to each stitch, and how to see it on imaging"],["regions","anatomy.html","Regional atlas","Peel layers region by region, with the danger structures marked"]]],
["Technique",[["suture","skills.html#motion","Suturing, step by step","Three animations you can slow down and scrub"],["valves","reconstruction.html#root","Valve and root reconstruction","Root, mitral valve and repair drawings that respond to what you change"],["root","lab.html#root","Aortic root, hands on","Pull the tissue with forceps and step through a valve replacement"],["mitral","lab.html#mitral","Mitral repair, hands on","Pull the leaflet with forceps and step through a repair"]]],
["Physiology",[["ecmo","lab.html#support","ECMO and balloon pump","VA ECMO, afterload and the mixing point, with live pressure traces"],["flow","lab.html#flow","Blood flow through the heart","Follow the flow through each chamber and defect"]]],
["Case practice",[["prep","round.html#prep-0","Case preparation","26 operations: anatomy to name, steps to say aloud, a 15 minute rehearsal"],["viva","round.html#viva","Timed viva room","Questions against the clock, with spaced recall of the ones you miss"],["disease","skills.html#pathology","Compare diseases","15 groups of disease models side by side"],["evidence","skills.html#review","What the sources say","Each anatomical claim with the paper behind it"],["reading","lab.html#reading","Reading desk","Chapters, guidelines and papers by operation"],["log","round.html#log","Practice log","What you have rehearsed, kept on this device"]]]];
const LABAT=Object.fromEntries(LAB.flatMap(g=>g[1]).map(m=>[m[0],m[1]])),labKey=at=>{const c=x=>x.replace(/\?[^#]*/,'').replace(/^(round\.html#prep).*/,'$1').split('/')[0],a=c(at||'');return Object.keys(LABAT).find(k=>c(LABAT[k])===a)||Object.keys(LABAT).find(k=>LABAT[k].split('#')[0]===a.split('#')[0])};
// ---------------------------------------------------------------- data
const get=(u,m={})=>{let p;return()=>p=p||fetch(u).then(r=>{if(!r.ok)throw Error(u);return r.json()}).catch(e=>{p=null;throw e})};
const topicsJ=DECKS?async()=>[]:get('suite/topics.json'),indexJ=get('suite/index.json'),cardsJ=DECKS?get('suite/cards.json'):async()=>({cards:[],pages:[]});
let TOPICS=null;
const KIND={n:'Read',a:'See and operate in 3D',i:'At the bedside',g:'On the film and ECG',l:'Practise in the lab',x:'Work it out',c:'Flashcards, in the practice app',k:'Film and ECG cards, in the practice app'},ORDER=['n','a','l','i','g','x','c','k'];

// ---------------------------------------------------------------- frames
const F={};let on=null,last=store('suite-last')||{};
const frameFor=(app,h)=>{let f=F[app];if(f){f.used=Date.now();if(h!=null&&h!==''&&h!==f.at)f.ready?send(f,{t:'go',h}):f.want=h;else if(h&&h===f.at&&f.ready)send(f,{t:'go',h});return f}
  // on a phone keep only the last few apps in memory
  const old=Object.entries(F).sort((a,b)=>a[1].used-b[1].used);while(old.length>=LIVE){const[k,x]=old.shift();x.el.remove();delete F[k]}
  const el=document.createElement('iframe');el.name='suite'+(CLAUDE?' claude':'');el.title=APPS[app].n;el.allow='fullscreen; clipboard-write';
  f=F[app]={el,used:Date.now(),ready:false,want:h||null,at:'',title:''};const inUrl=h&&(app==='st4'||app==='angio'||app==='lab')&&h[0]!=='?';if(inUrl)f.want=null;el.src=app==='lab'&&h?'lab/'+h:APPS[app].src+(inUrl?'#'+h:'');el.hidden=true;$('#frames').append(el);
  f.slow=setTimeout(()=>{if(!f.ready&&on===app){$('#wait').textContent='Still loading. Check your signal.'}},15000);return f};
const send=(f,m)=>f.el.contentWindow?.postMessage({suite:1,...m},'*');
const waitMsg=()=>{const f=F[on],w=$('#wait');w.hidden=!f||f.ready;if(f&&!f.ready)w.textContent='Opening '+APPS[on].n+'…'};

// ---------------------------------------------------------------- where we are: the bar's address is a plain #name
const slug=(app,at)=>{if(app==='lab'){const k=labKey(at);return'lab'+(k?'-'+k:'')}const a=APPS[app]||{tab:{st4:'notes',icu:'icu',hilum:'anatomy',angio:'angio'}[app]};if(a.at)return a.at;const p=(at||'').split('/')[0];return a.tab+((app==='st4'||app==='icu'||app==='angio')&&/^[a-z0-9]+$/i.test(p)&&p!=='home'?'-'+p:'')};
let here='';const setHash=(h,push)=>{if(h===here)return;here=h;try{push?location.hash=h:history.replaceState(history.state,'','#'+h)}catch{location.hash=h}};
// the other app opens in its own tab, at the same page or deck
const leave=(app,h)=>out(OTHER+'#'+(app==='angiocards'?'cards-angio'+(h==='viva'?'-viva':/^page:/.test(h)?'-'+h.slice(5):''):app==='st4cards'?'cards-notes'+(/^page:/.test(h)?'-'+h.slice(5):''):app==='icucards'?'cards-icu':app==='pacing'?'cards-pacing':app==='pacingref'?'pacing-reference':app==='st4'&&/^(\w+)\/\1--[\w-]+$/.test(h||'')?'notes-'+h.split('/')[1]:slug(app,h)));
// exam practice left the main app on 1 January 2027. Old #exam addresses go on to the practice app. On the web both apps share one store, so scores are already there;
// inside Claude each app has its own, so the link carries the scores and exam.js takes them in
const examAt=(h='exam')=>{const s=CLAUDE&&h==='exam'&&store('ct-exam');return OTHER+'#'+(s&&(Object.keys(s.q||{}).length||Object.keys(s.st||{}).length)?'exam-in-'+btoa(JSON.stringify({q:s.q,st:s.st})).replace(/\+/g,'.').replace(/\//g,'_').replace(/=+$/,''):h)};
function moved(h){if(!CLAUDE)return location.replace(examAt(h));page('moved',false);$('#page').innerHTML=`<section class="top in"><h1>Exam practice has moved</h1><p>The questions and stations now sit with the flashcards, in their own app.</p></section><section class="in"><ul class="rows"><li><a href="${esc(examAt())}" target="_blank" rel="noopener"><b>Open exam practice</b><small>Your scores go with you</small></a></li></ul></section>`}
const out=u=>{const l=document.createElement('a');l.href=u;l.target='_blank';l.rel='noopener';document.body.append(l);l.click();l.remove()};
function open(app,h,push=true){if(!APPS[app])return leave(app,h);if(h==null&&!F[app])h=last[app]?.[0]||'';closeAll();on=app;const f=frameFor(app,h);
  for(const k in F)F[k].el.hidden=k!==app;$('#page').hidden=true;setHash(slug(app,h||f.at),push);paint();waitMsg()}
function page(name,push=true){closeAll();on=null;for(const k in F)F[k].el.hidden=true;$('#wait').hidden=true;$('#page').hidden=false;setHash(name,push);paint(name);
  const P=$('#page');P.scrollTop=0;window.EXAM?.stop();if(name.startsWith('topic-'))topic(name.slice(6));else if(name==='emergency')emergency();else if(name==='papers')window.PAPERS.show(P,CLAUDE);else if(DECKS&&/^exam/.test(name))window.EXAM.show(P,name,page);else if(name==='lab')labs();else if(name!=='moved')DECKS?decks():home()}
function paint(name){const t=on?(DECKS?on:on==='icu'&&/^crash/.test(F[on]?.at)||on==='st4'&&/^em\d/.test(F[on]?.at)?'emergency':APPS[on].tab):name==='emergency'||name==='papers'||name==='lab'?name:/^exam/.test(name)?'exam':'home';document.querySelectorAll('[data-tab]').forEach(a=>a.dataset.tab===t?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));
  {const a=$('#tabs [aria-current]'),b=$('#tabs');if(a&&b.scrollWidth>b.clientWidth)b.scrollLeft=a.offsetLeft-b.offsetLeft-(b.clientWidth-a.offsetWidth)/2}
  $('#linksB').hidden=DECKS||!on||on==='pacingref';document.title=(on?APPS[on].n:name==='emergency'?'Emergency':name==='papers'?'New papers':name==='lab'?'Lab':/^exam/.test(name)?'Exam practice':name?.startsWith('topic-')?(TOPICS?.find(x=>x.id===name.slice(6))?.t||'Topic'):'')+(on||name!=='home'?' · ':'')+NAME}
function route(){const h=location.hash.slice(1)||'home';if(h===here)return;const[a,...r]=h.split('-'),sub=r.join('-');
  {const m=DECKS&&h.match(/^cards-(notes|angio)-([a-z0-9]+)$/);if(m)return open(m[1]==='notes'?'st4cards':'angiocards',m[2]==='viva'?'viva':'page:'+m[2],false)}if(BYAT[h])return open(BYAT[h],null,false);if(a==='exam'&&!DECKS)return moved(h);if(h==='home'||(DECKS?a==='exam':a==='topic'||h==='emergency'||h==='papers'||h==='lab'))return page(h,false);{const m=!DECKS&&h.match(/^notes-(\w+)(--[\w-]+)$/);if(m)return open('st4',m[1]+'/'+m[1]+m[2],false)}if(a==='lab'&&LABAT[sub]&&!DECKS)return open('lab',labKey(F.lab?.at)===sub?null:LABAT[sub],false);
  if(TAB[a]){const app=TAB[a],f=F[app];return open(app,sub?(f&&(f.at||'').split('/')[0]===sub?null:sub):null,false)}page('home',false)}
addEventListener('hashchange',route);

// links anywhere in the shell: data-app and data-h, or a plain #name
document.addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;if(a.dataset.app==='exam'){e.preventDefault();return page(a.dataset.h)}if(a.dataset.app){e.preventDefault();open(a.dataset.app,a.dataset.h||null);return}
  const h=a.getAttribute('href');if(h?.[0]!=='#')return;e.preventDefault();const n=h.slice(1);if(DECKS&&/^topic-/.test(n))return out(OTHER+h);if(BYAT[n])return open(BYAT[n],null);if(TAB[n])return(on===TAB[n]||/^(crash|em\d)/.test(F[TAB[n]]?.at||last[TAB[n]]?.[0]))&&n!=='anatomy'?open(TAB[n],{st4:'home',icu:'lcos',angio:'anatomy'}[TAB[n]]):open(TAB[n],null);page(n)});

// ---------------------------------------------------------------- messages from the apps
const runs={};
addEventListener('message',async e=>{const d=e.data;if(!d||d.suite!==1)return;const app=Object.keys(F).find(k=>F[k].el.contentWindow===e.source);if(!app)return;const f=F[app],m=APPS[app];
  if(d.t==='ready'){f.ready=true;clearTimeout(f.slow);if(f.want!=null)send(f,{t:'go',h:f.want});f.want=null;if(on===app)waitMsg()}
  else if(d.t==='at'){f.at=String(d.h||'');f.title=String(d.title||'');if(f.at){last[app]=[f.at,f.title];store('suite-last',last)}if(on===app){setHash(slug(app,f.at),false);paint()}
    if(app==='lab'&&f.at){const at=f.at;indexJ().then(I=>{const r=I.find(r=>r[0]==='lab'&&r[1]===at)||I.find(r=>r[0]==='lab'&&r[1]===at.replace(/\/\d+$/,''));if(r&&f.at===at){f.title=r[2].replace(/^(TOE view|Compare): /,'');last.lab=[at,f.title];store('suite-last',last)}}).catch(()=>{})}}
  else if(d.t==='open'){const k=appOf(String(d.path));if(k){let h=String(d.h||'');if(k==='lab')h=String(d.path).slice(4)+(h?'#'+h:'');if(k==='st4'&&!h)h='home';if(k==='angiocards'&&!h)h=null;open(k,h)}}
  else if(d.t==='find')openFind();
  else if(d.t==='ext'){if(/^https?:\/\//.test(d.u))out(d.u)} // the viewer opens outside links only from the outer page
  else if(d.t==='stop')runs[d.rid]?.abort();
  else if(d.t==='rpc'){const back=x=>send(f,{rid:d.rid,...x});try{
      if(!CLAUDE||!['sample','downloads'].includes(d.use))return back({val:null});const c=await window.claude.use(d.use);
      if(d.fn==='?')return back({val:!!c});if(!c)throw{code:'not_granted',message:'Not available in this view'};
      if(d.use==='downloads')return back({val:void await c.save(d.args[0])});
      if(d.fn==='limits')return back({val:JSON.parse(JSON.stringify(await c.limits()))});
      const ctl=runs[d.rid]=new AbortController(),o={...d.args[1],signal:ctl.signal};if(d.stream)o.onText=x=>back({text:{text:x.text,delta:x.delta}});
      const r=await(d.fn==='json'?c.json(d.args[0],o):c(d.args[0],o));back({val:JSON.parse(JSON.stringify(r??null))})}
    catch(x){back({err:{code:x?.code,message:String(x?.message||x),text:x?.text}})}finally{delete runs[d.rid]}}});

// ---------------------------------------------------------------- home, topics, cards
const row=(app,h,t,s)=>`<li><a href="#" data-app="${app}" data-h="${esc(h)}"><b>${esc(t)}</b>${s?`<small>${esc(s)}</small>`:''}</a></li>`;
const CRASH=[['crash/1','Arrest on the ICU'],['em4/em4--cardiac-arrest-on-the-ward-after-heart-surgery','Arrest on the ward'],['crash/2','Tamponade'],['crash/6','Bleeding'],['crash/5','RV failure'],['crash/3','SAM'],['crash/7','Vasoplegia'],['crash/8','VT or VF storm'],['crash/9','Pacing failure'],['crash/11','Desaturation'],['crash/13','Shock after STEMI'],['crash/4','Worse on balloon pump'],['crash/10','ECMO circuit'],['crash/12','Arrest on Impella or ECMO']],THEATRE=[['em4/em4--air-in-the-bypass-circuit','Air in the bypass circuit'],['em4/em4--aortic-dissection-at-cannulation','Dissection at cannulation'],['em4/em4--torn-pulmonary-artery-during-lobectomy','Torn pulmonary artery'],['em4/em4--av-groove-rupture-after-mitral-valve-replacement','AV groove rupture']],IN3D=['air in the bypass circuit','dissection at cannulation','torn pulmonary artery','AV groove rupture','arrest after heart surgery'].map(x=>['t:Emergency: '+x,x[0].toUpperCase()+x.slice(1)]);
const pills=l=>`<div class="g">${l.map(([h,t])=>`<a href="#" data-app="${h[0]==='e'?'st4':h[0]==='t'?'hilum':'icu'}" data-h="${h}">${t}</a>`).join('')}</div>`;
const emergJ=DECKS?async()=>[]:get('suite/emergency.json');
function emergency(){$('#page').innerHTML=`<section class="crash"><div class="in"><h1>Emergency</h1><p>Tap for the steps.</p><h2>ICU and ward</h2>${pills(CRASH)}<h2>In theatre</h2>${pills(THEATRE)}<h2>See it in 3D</h2>${pills(IN3D)}</div></section>
 <div class="in cols" id="el"><p class="sec">Loading the emergency notes…</p></div>
 <footer class="foot in"><p>Decision support for clinicians. No consultant has checked the content. Follow your local protocol.</p></footer>`;
 emergJ().then(E=>{const el=$('#el');if(el)el.innerHTML=E.map(([t,l])=>`<section class="sec"><h2>${esc(t)}</h2><ul class="rows">${l.map(([h,x])=>row('st4',h,x)).join('')}</ul></section>`).join('')}).catch(()=>{const el=$('#el');if(el)el.innerHTML='<p class="sec">The emergency notes did not load. Check your signal and reload.</p>'})}
function due(){const t=(()=>{const d=new Date();return Math.floor((d-d.getTimezoneOffset()*6e4)/864e5)})(),n=k=>{const s=store(k);return s?.c?[Object.values(s.c).filter(x=>x&&x.d<=t).length,Object.keys(s.c).length]:[0,0]};
  const q=store('ccc-suite-sm2-v1')||{},c=Object.values(q).filter(x=>x?.reps>0);return{st4cards:n('st4cards-v1'),angiocards:n('angiocards-v1'),icucards:[c.filter(x=>x.due<=Date.now()).length,c.length]}}
const dueRows=()=>{const d=due(),N={st4cards:'12,300 cards from the notes',angiocards:'316 cards and 21 viva cases',icucards:'134 cards',pacing:'Threshold, modes and troubleshooting'};
  return Object.keys(N).map(k=>row(k,'',APPS[k].n,N[k]+(d[k]?.[1]?` · ${d[k][1]} seen, ${d[k][0]} due today`:''))).join('')};
const examRows=()=>{const s=store('ct-exam')||{},q=Object.values(s.q||{}),r=s.run,n=Object.keys(s.st||{}).length,L=(h,t,x)=>`<li><a href="#${h}"><b>${t}</b><small>${x}</small></a></li>`;
  return(r?L('exam-'+(/^p[12]$/.test(r.k)?r.k:'run'),'Continue '+(/^p[12]$/.test(r.k)?'Paper '+r.k[1]:'your short set'),`${Object.keys(r.a||{}).length} of ${r.l.length} answered`):'')
   +L('exam','Written questions','240 questions: two timed papers, or short sets by topic'+(q.length?` · ${q.filter(x=>x[0]).length} right of ${q.length} tried`:''))+L('exam-s','Clinical and oral stations','48 stations: patients, instruments, imaging, orals'+(n?` · ${n} done`:''))+L('exam-ca','Circuit A','Half the stations, in exam order and timings')+L('exam-cb','Circuit B','The other half')};
function labs(){const at=last.lab;$('#page').innerHTML=`<section class="top in"><h1>Lab</h1><p>Practise with moving echo views, dissections, simulators and timed cases.</p>${at?.[0]?`<ul class="rows">${row('lab',at[0],'Continue',at[1])}</ul>`:''}</section>
 <div class="in cols">${LAB.map(([t,l])=>`<section class="sec"><h2>${esc(t)}</h2><ul class="rows">${l.map(([,h,n,w])=>row('lab',h,n,w)).join('')}</ul></section>`).join('')}</div>
 <footer class="foot in"><p>Teaching models, not patient data. The simulators show directions of change, not predictions. No consultant has checked the content.</p></footer>`}
const NAMES={st4:'Notes',icu:'Critical care',hilum:'3D anatomy',angio:'Angiogram and ECG'},WHAT={st4:'123 pages: topics, cheat sheets, trials, calculators',icu:'26 modules: low output, ECMO, Impella, gases, drugs',hilum:'253 operations and tours, 2,930 structures, viva cases',angio:'How to read a film, cath lab, graft planning, ECG'};
function home(){$('#page').innerHTML=`<section class="hero"><div class="in"><div class="txt"><h1>Cardio&shy;thoracics</h1><p>Notes, critical care, 3D operations, angiograms and a practice lab, linked topic by topic.</p></div><img src="suite/heart.webp" width="640" height="830" alt="The heart from the front, with its coronary arteries">
 <button class="big" id="homeQ" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.500" cy="10.500" r="6.500"/><path d="M15.500 15.500L21 21"/></svg>Search everything</button></div></section>
 <section class="sec in"><h2>Open an app</h2><ul class="rows cols">${Object.keys(NAMES).map(k=>row(k,last[k]?.[0]||'',NAMES[k],last[k]?.[1]?'Continue: '+last[k][1]:WHAT[k])).join('')}<li><a href="#lab"><b>Lab</b><small>Moving TOE views, 69 dissections, suturing, ECMO simulator, timed viva room</small></a></li><li><a href="#papers"><b>New papers</b><small>The latest from PubMed: surgical journals, JAMA, Nature, NEJM and more</small></a></li></ul></section>
 <section class="due"><div class="in"><h2>Practice</h2><p>Exam questions and flashcards have their own app.</p><ul class="rows cols"><li><a href="${esc(examAt())}" target="_blank" rel="noopener"><b>Exam questions</b><small>FRCS (C-Th): two timed papers, 48 stations, scores by topic</small></a></li><li><a href="${esc(OTHER)}" target="_blank" rel="noopener"><b>Flashcards</b><small>Four decks and the viva cases</small></a></li></ul></div></section>
 <section class="sec in"><h2>Topics</h2><div class="cols" id="tl"><p>Loading topics…</p></div></section>
 <footer class="foot in"><p>Revision and decision support for clinicians. No consultant has checked the content. Check the cited source before you rely on a number or a dose. Not a medical device.</p><p>Progress and stars are kept on this device. Never enter patient names or numbers.</p></footer>`;
 $('#homeQ').onclick=openFind;
 topicsJ().then(T=>{TOPICS=T;const el=$('#tl');if(el)el.innerHTML=['Cardiac','ICU','Thoracic','Congenital'].map(g=>`<div><h3>${g==='ICU'?'Critical care':g}</h3><ul class="rows">${T.filter(t=>t.g===g).map(t=>`<li><a href="#topic-${t.id}"><b>${esc(t.t)}</b></a></li>`).join('')}</ul></div>`).join('')}).catch(()=>{const el=$('#tl');if(el)el.innerHTML='<p>The topics did not load. Check your signal and reload.</p>'})}
function decks(){$('#page').innerHTML=`<section class="top in"><h1>CT practice</h1><p>Exam questions and flashcards. Scores and schedules are kept on this device.</p></section><div class="in cols"><section class="sec"><h2>Exam questions</h2><ul class="rows">${examRows()}</ul></section><section class="sec"><h2>Flashcards</h2><ul class="rows">${dueRows()}</ul></section></div>
 <section class="due"><div class="in"><h2>Notes, critical care, 3D and angiograms</h2><ul class="rows"><li><a href="${esc(OTHER)}" target="_blank" rel="noopener"><b>Open Cardiothoracics</b><small>The main app, for learning. Questions and cards link back to its notes</small></a></li></ul></div></section>
 <footer class="foot in"><p>Revision for clinicians. No consultant has checked the content. Not a medical device.</p></footer>`}
const groups=t=>ORDER.map(k=>t.l.find(x=>x[0]===k)).filter(Boolean);
function topic(id){const P=$('#page');P.innerHTML='<section class="top in"><p>Loading…</p></section>';topicsJ().then(T=>{TOPICS=T;if(here!=='topic-'+id)return;const t=T.find(x=>x.id===id);if(!t)return page('home',false);paint(here);
  P.innerHTML=`<section class="top in"><a href="#home">All topics</a><h1>${esc(t.t)}</h1></section><div class="in cols">${groups(t).map(([k,app,l])=>`<section class="sec"><h2>${KIND[k]}</h2><ul class="rows">${l.map(([h,x])=>row(app,h,x)).join('')}</ul></section>`).join('')}${t.q?`<section class="sec"><h2>Exam questions, in the practice app</h2><ul class="rows"><li><a href="${esc(OTHER)}#exam-t-${t.q[0]}" target="_blank" rel="noopener"><b>Written questions on this topic</b><small>${t.q[1]} single-best-answer questions with references</small></a></li></ul></section>`:''}</div><footer class="foot"></footer>`}).catch(()=>P.innerHTML='<section class="top in"><p>This topic did not load. Check your signal and reload.</p></section>')}

// ---------------------------------------------------------------- links for what is on screen
const STOP=new Set('the a an of and or in on to for with by from after before at as is are be it its your you this that not no new part step how what when why which who one two three viva case points overview update updates additions guideline guidelines notes course textbook account surgery surgical esc eacts aats sts nice tsra atlas 2017 2018 2019 2020 2021 2022 2023 2024 2025 2026 full text evidence best topics operation technique right left'.split(' '));
const words=s=>[...new Set(s.toLowerCase().replace(/₀|₁|₂/g,'2').split(/[^a-z0-9]+/).map(w=>w.length>4?w.replace(/(ies|es|s)$/,''):w).filter(w=>w.length>2&&!STOP.has(w)))];
let IDF=null,WORDS=null;
async function near(title,app){const I=await indexJ();if(!IDF){IDF={};WORDS=I.map(r=>words(r[2]));for(const w of WORDS)for(const x of w)IDF[x]=(IDF[x]||0)+1;for(const x in IDF)IDF[x]=Math.log(I.length/IDF[x])}
  const q=words(title);if(!q.length)return[];const tot=q.reduce((a,w)=>a+(IDF[w]||0),0),out=[];
  I.forEach((r,i)=>{if(r[0]===app)return;const w=WORDS[i];let s=0;for(const x of q)if(w.includes(x))s+=IDF[x];if(!s)return;const own=w.reduce((a,x)=>a+IDF[x],0);const v=s/Math.sqrt(tot*own);if(v>.5)out.push([v,r])});
  const n={};return out.sort((a,b)=>b[0]-a[0]).filter(([,r])=>(n[r[0]]=(n[r[0]]||0)+1)<=4).slice(0,10).map(x=>x[1])}
async function openLinks(){const f=F[on];if(!f)return;const app=on,at=f.at,D=$('#links');$('#lt').textContent=f.title||APPS[app].n;$('#ll').innerHTML='<p>Finding links…</p>';if(!D.open)D.showModal();
  try{const T=TOPICS=await topicsJ(),base=at.split('/')[0],full=[],part=[];
    for(const t of T)for(const[,a,l]of t.l)if(a===app){if(l.some(x=>x[0]===at))full.push(t);else if((app==='st4'||app==='icu')&&base&&l.some(x=>x[0].split('/')[0]===base))part.push(t)}
    const ts=[...new Set([...full,...part])],close=(await near(f.title,app));let h='';
    if(ts.length)h+=`<h3>Topics</h3><ul class="rows">${ts.map(t=>`<li><a href="#topic-${t.id}"><b>${esc(t.t)}</b><small>${groups(t).filter(x=>x[1]!==app&&APPS[x[1]]).map(x=>x[2].length+' '+({n:'notes',a:'3D',i:'bedside',g:'film and ECG',l:'lab',x:'calculators'})[x[0]]).join(' · ')}</small></a></li>`).join('')}</ul>`;
    if(ts.length&&ts.length<3)for(const[k,a,l]of groups(ts[0]))if(a!==app)h+=`<h3>${KIND[k]}</h3><ul class="rows">${l.map(([x,t])=>row(a,x,t)).join('')}</ul>`;
    if(close.length)h+=`<h3>Similar titles</h3><ul class="rows">${close.map(r=>row(r[0],r[1],r[2],r[3])).join('')}</ul>`;
    $('#ll').innerHTML=h||'<p>Nothing is linked to this page yet. Open a topic or a structure, or use search.</p>'}
  catch{$('#ll').innerHTML='<p>The links did not load. Check your signal and try again.</p>'}}
$('#linksB').onclick=openLinks;$('#lx').onclick=()=>$('#links').close();$('#links').onclick=e=>{if(e.target===$('#links'))$('#links').close()};

// ---------------------------------------------------------------- search
const GROUP=[['icu','Critical care'],['st4','Notes'],['hilum','3D anatomy and operations'],['angio','Angiogram and ECG'],['lab','Lab'],['exam','Exam practice'],['cards','Flashcards']];let more={},qt;
function openFind(){const D=$('#find');$('#links').close();if(!D.open)D.showModal();more={};$('#q').value='';search();$('#q').focus();indexJ().catch(()=>{})}
function closeAll(){for(const d of[$('#find'),$('#links')])if(d.open)d.close()}
$('#findB').onclick=openFind;$('#q').oninput=()=>{clearTimeout(qt);more={};qt=setTimeout(search,120)};
$('#find form').onsubmit=e=>{if(e.submitter?.id==='qx'&&document.activeElement!==$('#q'))return;e.preventDefault();if(document.activeElement===$('#q')&&$('#q').value.trim())$('#hits a')?.click();else $('#find').close()};
$('#qx').type='button';$('#qx').onclick=()=>$('#find').close();
addEventListener('keydown',e=>{if((e.metaKey||e.ctrlKey)&&e.key==='k'||e.key==='/'&&!/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)){e.preventDefault();openFind()}});
async function search(){const s=$('#q').value.trim().toLowerCase(),H=$('#hits');if(s.length<2){H.innerHTML=`<p>${DECKS?'Search the exam stations, every flashcard question and the viva cases.':'Search the notes, critical care, 3D anatomy, angiogram pages and calculators.'}</p>`;return}
  let I;try{I=await indexJ()}catch{H.innerHTML='<p>The search index did not load. Check your signal and try again.</p>';return}
  if($('#q').value.trim().toLowerCase()!==s)return;const w=s.split(/\s+/),res={},cnt={};let C=null;
  const rank=(t,x)=>{const a=t.toLowerCase();if(!w.every(y=>(a+' '+x).includes(y)))return 9;return a===s?0:a.startsWith(s)?1:w.every(y=>(' '+a).includes(' '+y))?2:w.every(y=>a.includes(y))?3:5};
  for(const r of I){const v=rank(r[2],r[3].toLowerCase());if(v>5)continue;const g=/cards$|^pacing$/.test(r[0])?'cards':r[0]==='pacingref'?'icu':r[0];(res[g]=res[g]||[]).push([v+(r[1].includes('/')||r[1].startsWith('s:')?.3:0),r])}
  const draw=()=>{const L=GROUP.map(([g,n])=>{const l=(res[g]||[]).sort((a,b)=>a[0]-b[0]);cnt[g]=l.length;if(!l.length)return'';const k=more[g]?80:5;
      return`<h3>${n}${l.length>k&&!more[g]?`<button type="button" data-more="${g}">All ${l.length>80?l.length+' (first 80)':l.length}</button>`:''}</h3><ul class="rows">${l.slice(0,k).map(([,r])=>row(...r)).join('')}</ul>`}).join('');
    H.innerHTML=(L||(C?'<p>No title matches. Try fewer words'+(DECKS?'':', or the full text below')+'.</p>':'<p>Searching…</p>'))+(DECKS?'':`<button class="wide" type="button" data-full="1">Search the full text of the notes for “${esc($('#q').value.trim())}”</button>`)};
  draw();H.onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.more){more[b.dataset.more]=1;draw()}else if(b.dataset.full)open('st4','?'+$('#q').value.trim())};
  try{C=await cardsJ()}catch{C={cards:[],pages:[]}}if($('#q').value.trim().toLowerCase()!==s)return;
  for(const[d,id,t,p]of C.cards){const v=rank(t,C.pages[p].toLowerCase());if(v<4)(res.cards=res.cards||[]).push([v,[d?'angiocards':'st4cards','card:'+id,t,C.pages[p]]])}draw()}

topicsJ().catch(()=>{});route();
}
