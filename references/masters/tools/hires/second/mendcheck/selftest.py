#!/usr/bin/env python3
"""A trial of the checker on pictures I make myself, so that a PASS and a FAIL of it mean something.
Writes only into mendcheck/selftest/. Nothing here is the maker's work and nothing here is delivered.

  good/<CODE>/  the order that stands, built again by me from the lead's words: the held solve in the big box
                (SW127 [1515,5945,1995,6147], BD77 [2243,5901,2669,6147]) and, for SW127, the narrow ground-side rule
                with the put-back in the tip box [2262,1108,2298,1146]. Masks copied unchanged.
  bad/<CODE>/   the same with faults planted on purpose (listed in selftest/<CODE>_planted.json); the checker must name each.

  python3 selftest.py CODE"""
import sys, os, json, shutil, numpy as np, cv2
code = sys.argv[1]; sys.argv = sys.argv[:1]
import mendcheck as mc
ST = mc.HERE + "selftest/"
pb, mb, cb = mc.three(mc.HERE + "before/" + code + "/")
B = mc.rgb(pb); M = mc.grey(mb); Ap = mc.rgb(mc.approved_file(code)); al = mc.grey(mc.alpha_file(code)); wpn = al > 0
HH, HW = B.shape[:2]; FH, FW = Ap.shape[:2]
U8 = np.clip(cv2.resize(Ap.astype(np.float32), (HW, HH), interpolation=cv2.INTER_LANCZOS4) + 0.5, 0, 255).astype(np.uint8)
lo_f, hi_f = mc.local_range(Ap)
P = B.copy()
info = dict(code=code, built_at=mc.now())
for bx in mc.HELD_BOXES.get(code, []):
    # crop on the 3 : 5 grid, 40 frame px of margin
    fx0 = max(0, (bx[0] * 3 // 5 - 40) // 3 * 3); fy0 = max(0, (bx[1] * 3 // 5 - 40) // 3 * 3)
    fx1 = min(FW, -(-(bx[2] * 3 // 5 + 40) // 3) * 3); fy1 = min(FH, -(-(bx[3] * 3 // 5 + 40) // 3) * 3)
    hx0, hy0, hx1, hy1 = fx0 * 5 // 3, fy0 * 5 // 3, fx1 * 5 // 3, fy1 * 5 // 3
    A = Ap[fy0:fy1, fx0:fx1].astype(np.float32); P0 = B[hy0:hy1, hx0:hx1]; m8 = M[hy0:hy1, hx0:hx1]; U = U8[hy0:hy1, hx0:hx1].astype(np.float32)
    ins = (m8 >= 128).astype(np.uint8)
    dist = np.where(ins > 0, cv2.distanceTransform(ins, cv2.DIST_L2, 5), cv2.distanceTransform(1 - ins, cv2.DIST_L2, 5)) - 0.5
    yy, xx = np.mgrid[hy0:hy1, hx0:hx1]
    edge_in = np.minimum.reduce([xx - bx[0], bx[2] - 1 - xx, yy - bx[1], bx[3] - 1 - yy]).astype(np.float32)
    w = (np.clip((3.5 - dist) / 1.5, 0, 1) * np.clip((edge_in + 1) / 6.0, 0, 1)).astype(np.float32)
    fy = (np.arange(hy0, hy1) * 3 // 5)[:, None]; fx = (np.arange(hx0, hx1) * 3 // 5)[None, :]
    lo = lo_f[fy, fx].astype(np.float32); hi = hi_f[fy, fx].astype(np.float32)
    ground = (P0 == mc.G8).all(axis=2) & (m8 == 0)
    Q = P0.astype(np.float32) * (1 - w[..., None]) + U * w[..., None]
    for it in range(10):
        r = A - mc.reduce_area(Q)
        Q += w[..., None] * cv2.resize(r, (Q.shape[1], Q.shape[0]), interpolation=cv2.INTER_LINEAR)
        Qc = np.clip(Q, lo, hi); s = w > 0; Q[s] = Qc[s]
        np.clip(Q, 0, 255, out=Q); Q[ground] = mc.GF
    Q8 = np.clip(Q + 0.5, 0, 255).astype(np.uint8); Q8[ground] = mc.G8
    P[hy0:hy1, hx0:hx1] = Q8
    info.setdefault("held", []).append(dict(box=bx, band_px=int((w > 0).sum()), changed_px=int((Q8 != P0).any(axis=2).sum())))
slo = np.minimum(U8, mc.G8); shi = np.maximum(U8, mc.G8); outside = mc.true_outside(M)
gb = np.zeros((HH, HW), bool)
for bx in mc.GROUND_BOXES.get(code, []):
    gb[bx[1]:bx[3], bx[0]:bx[2]] = True
if gb.any():
    sel = lambda X: outside & (M <= 1) & gb & (mc.out_of_span(X, slo, shi) > 10) & (mc.beyond_range(X, lo_f, hi_f) > 10)
    C, take, back, n = mc.my_hold(P, sel, slo, shi, Ap, wpn, mc.frame_diff(P, Ap, wpn))
    info["ground_rule"] = dict(taken_px=int(take.sum()), put_back_px=int(back.sum()), rounds=n, changed_px=int((C != P).any(axis=2).sum()))
    P = C
info["changed_px"] = int((P != B).any(axis=2).sum())
info["lock_before"] = mc.lock_regions(B, Ap, {"w": wpn})["w"]; info["lock_after"] = mc.lock_regions(P, Ap, {"w": wpn})["w"]

def write(kind, pic, mask=None):
    d = ST + kind + "/" + code + "/"; os.makedirs(d, exist_ok=True)
    cv2.imwrite(d + os.path.basename(pb), cv2.cvtColor(pic, cv2.COLOR_RGB2BGR))
    if mask is None:
        shutil.copyfile(mb, d + os.path.basename(mb))
    else:
        cv2.imwrite(d + os.path.basename(mb), mask)
    shutil.copyfile(cb, d + os.path.basename(cb))
write("good", P)

# ---- planted faults
bad = P.copy(); bm = M.copy(); planted = []
hbx = mc.HELD_BOXES[code][0]
ins = (M >= 128).astype(np.uint8); dfull = None
x0, y0, x1, y1 = hbx
sub = ins[y0:y1, x0:x1]
d_in = cv2.distanceTransform(sub, cv2.DIST_L2, 5); d_out = cv2.distanceTransform(1 - sub, cv2.DIST_L2, 5)
def pick(cond, k=0):
    ys, xs = np.nonzero(cond); i = len(ys) // 2 + k
    return int(ys[i]) + y0, int(xs[i]) + x0
inner = np.zeros(sub.shape, bool); inner[10:-10, 10:-10] = True
# 1 a weapon pixel far from every box, by 1 level
ys, xs = np.nonzero(ins[HH // 3:HH // 3 + 400] > 0); y, x = int(ys[len(ys) // 2]) + HH // 3, int(xs[len(xs) // 2]); bad[y, x, 0] ^= 1
planted.append(dict(n=1, what="a weapon-side pixel outside every box changed by 1 level", xy=[x, y], must_fail=["H1", "cond 1", "cond 3"]))
# 2 a weapon pixel in the held box, 8 px or more inside the line
y, x = pick((d_in >= 8) & inner); bad[y, x, 1] ^= 1
planted.append(dict(n=2, what="a weapon-side pixel in the held box, 8 px or more inside the line, changed by 1 level", xy=[x, y], must_fail=["H1", "cond 1", "cond 3"]))
# 3 a ground-side band pixel made white
y, x = pick((sub == 0) & (d_out <= 2) & (M[y0:y1, x0:x1] > 0) & inner); bad[y, x] = 255
planted.append(dict(n=3, what="a ground-side pixel of the band made white", xy=[x, y], must_fail=["H2"]))
# 4 an exact-ground pixel at mask 0, in the band, moved by 1 level
y, x = pick((M[y0:y1, x0:x1] == 0) & (d_out <= 3) & inner & (B[y0:y1, x0:x1] == mc.G8).all(axis=2)); bad[y, x, 0] = 111
planted.append(dict(n=4, what="a pixel that is exact ground at mask 0, in the band, moved by 1 level", xy=[x, y], must_fail=["H3", "cond 4"]))
# 5 a weapon-side band pixel far off the ground made exact ground (a grey pit)
offg = np.abs(P[y0:y1, x0:x1].astype(np.int16) - mc.G8.astype(np.int16)).max(axis=2)
far = cv2.blur(offg.astype(np.float32), (3, 3)) > 80
y, x = pick((sub > 0) & (d_in >= 2) & (d_in <= 3) & far & inner); bad[y, x] = mc.G8
planted.append(dict(n=5, what="a weapon-side pixel of the band, far off the ground, made exact ground (a grey pit)", xy=[x, y], must_fail=["cond 8", "H2"]))
# 6 one mask pixel changed by 1 level, far from every box
ys, xs = np.nonzero(M[HH // 2:HH // 2 + 200] == 255); y, x = int(ys[0]) + HH // 2, int(xs[0]); bm[y, x] = 254
planted.append(dict(n=6, what="one pixel of the outline mask changed from 255 to 254, outside every box", xy=[x, y], must_fail=["cond 3", "H3"]))
if gb.any():
    # 7 a ground-side pixel in the tip box that the rule does not name, changed
    tb = mc.GROUND_BOXES[code][0]
    ys, xs = np.nonzero((M[tb[1]:tb[3], tb[0]:tb[2]] == 0)); y, x = int(ys[3]) + tb[1], int(xs[3]) + tb[0]; bad[y, x] = (120, 120, 122)
    planted.append(dict(n=7, what="a ground pixel at mask 0 in the tip box, not one the rule names, made lighter", xy=[x, y], must_fail=["H1", "cond 4"]))
    # 8 the rule's left pixels in the tip box clamped all the same
    L = sel(P)
    if L.any():
        bad[L] = np.clip(bad[L], slo[L], shi[L])
        planted.append(dict(n=8, what="the %d pixels the rule had to leave in the tip box clamped all the same" % int(L.sum()), must_fail=["hold"]))
write("bad", bad, bm)
info["planted"] = planted
json.dump(info, open(ST + code + "_planted.json", "w"), indent=1)
print(json.dumps(info, indent=1))
