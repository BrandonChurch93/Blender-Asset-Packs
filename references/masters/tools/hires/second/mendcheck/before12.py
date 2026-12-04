#!/usr/bin/env python3
"""Where the frame pixels over 12 (counted in whole numbers) lie: on the outline of the approved cut-out or not.
  outline px = cover 128 or more with one of the 8 neighbours under 128;  near = within one frame px of such a px;
  line2 = within 2 frame px of the half-cover line on either side.   python3 before12.py CODE...   Reads only. -> results/before12.json"""
import sys, json, os, numpy as np, cv2
codes = sys.argv[1:]; sys.argv = sys.argv[:1]
import mendcheck as mc
from exact12 import red1
f = mc.HERE + "results/before12.json"; res = json.load(open(f)) if os.path.exists(f) else {}
k3 = np.ones((3, 3), np.uint8); k5 = np.ones((5, 5), np.uint8)
for code in codes:
    al = mc.grey(mc.alpha_file(code)); wpn = al > 0; Ap = mc.rgb(mc.approved_file(code)).astype(np.int64)
    half = (al >= 128).astype(np.uint8); edge = (half > 0) & (cv2.erode(half, k3) == 0); near = cv2.dilate(edge.astype(np.uint8), k3) > 0
    line2 = (cv2.dilate(half, k5) > 0) & (cv2.erode(half, k5) == 0)
    r = {}
    for nm, d in ((("before", mc.HERE + "before/" + code + "/"),) + ((("now", mc.HIRES + code + "/out/"),) if code in mc.HELD_BOXES else ())):
        P = mc.rgb(mc.three(d)[0]).astype(np.int64); d25 = np.abs(red1(red1(P, 0), 1) - 25 * Ap).max(axis=2) * wpn
        o = d25 > 300; ys, xs = np.nonzero(o)
        r[nm] = dict(over_12=int(o.sum()), on_an_outline_px=int((o & edge).sum()), on_or_beside_one=int((o & near).sum()), within_2_px_of_the_half_cover_line=int((o & line2).sum()),
                     under_half_cover=int((o & (al < 128)).sum()), largest=round(float(d25.max()) / 25.0, 2),
                     not_within_2_px=[dict(xy=[int(x), int(y)], cover=int(al[y, x]), diff=round(float(d25[y, x]) / 25.0, 2)) for y, x in zip(ys, xs) if not line2[y, x]][:16])
    res[code] = r; print(code, json.dumps(r), flush=True)
json.dump(res, open(f, "w"), indent=1)
