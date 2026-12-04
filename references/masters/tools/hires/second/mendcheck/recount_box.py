#!/usr/bin/env python3
"""SW127 before the mend, the mended box [1515,5945,1995,6147]: the over-30 count by the table's rule (A) and by my rewrite
of noblend's rule (B), and the pixels one counts and the other does not. Reads only. -> results/recount_box.json"""
import sys, json, numpy as np, cv2
sys.argv = sys.argv[:1]
import mendcheck as mc
code = "SW127"; x0, y0, x1, y1 = mc.HELD_BOXES[code] if not isinstance(mc.HELD_BOXES[code][0], list) else mc.HELD_BOXES[code][0]
pb, mb, cb = mc.three(mc.HERE + "before/" + code + "/"); P = mc.rgb(pb); M = mc.grey(mb); Ap = mc.rgb(mc.approved_file(code))
HH, HW = P.shape[:2]; lo, hi = mc.local_range(Ap)
U = np.clip(cv2.resize(Ap.astype(np.float32), (HW, HH), interpolation=cv2.INTER_LANCZOS4) + 0.5, 0, 255).astype(np.uint8)
k, lab, st, _ = cv2.connectedComponentsWithStats((M < 128).astype(np.uint8), connectivity=4)
big = st[:, cv2.CC_STAT_AREA] > 600; big[0] = False; outside = big[lab]
Pi = P.astype(np.int16); g = mc.G8
outspan = np.maximum((Pi - np.maximum(U, g).astype(np.int16)).max(axis=2), (np.minimum(U, g).astype(np.int16) - Pi).max(axis=2))
bey = mc.beyond_range(P, lo, hi)
eA = np.minimum(bey, outspan) * (outside & (M <= 1)); A30 = eA > 30
rB, pts = mc.count_noblend(P, M, lo, hi); eB = np.zeros((HH, HW), np.float32); eB[pts["y"], pts["x"]] = pts["e"]; B30 = eB > 30
inb = np.zeros((HH, HW), bool); inb[y0:y1, x0:x1] = True
inb2 = np.zeros((HH, HW), bool); inb2[y0:y1 + 1, x0:x1 + 1] = True
r = dict(whole=dict(A=int(A30.sum()), B=int(B30.sum())), in_the_box=dict(A=int((A30 & inb).sum()), B=int((B30 & inb).sum())),
         in_the_box_last_row_and_column_counted_in=dict(A=int((A30 & inb2).sum()), B=int((B30 & inb2).sum())),
         in_the_box_both=int((A30 & B30 & inb).sum()), only_A=int((A30 & ~B30 & inb).sum()), only_B=int((B30 & ~A30 & inb).sum()),
         only_A_px=[dict(xy=[int(x), int(y)], mask=int(M[y, x]), picture=P[y, x].tolist(), plain=U[y, x].tolist(), A=int(eA[y, x]), B=round(float(eB[y, x]), 1), beyond=int(bey[y, x]), outside_span=int(outspan[y, x])) for y, x in zip(*np.nonzero(A30 & ~B30 & inb))][:12],
         only_B_px=[dict(xy=[int(x), int(y)], mask=int(M[y, x]), picture=P[y, x].tolist(), plain=U[y, x].tolist(), A=int(eA[y, x]), B=round(float(eB[y, x]), 1), beyond=int(bey[y, x]), outside_span=int(outspan[y, x]), true_outside=bool(outside[y, x])) for y, x in zip(*np.nonzero(B30 & ~A30 & inb))][:12])
# what B's surplus over A is made of, whole picture, after the mend is in recount.json; here before
onlyB = B30 & ~A30
r["whole_only_B"] = dict(px=int(onlyB.sum()), not_in_true_outside=int((onlyB & ~outside).sum()), plain_itself_off_the_ground_so_span_is_wider=int((onlyB & outside & (outspan <= 30)).sum()))
json.dump(r, open(mc.HERE + "results/recount_box.json", "w"), indent=1); print(json.dumps(r))
