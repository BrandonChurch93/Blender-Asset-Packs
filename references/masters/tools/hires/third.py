"""Looks at places the count table names as possibly of the BD77 / SW127 kind. Reads only.
  python3 third.py CODE x0 y0 x1 y1 [name]   crops at 500 % into ../tries/CODE_third_<name>_{pair,marks}_500.png and numbers"""
import sys, os, json
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hires as h, ab
g8 = h.G.astype(np.uint8)

def main(code, win, name):
    D = ab.load(code); old = D["H8"]; m8 = D["m8"]
    D["outside"], _, _, _ = ab.true_outside(m8)
    Hi = old.astype(np.int16)
    beyond = np.maximum((Hi - D["hi"]).max(axis=2), (D["lo"] - Hi).max(axis=2))
    slo = np.minimum(D["U8"], g8); shi = np.maximum(D["U8"], g8)
    outspan = np.maximum((Hi - shi).max(axis=2), (slo.astype(np.int16) - Hi).max(axis=2))
    e = np.minimum(beyond, outspan) * (D["outside"] & (m8 <= 1))
    ins = (m8 >= 128).astype(np.uint8)
    band = (ins > 0) & (cv2.distanceTransform(ins, cv2.DIST_L2, 5) - 0.5 <= 2.0)
    diff = np.abs(Hi - D["U8"].astype(np.int16)).max(axis=2)
    x0, y0, x1, y1 = win; s = (slice(y0, y1), slice(x0, x1))
    sp = e[s]; b40 = (band & (diff > 40))[s]
    lum = old[s].astype(np.float32).mean(axis=2)
    brighter = (old[s].astype(np.int16).sum(axis=2) > D["U8"][s].astype(np.int16).sum(axis=2))
    fb = ab.frame_boxes(D, [win]); d = ab.dmap(old, D).max(axis=2)
    r = dict(window=win, specks_over_10=int((sp > 10).sum()), specks_over_30=int((sp > 30).sum()), specks_over_30_brighter_than_plain=int(((sp > 30) & brighter).sum()),
             speck_brightness_low_high=[int(lum[sp > 30].min()), int(lum[sp > 30].max())] if (sp > 30).any() else None,
             weapon_side_over_40=int(b40.sum()), weapon_side_over_60=int((band & (diff > 60))[s].sum()), weapon_side_over_40_darker_than_plain=int((b40 & ~brighter).sum()),
             px_at_0_0_0=int((old[s] == 0).all(axis=2).sum()), px_at_0_0_0_in_plain=int((D["U8"][s] == 0).all(axis=2).sum()),
             darkest_built=int(old[s].max(axis=2).min()), darkest_plain=int(D["U8"][s].max(axis=2).min()),
             lock_in_window=dict(largest=round(float(d[fb & D["wpn"]].max()), 2), px_over_12=int((d[fb & D["wpn"]] > 12).sum())))
    print(code, name, json.dumps(r), flush=True)
    pair = np.vstack([ab.label(ab.zoom(old, win), f"{code} as built, box {win} at 500 %"), ab.label(ab.zoom(D["U8"], win), "approved enlarged plainly")])
    mk = old.copy(); mk[band & (diff > 40)] = (255, 0, 0); mk[e > 30] = (0, 80, 255)
    marks = ab.label(ab.zoom(mk, win), "counted: weapon side over 40 red, ground-side specks over 30 blue")
    for k, im in (("pair", pair), ("marks", marks)):
        cv2.imwrite(os.path.join(h.OUT, "tries", f"{code}_third_{name}_{k}_500.png"), cv2.cvtColor(im, cv2.COLOR_RGB2BGR))
    p = os.path.join(h.OUT, "third_places.json"); o = json.load(open(p)) if os.path.exists(p) else {}
    o[f"{code} {name}"] = r; json.dump(o, open(p, "w"), indent=1)

if __name__ == "__main__":
    a = sys.argv[1:]
    for i in range(0, len(a), 6):
        main(a[i], [int(v) for v in a[i + 1:i + 5]], a[i + 5])
