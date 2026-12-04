#!/usr/bin/env python3
"""A third look for a fourth: where does the frame average of the hi-res picture stand furthest from the approved picture?
Per weapon (files before the mend): weapon frame px over 6, 8, 12 levels, and each cell of 100 hi-res px (60 frame px) with a
frame px over 8 or three over 6; for each such px, is it within 2 frame px of the cut-out line.
  python3 lock8.py [CODE...] -> results/lock8.json. Reads only."""
import sys, os, json, numpy as np, cv2
codes = sys.argv[1:]; sys.argv = sys.argv[:1]
import mendcheck as mc
BOXES = {"SW127": [1515, 5945, 1995, 6147], "BD77": [2243, 5901, 2669, 6147], "TR94": [1500, 5890, 2160, 6165]}
codes = codes or sorted(c for c in os.listdir(mc.HERE + "before/") if os.path.isdir(mc.HERE + "before/" + c))
res = {}
for code in codes:
    pb, mb, cb = mc.three(mc.HERE + "before/" + code + "/"); P = mc.rgb(pb); Ap = mc.rgb(mc.approved_file(code)); alpha = mc.grey(mc.alpha_file(code)); wpn = alpha > 0
    dif = np.abs(mc.reduce_area(P) - Ap.astype(np.float32)).max(axis=2) * wpn
    a = (alpha > 127).astype(np.uint8); k5 = np.ones((5, 5), np.uint8); edge = (cv2.dilate(a, k5) > 0) & (cv2.erode(a, k5) == 0)
    FH, FW = dif.shape; cells = []; bx = BOXES.get(code)
    for cy in range(0, FH, 60):
        for cx in range(0, FW, 60):
            d = dif[cy:cy + 60, cx:cx + 60]; n6, n8 = int((d > 6).sum()), int((d > 8).sum())
            if n8 >= 1 or n6 >= 3:
                hb = [cx * 5 // 3, cy * 5 // 3, (cx + 60) * 5 // 3, (cy + 60) * 5 // 3]
                inside = bool(bx and hb[2] > bx[0] and hb[0] < bx[2] and hb[3] > bx[1] and hb[1] < bx[3])
                cells.append(dict(cell=hb, over_6=n6, over_8=n8, largest=round(float(d.max()), 2), of_them_at_the_line=int(((d > 6) & edge[cy:cy + 60, cx:cx + 60]).sum()), in_a_mended_box=inside))
    r = dict(over_6=int((dif > 6).sum()), over_8=int((dif > 8).sum()), over_12=int((dif > 12).sum()), over_6_at_the_line=int(((dif > 6) & edge).sum()), largest=round(float(dif.max()), 2), cells=cells,
             cells_outside_the_boxes=[c for c in cells if not c["in_a_mended_box"]])
    res[code] = r
    print(code, "over 6 / 8 / 12: %d / %d / %d  (over 6 at the line %d)  largest %.2f   cells %d, outside the boxes %d" % (r["over_6"], r["over_8"], r["over_12"], r["over_6_at_the_line"], r["largest"], len(cells), len(r["cells_outside_the_boxes"])), flush=True)
    for c in r["cells_outside_the_boxes"]: print("    ", json.dumps(c))
json.dump(res, open(mc.HERE + "results/lock8.json", "w"), indent=1)
