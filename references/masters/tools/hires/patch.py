"""Look at the enlarged-only areas of a weapon: each one at 100 % with what is round it, and its middle at 300 %.
  python3 patch.py CODE            -> ../CODE/look/area_<n>.jpg  (n as in the notes)
Reads the built picture and measures.json; writes only into ../CODE/look/."""
import sys, os, json, glob
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hires as h
K = 5 / 3
for code in sys.argv[1:]:
    od = os.path.join(h.OUT, code, "out")
    m = json.load(open(os.path.join(od, "measures.json")))
    H8 = h.rd(glob.glob(os.path.join(od, "*front view at rendered resolution*x*.png"))[0])
    HH, HW = H8.shape[:2]
    for n, a in enumerate(m["enlarged_only_areas"], 1):
        x0, y0, x1, y1 = [int(round(v * K)) for v in a["box"]]
        cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
        w, hh = 480, 480                                  # 100 % view, the box in the middle
        X0, Y0 = int(min(max(0, cx - w // 2), HW - w)), int(min(max(0, cy - hh // 2), HH - hh))
        left = H8[Y0:Y0 + hh, X0:X0 + w].copy()
        # corner ticks only, so the box's own pixels stay clean
        for (px, py) in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
            qx, qy = px - X0, py - Y0
            if 0 <= qx < w and 0 <= qy < hh:
                cv2.drawMarker(left, (qx, qy), (255, 255, 0), cv2.MARKER_CROSS, 14, 1)
        zw, zh = 160, 160                                 # 300 % view of the box's middle
        ZX, ZY = int(min(max(0, cx - zw // 2), HW - zw)), int(min(max(0, cy - zh // 2), HH - zh))
        right = cv2.resize(H8[ZY:ZY + zh, ZX:ZX + zw], None, fx=3, fy=3, interpolation=cv2.INTER_NEAREST)
        out = np.hstack([left, np.full((hh, 8, 3), 34, np.uint8), right])
        p = os.path.join(h.OUT, code, "look", f"area_{n}.jpg")
        cv2.imwrite(p, cv2.cvtColor(out, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 94])
        print(code, n, a["box"], a["area_px"], a.get("fine_detail_rms_inside"), a.get("fine_detail_rms_round_it"), p)
