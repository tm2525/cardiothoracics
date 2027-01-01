// Runs first inside every app of the suite. On its own page it does nothing but keep reset buttons working.
// Inside the suite it passes links, positions, downloads and Claude calls to the shell (suite/shell.js).
(()=>{
const S=document.currentScript,ME=S.dataset.app,ROOT=new URL('..',S.src).href,IN=parent!==window&&/^suite/.test(window.name),CL=IN&&window.name.includes('claude');
// confirm() is blocked in some viewers: ask for a second tap instead
let sure=null,sureT;window.confirm=()=>{const b=window.event?.target?.closest?.('button')||null;if(b&&sure===b){sure=null;clearTimeout(sureT);b.textContent=b.dataset.was;return true}
  if(sure)sure.textContent=sure.dataset.was;sure=b;if(b){b.dataset.was=b.textContent;b.textContent='Tap again to confirm';clearTimeout(sureT);sureT=setTimeout(()=>{if(sure===b){b.textContent=b.dataset.was;sure=null}},4000)}return false};
if(!IN){window.suiteAt=()=>{};return}
const post=(m,t)=>parent.postMessage({suite:1,app:ME,...m},'*',t);
window.suiteAt=(h,title)=>post({t:'at',h,title});
// ---- links to another part of the suite open in the shell
const target=a=>{const r=a.getAttribute('href');if(!r||r[0]==='#'||a.hasAttribute('download'))return null;let u;try{u=new URL(a.href,location.href)}catch{return null}
  if(!u.href.startsWith(ROOT)||(u.pathname===location.pathname&&u.search===location.search))return null;if(ME==='lab'&&u.href.startsWith(ROOT+'lab/'))return null;return{path:u.href.slice(ROOT.length).split('#')[0].split('?')[0],h:decodeURIComponent(u.hash.slice(1))}};
document.addEventListener('click',e=>{const a=e.target.closest?.('a[href]');if(!a)return;setTimeout(()=>{},0);const t=target(a);if(t){e.preventDefault();e.stopPropagation();post({t:'open',...t})}
  else if(/^https?:/.test(a.getAttribute('href'))){if(CL){e.preventDefault();post({t:'ext',u:a.href})}else{a.target='_blank';a.rel='noopener'}}},false);
// ---- saving files: the shell offers them where the viewer blocks downloads
const rpc=(()=>{let n=0;const w={};addEventListener('message',e=>{const d=e.data;if(e.source!==parent||!d||d.suite!==1||!d.rid)return;const p=w[d.rid];if(!p)return;if(d.text){p.on?.(d.text);return}delete w[d.rid];d.err?p.no(Object.assign(new Error(d.err.message||'refused'),d.err)):p.ok(d.val)});
  return(use,fn,args,on,signal)=>new Promise((ok,no)=>{const rid=ME+(++n);w[rid]={ok,no,on};post({t:'rpc',rid,use,fn,args,stream:!!on});signal?.addEventListener('abort',()=>{post({t:'stop',rid});delete w[rid];no(new DOMException('Stopped','AbortError'))})})})();
if(CL){const real=HTMLAnchorElement.prototype.click;HTMLAnchorElement.prototype.click=function(){if(this.download&&/^(blob|data):/.test(this.href)){const n=this.download;fetch(this.href).then(r=>r.blob()).then(b=>rpc('downloads','save',[{filename:n,data:b}])).catch(()=>{});return}return real.call(this)};
  document.addEventListener('click',e=>{const a=e.target.closest?.('a[download]');if(a&&/^(blob|data):/.test(a.href)&&e.isTrusted){e.preventDefault();a.click()}},true);
  const opt=o=>{const{signal,onText,tools,...r}=o||{};return[r,onText,signal]},sample=(i,o)=>{const[r,t,s]=opt(o);return rpc('sample','',[i,r],t,s)};
  sample.json=(i,o)=>{const[r,t,s]=opt(o);return rpc('sample','json',[i,r],t,s)};sample.limits=()=>rpc('sample','limits',[]);
  const has={};const use=n=>n==='sample'||n==='downloads'?(has[n]=has[n]||rpc(n,'?',[]).then(v=>v?(n==='sample'?sample:{save:f=>rpc('downloads','save',[f])}):null).catch(()=>null)):Promise.resolve(null);
  if(window.claude)window.claude.use=use;else window.claude={use}; // the viewer locks window.claude itself, not its use()
  document.documentElement.classList.add('in-claude')}
// ---- the shell asks this app to open something: apps may define suiteGo(h); the rest use the address
let want=null,tm;const go=()=>{clearTimeout(tm);if(want==null)return;const f=window.suiteGo;if(S.dataset.wait&&!f){tm=setTimeout(go,120);return}const h=want;want=null;if(f)f(h);else if(decodeURIComponent(location.hash.slice(1))===h)dispatchEvent(new HashChangeEvent('hashchange'));else location.hash=h};
addEventListener('message',e=>{if(e.source!==parent||e.data?.suite!==1)return;if(e.data.t==='go'){want=e.data.h;go()}});
addEventListener('pointerdown',()=>post({t:'touch'}),true);
addEventListener('keydown',e=>{if((e.metaKey||e.ctrlKey)&&e.key==='k'){e.preventDefault();post({t:'find'})}});
addEventListener('DOMContentLoaded',()=>post({t:'ready'}));
})();
