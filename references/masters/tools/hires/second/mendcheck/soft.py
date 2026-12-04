#!/usr/bin/env python3
"""A number beside the look: is the mended edge softer than the edge beside it outside the box?
Steepness = mean size of the brightness step from pixel to pixel (Sobel, grey) over the pixels within 3.5 px of the
half-cover line. Inside the box: before, after, plain enlargement. Outside (the same edge in the 300 px round the box,
never touched): the hi-res picture and the plain enlargement. If the mended edge were softer than its neighbour, the
ratio after / plain inside would lie under the ratio hi-res / plain outside.   python3 soft.py CODE...   Reads only."""
import sys, json, numpy as np, cv2
codes = sys.argv[1:]; sys.argv = sys.argv[:1]
import mendcheck as mc
out = {}
for code in codes:
    box = mc.HELD_BOXES[code][0]
    pb, mb, _ = mc.three(mc.HERE + "before/" + code + "/"); pa = mc.three(mc.HIRES + code + "/out/")[0]
    B = mc.rgb(pb); A = mc.rgb(pa); M = mc.grey(mb); Ap = mc.rgb(mc.approved_file(code)); HH, HW = M.shape
    X0, Y0, X1, Y1 = max(0, box[0] - 340), max(0, box[1] - 340), min(HW, box[2] + 340), min(HH, box[3] + 340)
    U = np.clip(cv2.resize(Ap.astype(np.float32), (HW, HH), interpolation=cv2.INTER_LANCZOS4) + 0.5, 0, 255).astype(np.uint8)
    def steep(P):
        g = cv2.cvtColor(P[Y0:Y1, X0:X1], cv2.COLOR_RGB2GRAY).astype(np.float32)
        return np.hypot(cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3)) / 8.0
    sB, sA, sU = steep(B), steep(A), steep(U)
    ins = (M[Y0:Y1, X0:X1] >= 128).astype(np.uint8)
    d = np.where(ins > 0, cv2.distanceTransform(ins, cv2.DIST_L2, 5), cv2.distanceTransform(1 - ins, cv2.DIST_L2, 5)) - 0.5
    yy, xx = np.mgrid[Y0:Y1, X0:X1]; inbox = (xx >= box[0] + 6) & (xx < box[2] - 6) & (yy >= box[1] + 6) & (yy < box[3] - 6)
    outbox = (xx < box[0] - 6) | (xx >= box[2] + 6) | (yy < box[1] - 6) | (yy >= box[3] + 6)
    r = {}
    for nm, sel in (("band_within_3.5_px", d < 3.5), ("weapon_side_of_the_band", (d < 3.5) & (ins > 0)), ("just_inside_the_band_3.5_to_8_px_weapon_side", (d >= 3.5) & (d < 8) & (ins > 0))):
        i, o = sel & inbox, sel & outbox
        r[nm] = dict(inside_px=int(i.sum()), inside_before=round(float(sB[i].mean()), 2), inside_after=round(float(sA[i].mean()), 2), inside_plain=round(float(sU[i].mean()), 2),
                     inside_after_over_plain=round(float(sA[i].mean() / sU[i].mean()), 3), inside_before_over_plain=round(float(sB[i].mean() / sU[i].mean()), 3),
                     outside_px=int(o.sum()), outside_hires=round(float(sB[o].mean()), 2) if o.any() else None, outside_plain=round(float(sU[o].mean()), 2) if o.any() else None,
                     outside_hires_over_plain=round(float(sB[o].mean() / sU[o].mean()), 3) if o.any() else None, outside_unchanged=bool((sA[o] == sB[o]).all()))
    out[code] = r; print(code, json.dumps(r))
json.dump(out, open(mc.HERE + "results/soft.json", "w"), indent=1)
