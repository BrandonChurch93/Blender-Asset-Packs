#!/usr/bin/env python3
"""Lead's count on TR157's two lower rims, after the package checker's second pass (finding D2): where the pure-black
pixels that the plain enlargement does not have lie, and what each candidate box holds. Reads only; uses the mend
checker's own functions (mendcheck.py, cmp4.py's rule). Writes lead_try/TR157_boxes.json."""
import sys, os, json, numpy as np, cv2
sys.path.insert(0, '/home/user/workspace/mw/hires/second/mendcheck'); os.chdir('/home/user/workspace/mw/hires/second/mendcheck')
sys.argv = sys.argv[:1]
import mendcheck as mc
code = 'TR157'
pb, mb, cb = mc.three(mc.HIRES + code + '/out/')
P = mc.rgb(pb); M = mc.grey(mb); Ap = mc.rgb(mc.approved_file(code))
lo, hi = mc.local_range(Ap); bey = mc.beyond_range(P, lo, hi)
Pi = P.astype(np.int16); G = mc.G8.astype(np.int16); m = M.astype(np.float32) / 255.0
ex = np.full(P.shape[:2], -1e9, np.float32); pal = np.zeros(P.shape[:2], np.float32)
for c in range(3):
    d = (Pi[..., c] - G[c]).astype(np.float32); np.maximum(ex, d - m * (255.0 - G[c]), out=ex); np.maximum(ex, -d - m * G[c], out=ex); pal += d
e = np.minimum(bey.astype(np.float32), ex); gs = M < 128
U = np.clip(cv2.resize(Ap.astype(np.float32), (P.shape[1], P.shape[0]), interpolation=cv2.INTER_LANCZOS4) + 0.5, 0, 255).astype(np.uint8)
K = (P == 0).all(axis=2) & (U.max(axis=2) > 8)
dif = np.abs(mc.reduce_area(P) - Ap.astype(np.float32)).max(axis=2)
alpha = mc.grey(mc.alpha_file(code)); wpn = alpha > 0
out = {}
def box(b):
    x0, y0, x1, y1 = b; s = (slice(y0, y1), slice(x0, x1)); fs = (slice(y0 * 3 // 5, (y1 * 3 + 4) // 5), slice(x0 * 3 // 5, (x1 * 3 + 4) // 5))
    ys, xs = np.nonzero(K[s]); dw = dif[fs][wpn[fs]]
    r = dict(box=b, black_px_the_plain_has_not=int(K[s].sum()), ground_side_over_30=int((gs[s] & (e[s] > 30)).sum()),
             over_30_paler=int((gs[s] & (e[s] > 30) & (pal[s] > 0)).sum()), lock_largest=round(float(dw.max()), 2) if dw.size else None)
    if len(ys): r['black_rows'] = [int(ys.min() + y0), int(ys.max() + y0)]; r['black_cols'] = [int(xs.min() + x0), int(xs.max() + x0)]
    return r
for name, b in [('first as written', [860, 5890, 1070, 5990]), ('second as written', [2600, 5880, 2810, 5980]), ('second to 5990', [2600, 5880, 2810, 5990]),
                ('second to 6000', [2600, 5880, 2810, 6000]), ('wide right', [2500, 5800, 2900, 6200]), ('wide left', [760, 5800, 1170, 6200])]:
    out[name] = box(b)
ys, xs = np.nonzero(K[5800:6200, 2500:2900]); rows = {}
for y in ys: rows[int(y + 5800)] = rows.get(int(y + 5800), 0) + 1
out['wide right black px by row'] = rows
ys, xs = np.nonzero(K[5800:6200, 760:1170]); rows = {}
for y in ys: rows[int(y + 5800)] = rows.get(int(y + 5800), 0) + 1
out['wide left black px by row'] = rows
json.dump(out, open('/home/user/workspace/mw/hires/lead_try/TR157_boxes.json', 'w'), indent=1)
for k, v in out.items(): print(k, v)
