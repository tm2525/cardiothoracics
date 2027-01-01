// Writes papers.json, the saved list the Papers tab falls back on: node papers-saved.js http://localhost:8000/ papers.json   (serve the built app first; needs playwright and curl)
// Titles, journals and links only. Abstracts belong to the journals, so they are never saved here.
const{chromium}=require('playwright'),fs=require('fs'),{execFile}=require('child_process');
(async()=>{const[,,url,out]=process.argv,b=await chromium.launch(),p=await(await b.newContext({serviceWorkers:'block'})).newPage();
await p.route('https://eutils.ncbi.nlm.nih.gov/**',r=>execFile('curl',['-sSf','-m','60',r.request().url(),'-d','@-'],{maxBuffer:2e8},(e,o)=>e?r.abort():r.fulfill({headers:{'access-control-allow-origin':'*'},body:o})).stdin.end(r.request().postData()));
await p.goto(url);const D=await p.evaluate(async()=>{const P=window.PAPERS,f=await P.find({src:'main',days:30,sub:'',strong:false,q:''}),L=[];for(let i=0;i<f.ids.length;i+=100)L.push(...await P.fetchSome(f.ids.slice(i,i+100)));
 return{at:Date.now(),papers:L.sort((a,b)=>b.d<a.d?-1:b.d>a.d?1:b.id-a.id).map(({ab,s,...x})=>x)}});
await b.close();if(D.papers.length<20)throw Error('only '+D.papers.length+' papers');fs.writeFileSync(out,JSON.stringify(D));console.log(D.papers.length,'papers')})()
