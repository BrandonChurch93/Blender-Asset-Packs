#!/usr/bin/env python3
"""For job C (bardic_worker): the hi-res mask closed for tracing against the plain hi-res mask, on the 3600x6400 files themselves.
closed >= plain at every pixel; where it is higher: how many pixels, how many cross half cover, the clumps and their boxes; and what measures.json says beside it.
  python3 closed3.py [CODE..]     writes res_closed3.json. The places the notes list are compared by hand / by a later addition once their form is known."""
import sys
sys.dont_write_bytecode = True
import json, glob, numpy as np, cv2
import check as C
res = {}
def one(key, d, plain, closed, measures):
    a = C.gray(d + plain); b = C.gray(d + closed); assert a.shape == b.shape
    lower = b < a; higher = b > a
    r = {'size': list(a.shape[::-1]), 'px_closed_lower_than_plain': int(lower.sum()), 'px_closed_higher_than_plain': int(higher.sum()), 'px_same': int((a == b).sum()),
         'px_plain_under_128_closed_128_up': int(((a < 128) & (b >= 128)).sum()), 'px_plain_128_up_closed_under_128': int(((a >= 128) & (b < 128)).sum()), 'px_plain_0_closed_over_0': int(((a == 0) & (b > 0)).sum()),
         'plain_px_at_128': int((a >= 128).sum()), 'closed_px_at_128': int((b >= 128).sum())}
    if lower.any(): r['largest_lowering_levels'] = int((a.astype(int) - b)[lower].max())
    if higher.any():
        k, lab, st, cen = cv2.connectedComponentsWithStats(higher.astype(np.uint8), connectivity=8)
        o = np.argsort(-st[1:, cv2.CC_STAT_AREA])[:8] + 1
        r['raised_clumps'] = int(k - 1); r['largest_raised_clumps_x_y_w_h_px'] = [[int(v) for v in st[i]] for i in o]
        ys, xs = np.where(higher); r['raised_box_x0_y0_x1_y1'] = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]
    # the same at frame size (5 to 3 by area), half cover: frame pixels added and removed
    ra = C.reduce(a) >= 127.5; rb = C.reduce(b) >= 127.5
    r['frame_px_added_at_half_cover'] = int((rb & ~ra).sum()); r['frame_px_removed_at_half_cover'] = int((ra & ~rb).sum())
    try: r['measures_closed_mask'] = json.load(open(d + measures)).get('closed_mask')
    except Exception as e: r['measures_closed_mask'] = repr(e)
    res[key] = r; print(key, json.dumps(r)[:900], flush=True)
codes = sys.argv[1:]
for c, w in C.WP.items():
    if codes and c not in codes: continue
    v = w['views']['front']; one(c, '%s/%s/' % (C.B, c), v['mask_hires'], v['mask_hires_closed'], [f['file'] for f in w['files'] if f['role'] == 'front_hires_measures'][0])
for c, w in C.I.get('not_approved', {}).items():
    if codes and c not in codes: continue
    for vk, v in w.get('versions', {}).items(): one('%s %s' % (c, vk), '%s/not-approved/%s/' % (C.B, c), v['mask_hires'], v['mask_hires_closed'], v['measures_hires'])
json.dump(res, open(C.HERE + '/res_closed3.json', 'w'), indent=1)
