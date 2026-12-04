#!/usr/bin/env python3
"""Lead: copy one weapon's finished views into the main repo clone and record its line.
usage: publish.py CODE "gate line" "cautions line"   (no commit; the lead commits)"""
import sys, os, glob, shutil, json, subprocess, re
code, gate, caut = sys.argv[1], sys.argv[2], sys.argv[3]
V='/home/user/workspace/mw/views'; R='/home/user/workspace/wap2/references/masters/views'
src=f'{V}/{code}/out'; dst=f'{R}/{code}'
files=sorted(glob.glob(src+'/*'))
assert files, 'nothing in '+src
os.makedirs(dst, exist_ok=True)
for old in glob.glob(dst+'/*'):
    if os.path.basename(old).startswith('Fantasy RPG Weapon Pack 2 - '+code+' ') and 'rendered resolution' not in old and 'outline mask' not in old:
        os.remove(old)
names=[]
for f in files:
    b=os.path.basename(f)
    if not b.startswith('Fantasy RPG Weapon Pack 2 - '): print('SKIP odd name', b); continue
    shutil.copy2(f, dst+'/'+b); names.append(b)
name=re.sub(r' (side view|top view|strict front view|front, side and back views|front, top and back views|side and back views|top and back views).*$','',names[0].split(' - ',1)[1].split(' ',1)[1].rsplit(' - ',1)[0])
now=subprocess.run(['date','+%B %-d, %-I:%M %p'],env={**os.environ,'TZ':'America/Boise'},capture_output=True,text=True).stdout.strip()
sp=f'{V}/lead/status.json'
st=json.load(open(sp)) if os.path.exists(sp) else {}
st[code]={'name':name,'gate':gate,'cautions':caut,'published':now,'files':names}
json.dump(st,open(sp,'w'),indent=1)
print(code,name,len(names),'files ->',dst); [print('  ',n) for n in names]
