#!/usr/bin/env python3
"""Round 15, part 2, second layout for the goblin scene (SC4, take 2).

Why: take 1 used a mixed layout (the finished round 14 picture with two goblins painted out and two cut-outs pasted in)
and came back with all five goblins redrawn (other faces, other outfits, the brute without its pot helmet, the
bone-wearer's dagger in the other hand, the sneak hanging from a bough). The two wraith scenes of the same round, made
from a clean collage of cut-outs on a plain gradient, kept every creature. So the goblin layout is rebuilt the same way:
the five single-creature finals (round 13 G2, G3, G4; round 15 G1, G5), cut out, nothing mirrored, on a plain dusk
gradient, in the positions of the first layout (which are the round 14 positions for the three goblins that stay)."""
import json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
HERE = os.path.dirname(os.path.abspath(__file__))
R13 = os.path.join(os.path.dirname(HERE), "round-13")
sys.path.insert(0, R13); sys.path.insert(0, HERE)
import make_layout as ml            # cutout() of a round 13 final
import make_layout15 as l15         # cut() of a round 15 final
W, H = 2752, 1536
MIST = np.array([96, 104, 104], np.float32)
# code, source round, height px, left x, top y, haze, stands on the ground, ground shadow y (airborne)
ITEMS = [
 ("G4", 13, 470, 1420, 559, 0.16, True, None),      # bone-wearer: back, centre, smallest
 ("G1", 15, 480, 1560, 15, 0.04, False, 1130),      # sneak: upper right, in the air
 ("G5", 15, 600, 30, 600, 0.0, True, None),         # thief: left, running on the ground
 ("G3", 13, 800, 1900, 500, 0.0, True, None),       # brute: right, charging
 ("G2", 13, 930, 560, 48, 0.0, False, 1330),        # scrapper: left of centre, in the air, nearest and largest
]

def backdrop(hz=0.455):
    y = np.linspace(0, 1, H)[:, None]
    top, hor, low = np.array([44, 56, 62], np.float32), np.array([150, 142, 130], np.float32), np.array([54, 46, 40], np.float32)
    t = np.clip(y / hz, 0, 1) ** 1.6; sky = top + (hor - top) * t[..., None]
    g = np.clip((y - hz) / (1 - hz), 0, 1) ** 0.8; ground = hor + (low - hor) * g[..., None]
    return np.repeat(np.where(y[..., None] < hz, sky, ground), W, axis=1).astype(np.float32)

def shadow(canvas, cx, cy, rx, ry, k=0.5):
    sh = np.zeros((H, W), np.float32); yy, xx = np.ogrid[:H, :W]
    sh[((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1] = k
    sh = ndi.gaussian_filter(sh, 14)[..., None]
    return canvas * (1 - sh) + np.array([20, 18, 16], np.float32) * sh

def build():
    canvas = backdrop(); placed = {}
    for code, rnd, hpx, x, y, haze, ground, shy in ITEMS:
        cut = ml.cutout(code) if rnd == 13 else l15.cut(code)
        s = hpx / cut.size[1]; cut = cut.resize((round(cut.size[0] * s), hpx), Image.LANCZOS)
        c = np.asarray(cut).astype(np.float32); rgb, al = c[..., :3], c[..., 3:] / 255.0
        rgb = rgb * (1 - haze) + MIST * haze; w, h = cut.size
        if ground: canvas = shadow(canvas, x + w // 2, y + h - 6, int(w * 0.44), max(10, int(h * 0.045)))
        elif shy: canvas = shadow(canvas, x + w // 2, shy, int(w * 0.34), max(10, int(h * 0.035)), 0.36)
        xa, ya = max(0, x), max(0, y); xb, yb = min(W, x + w), min(H, y + h)
        sub = (slice(ya - y, yb - y), slice(xa - x, xb - x)); dst = (slice(ya, yb), slice(xa, xb))
        canvas[dst] = canvas[dst] * (1 - al[sub]) + rgb[sub] * al[sub]
        placed[code] = dict(source_round=rnd, box=[x, y, x + w, y + h], height_px=hpx, haze=haze, on_ground=ground,
                            cropped_by_frame=bool(x < 0 or y < 0 or x + w > W or y + h > H))
    im = Image.fromarray(np.clip(np.rint(canvas), 0, 255).astype(np.uint8))
    im.save(os.path.join(HERE, "layout", "SC4B-layout.jpg"), quality=93, subsampling=0)
    json.dump(placed, open(os.path.join(HERE, "layout", "SC4B-layout.json"), "w"), indent=1)
    im.resize((1376, 768), Image.LANCZOS).save(os.path.join(HERE, "view", "SC4B-layout-small.jpg"), quality=90)
    print(im.size, json.dumps(placed))

if __name__ == "__main__": build()
