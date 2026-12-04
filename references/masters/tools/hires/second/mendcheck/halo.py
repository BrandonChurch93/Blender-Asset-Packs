#!/usr/bin/env python3
"""SW127, big named box, on the 2:16 AM files: are the specks the mend left the approved picture's own?
Reads only. For every pixel that either count names in the box: what the hi-res front has, what the plain enlargement
of the approved picture has (three kinds), what the approved picture has in the 3 x 3 frame pixels round it, and how far
the pixel is from a hard step of the cut-out (my own rewrite of the band of the mend: 2.0 px full, fading to 3.5)."""
import sys, os, json, numpy as np, cv2
from PIL import Image
sys.argv = sys.argv[:1]
import mendcheck as mc
code = "SW127"; box = [1515, 5945, 1995, 6147]
pb, mb, cb = mc.three(mc.HERE + "before/" + code + "/")
B = mc.rgb(pb); M = mc.grey(mb); C = mc.grey(cb); Ap = mc.rgb(mc.approved_file(code)); al = mc.grey(mc.alpha_file(code))
HH, HW = B.shape[:2]
U4 = np.clip(cv2.resize(Ap.astype(np.float32), (HW, HH), interpolation=cv2.INTER_LANCZOS4) + 0.5, 0, 255).astype(np.uint8)
im = Image.fromarray(Ap); U3 = np.asarray(im.resize((HW, HH), Image.LANCZOS)); UB = np.asarray(im.resize((HW, HH), Image.BICUBIC))
la = 0.299 * U3[..., 0].astype(np.float32) + 0.587 * U3[..., 1] + 0.114 * U3[..., 2]
lo, hi = mc.local_range(Ap)
inb = lambda p: (p["x"] >= box[0]) & (p["x"] < box[2]) & (p["y"] >= box[1]) & (p["y"] < box[3])
res = dict(code=code, box=box, files="the 2:16 AM files (before/)")
# the two counts on the hi-res front and on each plain enlargement, in the box
def both(P):
    nb, pn = mc.count_noblend(P, M, lo, hi); s4, ps = mc.count_speck4(P, M, la)
    k = inb(pn); k4 = inb(ps)
    return dict(over_10=int(k.sum()), over_30=int((k & (pn["e"] > 30)).sum()), speck4=int(k4.sum())), pn, ps
res["hires_front"], pn, ps = both(B)
for nm, U in (("plain_L4", U4), ("plain_L3", U3), ("plain_BC", UB)):
    res[nm] = both(U)[0]
# distance from a hard step of the cut-out, hi-res px (rewrite of the mend's band)
k3 = np.ones((3, 3), np.uint8); ai = al.astype(np.int16)
hard = ((ai - cv2.erode(al, k3)) >= 128).astype(np.uint8); zero = ((cv2.dilate(al, k3) - ai) >= 128).astype(np.uint8)
x0, y0, x1, y1 = box[0] - 60, box[1] - 60, min(HW, box[2] + 60), min(HH, box[3] + 60)
yy, xx = np.mgrid[y0:y1, x0:x1]
hh = hard[yy * 3 // 5, xx * 3 // 5]; zh = zero[yy * 3 // 5, xx * 3 // 5]
t = np.maximum(cv2.distanceTransform(1 - hh, cv2.DIST_L2, 5), cv2.distanceTransform(1 - zh, cv2.DIST_L2, 5))
T = lambda y, x: float(t[y - y0, x - x0])
lum = lambda v: 0.299 * float(v[0]) + 0.587 * float(v[1]) + 0.114 * float(v[2])
def e_of(P, y, x):                      # noblend's "beyond" at one pixel of picture P
    p = P[y, x].astype(np.float32); fy, fx = y * 3 // 5, x * 3 // 5
    over = float((p - hi[fy, fx]).max()); under = float((lo[fy, fx] - p).max())
    m = M[y, x] / 255.0; d = p - mc.GF; ex1 = float(np.maximum(d - m * (255 - mc.GF), -d - m * mc.GF).max())
    return min(max(over, under), ex1)
def row(y, x):
    fy, fx = y * 3 // 5, x * 3 // 5
    a3 = Ap[max(0, fy - 1):fy + 2, max(0, fx - 1):fx + 2]; al3 = al[max(0, fy - 1):fy + 2, max(0, fx - 1):fx + 2]
    l3 = (0.299 * a3[..., 0].astype(np.float32) + 0.587 * a3[..., 1] + 0.114 * a3[..., 2])
    return dict(xy=[int(x), int(y)], mask=int(M[y, x]), closed_mask=int(C[y, x]), hires=B[y, x].tolist(), hires_brightness=round(lum(B[y, x]), 0),
                plain_L4=U4[y, x].tolist(), plain_L4_brightness=round(lum(U4[y, x]), 0), plain_L3_brightness=round(lum(U3[y, x]), 0), plain_BC_brightness=round(lum(UB[y, x]), 0),
                beyond_hires=round(e_of(B, y, x), 1), beyond_plain_L4=round(e_of(U4, y, x), 1),
                approved_3x3_brightness_low_high=[round(float(l3.min()), 0), round(float(l3.max()), 0)], approved_3x3_cover_low_high=[int(al3.min()), int(al3.max())],
                px_from_hard_step=round(T(y, x), 1), in_mend_band=bool(T(y, x) < 3.5))
k4 = inb(ps); S = [row(int(y), int(x)) for y, x in zip(ps["y"][k4], ps["x"][k4])]
k = inb(pn); N = [row(int(y), int(x)) for y, x in zip(pn["y"][k], pn["x"][k])]
res["speck4_px"] = S; res["over_10_px"] = N
def tell(R, name):
    n = len(R); band = [r for r in R if r["in_mend_band"]]; out = [r for r in R if not r["in_mend_band"]]
    g = 110.228
    own = lambda r: abs(r["plain_L4_brightness"] - g) > 30          # the plain enlargement is itself over 30 off the ground there
    own10 = lambda r: r["beyond_plain_L4"] > 10
    d = dict(px=n, in_my_band=len(band), outside_my_band=len(out),
             plain_L4_itself_over_30_off_ground=sum(own(r) for r in R), plain_L4_within_10_of_ground=sum(abs(r["plain_L4_brightness"] - g) <= 10 for r in R),
             plain_L4_itself_beyond_by_over_10=sum(own10(r) for r in R),
             outside_band_plain_itself_over_30=sum(own(r) for r in out), outside_band_plain_itself_beyond_over_10=sum(own10(r) for r in out),
             in_band_plain_itself_beyond_over_10=sum(own10(r) for r in band))
    res[name + "_summary"] = d; print(name, d)
print({k: res[k] for k in ("hires_front", "plain_L4", "plain_L3", "plain_BC")})
tell(S, "speck4"); tell(N, "over_10")
print("speck4 px outside my band:"); [print("  ", r) for r in S if not r["in_mend_band"]]
print("over-10 px outside my band, first 12 by size:"); [print("  ", r) for r in sorted([r for r in N if not r["in_mend_band"]], key=lambda r: -r["beyond_hires"])[:12]]
json.dump(res, open(mc.HERE + "results/sw127_halo.json", "w"), indent=1)
