#!/usr/bin/env python3
"""Numbers the package README carries, counted again by me. Reads only. -> results/readme_nums.json
  python3 readme_nums.py CODE...
For every weapon: the table's wide count (true outside, every mask value under half cover) on the picture in out/.
For the three mended weapons also, in the mended box, on the picture before (before/) and after (out/):
  black     px at exactly 0,0,0 where the plain enlargement (Lanczos 4 lobes, 8 bit) is over 8 in some channel
  bey30     ground side (mask under 128), more than 30 beyond the approved's lowest / highest within one frame px; paler / darker
            than the ground (sum of the three channels against the ground's)
  mine30    the same AND more than 30 further from the ground than a blend by the mask allows (my like-with-like rule)
  table30   the same as bey30 AND more than 30 outside the span ground..plain, true outside only (the table's wide rule)"""
import sys, json, os, numpy as np, cv2
codes = sys.argv[1:]; sys.argv = sys.argv[:1]
import mendcheck as mc
f = mc.HERE + "results/readme_nums.json"; res = json.load(open(f)) if os.path.exists(f) else {}
T = json.load(open(mc.HIRES + "ab_counts.json"))
def measures(P, M, U, lo, hi):
    Pi = P.astype(np.int16); g = mc.G8; G = g.astype(np.int16)
    bey = mc.beyond_range(P, lo, hi)
    outspan = np.maximum((Pi - np.maximum(U, g).astype(np.int16)).max(axis=2), (np.minimum(U, g).astype(np.int16) - Pi).max(axis=2))
    k, lab, st, _ = cv2.connectedComponentsWithStats((M < 128).astype(np.uint8), connectivity=4)
    big = st[:, cv2.CC_STAT_AREA] > 600; big[0] = False; outside = big[lab]
    m = M.astype(np.float32) / 255.0; ex = np.full(M.shape, -1e9, np.float32)
    for c in range(3):
        d = (Pi[..., c] - G[c]).astype(np.float32); np.maximum(ex, d - m * (255.0 - G[c]), out=ex); np.maximum(ex, -d - m * G[c], out=ex)
    pal = Pi.sum(axis=2) > int(G.sum()); palU = Pi.sum(axis=2) > U.astype(np.int16).sum(axis=2)
    black = (P == 0).all(axis=2) & (U.max(axis=2) > 8)
    return bey, outspan, outside, ex, pal, palU, black
for code in codes:
    Ap = mc.rgb(mc.approved_file(code)); lo, hi = mc.local_range(Ap); r = {}
    for name, d in ((("before", mc.HERE + "before/" + code + "/"),) if code in mc.HELD_BOXES else ()) + (("now", mc.HIRES + code + "/out/"),):
        pb, mb, cb = mc.three(d); P = mc.rgb(pb); M = mc.grey(mb); HH, HW = P.shape[:2]
        U = np.clip(cv2.resize(Ap.astype(np.float32), (HW, HH), interpolation=cv2.INTER_LANCZOS4) + 0.5, 0, 255).astype(np.uint8)
        bey, outspan, outside, ex, pal, palU, black = measures(P, M, U, lo, hi); gs = M < 128
        ew = np.minimum(bey, outspan) * (outside & gs)
        q = dict(whole_wide_over_10=int((ew > 10).sum()), whole_wide_over_30=int((ew > 30).sum()), whole_narrow_over_30=int(((ew > 30) & (M <= 1)).sum()),
                 whole_black=int(black.sum()))
        if name == "now":
            w = T[code]["ground_side_specks"]["same_test_at_any_mask_value_under_half_cover"]; q["table_wide"] = {k: w.get(k) for k in ("over_10", "over_30")}
        if code in mc.HELD_BOXES:
            x0, y0, x1, y1 = mc.HELD_BOXES[code][0]; s = (slice(y0, y1), slice(x0, x1))
            def three(sel): sel = sel[s]; return dict(px=int(sel.sum()), paler_than_ground=int((sel & pal[s]).sum()), darker=int((sel & ~pal[s]).sum()), paler_than_plain=int((sel & palU[s]).sum()))
            q["in_the_box"] = dict(black=int(black[s].sum()), bey30=three(gs & (bey > 30)), mine30=three(gs & (bey > 30) & (ex > 30)), table30=three(ew > 30),
                                   bey30_true_outside=three(gs & outside & (bey > 30)), bey30_mask_0_or_1=three((M <= 1) & (bey > 30)))
        r[name] = q
    res[code] = r; print(code, json.dumps(r), flush=True)
json.dump(res, open(f, "w"), indent=1)
