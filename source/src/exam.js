// The exam part of the practice app: two written mock papers, short practice sets, and Section 2 stations, in the format of the FRCS (C-Th).
// Questions, answers and references come from exam.json, which source/src/exam/make_exam.py builds from text files. Results stay on this device.
window.EXAM=(()=>{
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const store=(k,v)=>{try{if(v===undefined)return JSON.parse(localStorage.getItem(k)||'null');localStorage.setItem(k,JSON.stringify(v))}catch{return null}};
const KEY='ct-exam',PAPER=135*60,PER=67.5,LET='ABCDE';
const REG='https://www.jcie.org.uk/Utils/DocumentGenerator.aspx?Type=CMS&docID=456de175-d22b-44bd-abdb-55f6aacf3889',SITE='https://www.jcie.org.uk/content/content.aspx?ID=13',ISCP='https://www.iscp.ac.uk/media/1457/cardiothoracic-syllabus-appendix-2-v2-august-2026.pdf';
let D=null,wait=null,P=null,go=null,tick=0,S=Object.assign({run:null,hist:[],q:{},st:{}},store(KEY)||{}),QI={},SI={};
const save=()=>store(KEY,S),$=s=>P.querySelector(s),$$=s=>[...P.querySelectorAll(s)];
const load=()=>D?Promise.resolve(D):wait||(wait=fetch('suite/exam.json').then(r=>{if(!r.ok)throw 0;return r.json()}).then(j=>{D=j;j.q.forEach(q=>QI[q.i]=q);j.s.forEach(s=>SI[s.i]=s);if(S.run&&!S.run.l.every(i=>QI[i]))S.run=null;return j}).catch(e=>{wait=null;throw e}));
const mmss=s=>{s=Math.max(0,Math.round(s));const h=Math.floor(s/3600),m=Math.floor(s%3600/60);return(h?h+':'+String(m).padStart(2,'0'):m)+':'+String(s%60).padStart(2,'0')};
const mins=m=>m>=60?Math.floor(m/60)+' h'+(m%60?' '+m%60+' min':''):m+' min';
const pct=(a,b)=>b?Math.round(100*a/b):0;
const ex=k=>{const x=k&&D.x[k];return x?`<figure class="xf">${x.s||`<img src="${x.i}" width="600" height="600" alt="CT slice for this question">`}<figcaption>${esc(x.c)}</figcaption></figure>`:''};
const note=n=>`<p class="xn"><a href="#" data-app="st4" data-h="${esc(n[0])}">Read in the notes: ${esc(n[1])}</a></p>`;
const refs=r=>`<div class="xr"><b>${r.length>1?'References':'Reference'}</b><ul>${r.map(([t,u])=>`<li><a href="${esc(u)}" target="_blank" rel="noopener">${esc(t)}</a></li>`).join('')}</ul></div>`;
const btn=(id,t,c='')=>`<button type="button" class="xb ${c}" data-do="${id}">${t}</button>`;
const shuffle=a=>{for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const stop=()=>{clearInterval(tick);tick=0};
const here=()=>P&&!P.hidden&&/^#exam/.test(location.hash)&&!document.hidden;

// ---------------------------------------------------------------- scores by topic, from the latest answer to each question
function byTopic(){return D.t.map(([t,g,l])=>{const a=D.q.filter(q=>q.d===t),d=a.filter(q=>S.q[q.i]);return{t,g,l,n:a.length,done:d.length,ok:d.filter(q=>S.q[q.i][0]).length}})}
const bar=(ok,n)=>`<span class="xbar" aria-hidden="true"><i style="width:${pct(ok,n)}%"></i></span>`;
const table=(rows,links)=>`<ul class="xt">${rows.map(r=>`<li><b>${esc(r.t)}</b><span>${r.done?`${r.ok} of ${r.done}`:'Not tried'}</span>${bar(r.ok,r.done)}${links&&r.done&&r.ok/r.done<.7&&r.l.length?`<p>Read: ${r.l.map(([h,t])=>`<a href="#topic-${h}">${esc(t)}</a>`).join(', ')}</p>`:''}</li>`).join('')}</ul>`;
const LAST=k=>S.hist.filter(h=>h.k===k).slice(-1)[0];

// ---------------------------------------------------------------- first page
const PARTS={'cardiac-patient':['Cardiac patients',15],'thoracic-patient':['Thoracic patients',15],'cardiac-instruments':['Cardiac instruments',5],'cardiac-imaging':['Cardiac imaging and tests',5],'thoracic-instruments':['Thoracic instruments',5],'thoracic-imaging':['Thoracic imaging and tests',5],'cardiac-oral':['Cardiac oral: critical conditions, intensive care, trauma',10],'thoracic-oral':['Thoracic oral: critical conditions, intensive care, trauma',10]};
const circuit=c=>Object.keys(PARTS).flatMap(k=>D.s.filter(s=>s.k===k).filter((_,i)=>i%2===(c==='a'?0:1)));
function home(){stop();const r=S.run,rows=byTopic(),done=rows.reduce((a,x)=>a+x.done,0),ok=rows.reduce((a,x)=>a+x.ok,0),bad=D.q.filter(q=>S.q[q.i]&&!S.q[q.i][0]).length;
 const paper=(k,n)=>{const l=LAST('p'+k),on=r&&r.k==='p'+k;return`<li><a href="#exam-p${k}"><b>Paper ${k}</b><small>${on?`In progress: ${Object.keys(r.a).length} of ${r.l.length} answered, ${mmss(r.left)} left`:l?`Last score ${l.ok} of ${l.n} (${pct(l.ok,l.n)}%). Tap to sit it again`:`${n} questions, 2 h 15 min`}</small></a></li>`};
 const circ=c=>{const l=circuit(c),d=l.filter(s=>S.st[s.i]);return`<li><a href="#exam-c${c}"><b>Circuit ${c.toUpperCase()}</b><small>${d.length?`${d.length} of ${l.length} stations done`:`${l.length} stations and a sub-specialty oral, in exam timings`}</small></a></li>`};
 P.innerHTML=`<section class="top in"><h1>Exam</h1><p>Practice in the format of the FRCS (C-Th), at consultant level. ${D.q.length} original questions and ${D.s.length} stations.</p></section>
 <div class="in xw"><section class="sec"><h2>Section 1: written</h2><p class="xm">The real exam has two papers on one day. Each has 120 questions in 2 h 15 min: about 67 seconds a question, one best answer from five.</p>
 <ul class="rows">${r&&!/^p/.test(r.k)?`<li><a href="#exam-run"><b>Continue your short set</b><small>${Object.keys(r.a).length} of ${r.l.length} answered</small></a></li>`:''}${D.p.map((p,i)=>paper(i+1,p.length)).join('')}</ul>
 <h3>Short set</h3><div class="pf"><label><span>Topic</span><select id="xt"><option value="">All topics</option>${['Cardiac','Critical care','Thoracic','Congenital','Science'].map(g=>`<optgroup label="${g}">${D.t.filter(t=>t[1]===g).map(t=>`<option>${esc(t[0])}</option>`).join('')}</optgroup>`).join('')}</select></label>
 <label><span>Questions</span><select id="xq"><option>10</option><option selected>20</option><option>40</option></select></label>
 <label><span>Which ones</span><select id="xs"><option value="new">New ones first</option><option value="bad"${bad?'':' disabled'}>Ones I got wrong (${bad})</option><option value="any">Any</option></select></label>
 <label><span>Answers</span><select id="xa"><option value="now">After each question</option><option value="end">At the end, timed</option></select></label></div>${btn('set','Start the set')}</section>
 <section class="sec"><h2>Section 2: clinical and oral</h2><p class="xm">Each circuit follows the real order of parts: patients, instruments, imaging and orals. Say your answer aloud, then show ours and mark yourself.</p>
 <ul class="rows">${circ('a')}${circ('b')}<li><a href="#exam-s"><b>All stations</b><small>Pick one: patients, instruments, imaging, orals</small></a></li><li><a href="#" data-app="lab" data-h="round.html#viva"><b>Timed viva room</b><small>More practice against the clock, in the Lab</small></a></li></ul></section>
 <section class="sec"><h2>Your scores by topic</h2>${done?`<p class="xm">${ok} right of ${done} tried (${pct(ok,done)}%), from your latest answer to each question. Topics under 70% show what to read.</p>${table(rows,true)}<p>${btn('wipe','Clear my scores','q')}</p>`:'<p class="xm">Answer some questions and your weak topics will show here, with the pages to read.</p>'}</section>
 <section class="sec"><h2>About these questions</h2><ul class="xl"><li>Format: <a href="${REG}" target="_blank" rel="noopener">JCIE regulations and guide to the exam (August 2025)</a>. Check the <a href="${SITE}" target="_blank" rel="noopener">JCIE cardiothoracic page</a> for dates and changes before you apply. More in <a href="#" data-app="st4" data-h="frcs/frcs--frcs-c-th-examination-2026-jcie-regulations-recent-results-and-the-aug">our notes on the exam</a>.</li>
 <li>We wrote every question and station ourselves. None is a real or remembered exam question, and the exam boards have no part in this.</li>
 <li>JCIE does not publish how many questions each topic gets. Our mix (138 cardiac and critical care, 84 thoracic, 10 congenital, 8 science) follows the weight of topics in the <a href="${ISCP}" target="_blank" rel="noopener">UK syllabus</a>.</li>
 <li>JCIE sets a new pass mark for each exam and prints no fixed figure. So we show your score, not pass or fail. The length of a station in our circuits is the session time shared equally between its stations.</li>
 <li>No consultant has checked the questions. Most papers in the reference lists were read as abstracts. If an answer looks wrong, trust the source.</li></ul></section></div>
 <footer class="foot in"><p>For revision only. The patients are made up. Results are kept on this device.</p></footer>`;
 act({set(){const t=$('#xt').value,n=+$('#xq').value,w=$('#xs').value;let l=D.q.filter(q=>!t||q.d===t);if(w==='bad')l=l.filter(q=>S.q[q.i]&&!S.q[q.i][0]);l=shuffle(l);if(w==='new')l.sort((a,b)=>!!S.q[a.i]-!!S.q[b.i]);l=l.slice(0,n);
   if(!l.length){say('No questions match. Choose another topic or "Any".');return}
   if(S.run&&Object.keys(S.run.a).length&&!confirm('You have '+(/^p/.test(S.run.k)?'Paper '+S.run.k[1]:'a short set')+' in progress. Start a new set and lose it?'))return;
   start('set',l.map(q=>q.i),$('#xa').value==='end',t||'Mixed set');go('exam-run')},
  wipe(){if(confirm('Clear all your exam scores and station marks on this device?')){S.q={};S.hist=[];S.st={};save();home()}}})}
function say(t){let e=$('#xsay');if(!e){e=document.createElement('p');e.id='xsay';e.setAttribute('role','status');e.className='xm';$('[data-do=set]').after(e)}e.textContent=t}
function act(m){$$('[data-do]').forEach(b=>b.onclick=()=>m[b.dataset.do]&&m[b.dataset.do](b))}

// ---------------------------------------------------------------- written questions
function start(k,l,exam,name){S.run={k,l,exam,name,i:0,a:{},f:{},left:/^p/.test(k)?PAPER:Math.round(l.length*PER),used:0};save()}
function intro(k){stop();const n=+k[1],l=D.p[n-1],h=LAST(k),other=S.run&&Object.keys(S.run.a).length;
 P.innerHTML=`<section class="top in"><a href="#exam">Exam</a><h1>Paper ${n}</h1><p>${l.length} questions, 2 h 15 min, one best answer from five.</p></section><section class="in xw"><ul class="xl"><li>Answers and explanations come at the end, as a full list.</li><li>Flag a question to come back to it. You can change any answer until you finish.</li><li>No marks are lost for a wrong answer here, so answer them all.</li><li>The clock stops if you leave this page, and your answers are kept.</li></ul>${h?`<p class="xm">Last time: ${h.ok} of ${h.n} (${pct(h.ok,h.n)}%).</p>`:''}${other?'<p class="xm">Starting this paper ends the set you have in progress.</p>':''}${btn('go','Start the paper')}</section>`;
 act({go(){start(k,l,true,'Paper '+n);run()}})}
function run(){const r=S.run;if(!r)return home();stop();const q=QI[r.l[r.i]],a=r.a[q.i],shown=!r.exam&&a!=null,n=r.l.length;
 P.innerHTML=`<div class="xh"><div class="in"><a href="#exam" aria-label="Leave and keep your place">Exam</a><b>${r.i+1} of ${n}</b>${r.exam?`<span id="xc" role="timer">${mmss(r.left)}</span>`:`<span>${esc(r.name)}</span>`}<button type="button" data-do="all">All questions</button></div></div>
 <section class="in xw xq"><h1 tabindex="-1">${esc(q.s)}</h1>${ex(q.x)}<div class="xo" role="group" aria-label="Answers">${q.o.map((o,i)=>`<button type="button" data-o="${i}" aria-pressed="${a===i}"${shown?' disabled':''} class="${shown?i===q.a?'ok':i===a?'no':'':''}"><i>${LET[i]}</i><span>${esc(o)}${shown&&i===q.a?'<em>Right answer</em>':shown&&i===a?'<em>Your answer</em>':''}</span></button>`).join('')}</div>
 ${shown?answer(q):''}
 <div class="xa">${btn('prev','Back','q')}${r.exam?btn('flag',r.f[q.i]?'Flagged':'Flag','q'+(r.f[q.i]?' on':'')):''}${r.i<n-1?btn('next','Next'):btn('all',r.exam?'Check and finish':'Finish')}</div></section>`;
 if(!r.i)$('[data-do=prev]').disabled=true;P.scrollTop=0;
 $$('[data-o]').forEach(b=>b.onclick=()=>pick(+b.dataset.o));
 act({prev(){move(-1)},next(){move(1)},flag(){r.f[q.i]?delete r.f[q.i]:r.f[q.i]=1;save();run()},all(){grid()}});clock()}
const answer=q=>`<div class="xe"><p>${esc(q.e)}</p>${refs(q.r)}${note(q.n)}</div>`;
function pick(i){const r=S.run,q=QI[r.l[r.i]];if(!r.exam&&r.a[q.i]!=null)return;r.a[q.i]=i;if(!r.exam)S.q[q.i]=[i===q.a?1:0,(S.q[q.i]?.[1]||0)+1];save();if(r.exam)$$('[data-o]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.o===i));else{const y=P.scrollTop;run();P.scrollTop=y}}
function move(d){const r=S.run,i=r.i+d;if(i<0)return;if(i>=r.l.length)return grid();r.i=i;save();run()}
function clock(){const r=S.run;if(!r||!r.exam)return;let n=0,was=performance.now();tick=setInterval(()=>{const now=performance.now(),s=(now-was)/1000;was=now;if(!here()||s>5)return;r.left-=s;r.used+=s;const c=$('#xc');if(c){c.textContent=mmss(r.left);c.classList.toggle('low',r.left<600)}if(++n%5===0)save();if(r.left<=0){r.left=0;finish(true)}},1000)}
function grid(){stop();const r=S.run,left=r.l.filter(i=>r.a[i]==null).length,fl=Object.keys(r.f).length;
 P.innerHTML=`<div class="xh"><div class="in"><a href="#exam" aria-label="Leave and keep your place">Exam</a><b>${esc(r.name)}</b>${r.exam?`<span id="xc" role="timer">${mmss(r.left)}</span>`:''}</div></div><section class="in xw"><h2 class="xg">All questions</h2><p class="xm">${r.l.length-left} answered, ${left} not answered${fl?`, ${fl} flagged`:''}.</p>
 <div class="xn2">${r.l.map((i,k)=>`<button type="button" data-k="${k}" class="${r.a[i]!=null?'d':''}${r.f[i]?' f':''}" aria-label="Question ${k+1}${r.a[i]!=null?', answered':', not answered'}${r.f[i]?', flagged':''}">${k+1}</button>`).join('')}</div><p class="xm">Filled: answered.${r.exam?' Red corner: flagged.':''}</p><div class="xa">${btn('back','Back to the question','q')}${btn('end','Finish and see my score')}</div></section>`;P.scrollTop=0;
 $$('[data-k]').forEach(b=>b.onclick=()=>{r.i=+b.dataset.k;save();run()});act({back(){run()},end(){if(r.exam&&left&&!confirm(left+' not answered. Finish anyway?'))return;finish()}});clock()}
function finish(late){stop();const r=S.run;if(!r)return home();const l=r.exam?r.l:r.l.filter(i=>r.a[i]!=null);if(r.exam)l.forEach(i=>{if(r.a[i]!=null)S.q[i]=[r.a[i]===QI[i].a?1:0,(S.q[i]?.[1]||0)+1]});
 const res={k:r.k,name:r.name,d:Date.now(),l,a:r.a,ok:l.filter(i=>r.a[i]===QI[i].a).length,n:l.length,used:r.exam?r.used:0,late:!!late};S.run=null;if(l.length){S.hist.push({k:res.k,name:res.name,d:res.d,ok:res.ok,n:res.n});S.hist=S.hist.slice(-60);S.last=res}save();if(l.length)go('exam-result');else go('exam')}
function result(){stop();const r=S.last;if(!r||!r.l.every(i=>QI[i]))return home();const bad=r.l.filter(i=>r.a[i]!==QI[i].a),skip=bad.filter(i=>r.a[i]==null).length,rows=D.t.map(([t,g,l])=>{const a=r.l.filter(i=>QI[i].d===t);return{t,g,l,done:a.length,ok:a.filter(i=>r.a[i]===QI[i].a).length}}).filter(x=>x.done);
 const item=i=>{const q=QI[i],a=r.a[i];return`<details class="xd"><summary><span>${r.l.indexOf(i)+1}. ${esc(q.s)}</span></summary>${ex(q.x)}<p>${a==null?'You did not answer.':`Your answer: <b>${LET[a]}. ${esc(q.o[a])}</b>`}</p>${a===q.a?'':`<p>Right answer: <b>${LET[q.a]}. ${esc(q.o[q.a])}</b></p>`}${answer(q)}</details>`};
 P.innerHTML=`<section class="top in"><a href="#exam">Exam</a><h1>${r.ok} of ${r.n}</h1><p>${esc(r.name)}: ${pct(r.ok,r.n)}% right.${r.late?' The time ran out.':''}${skip?` ${skip} not answered.`:''}${r.used&&r.n>skip?` You took ${mmss(r.used/(r.n-skip))} a question. The exam allows about 1:07.`:''}</p></section>
 <div class="in xw"><section class="sec"><h2>By topic</h2>${table(rows,true)}</section>${bad.length?`<section class="sec"><h2>To go over (${bad.length})</h2>${bad.map(item).join('')}</section>`:''}${r.ok?`<section class="sec"><h2>Right (${r.ok})</h2>${r.l.filter(i=>r.a[i]===QI[i].a).map(item).join('')}</section>`:''}</div><footer class="foot in"><p>JCIE sets the pass mark afresh for each exam, so this is a score, not a pass or a fail.</p></footer>`;P.scrollTop=0}

// ---------------------------------------------------------------- Section 2
const mark=s=>{const m=S.st[s.i];return m?`Last mark ${m[0]} of ${m[1]}`:`${s.q.length} questions, ${PARTS[s.k][1]} min`};
const srow=(s,c)=>`<li><a href="#exam-s-${s.i}${c?'-'+c:''}"><b>${esc(s.t)}</b><small>${mark(s)}</small></a></li>`;
function stations(){stop();P.innerHTML=`<section class="top in"><a href="#exam">Exam</a><h1>All stations</h1><p>Answer aloud, then show our answer.</p></section><div class="in cols">${Object.entries(PARTS).map(([k,[t]])=>`<section class="sec"><h2>${t}</h2><ul class="rows">${D.s.filter(s=>s.k===k).map(s=>srow(s)).join('')}</ul></section>`).join('')}</div>${vivas('cardiac')}${vivas('thoracic')}`}
const vivas=k=>`<section class="sec in"><h2>Sub-specialty oral: ${k}</h2><details class="xd"><summary><span>${D.v[k].length} viva cases in the notes</span></summary><ul class="rows">${D.v[k].map(([h,t])=>`<li><a href="#" data-app="st4" data-h="${esc(h)}"><b>${esc(t[0].toUpperCase()+t.slice(1))}</b></a></li>`).join('')}</ul></details></section>`;
function circ(c){stop();const l=circuit(c),of=(...k)=>l.filter(s=>k.includes(s.k)),sub=S.sub||'cardiac',n=Math.floor(D.v[sub].length/3),b=(c==='a'?0:1)+2*((S.pick||0)%Math.floor(n/2)),v=[0,1,2].map(i=>D.v[sub][(b+i*n)%D.v[sub].length]);
 const part=(t,m,rows,x='')=>`<section class="sec"><h2>${t}</h2><p class="xm">${m}</p>${x}<ul class="rows">${rows}</ul></section>`,R=a=>a.map(s=>srow(s,c)).join('');
 P.innerHTML=`<section class="top in"><a href="#exam">Exam</a><h1>Circuit ${c.toUpperCase()}</h1><p>About 4 hours in all. Do one part at a time, or the whole circuit with a partner as examiner.</p></section><div class="in xw">
 ${part('Cardiac patients','One session of 45 min: 3 patients, 15 min each.',R(of('cardiac-patient')))}${part('Thoracic patients','One session of 45 min: 3 patients, 15 min each.',R(of('thoracic-patient')))}
 ${part('Cardiac instruments and imaging','30 min: 3 on instruments and 3 on imaging, 5 min each.',R(of('cardiac-instruments','cardiac-imaging')))}${part('Thoracic instruments and imaging','30 min: 3 on instruments and 3 on imaging, 5 min each.',R(of('thoracic-instruments','thoracic-imaging')))}
 ${part('Cardiac oral','30 min: critical conditions, intensive care and trauma.',R(of('cardiac-oral')))}${part('Thoracic oral','30 min: critical conditions, intensive care and trauma.',R(of('thoracic-oral')))}
 ${part('Sub-specialty oral','30 min, in the specialty you choose when you apply. These are viva cases from the notes: about 10 min each.',v.map(([h,t])=>`<li><a href="#" data-app="st4" data-h="${esc(h)}"><b>${esc(t[0].toUpperCase()+t.slice(1))}</b></a></li>`).join(''),`<div class="xa l">${btn('sc','Cardiac','q'+(sub==='cardiac'?' on':''))}${btn('st','Thoracic','q'+(sub==='thoracic'?' on':''))}${btn('other','Other cases','q')}</div>`)}</div>`;
 const re=f=>()=>{const y=P.scrollTop;f();save();circ(c);P.scrollTop=y};act({sc:re(()=>S.sub='cardiac'),st:re(()=>S.sub='thoracic'),other:re(()=>S.pick=(S.pick||0)+1)})}
function station(id,c){stop();const s=SI[id];if(!s)return stations();const list=c?circuit(c):D.s.filter(x=>x.k===s.k),nx=list[list.indexOf(s)+1],m=[],all=PARTS[s.k][1]*60;let left=all,open=0,show=false,on=true;
 const draw=()=>{const done=m.length===s.q.length;
  P.innerHTML=`<div class="xh"><div class="in"><a href="#${c?'exam-c'+c:'exam-s'}">${c?'Circuit '+c.toUpperCase():'Stations'}</a><b>${PARTS[s.k][0].split(':')[0]}</b><span id="xc" role="timer">${mmss(left)}</span><button type="button" data-do="pause">${on?'Pause':'Resume'}</button></div></div>
  <section class="in xw xq"><h1>${esc(s.t)}</h1><p class="xp">${esc(s.p)}</p>${ex(s.x)}
  ${s.q.map(([q,a],i)=>!show&&i>open?'':`<div class="xs"><h2>${esc(q)}</h2>${show||m[i]!=null||open===i&&m.seen===i?`<ul class="xl">${a.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>${show?'':`<div class="xa l" role="group" aria-label="Mark yourself">${['Missed it','Partly','Got it'].map((t,v)=>`<button type="button" class="xb q${m[i]===v?' on':''}" data-m="${i},${v}" aria-pressed="${m[i]===v}">${t}</button>`).join('')}</div>`}`:btn('see','Show the answer')}</div>`).join('')}
  ${done||show?`<div class="xe">${done?`<p><b>Your mark: ${m.reduce((a,b)=>a+b,0)} of ${2*s.q.length}.</b> Two for each answer you had, one for partly.</p>`:''}${refs(s.r)}${note(s.n)}</div>`:''}
  <div class="xa">${btn('ex',show?'Candidate view':'Examiner view: show all','q')}${nx&&(done||show)?`<a class="xb" href="#exam-s-${nx.i}${c?'-'+c:''}">Next station</a>`:''}</div></section>`;
  const keep=f=>()=>{const y=P.scrollTop;f();draw();P.scrollTop=y};
  act({see:keep(()=>m.seen=open),ex:keep(()=>show=!show),pause:keep(()=>on=!on)});
  $$('[data-m]').forEach(b=>b.onclick=keep(()=>{const[i,v]=b.dataset.m.split(',').map(Number);m[i]=v;if(i===open&&open<s.q.length-1){open++;}if(m.length===s.q.length){S.st[s.i]=[m.reduce((a,b)=>a+b,0),2*s.q.length,Date.now()];save()}}))};
 draw();P.scrollTop=0;let was=performance.now();tick=setInterval(()=>{const now=performance.now(),d=(now-was)/1000;was=now;if(!on||!here()||d>5)return;left-=d;const e=$('#xc');if(e){e.textContent=left>0?mmss(left):'Time up';e.classList.toggle('low',left<60)}},500)}

// keys: A to E or 1 to 5 to answer, arrows to move
document.addEventListener('keydown',e=>{if(!S.run||!here()||!/^#exam-(run|p\d)$/.test(location.hash)||e.ctrlKey||e.metaKey||e.altKey||document.querySelector('dialog[open]')||/INPUT|SELECT|TEXTAREA/.test(e.target.tagName)||!P.querySelector('.xo'))return;
 const k=e.key.toUpperCase(),i='ABCDE'.indexOf(k)>=0&&k.length===1?'ABCDE'.indexOf(k):'12345'.indexOf(k)>=0&&k.length===1?+k-1:-1;if(i>=0)pick(i);else if(e.key==='ArrowRight')move(1);else if(e.key==='ArrowLeft')move(-1)});

// scores carried over from the main app's private copy (see examAt in shell.js). The address is outside input: only known shapes and whole numbers get in
function take(t){try{const d=JSON.parse(atob(t.replace(/\./g,'+').replace(/_/g,'/'))),num=(a,n)=>Array.isArray(a)&&a.length===n&&a.every(x=>Number.isSafeInteger(x)&&x>=0);
 for(const[k,n]of[['q',2],['st',3]])for(const[i,a]of Object.entries(d[k]||{}))if(/^[0-9a-f]{6}$/.test(i)&&num(a,n)&&!S[k][i])S[k][i]=a;save()}catch{}}

return{stop,show(el,name,page){if(name.startsWith('exam-in-')){take(name.slice(8));return page('exam',false)}P=el;go=page;stop();if(!D)P.innerHTML='<section class="top in"><p>Loading…</p></section>';
 load().then(()=>{if(('#'+name)!==(location.hash||'#home'))return;const h=name.slice(5);
  if(/^p[12]$/.test(h))S.run&&S.run.k===h?run():intro(h);else if(h==='run')run();else if(h==='result')result();else if(/^c[ab]$/.test(h))circ(h[1]);else if(h==='s')stations();else if(/^t-\d+$/.test(h)){home();const t=D.t[+h.slice(2)],e=$('#xt');if(t){e.value=t[0];P.scrollTop=e.getBoundingClientRect().top+P.scrollTop-160}}else if(h.startsWith('s-')){const[,i,c]=h.split('-');station(i,c)}else home()})
 .catch(e=>{if(D)throw e;P.innerHTML='<section class="top in"><h1>Exam</h1><p>The questions did not load. Check your signal.</p><p><button type="button" class="xb">Try again</button></p></section>';P.querySelector('.xb').onclick=()=>window.EXAM.show(P,name,page)})}}})();
