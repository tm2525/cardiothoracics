import re
o=open('orig.html').read()
def r(a,b,n=1):
    global o
    assert o.count(a)>=1,(a[:60]); o=o.replace(a,b) if n==0 else o.replace(a,b,n)
# segment corrections
r('text-anchor="middle">14</text>','text-anchor="middle">12a</text>'); r('text-anchor="middle">14a</text>','text-anchor="middle">12b</text>')
r('14/14a OMs &nbsp; (15 = PDA from LCx when left-dominant)','12a/12b OM1 · OM2 &nbsp; (not drawn: 14 left posterolateral, 15 PDA from a dominant LCx)')
o=re.sub(r'<circle class="pin" (cx="\d+" cy="\d+" r="9"/>)<text class="seg" ([^>]*)>(\w+)</text>',r'<g data-seg="\3"><circle class="pin" \1<text class="seg" \2>\3</text></g>',o)
assert o.count('data-seg=')==16,o.count('data-seg=')
r('<svg viewBox="0 0 600 440"','<svg id="tree" viewBox="0 0 600 440"')
a=o.index('<p><strong>Proximal / mid / distal boundaries.'); b=o.index('</p>',a)+4
o=o[:a]+'<p><strong>Boundaries (SYNTAX).</strong> RCA: proximal runs from the ostium halfway to the acute margin, mid from there to the acute margin, distal from the margin to the PDA origin. LAD: proximal runs up to and including the first major septal, mid from there to the bend seen in RAO (or halfway to the apex), apical beyond. LCx: proximal runs to the origin of OM1, distal lies beyond the last marginal.</p>'+o[b:]
r('1 means a ≥50% stenosis within 5 mm of the carina. Medina 1,1,1 and 0,1,1 are "true" bifurcation lesions, and at the LM they move the patient firmly toward surgery.','1 means a ≥50% stenosis at the bifurcation (SYNTAX counts within 3 mm). Medina 1,1,1, 1,0,1 and 0,1,1 are the "true" bifurcation lesions, because the side branch is involved with the main vessel. At the left main they add complexity that belongs in the Heart Team discussion.')
r('seg 6: 50% eccentric, FFR 0.84 (not significant)','seg 6: 40% eccentric')
r('OM1 (14) 80% proximal','OM1 (12a) 80% proximal')
r('may have competitive-flow issues','little competitive flow for a graft')
r('<text class="nm" x="340" y="352" text-anchor="end"','<text class="nm" x="284" y="378"')
r('<text class="nm" x="392" y="130"','<text class="nm" x="364" y="150" text-anchor="end"')
# culprit teaching section
cul='''<section>
  <span class="eyebrow">Acute coronary syndromes</span>
  <h2>Finding the culprit</h2>
  <p>The tightest lesion is often not the one that ruptured. European guidance (ESC 2015, repeated in 2020) asks for <strong>at least two of five features</strong> before a lesion is called the culprit on angiography:</p>
  <ol><li>Filling defect consistent with thrombus, including an acute occlusion that ends abruptly with a squared-off or convex edge</li><li>Plaque ulceration: contrast and a hazy contour beyond the lumen</li><li>Plaque irregularity: irregular margins or overhanging edges</li><li>Dissection</li><li>Impaired flow</li></ol>
  <p>Then ask whether the territory matches the ECG and the new wall motion abnormality. The workbench applies this same rule and shows its reasoning.</p>
  <div class="tbl"><table><thead><tr><th>ECG</th><th>Look first at</th></tr></thead><tbody>
  <tr><td style="white-space:normal">V1 to V4 elevation</td><td>LAD. With aVR or aVL up and inferior depression, proximal to the first septal or diagonal</td></tr>
  <tr><td style="white-space:normal">Inferior, III above II, aVL down</td><td>RCA. Add V1 or V4R elevation and it is proximal, with RV involvement</td></tr>
  <tr><td style="white-space:normal">Inferior, II at or above III</td><td>Circumflex, or a dominant marginal</td></tr>
  <tr><td style="white-space:normal">I, aVL, with or without V2</td><td>First diagonal, high marginal or ramus</td></tr>
  <tr><td style="white-space:normal">V1 to V3 depression, V7 to V9 up</td><td>Circumflex or marginal; sometimes distal RCA</td></tr>
  <tr><td style="white-space:normal">Wide ST depression, aVR up</td><td>Left main, proximal LAD or three-vessel disease. Not a localising pattern</td></tr></tbody></table></div>
  <h3>When it won't resolve</h3>
  <ul><li>Imaging review found no identifiable culprit in more than 30% of ACS patients, and several in more than 10% (<a href="https://www.iris.unict.it/retrieve/b774620c-1d7a-41c4-ae3b-d9939fac3bda/Clinical%20use%20of%20intracoronary%20imaging.%20Part%202.pdf">European consensus on intracoronary imaging</a>).</li><li>In a 104-patient NSTEMI study, MRI with OCT pointed to a different lesion from the angiogram in 16% (<a href="https://katalog.lib.cas.cz/KNAV/EdsRecord/edsair,edsair.doi...........96fecc0a8f60854d5a0ed081ded4416f">abstract</a>).</li><li>A missing branch is a finding. A flush occlusion leaves no stump, so count the marginals and diagonals.</li><li>A chronic occlusion can sit beside the real culprit, which may be the donor artery feeding its collaterals.</li><li>With no lesion at all, think spasm, embolism, spontaneous dissection, takotsubo or myocarditis.</li></ul>
</section>

'''
r('<section>\n  <span class="eyebrow">Synthesis</span>',cul+'<section>\n  <span class="eyebrow">Synthesis</span>')
r('SYNTAX (Sianos 2005).','SYNTAX (Sianos 2005; segment definitions from <a href="https://syntaxscore.org/index.php/tutorial/definitions/14-appendix-i-segment-definitions">syntaxscore.org</a>). Culprit definition: <a href="https://academic.oup.com/eurheartj/article-pdf/37/3/267/23493022/ehv320.pdf">ESC 2015 NSTE-ACS guideline</a>, section 5.6.')
for x,y in [('minimal · not reported as disease', 'mild'), ('moderate · LM: significant', 'significant in the LM'), ('elsewhere: FFR ≤0.80 / iFR ≤0.89', 'elsewhere test FFR/iFR'), ('significant · counts as a vessel', 'significant'), ('critical · often TIMI 2 beyond', 'critical, often TIMI 2'), ('little competitive flow for a graft', 'low competitive flow'), ('occlusion · acute vs CTO', 'acute or chronic?'), ('dashed = collateral reconstitution', 'dashed: collateral fill'), ('no antegrade flow past the lesion', 'no flow past the lesion'), ('contrast passes the lesion but fails', 'dye passes, but fails'), ('full distal opacification, but fill and', 'distal bed fills, but'), ('washout slower than a normal artery', 'slower than normal'), ('brisk, complete fill and clearance', 'brisk, complete fill'), ('x="320" y="305" text-anchor="middle">distal LM', 'x="320" y="286" text-anchor="middle">distal LM'), ('<text class="vl" x="515" y="206">', '<text class="vl" x="485" y="203" text-anchor="end">'), ('<text class="vs" x="515" y="222">', '<text class="vs" x="485" y="226" text-anchor="end">'), ('<text class="vs" x="572" y="214">', '<text class="vs" x="566" y="236" text-anchor="middle">'), ('viewBox="0 0 640 420"', 'viewBox="-24 0 664 420"')]: r(x,y)
# shell
css=open('work.css').read()+open('lab.css').read()+open('ecg.css').read()+open('plus.css').read()+open('dark.css').read()+open('more.css').read()+open('theatre.css').read(); r('</style>\n\n<main>',css+'</style>\n</head><body>\n<main class="wide">')
a=o.index('<header>'); b=o.index('</header>')+9
o=o[:a]+'''<header>
  <div class="top"><h1>Angiogram<span> Reading System</span></h1><span class="hb"><button class="b dk" type="button">Dark mode</button><button class="b pr" type="button">Print</button><button class="b sbtn" id="findBtn" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg>Search</button></span></div>
  <p class="lede">Learn the anatomy and how to read a film, practise in the cath lab, test yourself, then upload one.</p>
  <nav class="tabs" aria-label="Pages"><a href="#anatomy">Anatomy</a><a href="#method">How to read</a><a href="#advanced">Advanced</a><a href="#lab">Cath lab</a><a href="#theatre">Operation</a><a href="#test">Test</a><a href="#progress">Progress</a><a href="#workbench">Upload</a><a href="#ecg">ECG</a><a href="#scoring">Scoring</a><a class="out" id="cardsLink" href="https://tm2525.github.io/Claude-apps/angiocards/" target="_blank" rel="noopener">Flashcards ↗</a></nav>
</header>
'''+open('work.html').read()+open('lab.html').read()+open('theatre.html').read()+open('plus.html').read()+open('ecg.html').read()+'<div id="method" hidden>'+o[b:]
r('</main>','</div>\n</main>\n<script>\n{\n'+open('dicom.js').read()+open('app.js').read()+'}\n</script>\n<script>\n'+open('ecg.js').read()+'</script>\n</body></html>')
r('<title>','<!DOCTYPE html>\n<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n<meta name="description" content="Learn, practise and test coronary angiogram and ECG reading: tap-to-name anatomy, a cath lab simulator, five-question tests, and a viewer for your own runs."><meta name="theme-color" content="#ffffff">\n<title>')
r('</title>\n<meta name="claude:viewport-fit-sides" content="cover">','</title>\n<meta name="claude:search" content="Coronary angiogram and 12-lead ECG reader. Photograph an ECG, link its pattern to the coronary segments, then upload video, DICOM or still runs, step through frames, measure stenosis, count TIMI frames, have Claude read key frames, and rank candidate culprit lesions with evidence for and against. Includes a hand-reading ECG page, criteria reference, diagrams, current guidelines and a report to copy.">')
r(':is(#method,#anatomy){display:flex',':is(#method,#anatomy):not([hidden]){display:flex'); r('#workbench{display:grid','#workbench:not([hidden]){display:grid'); r('.block{display:flex','.block:not([hidden]){display:flex')
r('*{box-sizing:border-box}','*{box-sizing:border-box}[hidden]{display:none!important}')
# WHITE single theme + diagrams
i=o.index('@media (prefers-color-scheme: dark)');j=o.index('*{box-sizing:border-box}',i);o=o[:i]+o[j:]
i=o.index(':root{');j=o.index('}',i)+1
o=o[:i]+""":root{color-scheme:light;
  --bg:#ffffff; --fg:#15181d; --muted:#59606b; --line:#dfe2e7;
  --accent:#0d6b7a; --accent-ink:#0a5560; --accent-soft:#e6f2f4;
  --film:#ffffff; --film-fg:#15181d; --film-dim:#59606b; --film-line:#dfe2e7;
  --vessel:#2b3038; --contrast:#1b1e24; --warn:#b4491b; --ok:#23703f;
  --display:"Instrument Serif",Georgia,"Times New Roman",serif;
  --body:"IBM Plex Sans",system-ui,-apple-system,"Segoe UI",sans-serif;
  --mono:"IBM Plex Mono",ui-monospace,SFMono-Regular,Menlo,monospace;
}"""+o[j:]
def film(mark,new):
    global o
    m=o.index(mark);a=o.rindex('<div class="film">',0,m);e=o.index('</svg>',m);cp=o.find('<p class="cap">',e,e+40)
    cap=''
    if cp>0: cap='<p class="note">'+o[cp+15:o.index('</p>',cp)]+'</p>';e=o.index('</p>',cp)
    e=o.index('</div>',e)+6;o=o[:a]+new+cap+o[e:]
