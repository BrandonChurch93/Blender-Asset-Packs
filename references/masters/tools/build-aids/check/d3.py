# job D part e: old single-precision means still standing in words. Reads only.
import json, glob, re
B = '/home/user/workspace/access-test/lead/references/build-aids'
MT = json.load(open('/home/user/workspace/mw/hires/means_test.json')); readme = open(B + '/README.md').read(); index = open(B + '/index.json').read(); out = []
def files(c):
    d = B + '/not-approved/BD195/' if c.startswith('BD195') else B + '/%s/' % c
    fs = [f for f in glob.glob(d + '*') if f.endswith(('.md', '.json')) and 'outline polygons' not in f and 'landmarks' not in f]
    if c.startswith('BD195'): fs = [f for f in fs if ('as picked' in f) == (c == 'BD195A') or ('as picked' not in f and 'invented' not in f)]
    return fs
def r3(v): return '%.3f' % (int(v * 1000 + 0.5) / 1000)
for x in MT:
    c = x['code']; pairs = [('whole', x['mean_in_measures_before'], x['mean_double'])]
    for k, v in x.items():
        if isinstance(v, list) and len(v) == 2 and k != 'moved': pairs.append((k, v[0], v[1]))
    for name, old, new in pairs:
        if old == new: continue
        olds = {('%.4f' % old)}; 
        if r3(old) != r3(new): olds.add(r3(old))
        if ('%.2f' % old) != ('%.2f' % new): olds.add('%.2f' % old)
        for o in olds:
            pat = re.compile(r'(?<![\d.])' + re.escape(o) + r'(?!\d)')
            for f in files(c):
                t = open(f).read()
                for m in pat.finditer(t):
                    out.append([c, name, 'old ' + o, 'new %s' % new, f.split(' - ')[-1][:40], t[max(0, m.start() - 110):m.end() + 60].replace('\n', ' ')])
    print(c, [(n, o, w) for n, o, w in pairs if o != w])
print(len(out), 'places where an old value stands in the weapon\'s own text files')
seen = set()
for o in out:
    key = (o[0], o[2], o[4], o[5][:80])
    if key in seen: continue
    seen.add(key); print(' ', o[0], o[1], o[2], o[3], '|', o[4], '|', o[5][:230])
json.dump(out, open('res_d3.json', 'w'), indent=1)
# README table rows against measures.json to 3 decimals is done by readme.py. Old 4-decimal values anywhere in README / index:
for v in ('0.1315', '0.1295', '0.1463', '0.1275', '0.1187', '0.1248', '0.1222', '0.1225', '0.1221', '0.1278', '0.118 ', '0.1227', '0.1218'):
    print(v, 'README', len(re.findall(re.escape(v), readme)), 'index', len(re.findall(re.escape(v), index)))
