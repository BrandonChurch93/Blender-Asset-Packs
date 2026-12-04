"""Set up one weapon: folders, the reference picture, and its three settings files (never overwrites one that exists).
  python3 new_weapon.py CODE
Shared script: only the tools' owner edits it."""
import sys, os, json, subprocess, numpy as np
sys.path.insert(0, '/home/user/workspace/mw/views/tools')
import vcommon
V = vcommon.V; code = sys.argv[1]; name = vcommon.name_of(code)
for s in ('takes', 'work', 'out'): os.makedirs(V + code + '/' + s, exist_ok=True)
os.makedirs(V + 'landmarks', exist_ok=True); os.makedirs(V + 'prompts', exist_ok=True)
subprocess.check_call([sys.executable, V + 'tools/make_refs.py', code])
p = V + 'landmarks/%s.json' % code
if not os.path.exists(p):
    json.dump({"name": name, "side": "top_t1" if vcommon.landscape(code) else "side_t1", "direction": "right", "landmarks": [{"name": "TOP PART top", "kind": "top"}, {"name": "BOTTOM PART bottom", "kind": "bottom"}]}, open(p, 'w'), indent=1)
    print('made', p)
if not os.path.exists(V + 'prompts/%s.json' % code):
    subprocess.check_call([sys.executable, V + 'tools/prompts.py', code])
    if vcommon.landscape(code):
        q = V + 'prompts/%s.json' % code; S = json.load(open(q)); S['own_top'] = ''; json.dump(S, open(q, 'w'), indent=1); subprocess.check_call([sys.executable, V + 'tools/prompts.py', code])
p = V + code + '/findings.md'
if not os.path.exists(p):
    open(p, 'w').write(open(V + 'tools/findings_template.md').read()); print('made', p)
_, m, f = vcommon.front(code); r = np.where(m.any(1))[0]; c = np.where(m.any(0))[0]
print('%s %s | front %s | weapon rows %d-%d (height %d px), cols %d-%d%s' % (code, name, f, r[0], r[-1], r[-1] - r[0] + 1, c[0], c[-1], ' | LYING weapon: worked on turned a quarter turn clockwise' if vcommon.landscape(code) else ''))
