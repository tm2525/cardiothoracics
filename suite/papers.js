// The Papers tab. Asks PubMed for new cardiothoracic papers each time it is opened, so nothing has to be rebuilt to stay current.
// Searches, journals, subjects, boosts and the learning order come from the Lit Radar kit. No key is needed.
// Where PubMed cannot be reached (no signal, or inside Claude) it shows papers.json, a dated list of titles saved with the app.
window.PAPERS=(()=>{
const BASE='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/',LIVEAPP='https://tm2525.github.io/cardiothoracics/#papers',STEP=50,RANKMAX=400;
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const store=(k,v)=>{try{if(v===undefined)return JSON.parse(localStorage.getItem(k)||'null');localStorage.setItem(k,JSON.stringify(v))}catch{return null}};

// ---------------------------------------------------------------- what to search. Journal names are NLM abbreviations
const J={
 aats:['J Thorac Cardiovasc Surg','JTCVS Open','JTCVS Tech','Semin Thorac Cardiovasc Surg','Semin Thorac Cardiovasc Surg Pediatr Card Surg Annu'],
 eacts:['Eur J Cardiothorac Surg','Interdiscip Cardiovasc Thorac Surg','Multimed Man Cardiothorac Surg'],
 sts:['Ann Thorac Surg','Ann Thorac Surg Short Rep'],
 more:['Ann Cardiothorac Surg','J Cardiothorac Surg','Gen Thorac Cardiovasc Surg','Asian Cardiovasc Thorac Ann','Thorac Cardiovasc Surg','Port J Card Thorac Vasc Surg','Innovations (Phila)','World J Pediatr Congenit Heart Surg','J Heart Lung Transplant','J Thorac Oncol','J Cardiothorac Vasc Anesth','J Thorac Dis'],
 jama:['JAMA','JAMA Surg','JAMA Cardiol','JAMA Oncol','JAMA Netw Open','JAMA Intern Med'],
 nature:['Nature','Nat Med','Nat Rev Cardiol','Nat Cardiovasc Res','Nat Commun','Nat Rev Clin Oncol','Nat Biomed Eng','Nat Rev Dis Primers'],
 general:['N Engl J Med','NEJM Evid','Lancet','Lancet Respir Med','Lancet Oncol','BMJ','Ann Surg','Br J Surg'],
 cardiology:['Circulation','Eur Heart J','J Am Coll Cardiol','JACC Cardiovasc Interv','EuroIntervention','Circ Heart Fail','Circ Cardiovasc Interv','Heart','Eur J Heart Fail'],
 lung:['Chest','Thorax','Eur Respir J','Am J Respir Crit Care Med','Lung Cancer','J Clin Oncol'],
 icu:['ASAIO J','Perfusion','Artif Organs','Intensive Care Med','Crit Care Med','Crit Care','Eur Heart J Acute Cardiovasc Care','Br J Anaesth']};
const SURG=['aats','eacts','sts','more'],WIDE=['jama','nature','general','cardiology','lung','icu'];
const SRC={main:'All main journals',aats:'JTCVS family (AATS)',eacts:'EJCTS and ICVTS (EACTS)',sts:'Annals (STS)',more:'Other surgical journals',jama:'JAMA family',nature:'Nature family',general:'NEJM, Lancet, BMJ and surgery',cardiology:'Cardiology journals',lung:'Lung and cancer journals',icu:'ECMO and critical care journals',all:'All of PubMed',ecmo:'ECMO after heart surgery'};
const TOPIC='("Cardiac Surgical Procedures"[Mesh] OR "Thoracic Surgical Procedures"[Mesh] OR "Coronary Artery Bypass"[Mesh] OR "Heart Valve Prosthesis Implantation"[Mesh] OR "Transcatheter Aortic Valve Replacement"[Mesh] OR "Heart Transplantation"[Mesh] OR "Lung Transplantation"[Mesh] OR "Extracorporeal Membrane Oxygenation"[Mesh] OR "Heart-Assist Devices"[Mesh] OR "cardiac surgery"[tiab] OR "cardiac surgical"[tiab] OR "heart surgery"[tiab] OR "thoracic surgery"[tiab] OR "cardiothoracic"[tiab] OR "cardiopulmonary bypass"[tiab] OR CABG[tiab] OR "coronary artery bypass"[tiab] OR "valve replacement"[tiab] OR "valve repair"[tiab] OR "valve surgery"[tiab] OR TAVI[tiab] OR TAVR[tiab] OR "aortic dissection"[tiab] OR "aortic aneurysm*"[tiab] OR "aortic arch"[tiab] OR "aortic root"[tiab] OR "lung resection"[tiab] OR lobectomy[ti] OR segmentectomy[tiab] OR pneumonectomy[tiab] OR thoracoscop*[tiab] OR thymectomy[tiab] OR esophagectomy[tiab] OR oesophagectomy[tiab] OR empyema[ti] OR pneumothorax[ti] OR "congenital heart surgery"[tiab] OR "heart transplant*"[tiab] OR "cardiac transplant*"[tiab] OR "lung transplant*"[tiab] OR "ventricular assist"[tiab] OR ECMO[tiab])';
const ECMO='("Extracorporeal Membrane Oxygenation"[Mesh] OR ECMO[tiab] OR ECLS[tiab] OR "extracorporeal life support"[tiab] OR "extracorporeal membrane oxygenation"[tiab] OR venoarterial[tiab] OR "veno-arterial"[tiab])',
 PCT='(postcardiotomy[tiab] OR "post-cardiotomy"[tiab] OR "Cardiac Surgical Procedures"[Mesh] OR "cardiac surgery"[tiab] OR "heart surgery"[tiab] OR "cardiopulmonary bypass"[tiab] OR "failure to wean"[tiab])',
 MCS='("Heart-Assist Devices"[Mesh] OR "mechanical circulatory support"[tiab] OR Impella[tiab] OR ECPELLA[tiab] OR "left ventricular unloading"[tiab] OR "LV venting"[tiab] OR "intra-aortic balloon"[tiab])',
 SHOCK='("Shock, Cardiogenic"[Mesh] OR "cardiogenic shock"[tiab] OR "Cardiac Output, Low"[Mesh] OR "low cardiac output"[tiab])';
const NOT=' NOT (preprint[pt] OR letter[pt] OR comment[pt] OR editorial[pt] OR news[pt] OR "published erratum"[pt] OR "retraction notice"[pt])';
// new papers wait weeks for their publication type, so each [pt] has a title or abstract partner
const STRONG='("Randomized Controlled Trial"[pt] OR "Meta-Analysis"[pt] OR "Systematic Review"[pt] OR "Practice Guideline"[pt] OR Guideline[pt] OR randomised[tiab] OR randomized[tiab] OR "meta-analysis"[tiab] OR "systematic review"[tiab] OR guideline*[ti] OR consensus[ti])';
// subject: name, words (matched from the start of a word; * = any ending), the topic page it belongs to
const SUB={
 coronary:['Coronary',['CABG','coronary artery bypass','off-pump','arterial graft*','radial artery','coronary surgery','saphenous vein graft*'],'coronary'],
 valve:['Valves',['aortic valve','mitral','tricuspid','pulmonary valve','TAVI','TAVR','Ross procedure','valve repair','valve replacement','endocarditis'],'aorticvalve'],
 aorta:['Aorta',['aortic dissection*','aortic aneurysm*','elephant trunk','aortic root','aortic arch','thoracic aort*'],'aorta'],
 lung:['Lung cancer',['lobectomy','segmentectomy','non-small cell','NSCLC','lung cancer','lung resection','pulmonary nodule*'],'lungresection'],
 thoracic:['Other thoracic',['pneumothora*','empyema','oesophag*','esophag*','mediastin*','chest wall','chest drain*','chest tube*','thymoma*','thymectomy','pleural','rib fracture*'],'pleura'],
 transplant:['Transplant and support',['heart transplant*','lung transplant*','cardiac transplant*','LVAD*','ventricular assist','ECMO','extracorporeal membrane','extracorporeal life support','Impella','normothermic perfusion'],'mcs'],
 critical:['Critical care',['low cardiac output','vasopleg*','acute kidney injury','delirium','atrial fibrillation','cardiogenic shock','tamponade','cardiac arrest'],'lowoutput'],
 congenital:['Congenital',['congenital heart','Fontan','Norwood','tetralogy','hypoplastic left','septal defect*','single ventricle','coarctation'],'conotruncal'],
 training:['Training and quality',['surgical training','simulation','learning curve','volume-outcome','audit','trainee*','residen*'],'']};
const RX=Object.fromEntries(Object.entries(SUB).map(([k,[,w]])=>[k,new RegExp('(?<![a-z0-9])('+w.map(x=>x.replace(/[*]$/,'')+(x.endsWith('*')?'':'(?![a-z0-9])')).join('|')+')','i')]));
// a narrower topic page where the title names one
const NARROW=[['mitral','mitral','Mitral valve'],['tricuspid','tricuspid','Tricuspid valve'],['pulmonary valve','pulmonaryvalve','Pulmonary valve'],['endocarditis','endocarditis','Endocarditis'],['lung transplant','emphysema','Lung transplantation'],['(heart|cardiac) transplant','transplant','Heart transplantation'],['o?esophag','oesophagus','Oesophagus'],['mediastin|thymo|thymec','mediastinum','Mediastinum and thymus'],['chest wall|rib fracture','chestwall','Chest wall'],['segmentectomy','segments','Segmentectomy'],['nodule','nodules','Nodules'],['atrial fibrillation','af','Atrial fibrillation'],['tamponade','tamponade','Tamponade'],['cardiac arrest','arrest','Cardiac arrest'],['fontan|single ventricle|norwood|hypoplastic left','single','Single ventricle'],['septal defect','shunts','Septal defects'],['coarctation','arch','Arch obstruction']];
const WIDER={mitral:'valve',tricuspid:'valve',pulmonaryvalve:'valve',endocarditis:'valve',emphysema:'transplant',transplant:'transplant',oesophagus:'thoracic',mediastinum:'thoracic',chestwall:'thoracic',segments:'lung',nodules:'lung',af:'critical',tamponade:'critical',arrest:'critical',single:'congenital',shunts:'congenital',arch:'congenital'};
const topicsOf=p=>{const n=NARROW.filter(x=>new RegExp('(?<![a-z])('+x[0]+')','i').test(p.t)),had=new Set(n.map(x=>WIDER[x[1]])),out=n.map(x=>[x[1],x[2]]);for(const g of p.g)if(SUB[g][2]&&!had.has(g)&&RX[g].test(p.t))out.push([SUB[g][2],{valve:'Aortic valve and root',thoracic:'Pleura and drains',transplant:'ECMO and VADs',critical:'Low output and shock',congenital:'Congenital'}[g]||SUB[g][0]]);return out.slice(0,3)};
const PROFILE='Practice-changing adult cardiothoracic surgery evidence randomised randomized trials meta-analyses guidelines coronary valve aortic thoracic oncology surgery minimally invasive robotic VATS lobectomy mechanical circulatory support transplantation cardiac surgical critical care surgical training outcomes postcardiotomy cardiogenic shock veno-arterial ECMO extracorporeal unloading Impella weaning cannulation';
const BOOST={'Randomized Controlled Trial':.3,'Meta-Analysis':.2,'Practice Guideline':.25,'Guideline':.25,'Multicenter Study':.1};
const ta=k=>'('+k.flatMap(x=>J[x]).map(j=>`"${j}"[ta]`).join(' OR ')+')';
function query(s){
 let q=s.src==='main'?`(${ta(SURG)} OR (${ta(WIDE)} AND ${TOPIC}))`:s.src==='all'?`(${ta(SURG)} OR ${TOPIC})`:s.src==='ecmo'?`((${ECMO} AND (${PCT} OR ${MCS})) OR (${SHOCK} AND ${PCT} AND ${MCS}))`:SURG.includes(s.src)?ta([s.src]):`(${ta([s.src])} AND ${TOPIC})`;
 if(s.sub)q+=` AND (${SUB[s.sub][1].map(w=>`"${w}"[tiab]`).join(' OR ')})`;
 if(s.strong)q+=' AND '+STRONG;
 const t=s.q.replace(/[()[\]"]/g,' ').trim();if(t)q+=' AND '+t.split(/\s+/).filter(x=>!/^(and|or|not)$/i.test(x)).map(x=>x+'[tiab]').join(' AND ');
 return q+NOT}

// ---------------------------------------------------------------- PubMed: three requests a second at most, without a key
let gate=Promise.resolve();
const ask=(path,body)=>{const run=async()=>{for(let n=0;;n++){let r;try{r=await fetch(BASE+path,{method:'POST',body:new URLSearchParams({db:'pubmed',tool:'ct-papers',...body}),signal:AbortSignal.timeout(30000)})}catch(e){if(n>1)throw e}
  if(r?.ok)return r;if(r&&r.status!==429&&r.status<500||n>1)throw Error('PubMed '+r?.status);await new Promise(f=>setTimeout(f,800*2**n))}};
 const p=gate.then(run);gate=p.catch(()=>{}).then(()=>new Promise(f=>setTimeout(f,350)));return p};
const find=async s=>{for(let n=0;;n++){const r=(await(await ask('esearch.fcgi',{term:query(s),retmode:'json',retmax:9999,datetype:'edat',reldate:s.days})).json()).esearchresult;
 if(r?.idlist&&!r.ERROR)return{ids:r.idlist,n:+r.count};if(n>1)throw Error('PubMed did not answer the search')}}; // a busy PubMed can answer 200 with no result
// the search leaves these out too; this catches records PubMed labels late
const DROP=/^(preprint|letter|comment|editorial|news|published erratum|retraction of publication|retraction notice|biography|portrait|interview)$/i;
const tx=e=>e?e.textContent.replace(/\s+/g,' ').trim():'';
function parse(xml){const d=new DOMParser().parseFromString(xml,'text/xml');if(d.querySelector('parsererror'))throw Error('PubMed sent an unreadable answer');
 return[...d.querySelectorAll('PubmedArticle')].map(a=>{const c=a.querySelector('MedlineCitation'),r=c.querySelector('Article'),au=[...r.querySelectorAll('AuthorList>Author')].map(x=>[tx(x.querySelector('LastName')),tx(x.querySelector('Initials'))].join(' ').trim()||tx(x.querySelector('CollectiveName'))).filter(Boolean);
  const ab=[...r.querySelectorAll('Abstract>AbstractText')].map(x=>[x.getAttribute('Label')||'',tx(x),x.getAttribute('NlmCategory')||'']);
  const e=a.querySelector('PubmedData>History>PubMedPubDate[PubStatus=entrez]'),g=k=>tx(e?.querySelector(k)).padStart(2,'0');
  const p={id:tx(c.querySelector('PMID')),t:tx(r.querySelector('ArticleTitle')),j:tx(c.querySelector('MedlineJournalInfo>MedlineTA'))||tx(r.querySelector('Journal>ISOAbbreviation')),a:au.length>1?au[0]+' and others':au[0]||'',
   y:[...r.querySelectorAll('PublicationTypeList>PublicationType')].map(tx),doi:tx(a.querySelector('PubmedData>ArticleIdList>ArticleId[IdType=doi]')),d:e?`${g('Year')}-${g('Month')}-${g('Day')}`:'',ab};
  return dress(p)}).filter(p=>p.t&&!p.y.some(y=>DROP.test(y)))}
const dress=p=>{const s=p.t+' '+(p.ab||[]).map(x=>x[1]).join(' ');p.g=p.g||Object.keys(SUB).filter(k=>RX[k].test(s));p.bad=p.bad||p.y.some(x=>/^(retracted publication|expression of concern)$/i.test(x))||/^retracted\b/i.test(p.t);return p};
const fetchSome=async ids=>parse(await(await ask('efetch.fcgi',{id:ids.join(','),retmode:'xml'})).text());

// ---------------------------------------------------------------- order: likeness to the interest profile, then what the thumbs teach it
const SKIP=new Set('the and for with from that this was were are after before between during among into than their have has had not its our who which patients patient study results methods conclusions background objective using use'.split(' '));
const words=s=>[...new Set(s.toLowerCase().split(/[^a-z0-9]+/).filter(w=>w.length>2&&!SKIP.has(w)).map(w=>w.length>4?w.replace(/(ies|es|s)$/,''):w))];
const PW=new Set(words(PROFILE)),pct=v=>{const o=v.map((x,i)=>[x,i]).sort((a,b)=>a[0]-b[0]),r=[];o.forEach(([,i],k)=>r[i]=v.length>1?k/(v.length-1):1);return r};
// a small logistic regression on the words of the titles you rated. It starts at 20 ratings with at least 5 each way, and its say grows to 80%
function taste(R){const L=Object.values(R),up=L.filter(r=>r[0]>0).length;if(L.length<20||up<5||L.length-up<5)return null;
 const X=L.map(r=>words(r[1])),Y=L.map(r=>r[0]>0?1:0),W={},c=[L.length/2/(L.length-up),L.length/2/up];let b=0;
 const z=x=>1/(1+Math.exp(-(b+x.reduce((a,w)=>a+(W[w]||0),0)/Math.sqrt(x.length||1))));
 for(let n=0;n<150;n++)X.forEach((x,i)=>{const g=.3*c[Y[i]]*(Y[i]-z(x));b+=g*.1;for(const w of x)W[w]=(W[w]||0)*.999+g/Math.sqrt(x.length)});
 return{p:t=>z(words(t)),w:Math.min(.8,L.length/100)}}
function rank(P,R){const T=taste(R),sim=pct(P.map(p=>{const w=words(p.t+' '+(p.ab||[]).map(x=>x[1]).join(' '));return w.filter(x=>PW.has(x)).length/Math.sqrt(w.length||1)})),like=T&&pct(P.map(p=>T.p(p.t)));
 P.forEach((p,i)=>p.s=(T?T.w*like[i]+(1-T.w)*sim[i]:sim[i])+p.y.reduce((a,y)=>a+(BOOST[y]||0),0)-(p.bad?9:0));return[...P].sort((a,b)=>b.s-a.s)}

// ---------------------------------------------------------------- the page
const KIND=[[/guideline/i,'Guideline'],[/^meta-analysis$/i,'Meta-analysis'],[/^randomized controlled trial$/i,'Randomised trial'],[/^systematic review$/i,'Systematic review'],[/^clinical trial/i,'Clinical trial'],[/^multicenter study$/i,'Multicentre'],[/^observational study$/i,'Observational'],[/^review$/i,'Review'],[/^case reports$/i,'Case report']];
const kind=p=>{for(const[r,n]of KIND)if(p.y.some(y=>r.test(y)))return n;const t=p.t;return/meta-analysis/i.test(t)?'Meta-analysis':/randomi[sz]ed/i.test(t)&&/trial/i.test(t)&&!/protocol|emulat|non-?randomi/i.test(t)?'Randomised trial':/systematic review/i.test(t)?'Systematic review':''};
const day=d=>{if(!d)return'Date not given';const[y,m,x]=d.split('-').map(Number);return new Date(y,m-1,x).toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long',...(y!==new Date().getFullYear()?{year:'numeric'}:{})})};
const when=t=>new Date(t).toLocaleString('en-GB',{day:'numeric',month:'long',hour:'2-digit',minute:'2-digit'});
let S={src:'main',days:30,sub:'',strong:false,order:'new',q:''},R=store('papers-rated')||{},V=null,run=0;
{const o=store('papers-view');if(o&&SRC[o.src]&&[7,30,90].includes(o.days))S={...S,src:o.src,days:o.days,sub:SUB[o.sub]?o.sub:'',strong:!!o.strong,order:o.order==='best'?'best':'new'}}
const concl=p=>{const c=(p.ab||[]).filter(x=>x[2]==='CONCLUSIONS'||/conclusion|interpretation/i.test(x[0]));return c.map(x=>x[1]).join(' ')};
const card=p=>{const v=R[p.id]?.[0]||0,c=concl(p),k=kind(p),t=topicsOf(p);return`<article class="pp" data-id="${esc(p.id)}"><p class="pm">${k?`<b>${k}</b> `:''}${esc(p.j)}${p.a?' · '+esc(p.a):''}</p>${p.bad?'<p class="pw">Retracted, or the journal has raised a concern</p>':''}
 <h3><a href="${esc(p.doi?'https://doi.org/'+encodeURI(p.doi):'https://pubmed.ncbi.nlm.nih.gov/'+p.id+'/')}" target="_blank" rel="noopener">${esc(p.t)}</a></h3>${c?`<p class="pc"><span>Authors’ conclusion</span> ${esc(c)}</p>`:''}
 ${p.ab?.length?`<details><summary>Abstract</summary>${p.ab.map(x=>`<p>${x[0]?`<b>${esc(x[0][0]+x[0].slice(1).toLowerCase())}.</b> `:''}${esc(x[1])}</p>`).join('')}</details>`:V.saved?'':'<p class="pm">No abstract on PubMed yet.</p>'}
 <div class="pa"><button type="button" data-v="1" aria-pressed="${v>0}">Useful</button><button type="button" data-v="-1" aria-pressed="${v<0}">Not for me</button><a href="https://pubmed.ncbi.nlm.nih.gov/${esc(p.id)}/" target="_blank" rel="noopener">PubMed</a>${t.map(x=>`<a href="#topic-${x[0]}">Topic: ${x[1]}</a>`).join('')}</div></article>`};
function list(){const el=document.querySelector('#pl');if(!el||!V)return;const L=S.order==='best'?rank(V.P,R):[...V.P].sort((a,b)=>b.d<a.d?-1:b.d>a.d?1:b.id-a.id);V.L=L;
 let h='',d=null;for(const p of L.slice(0,V.show)){if(S.order==='new'&&p.d!==d){d=p.d;h+=`<h2>${day(d)}</h2>`}h+=card(p)}
 const left=V.n-Math.min(V.show,L.length);el.innerHTML=h||`<p class="pe">No papers match. Try a longer period or a wider choice of journals.</p>`;
 if(left>0&&!(S.order==='best'&&V.show>=L.length))el.innerHTML+=`<button class="wide" type="button" id="pmore">Show more (${left.toLocaleString('en-GB')} left)</button>`}
const say=t=>{const e=document.querySelector('#ps');if(e)e.textContent=t};
const N=n=>n.toLocaleString('en-GB')+(n===1?' paper':' papers');
function said(){if(!V)return;const n=Object.keys(R).length;say((V.saved?`Saved list from ${when(V.at)}. ${N(V.n)}, titles only. `:`PubMed checked ${when(V.at)}. ${N(V.n)} added in the last ${S.days} days. `)+(S.order==='best'?(V.n>(V.got||V.n)?`Ordering the newest ${V.got}. `:'')+(taste(R)?`Order learned from your ${n} ratings.`:`${n} rated. It starts learning from you at 20.`):''))}
const inList=p=>{const g=S.src==='main'||S.src==='all'||(S.src==='ecmo'?/ECMO|ECLS|extracorporeal|postcardiotomy/i.test(p.t):J[S.src].some(j=>j.toLowerCase()===p.j.toLowerCase()));const since=new Date(V.at);since.setDate(since.getDate()-S.days);
 return g&&(!S.sub||p.g.includes(S.sub))&&(!S.strong||/Guideline|Meta|Randomised|Systematic/.test(kind(p)))&&S.q.toLowerCase().split(/\s+/).every(w=>p.t.toLowerCase().includes(w))&&p.d>=since.toISOString().slice(0,10)};
async function load(offline){const me=++run,el=document.querySelector('#pl');store('papers-view',{...S,q:''});say('Checking PubMed…');if(!offline){el.innerHTML='';try{
   const f=await find(S);if(me!==run)return;const first=f.ids.slice(0,S.order==='best'?RANKMAX:STEP),P=[];
   for(let i=0;i<first.length;i+=100){if(i)say(`Reading ${i} of ${first.length}…`);P.push(...await fetchSome(first.slice(i,i+100)));if(me!==run)return}
   V={at:Date.now(),n:f.n,ids:f.ids,got:first.length,P,show:STEP};list();said();return}catch(e){if(me!==run)return;console.warn('papers',e)}}
 try{const r=await fetch('suite/papers.json');if(!r.ok)throw 0;const D=await r.json();if(me!==run)return;V={at:D.at,saved:true,show:STEP};V.P=D.papers.map(p=>dress({...p})).filter(inList);V.n=V.P.length;list();said();
   el.insertAdjacentHTML('afterbegin',offline?`<p class="pe">This copy inside Claude can’t reach PubMed. <a href="${LIVEAPP}" target="_blank" rel="noopener">Open the live Papers tab</a> for today’s papers and abstracts.</p>`:'<p class="pe">PubMed did not answer, so this is the saved list. <button type="button" id="pagain">Try again</button></p>')}
 catch{if(me===run){say('');el.innerHTML='<p class="pe">The papers did not load. Check your signal. <button type="button" id="pagain">Try again</button></p>'}}}
async function more(){const b=document.querySelector('#pmore');if(V.saved||V.show<V.P.length||S.order==='best'){V.show+=STEP;return list()}
 b.disabled=true;b.textContent='Loading…';const me=run;try{const x=await fetchSome(V.ids.slice(V.got,V.got+STEP));if(me!==run)return;V.got+=STEP;V.P.push(...x);V.show+=STEP;list()}catch{b.disabled=false;b.textContent='That did not load. Try again'}}
const opts=(o,v)=>Object.entries(o).map(([k,n])=>`<option value="${k}"${k===String(v)?' selected':''}>${n}</option>`).join('');
function show(P,offline){const f=(l,n,o,v)=>`<label><span>${l}</span><select name="${n}">${opts(o,v)}</select></label>`;
 P.innerHTML=`<section class="top in"><h1>New papers</h1><p id="ps" role="status"></p></section><form class="in pf" id="pf">
 ${f('Journals','src',SRC,S.src)}${f('Added in','days',{7:'Last 7 days',30:'Last 30 days',90:'Last 90 days'},S.days)}${f('Subject','sub',{'':'All subjects',...Object.fromEntries(Object.entries(SUB).map(([k,v])=>[k,v[0]]))},S.sub)}${f('Order','order',{new:'Newest first',best:'Best match for you'},S.order)}
 <label class="pq"><span>Words in title or abstract</span><input name="q" type="search" enterkeyhint="search" autocomplete="off" value="${esc(S.q)}"></label><label class="pk"><input type="checkbox" name="strong"${S.strong?' checked':''}> Trials, reviews and guidelines only</label></form>
 <div class="in" id="pl"></div><section class="in pj"><details><summary>Which journals are checked</summary><p>Everything new in the surgical journals, and cardiothoracic papers in the others. All are read through PubMed, which usually lists a paper within days of publication. Letters, editorials and preprints are left out. To look beyond these journals, choose All of PubMed.</p>${Object.keys(J).map(k=>`<p><b>${SRC[k]}.</b> ${J[k].map(esc).join(', ')}</p>`).join('')}</details></section>
 <footer class="foot in"><p>These papers are listed automatically and nobody has appraised them. The notes do not change when a new paper appears here. Read the paper before you change practice.</p><p>Your ratings stay on this device.</p></footer>`;
 const F=P.querySelector('#pf'),go=()=>{S={src:F.src.value,days:+F.days.value,sub:F.sub.value,order:F.order.value,strong:F.strong.checked,q:F.q.value.trim()};load(offline)};
 F.onsubmit=e=>{e.preventDefault();F.q.blur();if(F.q.value.trim()!==S.q)go()};F.onchange=go;
 P.querySelector('#pl').onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.id==='pmore')return more();if(b.id==='pagain')return load(offline);if(!b.dataset.v)return;
  const a=b.closest('.pp'),p=V.P.find(x=>x.id===a.dataset.id),v=+b.dataset.v;if(R[p.id]?.[0]===v)delete R[p.id];else R[p.id]=[v,p.t];store('papers-rated',R);a.querySelectorAll('[data-v]').forEach(x=>x.setAttribute('aria-pressed',R[p.id]?.[0]===+x.dataset.v));said()};
 load(offline)}
return{show,query,find,fetchSome,parse,rank,taste,J,SRC,SUB}})();
