# job D part e: every "mean 0.x" in the notes and second looks of the 19 fronts against measures.json (whole weapon). Reads only.
import json, glob, re
B = '/home/user/workspace/access-test/lead/references/build-aids'; I = json.load(open(B + '/index.json')); out = {}
def rd(v, n): return round(v + 1e-12, n)
for c in list(I['weapons']) + ['BD195A', 'BD195B']:
    d = B + '/not-approved/BD195/' if c.startswith('BD195') else B + '/%s/' % c
    pick = lambda fs: [f for f in fs if not c.startswith('BD195') or ('as picked' in f) == (c == 'BD195A')]
    m = json.load(open(pick(glob.glob(d + '*measures.json'))[0])); new = m['reduced_vs_approved']['mean_worst']; allowed = {new}
    if 'edge_mend' in m:
        for w in ('lock_before', 'lock_after'):
            for p in m['edge_mend'][w].values(): allowed.add(p['mean'])
    r = {}
    for kind, pat in (('notes', '*rendered resolution*notes.md'), ('second look', '*second look.md')):
        t = open(pick(glob.glob(d + pat))[0]).read(); hits = []
        for mm in re.finditer(r'mean(?: difference| abs)?(?: of)? (0\.\d{3,4})(?!\d)', t):
            v = float(mm.group(1)); n = len(mm.group(1)) - 2
            ok = any(abs(rd(a, n) - v) < 1e-9 for a in allowed)
            hits.append((mm.group(1), ok, t[max(0, mm.start() - 70):mm.end() + 30].replace('\n', ' ')))
        r[kind] = hits
    out[c] = r
    print(c, 'measures', new, '| notes:', [(h[0], h[1]) for h in r['notes']], '| second look:', [(h[0], h[1]) for h in r['second look']])
    for k in r:
        for h in r[k]:
            if not h[1]: print('      NOT the value of measures.json:', k, '|', h[2][:200])
json.dump(out, open('res_d4.json', 'w'), indent=1)
