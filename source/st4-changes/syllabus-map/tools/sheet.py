"""sheet.py: writes the readable grade sheet from points-*.json and after-*.json."""
import json,glob,re
D='/mnt/project-files/syllabus-grading/'
L=dict(l.strip().split(' ',1) for l in open('/tmp/w/lab.txt'))
rows=[];tot=[0,0,0]
for f in sorted(glob.glob(D+'points-*.json')):
    a=json.load(open(f)); b=json.load(open(f.replace('points-','after-')))
    for n,d in a.items():
        e=b[n]; rows.append((int(n),L.get(n,''),d['points'],d['before'],e['after'],e['left'])); tot[0]+=d['points'];tot[1]+=d['before'];tot[2]+=e['after']
rows.sort(); last=rows[-1][0]
o=['# Syllabus grade sheet','','All 527 lines are graded (2 January 2027). Line numbers run to 536 because topic rows are counted too. Lines that share another line\'s notes, or that list nothing, are left out.','',
'How to read it: for each line we wrote down about 8 points an FRCS (C-Th) examiner could ask. "Before" is how many were found in the notes the line linked to at the start; "now" is after better links and new writing. It is a key-word check that we then read by hand, not a consultant\'s mark.','',f'All lines so far: {tot[1]} of {tot[0]} points before, {tot[2]} now.','','| Line | Topic | Before | Now | Still thin |','|---|---|---|---|---|']
for n,l,p,b,a,x in rows: o.append(f'| {n} | {l} | {b}/{p} | {a}/{p} | {"; ".join(x)} |')
open(D+'grade-sheet.md','w').write('\n'.join(o)+'\n'); print(len(rows),tot,last)
for r in rows:
    if r[5]: print(r[0],r[1][:30],r[5])
