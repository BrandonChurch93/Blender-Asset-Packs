#!/usr/bin/env python3
"""SW127 (or another code), named boxes, on the 2:16 AM files (before/): do the ground-side specks and the weapon-side
pixels far from the plain enlargement sit together? Reads only; writes results/<code>_partner.json.

speck   = ground side, counted by noblend's rule as more than 30 beyond (mask 0 or 1), my rewrite; speck4's kind beside it
partner = weapon side (outline mask 128 or more), worst channel more than 40 from the plain enlargement (L4, rounded to
          8 bits); given twice: within 2 px of the half-cover line (centre to centre, as the maker's band), and at any depth
A hi-res pixel lies on 1 or 2 frame pixels each way (hi-res pixel x covers frame pixels 3x // 5 and (3x + 2) // 5).
"same frame pixel" = some frame pixel holds a part of both; "touching" = frame pixels that share a side or a corner.

Second part, the question behind it: clamp ALL the true outside to the span (ground .. plain enlargement) and see which
weapon frame pixels then lie over max(12, their difference before). A speck under such a frame pixel cannot be mended
alone. One pass, no putting back."""
import sys, json, numpy as np, cv2
code = sys.argv[1] if len(sys.argv) > 1 else "SW127"
sys.argv = sys.argv[:1]
import mendcheck as mc
boxes = [j["box"] for j in json.load(open(mc.HIRES + "mend.json")).get(code, [])]
pb, mb, cb = mc.three(mc.HERE + "before/" + code + "/")
B = mc.rgb(pb); M = mc.grey(mb); Ap = mc.rgb(mc.approved_file(code)); al = mc.grey(mc.alpha_file(code))
HH, HW = B.shape[:2]; FH, FW = Ap.shape[:2]
U8 = np.clip(cv2.resize(Ap.astype(np.float32), (HW, HH), interpolation=cv2.INTER_LANCZOS4) + 0.5, 0, 255).astype(np.uint8)
from PIL import Image
U3 = np.asarray(Image.fromarray(Ap).resize((HW, HH), Image.LANCZOS)); la = 0.299 * U3[..., 0].astype(np.float32) + 0.587 * U3[..., 1] + 0.114 * U3[..., 2]; del U3
lo, hi = mc.local_range(Ap)
_, pn = mc.count_noblend(B, M, lo, hi); _, ps = mc.count_speck4(B, M, la)
S30 = np.zeros((HH, HW), bool); k = pn["e"] > 30; S30[pn["y"][k], pn["x"][k]] = True
S10 = np.zeros((HH, HW), bool); S10[pn["y"], pn["x"]] = True
S4 = np.zeros((HH, HW), bool); S4[ps["y"], ps["x"]] = True
off = np.abs(B.astype(np.int16) - U8.astype(np.int16)).max(axis=2)
ins = (M >= 128).astype(np.uint8)
depth = cv2.distanceTransform(ins, cv2.DIST_L2, 5)
W40b = (ins > 0) & (off > 40) & (depth <= 2.01); W40 = (ins > 0) & (off > 40); W25b = (ins > 0) & (off > 25) & (depth <= 2.01)

