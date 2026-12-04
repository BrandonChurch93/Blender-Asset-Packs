#!/usr/bin/env python3
"""The count table of the maker (mw/hires/ab_counts.json), over-30 and over-10 ground-side specks, counted again by me.
  A   the table's own rule, written again from its text: true outside (ground at half cover joined edge to edge in a region
      of more than 600 px), mask 0 or 1, more than T outside the span ground..plain enlargement (Lanczos 4 lobes, 8 bit) in
      the worst channel AND more than T beyond the approved picture's lowest / highest within one frame pixel (3 x 3),
      hi-res pixel i -> frame pixel i * 3 // 5 (whole numbers)
  A2  the same, but the frame pixel taken as OpenCV's nearest-neighbour resize takes it (as the maker's code does)
  B   my earlier rewrite of noblend's rule (mask 0 or 1, beyond a blend by the mask instead of the span to the plain)
  python3 recount.py CODE...  -> results/recount.json. Reads only."""
import sys, json, os, numpy as np, cv2
codes = sys.argv[1:]; sys.argv = sys.argv[:1]
import mendcheck as mc
T = json.load(open(mc.HIRES + "ab_counts.json")); f = mc.HERE + "results/recount.json"; res = json.load(open(f)) if os.path.exists(f) else {}
for code in codes:
    pb, mb, cb = mc.three(mc.HIRES + code + "/out/"); P = mc.rgb(pb); M = mc.grey(mb); Ap = mc.rgb(mc.approved_file(code))
    HH, HW = P.shape[:2]; lo, hi = mc.local_range(Ap)
    U = np.clip(cv2.resize(Ap.astype(np.float32), (HW, HH), interpolation=cv2.INTER_LANCZOS4) + 0.5, 0, 255).astype(np.uint8)
    k, lab, st, _ = cv2.connectedComponentsWithStats((M < 128).astype(np.uint8), connectivity=4)
    big = st[:, cv2.CC_STAT_AREA] > 600; big[0] = False; outside = big[lab]
    Pi = P.astype(np.int16); g = mc.G8
    slo = np.minimum(U, g).astype(np.int16); shi = np.maximum(U, g).astype(np.int16)
    outspan = np.maximum((Pi - shi).max(axis=2), (slo - Pi).max(axis=2))
    bey = mc.beyond_range(P, lo, hi)                                                     # i * 3 // 5
    iy = cv2.resize(np.arange(Ap.shape[0], dtype=np.float32).reshape(-1, 1), (1, HH), interpolation=cv2.INTER_NEAREST)[:, 0].astype(int)
    ix = cv2.resize(np.arange(Ap.shape[1], dtype=np.float32).reshape(1, -1), (HW, 1), interpolation=cv2.INTER_NEAREST)[0].astype(int)
    ny = int((iy != np.arange(HH) * 3 // 5).sum()); nx = int((ix != np.arange(HW) * 3 // 5).sum())
    bey2 = np.full((HH, HW), -32768, np.int16)
    for c in range(3):
        np.maximum(bey2, Pi[..., c] - hi[..., c][iy[:, None], ix[None, :]], out=bey2); np.maximum(bey2, lo[..., c][iy[:, None], ix[None, :]].astype(np.int16) - Pi[..., c], out=bey2)
    sel = outside & (M <= 1)
    eA = np.minimum(bey, outspan) * sel; eA2 = np.minimum(bey2, outspan) * sel
    rB, ptsB = mc.count_noblend(P, M, lo, hi)
    t = T[code]["ground_side_specks"]
    A30, A230 = eA > 30, eA2 > 30
    ys, xs = np.nonzero(A30 ^ A230)
    r = dict(table=dict(over_10=t["over_10"], over_30=t["over_30"], largest=t["largest"]),
             A_my_rewrite=dict(over_10=int((eA > 10).sum()), over_30=int(A30.sum()), largest=int(eA.max())),
             A2_with_the_makers_frame_pixel=dict(over_10=int((eA2 > 10).sum()), over_30=int(A230.sum()), largest=int(eA2.max())),
             B_noblend_rule=dict(over_10=rB["over_10"], over_30=rB["over_30"], largest=rB["largest"]),
             rows_where_the_two_frame_pixel_rules_differ=ny, columns=nx, first_rows=[int(v) for v in np.nonzero(iy != np.arange(HH) * 3 // 5)[0][:6]], first_columns=[int(v) for v in np.nonzero(ix != np.arange(HW) * 3 // 5)[0][:6]],
             over_30_px_counted_by_one_and_not_the_other=[dict(xy=[int(x), int(y)], mine=bool(A30[y, x]), makers=bool(A230[y, x]), beyond_mine=int(bey[y, x]), beyond_makers=int(bey2[y, x]), outside_span=int(outspan[y, x])) for y, x in zip(ys, xs)][:20],
             over_10_px_counted_by_one_and_not_the_other=int(((eA > 10) ^ (eA2 > 10)).sum()),
             # B against A: who counts what the other does not, over 30
             mask_0_or_1_not_in_true_outside_over_30_by_B=None)
    eB = np.zeros((HH, HW), np.float32); eB[ptsB["y"], ptsB["x"]] = ptsB["e"]; B30 = eB > 30
    r["B_and_A_over_30"] = dict(both=int((B30 & A30).sum()), only_B=int((B30 & ~A30).sum()), only_A=int((A30 & ~B30).sum()), only_B_not_in_true_outside=int((B30 & ~A30 & ~outside).sum()),
                                only_B_in_true_outside=int((B30 & ~A30 & outside).sum()), only_A_first=[[int(x), int(y)] for y, x in list(zip(*np.nonzero(A30 & ~B30)))[:5]])
    del r["mask_0_or_1_not_in_true_outside_over_30_by_B"]
    res[code] = r; print(code, json.dumps(r), flush=True)
json.dump(res, open(f, "w"), indent=1)
