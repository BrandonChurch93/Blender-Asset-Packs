"""How many level 2 plates would all 17 weapons need? Counts only; renders nothing.
Plates of 801x597 frame pixels (lying frame BD201: worked turned, as the join does), overlapping by about a fifth (step 640x477),
laid over the weapon's bounding box. A plate counts if at least 2 % of it is weapon.
"Dense" = the plate's fine detail (RMS of grey minus its blur, sigma 3, over its weapon pixels, in the approved picture)
is at least that of the least dense of the six pilot plates."""
import sys, os, json, math, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hires as h, level2 as L2
PW, PH, SX, SY = 801, 597, 640, 477
CODES = "SW187 SW127 BD201 TR157 SW184 SW190 SW218 SW216 BD191 BD197 BD77 BD140 TR251 TR287 TR284 TR94 TR54".split()

def tiles(code):
    A8, al8, tall = h.load_weapon(code)
    g = cv2.cvtColor(A8, cv2.COLOR_RGB2GRAY).astype(np.float32)
    f2 = (g - cv2.GaussianBlur(g, (0, 0), 3.0)) ** 2
    w = al8 > 127
    ys, xs = np.nonzero(w); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    nx = max(1, math.ceil((x1 - x0 - PW) / SX) + 1); ny = max(1, math.ceil((y1 - y0 - PH) / SY) + 1)
    out = []
    for j in range(ny):
        for i in range(nx):
            tx = int(min(max(0, x0 + i * SX if nx > 1 else (x0 + x1 - PW) // 2), w.shape[1] - PW))
            ty = int(min(max(0, y0 + j * SY if ny > 1 else (y0 + y1 - PH) // 2), w.shape[0] - PH))
            ww = w[ty:ty + PH, tx:tx + PW]
            if ww.mean() < 0.02:
                continue
            out.append((tx, ty, float(ww.mean()), float(np.sqrt(f2[ty:ty + PH, tx:tx + PW][ww].mean()))))
    return out, (A8, al8, f2, w)

def main():
    plan = json.load(open(os.path.join(L2.P2, "plates.json")))
    pilot = []
    for code in ("SW187", "TR287"):
        _, (A8, al8, f2, w) = tiles(code)
        for p in plan[code]["plates"]:
            ww = w[p["y"]:p["y"] + p["h"], p["x"]:p["x"] + p["w"]]
            pilot.append(float(np.sqrt(f2[p["y"]:p["y"] + p["h"], p["x"]:p["x"] + p["w"]][ww].mean())))
    thr = min(pilot)
    res = {"pilot_plate_fine_detail_rms": [round(v, 2) for v in pilot], "dense_threshold": round(thr, 2), "weapons": {}}
    tw = td = 0
    for code in CODES:
        t, _ = tiles(code)
        nd = sum(1 for x in t if x[3] >= thr)
        res["weapons"][code] = dict(plates_whole_weapon=len(t), plates_dense_only=nd)
        tw += len(t); td += nd
        print(code, len(t), nd, flush=True)
    res["total_whole"] = tw; res["total_dense"] = td
    json.dump(res, open(os.path.join(L2.P2, "estimate.json"), "w"), indent=1)
    print("pilot", res["pilot_plate_fine_detail_rms"], "threshold", res["dense_threshold"], "whole", tw, "dense", td)

if __name__ == "__main__":
    main()
