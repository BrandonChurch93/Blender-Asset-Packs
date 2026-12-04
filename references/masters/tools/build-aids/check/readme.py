# the facts of README.md (the test writing of 2:16 AM) against the folder, index.json, the measures.json files and my own outline run
import json, os, re, glob
B = '/home/user/workspace/access-test/lead/references/build-aids'; I = json.load(open(B + '/index.json')); WP = I['weapons']; T = open(B + '/README.md').read(); L = T.split('\n'); out = {}; finds = []
def F(wt, what, **k): finds.append(dict(w=wt, what=what, **k)); print('  FINDING', wt, what, json.dumps(k, ensure_ascii=False)[:700])
# 1 folders, files, MB
nf = sum(len(os.listdir(B + '/' + c)) for c in WP); nb = sum(os.path.getsize(B + '/' + c + '/' + f) for c in WP for f in os.listdir(B + '/' + c))
m = re.search(r'(\d+) folders, (\d+) files, (\d+) MB', T); out['folders_files_MB'] = {'readme': m.groups(), 'measured': [len(WP), nf, round(nb / 1e6, 1), round(nb / 2**20, 1)]}
if int(m.group(2)) != nf or int(m.group(3)) not in (round(nb / 1e6), round(nb / 2**20)): F(2, 'folders, files, MB', **out['folders_files_MB'])
d = B + '/not-approved/BD195'; nb2 = sum(os.path.getsize(d + '/' + f) for f in os.listdir(d)); m = re.search(r'(\d+) files, ([\d.]+) MB \(MEASURED\), listed', T)
out['bd195_files_MB'] = {'readme': m.groups(), 'measured': [len(os.listdir(d)), round(nb2 / 1e6, 1), round(nb2 / 2**20, 1)]}
if int(m.group(1)) != len(os.listdir(d)) or float(m.group(2)) not in (round(nb2 / 1e6, 1), round(nb2 / 2**20, 1)): F(2, 'BD195 files, MB', **out['bd195_files_MB'])
# 2 the name table
out['name_table'] = []
for l in L:
    m = re.match(r'\| `([^`]+)` \| (\d+) \|', l)
    if not m: continue
    pat = re.escape(' ' + m.group(1)).replace('WxH', r'\d+x\d+') + '$'; n = sum(1 for c, w in WP.items() if any(re.search(pat, r['file']) for r in w['files']))
    miss = [c for c, w in WP.items() if not any(re.search(pat, r['file']) for r in w['files'])]
    out['name_table'].append({'name': m.group(1), 'readme': int(m.group(2)), 'folders_with_exactly_that_name': n, 'without': miss if len(miss) <= 4 else len(miss)})
    if n != int(m.group(2)): F(1, 'name table: the count is not the count of folders that hold exactly that name', name=m.group(1), readme=int(m.group(2)), measured=n, without=miss if len(miss) <= 4 else len(miss))
named = set()
for c, w in WP.items():
    for r in w['files']:
        hit = False
        for e in out['name_table']:
            if re.search(re.escape(' ' + e['name']).replace('WxH', r'\d+x\d+') + '$', r['file']): hit = True
        if not hit: named.add(re.sub(r'^.*? - \S+ ', '', r['file']) if False else r['file'].split(w['name'] + ' ', 1)[1])
