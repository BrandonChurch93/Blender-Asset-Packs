# job D part b1: the means, 99.9th, largest, counts and verdicts in the 19 measures.json against my exact count of job C (res_fcount.json). Reads only.
import json, glob
B = '/home/user/workspace/access-test/lead/references/build-aids'; I = json.load(open(B + '/index.json')); F = json.load(open('res_fcount.json'))
MT = {x['code']: x for x in json.load(open('/home/user/workspace/mw/hires/means_test.json'))}
out = {}; finds = []
def cmp(c, what, theirs, mine, tol=0.0):
    ok = abs(theirs - mine) <= tol + 1e-9
    if not ok: finds.append([c, what, theirs, mine])
    return ok
for c in list(I['weapons']) + ['BD195A', 'BD195B']:
    if c.startswith('BD195'):
        f = [x for x in glob.glob(B + '/not-approved/BD195/*measures.json') if ('as picked' in x) == (c == 'BD195A')]; mine = F['BD195'][c[-1]]['lock']
    else: f = glob.glob(B + '/%s/*measures.json' % c); mine = F[c]['lock']
    assert len(f) == 1; m = json.load(open(f[0])); rv = m['reduced_vs_approved']; lk = m['lock']; w = mine['whole']
    r = dict(mean_measures=rv['mean_worst'], mean_exact=w['mean'], p999_measures=rv['p999_worst'], p999_exact=w['p999'], largest_measures=rv['max_worst'], largest_exact=w['largest'],
             over_measures=rv.get('px_over_largest_limit'), over_exact=w['px_over_12'], at_exactly_12=w['px_at_exactly_12'], lock_pass=lk['pass'],
             flags={k: v for k, v in lk.items() if k.endswith('_ok')}, mean_summed_in=('double precision' in rv.get('mean_summed_in', '')), means_test=MT.get(c, {}).get('mean_double'), means_test_moved=MT.get(c, {}).get('moved'))
    cmp(c, 'mean', rv['mean_worst'], w['mean']); cmp(c, 'p999', rv['p999_worst'], w['p999'], 0.005); cmp(c, 'largest', rv['max_worst'], w['largest'], 0.005)
    if r['over_measures'] is not None and not (w['px_over_12'] <= r['over_measures'] <= w['px_over_12'] + w['px_at_exactly_12']): finds.append([c, 'px over 12', r['over_measures'], w['px_over_12']])
    want = dict(mean_ok=w['mean'] <= 0.3, p999_ok=w['p999'] <= 2.5, max_ok=w['largest'] <= 12.0)
    for k, v in want.items():
        if lk[k] != v: finds.append([c, k, lk[k], v])
    if r['means_test'] is not None and r['means_test'] != rv['mean_worst']: finds.append([c, 'means_test.json mean_double against measures', r['means_test'], rv['mean_worst']])
    if 'edge_mend' in m:
        e = m['edge_mend']; r['boxes'] = {}
        for when, mm in (('lock_before', F[c]['before']['lock']), ('lock_after', mine)):
            for part in ('whole', 'outside_the_box', 'inside_the_box'):
                t = e[when][part]; x = mm[part]; r['boxes'][when + '.' + part] = dict(measures=[t['px'], t['mean'], t['p999'], t['largest'], t['px_over_12']], exact=[x['px'], x['mean'], x['p999'], x['largest'], x['px_over_12'], x['px_at_exactly_12']])
                cmp(c, when + '.' + part + ' px', t['px'], x['px']); cmp(c, when + '.' + part + ' mean', t['mean'], x['mean']); cmp(c, when + '.' + part + ' p999', t['p999'], x['p999'], 0.005); cmp(c, when + '.' + part + ' largest', t['largest'], x['largest'], 0.005)
                if not (x['px_over_12'] <= t['px_over_12'] <= x['px_over_12'] + x['px_at_exactly_12']): finds.append([c, when + '.' + part + ' px over 12', t['px_over_12'], x['px_over_12']])
    out[c] = r; print(c, r['mean_measures'], r['mean_exact'], '|', r['p999_measures'], r['p999_exact'], '|', r['largest_measures'], r['largest_exact'], '|', r['over_measures'], r['over_exact'], r['at_exactly_12'], '|', r['lock_pass'], r['mean_summed_in'], r['means_test'], r['means_test_moved'])
    for k, v in r.get('boxes', {}).items(): print('     ', k, v)
print('differ:', finds); json.dump(dict(results=out, differ=finds), open('res_d1.json', 'w'), indent=1)
