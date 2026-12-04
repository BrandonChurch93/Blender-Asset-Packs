#!/usr/bin/env python3
"""Lead: copy the outline numbers (profiles/out) and the outline curves (outlines/out) of the named weapons into the repo clone.
  python3 publish_aids.py [--profiles | --outlines] all | CODE [CODE ...]     (no commit; the lead commits)
Publish a source only when its worker has reported it done."""
import sys, os, glob, shutil, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import leadlib
V, R = leadlib.V, leadlib.R
KIND = re.compile(r' landmarks\.json$| outline by (row|column)[^/]*\.(csv|jpg)$| outline for Blender\.svg$| outline polygons\.json$| outline curves? [^/]*\.jpg$')
codes = sys.argv[1:]
SUBS = ('profiles', 'outlines')
if codes and codes[0] in ('--profiles', '--outlines'): SUBS = (codes[0][2:],); codes = codes[1:]
if codes == ['all']: codes = sorted(json.load(open(V + '/lead/status.json')))
for c in codes:
    dst = f'{R}/{c}'; os.makedirs(dst, exist_ok=True); n = 0
    for sub in SUBS:
        src = f'{V}/{sub}/out/{c}'
        if not os.path.isdir(src): continue
        if os.path.exists(src + '/STOPPED.txt'): print(c, sub, 'STOPPED: not copied'); continue
        files = [f for f in sorted(glob.glob(src + '/*')) if os.path.basename(f).startswith('Fantasy RPG Weapon Pack 2 - ' + c + ' ')]
        if not files: continue
        # replace older files of this source's kinds only
        mine = (' landmarks.json', ' outline by ') if sub == 'profiles' else (' outline for Blender', ' outline polygons', ' outline curve')
        for old in glob.glob(dst + '/*'):
            b = os.path.basename(old)
            if KIND.search(b) and any(m in b for m in mine): os.remove(old)
        for f in files:
            b = os.path.basename(f)
            if not KIND.search(b): print('  SKIP odd name', b); continue
            shutil.copy2(f, dst + '/' + b); n += 1
    print(c, n, 'files')
