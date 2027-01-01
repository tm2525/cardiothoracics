// Tells the shell which page of the lab is open, and opens the page the shell asks for. h is a page with its hash, such as "skills.html#echo/3".
{const at=()=>window.suiteAt?.(location.pathname.split('/').pop()+location.search+location.hash,document.title.replace(/^Lab · | · Lab$/g,''));
window.suiteGo=h=>{const u=new URL(h,location.href);if(!/^[a-z]+\.html$/.test(u.pathname.split('/').pop())||u.href===location.href)return;location.href=u.href};
addEventListener('hashchange',()=>setTimeout(at,60));addEventListener('load',()=>setTimeout(at,60));
const r=history.replaceState;history.replaceState=function(...a){const x=r.apply(this,a);setTimeout(at,60);return x}}