out['file_endings_in_no_row_of_the_name_table'] = sorted(named)
# 3 the hi-res table
out['hires_table'] = {}
for l in L:
    m = re.match(r'\| (\w+) [SBT]\d .*? \| (\d+x\d+) \| ([\d.]+) / ([\d.]+) / ([\d.]+) \| (.*?) \| ([\d.]+) \| x([\d.]+) \(x([\d.]+)\) \| ([\d.]+) % \| (.*?) \|$', l)
    if not m: continue
    c = m.group(1); j = json.load(open(glob.glob(B + '/' + c + '/*measures.json')[0])); r = j['reduced_vs_approved']; bad = []
    exp = ['%dx%d' % tuple(j['size']), '%.3f' % r['mean_worst'], '%.2f' % r['p999_worst'], '%.1f' % r['max_worst'], None, '%.4f' % j['outline']['iou'], '%.2f' % j['gain']['laplacian_ratio'], '%.2f' % j['gain']['laplacian_ratio_over_control'], '%.1f' % (j['enlarged_only_share'] * 100)]
    for i, (a, b) in enumerate(zip(m.groups()[1:10], exp)):
        if b is not None and a != b: bad.append((i, a, b))
    lockw = m.group(6); want = 'pass' if j['lock']['pass'] else 'FAIL'
    if not lockw.startswith(want): bad.append(('lock', lockw, want))
    if not j['lock']['pass']:
        mm = re.search(r'\((\d+) px(?:: (\d+) in the mended box, (\d+) outside it)?\)', lockw)
        if not mm or int(mm.group(1)) != r['px_over_largest_limit']: bad.append(('px over', lockw, r['px_over_largest_limit']))
        if mm and mm.group(2):
            la = j['edge_mend']['lock_after']
            if [int(mm.group(2)), int(mm.group(3))] != [la['inside_the_box']['px_over_12'], la['outside_the_box']['px_over_12']]: bad.append(('in / outside the box', lockw, la['inside_the_box']['px_over_12'], la['outside_the_box']['px_over_12']))
        if [k for k in ('size_ok', 'corner_ok', 'mean_ok', 'p999_ok', 'iou_ok', 'outside_ok', 'not_bitten_ok') if not j['lock'][k]]: bad.append(('fails more than largest', lockw))
    sl = glob.glob(B + '/' + c + '/*second look.md'); v = open(sl[0]).readline().strip().replace('VERDICT: ', '') if sl else 'Not looked at yet'
    if m.group(11) != v: bad.append(('second look', m.group(11), v))
    out['hires_table'][c] = bad
    if bad: F(2, 'hi-res table differs from measures.json / second look', code=c, bad=bad)
# 4 side table
out['side_table'] = {}
for l in L:
    m = re.match(r'\| (\w+) [SBT]\d .*? \| `(\w+)/` \| (.*?) \| (.*) \| (.*) \|$', l)
    if not m or m.group(1) not in WP: continue
    c = m.group(1); w = WP[c]; bad = []
    if m.group(4).strip() != w['side_view_against_the_front'].strip(): bad.append('gate words differ')
    if m.group(5).strip() != w['do_not_trust_in_the_side_view'].strip(): bad.append('cautions differ')
    vs = [k.replace('_', ' ') for k in w['views'] if k not in ('front', 'back')]
    if [x.split(' (')[0] for x in m.group(3).split(', ')] != vs: bad.append(('views', m.group(3), vs))
    out['side_table'][c] = bad
    if bad: F(2, 'side table differs from index.json', code=c, bad=bad, readme=[m.group(4)[:200], m.group(5)[:200]], index=[w['side_view_against_the_front'][:200], w['do_not_trust_in_the_side_view'][:200]])
# 5 outline sums
o = json.load(open('res_outline.json'))['results']; s = {'views': 0, 'pieces': 0, 'slivers': 0, 'holes': 0}
for c in o:
    for v in o[c].values(): s['views'] += 1; s['pieces'] += v['pieces']; s['slivers'] += v['slivers']; s['holes'] += v['holes']
m = re.search(r'over the (\d+) views of the 17 weapons: (\d+) real pieces and (\d+) slivers[;,] (\d+) holes', T); out['outline_sums'] = {'readme': [int(x) for x in m.groups()], 'measured': [s['views'], s['pieces'], s['slivers'], s['holes']]}
if out['outline_sums']['readme'] != out['outline_sums']['measured']: F(2, 'outline sums', **out['outline_sums'])
# 6 BD195 table
for l in L:
    m = re.match(r'\| ([AB])\. .*\| ([\d.]+) / ([\d.]+) / ([\d.]+) \| (.*?) \| x([\d.]+) \(x([\d.]+)\) \|', l)
    if not m: continue
    ver = I['not_approved']['BD195']['versions'][m.group(1)]; j = json.load(open(d + '/' + ver['measures_hires'])); r = j['reduced_vs_approved']
    exp = ['%.3f' % r['mean_worst'], '%.2f' % r['p999_worst'], '%.1f' % r['max_worst'], None, '%.2f' % j['gain']['laplacian_ratio'], '%.2f' % j['gain']['laplacian_ratio_over_control']]; bad = [(a, b) for a, b in zip(m.groups()[1:], exp) if b is not None and a != b]
    mm = re.search(r'\((\d+) px\)', m.group(5))
    if j['lock']['pass'] or not mm or int(mm.group(1)) != r['px_over_largest_limit']: bad.append(('lock', m.group(5), j['lock']['pass'], r['px_over_largest_limit']))
    out['bd195_table_' + m.group(1)] = bad
    if bad: F(2, 'BD195 table differs from its measures.json', version=m.group(1), bad=bad)
print(json.dumps(out, ensure_ascii=False, indent=0)[:5000]); json.dump({'results': out, 'findings': finds}, open('res_readme.json', 'w'), indent=1, ensure_ascii=False); print(len(finds), 'findings')
