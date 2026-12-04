"""Does a level 2 plate hold finer detail than what it was given? Direct test, no join.
The plate's input (cut from level 1, 1335x995) is enlarged to the plate's size (2400x1792) and compared
with the plate on weapon pixels: fine-detail energy in three bands of size
 band A: finer than the 2x picture can hold (lost when the plate is reduced 3x -> 2x)
 band B: between level 1 size (5/3) and 2x
 band C: between the approved size and level 1 size
python3 level2_plate_check.py CODE"""
import sys, os, json, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hires as h, level2 as L2

def bands(img, wm):
    g = img.astype(np.float32)
    H, W = g.shape[:2]
    def lp(f):  # area reduce by factor f and bring back
        s = cv2.resize(g, (int(round(W / f)), int(round(H / f))), interpolation=cv2.INTER_AREA)
        return cv2.resize(s, (W, H), interpolation=cv2.INTER_CUBIC)
    l2, l1, l0 = lp(1.5), lp(1.8), lp(3.0)
    r = lambda d: float(np.sqrt(((d ** 2).mean(axis=2))[wm].mean()))
    return dict(A_finer_than_2x=round(r(g - l2), 3), B_level1_to_2x=round(r(l2 - l1), 3), C_approved_to_level1=round(r(l1 - l0), 3))

def main(code):
    P = json.load(open(os.path.join(L2.P2, "plates.json")))[code]
    out = []
    for p in P["plates"]:
        if not os.path.exists(p["out"] + ".png"):
            continue
        pl = h.rd(p["out"] + ".png"); gi = h.rd(p["file"])
        up = cv2.resize(gi, (pl.shape[1], pl.shape[0]), interpolation=cv2.INTER_LANCZOS4)
        wm = (np.abs(up.astype(np.int16) - np.array([110, 110, 112])).max(axis=2) > 12)
        wm = cv2.erode(wm.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
        a, b = bands(pl, wm), bands(up, wm)
        out.append(dict(plate=p["n"], plate_bands=a, input_enlarged_bands=b, ratio={k: round(a[k] / max(b[k], 1e-6), 2) for k in a}))
        print(code, "plate", p["n"], "plate", a, "| its input enlarged", b, "| ratio", out[-1]["ratio"])
    json.dump(out, open(os.path.join(L2.P2, code, "plate_check.json"), "w"), indent=1)

if __name__ == "__main__":
    for c in sys.argv[1:]:
        main(c)