def to_frame(sel):
    """Frame pixels that hold a part of any chosen hi-res pixel."""
    ys, xs = np.nonzero(sel); f = np.zeros((FH, FW), bool)
    for fy in (ys * 3 // 5, np.minimum((ys * 3 + 2) // 5, FH - 1)):
        for fx in (xs * 3 // 5, np.minimum((xs * 3 + 2) // 5, FW - 1)):
            f[fy, fx] = True
    return f

def from_frame(f, ys, xs):
    """For hi-res pixels: does any frame pixel they lie on have the flag?"""
    r = np.zeros(len(ys), bool)
    for fy in (ys * 3 // 5, np.minimum((ys * 3 + 2) // 5, FH - 1)):
        for fx in (xs * 3 // 5, np.minimum((xs * 3 + 2) // 5, FW - 1)):
            r |= f[fy, fx]
    return r

k3 = np.ones((3, 3), np.uint8)
# second part: the full clamp of the true outside, one pass
n, lab, st, _ = cv2.connectedComponentsWithStats((M < 128).astype(np.uint8), connectivity=4)
big = st[:, cv2.CC_STAT_AREA] > 600; big[0] = False; outside = big[lab]; del lab
slo = np.minimum(U8, mc.G8); shi = np.maximum(U8, mc.G8)
C = B.copy(); take = outside & ((B < slo) | (B > shi)).any(axis=2); C[take] = np.clip(B[take], slo[take], shi[take])
wpn = al > 0
d0 = (np.abs(mc.reduce_area(B) - Ap.astype(np.float32)).max(axis=2)) * wpn
d1 = (np.abs(mc.reduce_area(C) - Ap.astype(np.float32)).max(axis=2)) * wpn
bad = d1 > np.maximum(12.0, d0) + 0.005                    # frame pixels the full clamp would push over the limit, or further over it

res = dict(code=code, files="the 2:16 AM files (before/)", plain="L4 (OpenCV INTER_LANCZOS4 on floating point, rounded to 8 bits)", boxes=[])
for bx in boxes:
    inb = np.zeros((HH, HW), bool); inb[bx[1]:bx[3], bx[0]:bx[2]] = True
    r = dict(box=bx)
    for wn, Wm in (("partner_within_2px_of_line_over_40", W40b), ("partner_any_depth_over_40", W40), ("partner_within_2px_of_line_over_25", W25b)):
        Wb = Wm & inb; FWp = to_frame(Wb); FWt = cv2.dilate(FWp.astype(np.uint8), k3) > 0
        dW = cv2.distanceTransform((~Wb).astype(np.uint8), cv2.DIST_L2, 5) if Wb.any() else np.full((HH, HW), 1e9, np.float32)
        q = dict(partner_px=int(Wb.sum()), frame_px_with_a_partner=int(FWp.sum()))
        for sn, Sm in (("over_30", S30), ("speck4", S4), ("over_10", S10)):
            Sb = Sm & inb; ys, xs = np.nonzero(Sb); FS = to_frame(Sb)
            same = from_frame(FWp, ys, xs); touch = from_frame(FWt, ys, xs); dd = dW[ys, xs]
            q[sn] = dict(speck_px=int(len(ys)), speck_px_with_partner_in_same_frame_px=int(same.sum()), speck_px_with_partner_in_same_or_touching_frame_px=int(touch.sum()),
                         speck_px_alone=int((~touch).sum()),
                         frame_px_with_a_speck=int(FS.sum()), of_them_with_a_partner_too=int((FS & FWp).sum()), of_them_with_a_partner_in_same_or_touching=int((FS & FWt).sum()),
                         frame_px_alone=int((FS & ~FWt).sum()),
                         hires_px_to_nearest_partner=dict(within_2=int((dd <= 2).sum()), within_3=int((dd <= 3).sum()), within_5=int((dd <= 5).sum()), median=round(float(np.median(dd)), 1) if len(dd) else None),
                         alone_at=[[int(x), int(y)] for y, x in zip(ys[~touch][:40], xs[~touch][:40])])
        # and the other way round: partners without a speck
        Sb = S30 & inb; FS = to_frame(Sb); FSt = cv2.dilate(FS.astype(np.uint8), k3) > 0; ys, xs = np.nonzero(Wb)
        q["partner_px_with_a_speck_over_30_in_same_or_touching_frame_px"] = int(from_frame(FSt, ys, xs).sum())
        r[wn] = q
    # the full clamp alone
    fb = np.zeros((FH, FW), bool); fb[max(0, bx[1] * 3 // 5 - 1):bx[3] * 3 // 5 + 2, max(0, bx[0] * 3 // 5 - 1):bx[2] * 3 // 5 + 2] = True
    cl = dict(ground_side_px_the_clamp_would_change=int((take & inb).sum()), frame_px_pushed_over_max_12_or_old=int((bad & fb).sum()))
    for sn, Sm in (("over_30", S30), ("speck4", S4), ("over_10", S10)):
        ys, xs = np.nonzero(Sm & inb); u = from_frame(bad, ys, xs)
        w40 = from_frame(to_frame(W40b & inb), ys, xs)
        cl[sn] = dict(speck_px=int(len(ys)), under_a_frame_px_the_clamp_would_push_over=int(u.sum()), free_to_mend_alone=int((~u).sum()),
                      of_the_pushed_over_with_partner_in_same_frame_px=int((u & w40).sum()), of_the_free_with_partner_in_same_frame_px=int((~u & w40).sum()))
    r["full_clamp_alone_one_pass"] = cl
    res["boxes"].append(r)
res["whole_picture"] = dict(over_30=int(S30.sum()), speck4=int(S4.sum()), over_10=int(S10.sum()), partner_within_2px_over_40=int(W40b.sum()), partner_any_depth_over_40=int(W40.sum()),
                            ground_side_px_the_clamp_would_change=int(take.sum()), frame_px_pushed_over_max_12_or_old=int(bad.sum()))
ys, xs = np.nonzero(S30); u = from_frame(bad, ys, xs); FWt = cv2.dilate(to_frame(W40b).astype(np.uint8), k3) > 0; t = from_frame(FWt, ys, xs)
res["whole_picture"].update(over_30_under_a_frame_px_the_clamp_would_push_over=int(u.sum()), over_30_with_partner_in_same_or_touching_frame_px=int(t.sum()))
res["run_at"] = mc.now()
json.dump(res, open(mc.HERE + "results/%s_partner.json" % code, "w"), indent=1)
for r in res["boxes"]:
    print(r["box"])
    for wn in ("partner_within_2px_of_line_over_40", "partner_any_depth_over_40", "partner_within_2px_of_line_over_25"):
        q = r[wn]; print(" ", wn, "px", q["partner_px"], "frame px", q["frame_px_with_a_partner"], "| partners with a speck near:", q["partner_px_with_a_speck_over_30_in_same_or_touching_frame_px"])
        for sn in ("over_30", "speck4", "over_10"):
            s = q[sn]; print("    %-8s px %3d: same %3d, same or touching %3d, alone %3d | frame px %3d: same %3d, s/t %3d, alone %3d | nearest partner <=2: %d <=3: %d <=5: %d median %s" % (
                sn, s["speck_px"], s["speck_px_with_partner_in_same_frame_px"], s["speck_px_with_partner_in_same_or_touching_frame_px"], s["speck_px_alone"], s["frame_px_with_a_speck"], s["of_them_with_a_partner_too"],
                s["of_them_with_a_partner_in_same_or_touching"], s["frame_px_alone"], s["hires_px_to_nearest_partner"]["within_2"], s["hires_px_to_nearest_partner"]["within_3"], s["hires_px_to_nearest_partner"]["within_5"], s["hires_px_to_nearest_partner"]["median"]))
    print("  full clamp alone:", json.dumps(r["full_clamp_alone_one_pass"]))
print("whole picture:", json.dumps(res["whole_picture"]))