dg=lambda n:'<div class="dg" data-d="%s"></div>'%n
film('aria-label="Vessel silhouettes',dg('sten')+'<h3>Shape and length</h3>'+dg('shape')+'<h3>Why one view is never enough</h3>'+dg('ecc')+dg('area'))
film('aria-label="Four vessels showing TIMI',dg('timi')+'<h3>What each part of the run tells you</h3>'+dg('timing'))
film('aria-label="Medina bifurcation',dg('med'))
def after(mark,new):
    global o
    assert o.count(mark)==1,(o.count(mark),mark[:50]);k=o.index(mark)+len(mark);k=o.index('</p>',k)+4;o=o[:k]+new+o[k:]
after('<p><strong>Dominance</strong>',dg('dom')+'<h3>Territories</h3>'+dg('bull')+'<h3>Origins a surgeon must not miss</h3>'+dg('anom'))
after('A segment seen in one view only has not been seen.','</div>@@') ; o=re.sub(r'</div>@@\s*</div>','</div>@@',o,count=1); o=o.replace('</div>@@','</div><h3>Turn the C-arm yourself</h3><p>Drag the sliders or pick a view. The arteries are projected from a simplified 3D heart, so real patients differ. The pale column is the spine: it moves to the right of the picture in LAO and to the left in RAO. The model measures foreshortening only, not overlap, so where it differs from the table of best views, follow the table.</p>'+dg('arm')+'<h3>The nine working views</h3>'+dg('views').replace('dg"','dg three"'))
r('<div class="tbl"><table>\n    <thead><tr><th>Rentrop',dg('ren')+'<div class="tbl"><table>\n    <thead><tr><th>Rentrop')
r('  <p>Then ask whether the territory matches',dg('feat')+'  <h3>Acute or chronic occlusion?</h3>'+dg('occl')+'  <h3>Working through it</h3>'+dg('flow')+'  <h3>Match the ECG</h3>\n  <p>Then ask whether the territory matches')
r("<h3>When it won't resolve</h3>",dg('ecg')+"<p class=\"note\">Orange leads are up, blue leads are down.</p><h3>Spontaneous dissection</h3><p>Suspect it in younger patients, especially women, with few risk factors.</p>"+dg('scad')+"<h3>When it won't resolve</h3>")
r('  <p class="note">SYNTAX II adds',dg('wts')+'  <p class="note">SYNTAX II adds')
r('<h2>What the operation needs from the film</h2>','<h2>What the operation needs from the film</h2>'+dg('cabg')+'<h3>Why moderate lesions make poor graft targets</h3>'+dg('comp'))
r('<h2>Where readings go wrong</h2>','<h2>Where readings go wrong</h2>'+dg('pit'))
r('<footer>Grading','''<section>
  <span class="eyebrow">Checked December 2026</span>
  <h2>What changed in 2025 and 2026</h2>
  <ul><li><strong>MI types 1 to 5 have gone.</strong> The <a href="https://academic.oup.com/eurheartj/advance-article/doi/10.1093/eurheartj/ehag101/8766309?login=false">Fifth Universal Definition</a> (August 2026) uses primary, secondary and procedure-related MI. Dissection, embolism and spasm now count as primary MI, so look for them when there is no plaque culprit.</li>
  <li><strong>MI after CABG is redefined.</strong> It covers a coronary complication within 30 days of any cardiac procedure, shown by angiography or new loss of wall motion or viable muscle. A troponin multiple alone no longer makes the diagnosis.</li>
  <li><strong>Occlusion without ST elevation is recognised.</strong> The same document names Wellens, de Winter, posterior, Aslanger and Sgarbossa patterns.</li>
  <li><strong>Intravascular imaging is a class 1 recommendation</strong> to guide PCI in complex ACS lesions, and complete revascularisation is advised for multivessel disease in both STEMI and NSTE-ACS (<a href="https://www.jacc.org/doi/10.1016/j.jacc.2024.11.009">ACC/AHA 2025</a>). Two trials in 2026 have since questioned routine IVUS (<a href="#inside">details</a>).</li>
  <li><strong>Poor LV with multivessel disease.</strong> If the Heart Team chooses revascularisation at an LVEF of 35% or less, CABG should be the first choice (IIa, <a href="https://doi.org/10.1093/eurheartj/ehag100">ESC heart failure guideline 2026</a>). ESC 2024 makes CABG over medical therapy class I.</li></ul>
</section>

<footer>Grading''')
r('follow the 2018 ESC/EACTS and 2021 ACC/AHA guidance','follow the 2018 ESC/EACTS and 2021 ACC/AHA guidance, with the later changes listed above')
r('<section>\n  <span class="eyebrow">Pitfalls</span>','<section>\n  <span class="eyebrow">After surgery</span>\n  <h2>Reading grafts and chronic occlusions</h2>\n  <ul><li><b>Find every graft</b>: operation note first; look for markers/clips; aortography if a graft cannot be engaged: a flush occlusion leaves a stump or nothing</li><li><b>LIMA</b>: engage from the left subclavian (JR4/IM catheter); patency ~90–95% at 10 y. <b>String sign</b> = diffusely narrow LIMA from competitive flow into a non-critical native LAD, not a graft failure to treat</li><li><b>SVG</b>: 10–25% fail in year 1 (thrombosis, anastomotic intimal hyperplasia), then ~2–5%/year atherosclerosis; 50% occluded at 10 y. Degenerated SVG = diffuse, friable disease: high embolic risk for PCI, redo-CABG consideration</li><li><b>Radial</b>: spasm-prone at angiography (give verapamil/GTN); patency depends on target stenosis ≥70%</li><li><b>Anastomotic stenosis</b> (distal) vs body vs proximal aortic: location changes management (PCI of anastomosis vs native vessel)</li><li><b>Native vessel</b> beyond a patent graft usually progresses to occlusion; report native disease for completeness but grafted territory is what matters</li><li><b>Redo decisions</b>: patent LIMA–LAD is the strongest reason to avoid redo sternotomy: consider PCI of other targets or MIDCAB/hybrid</li></ul>\n  <h3>How hard is this occlusion to open?</h3>\n  <p>J-CTO gives one point for each of these: 0 easy, 1 intermediate, 2 difficult, 3 or more very difficult.</p>\n  <div class="dg" data-d="jcto"></div>\n</section>\n\n'+'<section>\n  <span class="eyebrow">Pitfalls</span>')
r('  <p class="note">SYNTAX II adds','<h3>Stable disease: ESC 2024 classes</h3><div class="tbl"><table><thead><tr><th>Anatomy</th><th>CABG</th><th>PCI</th></tr></thead><tbody><tr><td style="white-space:normal">Left main, SYNTAX 0 to 22</td><td>I, preferred</td><td>I, if as complete</td></tr><tr><td style="white-space:normal">Left main, SYNTAX 23 to 32</td><td>I, preferred</td><td>IIa, if as complete</td></tr><tr><td style="white-space:normal">Multivessel with diabetes</td><td>I</td><td>IIa, very high surgical risk only</td></tr><tr><td style="white-space:normal">Three-vessel, no diabetes</td><td>I</td><td>I, if low to intermediate complexity, preserved LVEF and as complete</td></tr><tr><td style="white-space:normal">One or two vessels, proximal LAD</td><td>I</td><td>I</td></tr><tr><td style="white-space:normal">One or two vessels, no proximal LAD</td><td>IIb, if unsuitable for PCI</td><td>I, for symptoms</td></tr><tr><td style="white-space:normal">Multivessel, LVEF 35% or less</td><td>I</td><td>IIb, high surgical risk</td></tr></tbody></table></div><p class="note">From the <a href="https://academic.oup.com/ejcts/article/66/4/ezae360/7823197">EACTS summary of the 2024 ESC guideline</a>, for people fit for surgery unless stated.</p>'+'  <p class="note">SYNTAX II adds')
r('PCI and CABG comparable for LM; CABG still favoured for 3VD in diabetics and low EF','Left main: CABG preferred, PCI an accepted alternative. Three-vessel with diabetes or low LVEF: CABG')
r('CABG favoured for 3VD; LM debated, Heart Team decision','Left main: CABG preferred, PCI should be considered. Three-vessel: CABG favoured')
# second source pass: Kern handbook, brought up to date
KERN='Kern MJ, <i>The Cardiac Catheterization Handbook</i>, 5th ed, 2011'
T=lambda h,rows:'<div class="tbl"><table><thead><tr>'+''.join('<th>%s</th>'%x for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td style="white-space:normal">%s</td>'%x for x in q)+'</tr>' for q in rows)+'</tbody></table></div>'
def before(mark,new):
    global o
    assert o.count(mark)==1,(o.count(mark),mark[:50]);o=o.replace(mark,new+mark)
def sec(mark,new):
    global o
    k=o.index('<h2>'+mark);q=o.rindex('<section',0,k);o=o[:q]+new+'\n\n'+o[q:]
r(dg('anom'),dg('anom')+'<h3>Left main from the right sinus: dot or eye?</h3><p>Look at the RAO view, on a root shot, an LV gram or a coronary injection. A vessel seen end-on is a dot. A left main and circumflex that loop together make an eye.</p>'+dg('eye')
 +'<p><strong>What to do.</strong> Confirm the course on CT. Surgery is recommended for an artery from the wrong sinus that causes symptoms or proven ischaemia. In an adult without symptoms it is reasonable for a left coronary with high-risk anatomy, and for the rest either observation or surgery may be reasonable (<a href="https://www.jacc.org/doi/10.1016/j.jacc.2025.09.006">ACC/AHA adult congenital guideline 2025</a>).</p><p class="note">Abnormal origins: <a href="https://www.jacc.org/doi/10.1016/j.jacc.2025.09.006">ACC/AHA adult congenital guideline 2025</a> and the same handbook. Dot and eye signs: '+KERN+', chapter 4, after Serota and colleagues.</p>')
before('<h3>Turn the C-arm yourself</h3>','<h3>The box of four</h3>'+dg('box4')+'<p><strong>Follow the pan.</strong> A good run moves with the dye. On a left coronary run it should end over the RCA territory, and on an RCA run over the LAD, long enough to show late collaterals. If the run stops early, you cannot say a blocked vessel has no collaterals.</p>')
sec('Diameter stenosis','<section>\n  <span class="eyebrow">Before the picture</span>\n  <h2>The pressure at the catheter tip</h2>\n  <p>Ask what the pressure did when the catheter engaged. It can show an ostial lesion that the pictures hide.</p>'+dg('press')
 +'<ul><li><b>Damping at the left main</b>: treat it as an ostial stenosis until shown otherwise. Another cause is a catheter sitting deep in the LAD.</li><li><b>No reflux of dye into the root</b> on injection also points to an ostial left main lesion.</li><li><b>A smooth narrowing at the tip</b> may be spasm. It should be looked at again after GTN with the catheter moved.</li></ul>'
 +'<h3>The tight left main</h3><p>Expect a short study: often two views, LAO cranial and RAO caudal, and sometimes no LV gram. That is good practice, not a poor film. Check that the distal targets can be seen well enough to graft, and ask for echo to give LV function and valves.</p>'+dg('lmperf')
 +'<p>The same sum applies during transfer and at induction of anaesthesia, so protect the diastolic pressure.</p><p class="note">'+KERN+', chapter 4. The figure uses its worked example.</p>\n</section>')
sec('TIMI flow, blush','<section>\n  <span class="eyebrow">Grading · significance</span>\n  <h2>Does the narrowing matter?</h2>\n  <p>Two experienced readers can differ by 20% on the same stenosis. The eye cannot say whether an intermediate lesion limits flow, so measure it. ESC counts 40 to 90% as intermediate, or 40 to 70% in the left main.</p>'+dg('ffr')
 +T(['Test','What it measures','Significant if'],[['FFR','Pressure beyond the lesion divided by aortic pressure, at full flow after adenosine','0.80 or less'],['iFR','The same ratio at rest, in part of diastole. No adenosine','0.89 or less'],['QFR','A flow ratio worked out from two angiogram views. No wire','0.80 or less'],['IVUS, left main','Smallest lumen area','Below 6 mm². Treatment can be safely deferred at 6 mm² or more']])
 +'<p><strong>What ESC 2024 advises.</strong> Outside the left main, test intermediate lesions before treating them (class I). In the left main, pressure wire or IVUS should be considered (IIa). Do not wire every vessel as a routine (III).</p><ul><li><b>FFR falls with the muscle supplied.</b> The same 60% lesion matters more in a proximal LAD than in a small marginal.</li><li><b>IVUS shows anatomy, not flow.</b> It is most useful where the angiogram is weakest: ostial, short or diffusely diseased left main.</li><li><b>Before CABG the evidence is mixed.</b> Arterial grafts to vessels with FFR below 0.78 had 97% patency at six months in one study. In the GRAFFITI trial, FFR guidance meant fewer grafts but the same patency at one year.</li></ul>'
 +'<p class="note">The 2011 book uses 0.75 to 0.80 for FFR; 0.80 is the current cut-off. Sources: <a href="https://doi.org/10.1093/eurheartj/ehae177">ESC chronic coronary syndromes 2024</a>, <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC8206001">left main IVUS, FFR and iFR</a>, <a href="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8609503/">imaging to guide CABG</a>, <a href="https://eurointervention.pcronline.com/article/graft-patency-after-ffr-guided-versus-angiography-guided-coronary-artery-bypass-grafting-the-graffiti-trial">GRAFFITI</a>.</p>\n</section>')
after('Corrected TIMI frame count','<h3>Frame count by artery</h3>'+T(['Artery','Stop when dye enters','Normal at 30 frames/s','At 15 frames/s'],[['LAD','The fork at its far end','36, or 21 after dividing by 1.7','18, or 11 corrected'],['Circumflex','The last fork on the longest branch','22','11'],['RCA','The first posterolateral branch','20','10']])+'<p class="note">Start at the first frame where dye fills the full width of the origin and is moving forward. Most labs now record at 15 frames/s or fewer, so check before you compare. '+KERN+', chapter 4.</p>')
sec('What the operation','<section>\n  <span class="eyebrow">The other injections</span>\n  <h2>The LV gram and the root shot</h2>\n  <h3>Which wall is which</h3>'+dg('lvg')+'<h3>How a wall moves</h3>'+dg('wm')
 +'<p>Ignore ectopic beats and the beat after one. A wall that does not move in the territory of a tight artery may still be alive, so ask about viability before you call it scar.</p><h3>Mitral regurgitation, RAO</h3>'+dg('mrg')+'<h3>Aortic regurgitation, root shot</h3>'+dg('arg')
 +'<ul><li><b>False mitral regurgitation</b>: a run of ectopics, or a catheter caught in the mitral apparatus.</li><li><b>Judge aortic regurgitation in RAO.</b> LAO tends to overestimate it.</li><li><b>Echo decides the grade.</b> These grades are a cross-check. If the two disagree, sort it out before theatre.</li></ul><p class="note">'+KERN+', chapter 4.</p>\n</section>')
before('  <h3>How hard is this occlusion to open?</h3>','  <h3>Where each graft starts</h3>'+dg('gview')+'<h3>Which view shows which graft</h3>'+T(['Graft to','Views'],[['RCA or PDA','LAO cranial, RAO, AP cranial'],['LAD, vein or LIMA','Lateral for the join, then RAO cranial, LAO cranial and AP'],['Diagonal','LAO cranial, RAO cranial'],['Circumflex or marginal','LAO caudal, RAO caudal']])+'<p>See the aortic end, the body, the far join and the run-off for every graft. A blocked graft should be shown as a stump: a graft nobody found is not proven blocked.</p><p class="note">'+KERN+', chapters 2 and 4.</p>')
r('<h2>Where readings go wrong</h2>'+dg('pit'),'<h2>Where readings go wrong</h2>'+dg('pit')+'<h3>A missing vessel is not always a blocked one</h3>'+dg('miss'))

# current guidelines, December 2026
def after2(mark,new):
    global o
    assert o.count(mark)==1,(o.count(mark),mark[:60]);o=o.replace(mark,mark+new)
A=lambda u,t:'<a href="%s">%s</a>'%(u,t)
r('<h2>What changed in 2025 and 2026</h2>','<h2>What the guidelines say now</h2><h3>Changed in 2025 and 2026</h3>')
_m='CABG should be the first choice (IIa, <a href="https://doi.org/10.1093/eurheartj/ehag100">ESC heart failure guideline 2026</a>). ESC 2024 makes CABG over medical therapy class I.</li></ul>'
after2(_m,'<h3>Doing the angiogram</h3>'
 +'<ul><li><b>Access:</b> radial first (class I, ESC 2024; also preferred for PCI in ACS, ACC/AHA 2025).</li>'
 +'<li><b>Intermediate lesion:</b> FFR, iFR or QFR before treating it (class I). In the left main, FFR, iFR or IVUS should be considered (IIa).</li>'
 +'<li><b>Complex PCI:</b> guide it with IVUS or OCT (class I). That includes left main, true bifurcations and long lesions. Two 2026 trials found no benefit from routine IVUS (<a href="#inside">see both sides</a>).</li>'
 +'<li><b>Nothing obstructive, but symptoms persist:</b> test coronary function in the lab, for spasm and small vessel disease (class I).</li>'
 +'<li><b>eGFR below 30:</b> low or iso-osmolar contrast and as little of it as possible (class I). IV fluid around the test may be considered (IIb). Above 30, drinking fluids did as well as IV fluid in trials. Kidney disease is not a reason to withhold a needed angiogram.</li></ul>'
 +'<h3>Before heart surgery and other operations</h3>'
 +'<ul><li><b>Valve surgery:</b> CT coronary angiography if the likelihood of disease is 50% or less (class I). Above that, an invasive angiogram (class I).</li>'
 +'<li><b>Grafting at valve surgery:</b> recommended for stenosis of 70% or more (class I); 50% or more can be considered for the left main. For 50 to 70% elsewhere it should be considered (IIa).</li>'
 +'<li><b>Severe aortic stenosis:</b> read FFR with caution, because the valve changes coronary flow.</li>'
 +'<li><b>Before TAVI:</b> PCI should be considered for 90% or tighter in a vessel of at least 2.5 mm (IIa). From 70% in a proximal main vessel it may be considered (IIb).</li>'
 +'<li><b>Heart failure:</b> invasive angiography is recommended with angina and a high probability of disease, if revascularisation is an option (class I).</li>'
 +'<li><b>Non-cardiac surgery:</b> routine revascularisation beforehand is not recommended. For a significant left main stenosis, treating it first and delaying the operation is reasonable (2a).</li></ul>'
 +'<h3>Which guideline is current</h3>'
 +T(['Topic','Latest found','Status'],[
  [A('https://doi.org/10.1093/eurheartj/ehae177','ESC chronic coronary syndromes'),'2024','Current. The main source for how to do an angiogram'],
  [A('https://www.ahajournals.org/doi/10.1161/CIR.0000000000001309','ACC/AHA acute coronary syndromes'),'2025','Current'],
  ['ESC acute coronary syndromes','2023','No newer ESC version found'],
  [A('https://doi.org/10.1093/eurheartj/ehaf194','ESC/EACTS valve disease'),'2025','Current. Replaces 2021'],
  [A('https://doi.org/10.1093/eurheartj/ehag100','ESC heart failure'),'2026','Current'],
  [A('https://doi.org/10.1093/eurheartj/ehag098','ESC heart and kidney disease'),'2026','New. Covers contrast'],
  [A('https://www.ahajournals.org/doi/10.1161/CIR.0000000000001472','AHA/ACC non-cardiac surgery'),'2026','Current'],
  ['ESC/EACTS revascularisation','2018','Old. ESC 2024 now covers stable disease'],
  ['ACC/AHA/SCAI revascularisation','2021','Current in the US. Surgical societies disputed its CABG advice'],
  [A('https://www.nice.org.uk/guidance/ng185','NICE acute coronary syndromes, NG185'),'2020','Reviewed by NICE in July 2026'],
  [A('https://www.acc.org/guidelines/guidelines-and-clinical-documents-in-progress','ACC revascularisation appropriate use criteria'),'Due late 2026','Not found yet on 29 December 2026']])
 +'<p class="note">Searched on 29 December 2026. These are short pointers, not the full recommendations. The ACC/AHA entries were checked against summaries and extracts, and the rest against parts of the guideline text. Check the guideline itself before you act on it.</p>')
# contents row with anchors
names=[('What each angle','views','Views'),('Seven passes','passes','Seven passes'),('The pressure at','pressure','Tip pressure'),('Diameter stenosis','stenosis','Stenosis'),('Does the narrowing','significance','FFR, IVUS'),('TIMI flow, blush','flow','Flow'),('Medina class','medina','Bifurcations'),('Finding the culprit','culprit','Culprit'),('SYNTAX, and what','syntax','SYNTAX'),('The summary, in','summary','Report'),('The LV gram','lvgram','LV gram, root shot'),('What the operation','grafts','Grafts'),('Reading grafts','postcabg','After CABG, CTO'),('Where readings go','pitfalls','Pitfalls'),('What the guidelines','updates','Guidelines')]
for t,i,_ in names:
    k=o.index('<h2>'+t);q=o.rindex('<section>',0,k);o=o[:q]+'<section id="%s">'%i+o[q+9:]
r('<div id="method" hidden>','<div id="method" hidden><nav class="toc" aria-label="Sections">'+''.join('<a href="#%s">%s</a>'%(i,n) for _,i,n in names)+'</nav>')
r("$('map').innerHTML=$('tree')",open('diagrams.js').read().replace("document.querySelectorAll('[data-d]').forEach(",open('diag3.js').read()+open('diag4.js').read()+open('diag5.js').read()+open('diag6.js').read()+open('anat.js').read()+open('lab.js').read()+"document.querySelectorAll('[data-d]').forEach(",1)+"$('map').innerHTML=$('tree')")
a=o.index('<section>\n  <span class="eyebrow">Orientation');z=o.index('</section>',a)+10;an=o[a:z];o=o[:a]+o[z:]
an=an.replace('<h2>The tree, with the segment numbers everyone uses</h2>','<h2>Coronary anatomy</h2>').replace('  <span class="eyebrow">Orientation</span>\n','')
r('<div id="method" hidden>','<div id="anatomy" hidden>'+an+'<p><a class="b" style="text-decoration:none;display:inline-flex;align-items:center" href="#method">Next: how to read a film</a></p></div><div id="method" hidden>')
r('</div>\n</main>','<p><a class="b" style="text-decoration:none;display:inline-flex;align-items:center" href="#workbench">Next: upload one</a></p></div>\n</main>')
# ---- the Advanced page (advanced.py, diag3.js) ----
import advanced
AV=[('trouble','When PCI goes wrong'),('inside','IVUS and OCT'),('ct','CT'),('anoca','Clear arteries'),('unusual','Unusual arteries'),('redo','Redo'),('evidence','Trials')]
av=advanced.page(dg,T,A);r('</div>\n</main>','</div>\n<div id="advanced" hidden><nav class="toc" aria-label="Sections">'+''.join('<a href="#%s">%s</a>'%x for x in AV)+'</nav>\n\n'+'\n\n'.join(av)+'</div>\n</main>')
o=o.replace(':is(#method,#anatomy)',':is(#method,#anatomy,#advanced)')
# ---- ECG and territory, on the Anatomy page (diag4.js) ----
i=o.index('</section>',o.index('<div id="anatomy"'))+len('</section>')
TERR='<section id="territory">\n<span class="eyebrow">ECG and territory</span>\n<h2>Which leads, which wall, which artery</h2>\n<p>Tap an artery to see what is lost and what the ECG shows. Or work backwards from the leads.</p>'+dg('terr')+'<h3>Where the leads look from</h3>'+dg('leadseye')+'<h3>On one page</h3>'+T(['Leads up','Wall','Mirror change','Usual artery'],[
 ['V1 to V4','Front wall and septum','II, III, aVF down if the block is before the diagonal','LAD'],['I, aVL','High side wall','III, aVF','Diagonal, marginal, proximal LAD'],['V5, V6','Low side wall, apex','Often none','Far LAD or circumflex'],['II, III, aVF','Inferior wall','aVL, I','RCA in about 4 of 5, or circumflex'],['V7 to V9','Back of the side wall','V1 to V3 down','Circumflex'],['V3R, V4R','Right ventricle','None','RCA, before the RV branch']])\
+'<h3>More than muscle</h3>'+T(['Structure','Fed by','So watch for'],[['Sinus node','RCA in 68%, circumflex in 22%','Slow rhythm in inferior infarcts'],['AV node','RCA alone in 82%, left coronary alone in 15%','Block in inferior infarcts. Usually narrow QRS, and it usually recovers'],['Right bundle and front fascicle','LAD septals','Block in anterior infarcts. Wide QRS, a large infarct and a poor outlook'],['Anterolateral papillary muscle','LAD and circumflex','Rarely ruptures'],['Posteromedial papillary muscle','One artery: RCA, or circumflex if left dominant','Rupture after an inferior infarct'],['Septum','LAD in front and at the apex, PDA behind','Rupture near the apex in anterior infarcts, near the base in inferior ones']])\
+dg('cond')+'<h3>When the map misleads</h3><ul><li><b>Dominance:</b> the inferior wall belongs to whichever artery gives the PDA.</li><li><b>Segments 12 and 16</b> on the side wall swap between LAD and circumflex. In one MRI study, 68% of defects in segment 12 and 58% in segment 16 traced to the LAD, not the circumflex.</li><li><b>A long LAD</b> wraps the apex and lifts the inferior leads too.</li><li><b>Collaterals and old grafts:</b> a block in one artery can injure the wall of another. After CABG, think in grafts, not only native arteries.</li><li><b>Old infarct, bundle branch block, pacing and LVH</b> make the leads unreliable for location.</li></ul>'\
+'<p class="note">Sources: '+A('https://pmc.ncbi.nlm.nih.gov/articles/PMC6931954','LAD level from the ECG')+'; '+A('https://pmc.ncbi.nlm.nih.gov/articles/PMC6932424','ECG against cardiac MRI by segment')+' (its lead map comes from a small study); '+A('https://pmc.ncbi.nlm.nih.gov/articles/PMC5841878/table/JEW038TB3','segments reassigned on MRI')+'; '+A('https://www.doi.org/10.1378/chest.122.1.134','RCA or circumflex, Chest 2002')+'; '+A('https://pmc.ncbi.nlm.nih.gov/articles/PMC4743947','sinus node artery')+'; '+A('https://www.pubmed.gov/37245092/','AV node artery')+'. Marginal and left-dominant patterns, complications and graft targets are standard teaching. The segment shading is a guide, not a measurement.</p>\n</section>'
o=o[:i]+TERR+o[i:]
r('<div id="anatomy" hidden><section>','<div id="anatomy" hidden><nav class="toc" aria-label="Sections"><a href="#segments">Segments</a><a href="#territory">ECG and territory</a></nav><section id="segments">')
r('  <h3>Match the ECG</h3>\n','  <h3>Match the ECG</h3>\n  <p><a href="#territory">Tap an artery to see its wall and leads</a>.</p>\n')
# ---- charts (diag5.js) ----
def put(sid,mark,name,after=True):
    global o
    i=o.index('<section id="%s">'%sid);j=o.index(mark,i);assert j<o.index('</section>',i),(sid,mark)
    if after:j+=len(mark)
    o=o[:j]+dg(name)+o[j:]
def head(sid,name):
    global o
    i=o.index('<section id="%s">'%sid);j=o.index('</h2>',i)+5
    if o[j:].lstrip().startswith('<p>'):j=o.index('</p>',j)+4
    o=o[:j]+dg(name)+o[j:]
head('passes','passmap');head('summary','report');head('updates','thr');head('redo','redoflow');head('grafts','patency')
put('syntax','<h3>Stable disease: ESC 2024 classes</h3>','heat');put('evidence','<div class="dg" data-d="lm10"></div>','ptr');put('inside','<h3>Does it change outcomes?</h3>','imgtr');put('trouble','<h3>Perforation: the Ellis grades</h3><div class="dg" data-d="ellis"></div>','ellisbar');put('anoca','<h3>MINOCA</h3>','minoca')
i=o.index('<section id="grafts">');o=o[:i]+open('refer.html').read()+o[i:];r('<a href="#grafts">Grafts</a>','<a href="#refer">Referral</a><a href="#grafts">Grafts</a>')
i=o.index('<h3>The nine working views</h3>');i=o.index('data-d="views"></div>',i)+len('data-d="views"></div>');o=o[:i]+'<h3>The same views on film</h3>'+dg('fviews')+'<p class="note">Computer drawn from one 3D heart. The spine and catheter are in the picture on purpose: they tell you the angle.</p>'+o[i:]
i=o.index('data-d="dom"></div>')+len('data-d="dom"></div>');o=o[:i]+dg('fdom')+o[i:]
put('pitfalls','<div class="dg" data-d="pit"></div>','fpit');put('culprit','<div class="dg" data-d="occl"></div>','focc');put('postcabg','<h3>Which view shows which graft</h3>','fgr')
put('grafts','<h3>Why moderate lesions make poor graft targets</h3>','x_');o=o.replace('<h3>Why moderate lesions make poor graft targets</h3>'+dg('x_'),'<h3>Ways to lay out the grafts</h3>'+dg('glay')+'<h3>Why moderate lesions make poor graft targets</h3>')
# ---- links to the matching ST4 notes (st4-src/angiolinks.py holds the links back) and to the viva cases ----
N='https://tm2525.github.io/Claude-apps/st4/#';R='c5/c5--reading-a-coronary-angiogram-part-'
P1,P2,P3,P4=(R+'1-which-view-which-vessel','Angiogram part 1: views'),(R+'2-the-right-coronary-dominance-gradi','Angiogram part 2: dominance and grading'),(R+'3-flow-collaterals-and-grafts','Angiogram part 3: flow and grafts'),(R+'4-the-surgeon-s-read-physiology-and-',"Angiogram part 4: the surgeon's read")
for sid,ls in {'views':[P1],'passes':[('k27/k27--coronary-angiogram-what-to-look-for-in-two-minutes','What to look for in two minutes')],'pressure':[('fc1/fc1--11-pressure-wire-pitfalls','Pressure wire pitfalls')],
 'stenosis':[P2],'significance':[P4,('fc1/fc1--8-ffr-thresholds-and-recommendations','FFR thresholds')],'flow':[P3],'medina':[P2],
 'culprit':[('c5/c5--esc-2023-acute-coronary-syndromes-guideline-cabg-and-mechanical-compli','ESC 2023 ACS: CABG and mechanical complications')],'syntax':[('fc1/fc1--5-syntax-score','SYNTAX score')],
 'grafts':[P4],'postcabg':[P3,('c17/c17--perioperative-myocardial-infarction-after-cardiac-surgery-causes-diagn','Infarction after cardiac surgery')],
 'updates':[('c5/c5--esc-2024-chronic-coronary-syndromes-revascularisation-part-3-recommend','ESC 2024 revascularisation'),('c10/c10--2025-esc-eacts-vhd-guidelines-coronary-disease-af-and-associated-condi','Valve guideline 2025: coronary disease')],
 'inside':[('fc1/fc1--14-intracoronary-imaging-ivus-and-oct','IVUS and OCT')],'trouble':[('fc1/fc1--6-complications','Cath lab complications')],'anoca':[('c5/c5--esc-2024-chronic-coronary-syndromes-angina-ischaemia-with-non-obstruct','ANOCA and INOCA')],
 'unusual':[('g3/g3--american-achd-guideline-2025-coronary-anomalies-coronary-fistula-and-v','Coronary anomalies and fistula'),('c5/c5--esc-2024-guideline-subclavian-artery-stenosis-and-the-internal-mammary','Subclavian stenosis and the LIMA'),('g12/g12--kawasaki-disease-coronary-bypass-in-children','Kawasaki CABG')],
 'redo':[('c11/c11--viva-case-redo-coronary-artery-bypass-tsra-clinical-scenarios-ch-37','Viva: redo CABG'),('c11/c11--myocardial-protection-with-patent-grafts','Protection with patent grafts')],
 'evidence':[('c5/c5--coronary-surgery-evidence-2025-to-2026-newton-cabg-favor-iv-qvas-two-s','Coronary surgery evidence 2025 to 2026')]}.items():
    i=o.index('<section id="%s">'%sid);j=o.index('</section>',i)
    o=o[:j]+'<p class="note stn">ST4 notes: '+' · '.join('<a href="%s%s" target="_blank" rel="noopener">%s</a>'%(N,u,t) for u,t in ls)+'</p>\n'+o[j:]
r('<p><a class="b" style="text-decoration:none;display:inline-flex;align-items:center" href="#method">Next: how to read a film</a></p>','<p class="note stn">ST4 notes: <a href="'+N+'fc1/fc1--2-coronary-anatomy-and-dominance" target="_blank" rel="noopener">Coronary anatomy and dominance</a> · <a href="'+N+'g12/g12--anomalous-aortic-origin-of-a-coronary-artery-aats-2017-recommendations" target="_blank" rel="noopener">Anomalous coronary origins</a></p><p><a class="b" style="text-decoration:none;display:inline-flex;align-items:center" href="#method">Next: how to read a film</a></p>')
r('href="#workbench">Next: upload one</a></p>','href="#lab">Next: the cath lab</a> <a class="b" style="text-decoration:none;display:inline-flex;align-items:center" href="#workbench">Upload one</a> <a class="b" style="text-decoration:none;display:inline-flex;align-items:center" href="https://tm2525.github.io/Claude-apps/angiocards/#viva" target="_blank" rel="noopener">Practise: viva cases</a></p>')
o=o.replace('/*LAB2*/',open('lab2.js').read().replace('/*TEAM*/',open('team.js').read())).replace('/*PLUS*/',open('plus_all.js').read()).replace('/*THEATRE*/',open('heart3.js').read()+open('theatre.js').read())
i=o.index('<div class="film">',o.index('<section id="segments">'));j=o.index('</div>',o.index('</svg>',i))+6;o=o[:i]+'<div hidden>'+o[i:j]+'</div>'+o[j:]
a=o.index('<p>Before any lesion is described, name the segment.');b=o.index('</p>',a)+4;o=o[:a]+'<div id="atlas"></div><p>Name the segment before you describe the lesion. These SYNTAX numbers are what the report, the Heart Team form and the calculator all use.</p>'+o[b:]
assert not __import__('re').search('prefers-color-scheme|data-theme',o)
open('../claude-copy/angio-reading-system.html','w').write(o); print(len(o))
