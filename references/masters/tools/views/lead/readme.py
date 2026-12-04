#!/usr/bin/env python3
"""Lead: rewrite 'Where it stands' in the views README from lead/status.json."""
import json, re, subprocess, os
V='/home/user/workspace/mw/views'; R='/home/user/workspace/wap2/references/masters/views'
ORDER=['SW184','SW190','SW218','SW127','SW187','SW216','BD191','BD197','BD201','BD77','BD140','TR251','TR287','TR284','TR157','TR94','TR54']
NAMES={'SW184':'S1 Archangel scythe','SW190':'S2 Armillary staff','SW218':'S3 Triple heart flail','SW127':'S4 Prism scimitar (recut blade A)','SW187':"S6 Seraph's oath long sword",'SW216':'S7 Rose in bloom great axe','BD191':'B2 Pride of lions hammer','BD197':'B3 Cathedral bell flail','BD201':"B4 Lion's fanfare hand cannon",'BD77':'B5 Harp great bow','BD140':'B6 Treble-clef great sword','TR251':'T1 Harvest moon sabre','TR287':'T2 Carousel charger war axe','TR284':'T3 Spring trap great maul','TR157':'T4 Mirror-shard daggers','TR94':"T5 Strongman's great mallet",'TR54':'T6 Masked sabre'}
st=json.load(open(V+'/lead/status.json'))
extra=json.load(open(V+'/lead/extra.json')) if os.path.exists(V+'/lead/extra.json') else {}
now=subprocess.run(['date','+%B %-d, %Y, %-I:%M %p'],env={**os.environ,'TZ':'America/Boise'},capture_output=True,text=True).stdout.strip()
done=[c for c in ORDER if c in st]
rows=['| Weapon | Folder | Measured against the front | What not to trust in it |','|---|---|---|---|']
for c in ORDER:
    if c in st:
        s=st[c]; rows.append(f"| {c} {NAMES[c]} | `{c}/` | {s['gate']} | {s['cautions']} |")
    else:
        rows.append(f"| {c} {NAMES[c]} | not yet | in work | |")
if 'BD195' in st:
    s=st['BD195']; rows.append(f"| BD195 B1 Eclipse staff (NOT APPROVED, shaft not picked) | `BD195/` | {s['gate']} | {s['cautions']} |")
head=[now+' Mountain Time.','',
f"- All {len(done)} approved weapons have their second view here, each in its own folder with the sheet of the three views and the notes: 16 side views and, for BD201, a top view (it lies along the frame). 12 passed the measure against the front; 5 did not and are kept and named (BD201, BD77, BD140, TR284, SW216). The numbers are the worker's, made with `landmarks.py`; the lead looked at every sheet and measured each picture again (size, ground colour, top and bottom rows, nothing floating beside the weapon).",
("- B1 BD195 Eclipse staff is NOT APPROVED (Brandon has not chosen its shaft, version A or B). Its side view was made ahead of the pick, from version B with the shaft band made plain, and is in `BD195/` under that label; it did not pass and tells little (last row of the table). Nothing of BD195 is in `references/approved/`." if 'BD195' in st else "- B1 BD195 Eclipse staff is not approved yet (Brandon has not chosen its shaft) and has no views."),
"- The two-weapon pilot is in `pilot/`, unchanged. SW187 and TR287 were made again in the final format without new picture calls."]
head+=extra.get('lines',[])
body='\n'.join(head)+'\n\n'+'\n'.join(rows)+'\n\n'
p=R+'/README.md'; s=open(p).read()
a=s.index('## Where it stands'); b=s.index('## What the pilot found')
s=s[:a]+'## Where it stands\n\n'+body+s[b:]
open(p,'w').write(s); print('README: ',len(done),'of 17,',now)
