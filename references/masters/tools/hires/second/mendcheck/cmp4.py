#!/usr/bin/env python3
"""Like with like: the firing places outside the three boxes measured the same way as the three boxes before their mend.
  python3 cmp4.py CODE DIR(before|out) x0,y0,x1,y1 [x0,y0,x1,y1 ...]  -> one line per box, added to results/cmp4.json. Reads only."""
import sys, os, json, numpy as np, cv2
code, where = sys.argv[1:3]; boxes = [[int(v) for v in b.split(",")] for b in sys.argv[3:]]; sys.argv = sys.argv[:1]
import mendcheck as mc
pb, mb, cb = mc.three((mc.HERE + "before/" + code + "/") if where == "before" else (mc.HIRES + code + "/out/"))
P = mc.rgb(pb); M = mc.grey(mb); Ap = mc.rgb(mc.approved_file(code)); alpha = mc.grey(mc.alpha_file(code)); wpn = alpha > 0
lo, hi = mc.local_range(Ap); bey = mc.beyond_range(P, lo, hi)
Pi = P.astype(np.int16); G = mc.G8.astype(np.int16); m = M.astype(np.float32) / 255.0
ex = np.full(P.shape[:2], -1e9, np.float32); pal = np.zeros(P.shape[:2], np.float32)
for c in range(3):
    d = (Pi[..., c] - G[c]).astype(np.float32); np.maximum(ex, d - m * (255.0 - G[c]), out=ex); np.maximum(ex, -d - m * G[c], out=ex); pal += d
e = np.minimum(bey.astype(np.float32), ex); gs = M < 128
U = np.clip(cv2.resize(Ap.astype(np.float32), (P.shape[1], P.shape[0]), interpolation=cv2.INTER_LANCZOS4) + 0.5, 0, 255).astype(np.uint8)
Kall = (P == 0).all(axis=2) & (U.max(axis=2) > 8)
k9 = np.ones((9, 9), np.uint8); near = (cv2.dilate(gs.astype(np.uint8), k9) > 0) & (cv2.dilate((~gs).astype(np.uint8), k9) > 0)
line = (~gs) & (cv2.dilate(gs.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0)          # weapon-side px that touch the ground side
dif = np.abs(mc.reduce_area(P) - Ap.astype(np.float32)).max(axis=2)
# how black is the plain where the picture is 0,0,0: the fault makes black where the approved has none
f = os.path.join(mc.HERE, "results/cmp4.json"); res = json.load(open(f)) if os.path.exists(f) else {}
for b in boxes:
    x0, y0, x1, y1 = b; s = (slice(y0, y1), slice(x0, x1)); fs = (slice(y0 * 3 // 5, (y1 * 3 + 4) // 5), slice(x0 * 3 // 5, (x1 * 3 + 4) // 5))
    dw = dif[fs][wpn[fs]]; L = int(line[s].sum()); K = Kall[s] & near[s]
    r = dict(picture=where, box=b, line_px=L, ground_side_over_10=int((gs[s] & (e[s] > 10)).sum()), ground_side_over_30=int((gs[s] & (e[s] > 30)).sum()),
             over_30_paler=int((gs[s] & (e[s] > 30) & (pal[s] > 0)).sum()), over_30_darker=int((gs[s] & (e[s] > 30) & (pal[s] <= 0)).sum()),
             largest_beyond=int(e[s][gs[s]].max()), black_px_the_plain_has_not_near_the_line=int(K.sum()), black_px_the_plain_has_not_anywhere=int(Kall[s].sum()),
             plain_at_those_black_px_median=int(np.median(U[s][K].max(axis=1))) if K.any() else None, plain_at_those_black_px_largest=int(U[s][K].max()) if K.any() else None,
             lock_weapon_frame_px=int(len(dw)), lock_mean=round(float(dw.mean(dtype=np.float64)), 4), lock_largest=round(float(dw.max()), 2), lock_px_over_12=int((dw > 12).sum()), lock_px_over_8=int((dw > 8).sum()), lock_px_over_6=int((dw > 6).sum()))
    r["over_30_per_100_line_px"] = round(100.0 * r["ground_side_over_30"] / max(1, L), 2); r["black_per_100_line_px"] = round(100.0 * r["black_px_the_plain_has_not_near_the_line"] / max(1, L), 2)
    res["%s %s %s" % (code, where, b)] = r
    print(code, json.dumps(r))
json.dump(res, open(f, "w"), indent=1)
