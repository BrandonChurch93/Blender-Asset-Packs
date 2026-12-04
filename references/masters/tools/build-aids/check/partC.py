#!/usr/bin/env python3
"""bardic_worker, job C. Read only; writes res_partC_<part>.json here.
  python3 partC.py bd195src   every file in not-approved/BD195/: which source file (mw/hires/BD195A/out, BD195B/out, second/BD195A|B/look.md, wap2 views/BD195, mw/views/BD195) has the same bytes
  python3 partC.py mend       the hi-res pictures and plain masks of the pack against mw/hires/second/mendcheck/before/
  python3 partC.py closedsame the closed masks of the pack against what closedtest.py passed (plain mask sha + the raised set kept in closedtest_tmp/)"""
import sys
sys.dont_write_bytecode = True
import os, glob, json, hashlib, numpy as np
import check as C
W = C.W; B = C.B; BEF = W + '/mw/hires/second/mendcheck/before/'
BOX = {'SW127': [1515, 5945, 1995, 6147], 'BD77': [2243, 5901, 2669, 6147], 'TR94': [1500, 5890, 2160, 6165]}
def bbox(m):
    ys, xs = np.nonzero(m); return [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(ys) else None
def bd195src():
    w = C.I['not_approved']['BD195']; d = B + '/' + w['folder']; res = {}; finds = []
    pools = {'mw/hires/BD195A/out': W + '/mw/hires/BD195A/out/*', 'mw/hires/BD195B/out': W + '/mw/hires/BD195B/out/*', 'mw/hires/second/BD195A': W + '/mw/hires/second/BD195A/*', 'mw/hires/second/BD195B': W + '/mw/hires/second/BD195B/*',
             'wap2/references/masters/views/BD195': W + '/wap2/references/masters/views/BD195/*', 'mw/views/BD195': W + '/mw/views/BD195/*', 'mw/views/BD195/out': W + '/mw/views/BD195/out/*'}
    by = {}
    for k, g in pools.items():
        for f in glob.glob(g):
            if os.path.isfile(f): by.setdefault(C.sha(f), []).append(f.replace(W + '/', ''))
    for r in w['files']:
        h = C.sha(d + r['file']); hit = by.get(h, [])
        res[r['file']] = {'role': r['role'], 'same_bytes_at': hit}
        if not hit: finds.append({'w': 0, 'what': 'no file with the same bytes in the source folders searched', 'file': r['file'], 'role': r['role']})
        print(r['role'], '|', r['file'][len(C.P) + 20:], '|', hit[:2], flush=True)
    used = set(x for v in res.values() for x in v['same_bytes_at'])
    left = sorted(f for fs in by.values() for f in fs if f not in used and ('/out/' in f and 'hires/BD195' in f or f.startswith('wap2/')))
    res['_source_files_not_in_the_package'] = left
    C.save('partC_bd195src', res, finds); print('source files (hires out, wap2 views) with no twin in the package:', left)
def mend():
    res = {}; finds = []
    rows = [(c, '%s/%s/' % (B, c), w['views']['front']['picture_hires'], w['views']['front']['mask_hires'], c) for c, w in C.WP.items()]
    na = C.I['not_approved']['BD195']
    for k, ver in na['versions'].items(): rows.append(('BD195' + k, B + '/' + na['folder'], ver['picture_hires'], ver['mask_hires'], 'BD195' + k))
    for key, d, pic, mask, bc in rows:
        bp = glob.glob(BEF + bc + '/* front view at rendered resolution* - *.png'); bm = [p for p in glob.glob(BEF + bc + '/* front view outline mask* - *.png') if 'closed for tracing' not in p]
        assert len(bp) == 1 and len(bm) == 1, (key, bp, bm)
        r = {'picture_same_bytes_as_before': C.sha(d + pic) == C.sha(bp[0]), 'plain_mask_same_bytes_as_before': C.sha(d + mask) == C.sha(bm[0])}
        if not r['picture_same_bytes_as_before']:
            a = C.rgb(d + pic); b = C.rgb(bp[0]); r['picture_same_size'] = a.shape == b.shape
            if a.shape == b.shape:
                df = (a != b).any(2); r['picture_px_that_differ'] = int(df.sum()); r['picture_differ_box_x0_y0_x1_y1_last_px'] = bbox(df); r['largest_level_step'] = int(np.abs(a.astype(np.int16) - b).max())
                if key in BOX:
                    x0, y0, x1, y1 = BOX[key]; r['box'] = BOX[key]
                    ins = np.zeros(df.shape, bool); ins[y0:y1, x0:x1] = True; r['px_that_differ_outside_the_box_as_x0_y0_x1_y1_one_past'] = int((df & ~ins).sum())
                    ins2 = np.zeros(df.shape, bool); ins2[y0:y1 + 1, x0:x1 + 1] = True; r['px_that_differ_outside_the_box_with_x1_y1_counted_in'] = int((df & ~ins2).sum())
                    m = C.gray(d + mask); G = np.array([110, 110, 112], np.uint8)
                    r['differing_px_where_plain_mask_is_0'] = int((df & (m == 0)).sum()); r['differing_px_now_exact_ground'] = int((df & (a == G).all(2)).sum()); r['differing_px_were_exact_ground'] = int((df & (b == G).all(2)).sum())
                    r['differing_px_at_mask_255'] = int((df & (m == 255)).sum()); r['differing_px_at_mask_1_to_254'] = int((df & (m > 0) & (m < 255)).sum())
        if not r['plain_mask_same_bytes_as_before']:
            a = C.gray(d + mask); b = C.gray(bm[0]); df = a != b
            r['mask_px_that_differ'] = int(df.sum()); r['mask_differ_box_x0_y0_x1_y1_last_px'] = bbox(df); r['mask_px_raised'] = int((a > b).sum()); r['mask_px_lowered'] = int((a < b).sum())
            r['mask_values_before_there'] = sorted(set(int(v) for v in b[df]))[:12]; r['mask_values_now_there'] = sorted(set(int(v) for v in a[df]))[:12]
        res[key] = r; print(key, json.dumps(r), flush=True)
        if key in BOX:
            if r['picture_same_bytes_as_before']: finds.append({'w': 2, 'code': key, 'what': 'said mended, but the picture is the before file byte for byte'})
            elif r.get('px_that_differ_outside_the_box_with_x1_y1_counted_in'): finds.append({'w': 3, 'code': key, 'what': 'picture differs from the before file outside the mend box', **r})
            if not r['plain_mask_same_bytes_as_before']: finds.append({'w': 3, 'code': key, 'what': 'plain mask differs from the before file', **r})
        elif key.startswith('BD195'):
            if not r['picture_same_bytes_as_before']: finds.append({'w': 3, 'code': key, 'what': 'picture differs from the before file', **r})
        else:
            if not r['picture_same_bytes_as_before']: finds.append({'w': 3, 'code': key, 'what': 'picture not mended by the list, but differs from the before file', **r})
            if not r['plain_mask_same_bytes_as_before']: finds.append({'w': 3, 'code': key, 'what': 'plain mask differs from the before file', **r})
    # the before files against their own list
    bad = []
    for l in open(BEF + 'SHA256SUMS.txt').read().split('\n'):
        if l:
            h, n = l.split('  ', 1)
            if not os.path.isfile(BEF + n) or C.sha(BEF + n) != h: bad.append(n)
    res['_before_files_not_as_in_their_SHA256SUMS'] = bad
    C.save('partC_mend', res, finds)
def closedsame():
    R = json.load(open(C.HERE + '/res_closedtest.json')); res = {}; finds = []
    rows = [(c, '%s/%s/' % (B, c), w['views']['front']['mask_hires'], w['views']['front']['mask_hires_closed'], c) for c, w in C.WP.items()]
    na = C.I['not_approved']['BD195']
    for k, ver in na['versions'].items(): rows.append(('BD195' + k, B + '/' + na['folder'], ver['mask_hires'], ver['mask_hires_closed'], 'BD195' + k))
    for key, d, mask, closed, tc in rows:
        t = R[tc]; z = np.load(C.HERE + '/closedtest_tmp/' + tc + '.npz'); sh = tuple(z['shape']); raised = np.unpackbits(z['raised'])[:sh[0] * sh[1]].reshape(sh).astype(bool)
        a = C.gray(d + mask); b = C.gray(d + closed); want = a.copy(); want[raised] = 255
        dry = glob.glob(W + '/mw/hires/second/closedcheck/' + tc + '/*closed for tracing*.png'); out = [p for p in glob.glob(W + '/mw/hires/' + tc + '/out/*closed for tracing*.png')]
        r = {'plain_mask_sha_is_the_one_tested': C.sha(d + mask) == t['plain_mask_sha256'], 'tested_closed_py': t['closed_py_sha256'][:16], 'raised_px_tested': int(raised.sum()), 'raised_px_in_package': int((b > a).sum()),
             'closed_mask_px_that_differ_from_the_array_tested': int((b != want).sum()), 'closed_lower_than_plain_px': int((b < a).sum()),
             'same_bytes_as_out_folder': len(out) == 1 and C.sha(out[0]) == C.sha(d + closed), 'same_bytes_as_the_dry_run_file': len(dry) == 1 and C.sha(dry[0]) == C.sha(d + closed), 'sha256': C.sha(d + closed)}
        res[key] = r; print(key, json.dumps(r), flush=True)
        if not r['plain_mask_sha_is_the_one_tested'] or r['closed_mask_px_that_differ_from_the_array_tested'] or not r['same_bytes_as_out_folder']: finds.append({'w': 3, 'code': key, 'what': 'closed mask in the package is not the one tested', **r})
    C.save('partC_closedsame', res, finds)
if __name__ == '__main__': globals()[sys.argv[1]]()
