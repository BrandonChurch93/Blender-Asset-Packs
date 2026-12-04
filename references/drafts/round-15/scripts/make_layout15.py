#!/usr/bin/env python3
"""Round 15, part 2: the layout pictures for the goblin scene (SC4) and the two wraith scenes (SC5 look A, SC6 look B).

SC4: the round 14 goblin scene, which Brandon found "not bad", with the two goblins he named as out of place taken out
(the thief at the far left and the sneak at the bottom middle, with the thief's ground shadow; the holes are filled with
a blur of what surrounds them) and the two redrawn goblins of round 15 pasted in: the thief, now running straight at
the camera, on the left, and the sneak, now dropping through the air, at the upper right. The scrapper, the bone-wearer
and the brute are untouched. Sizes follow the perspective of that picture (horizon at y = 699; a standing goblin whose
feet are at ground line y is about 1.33 x (y - 699) px tall).
SC5 and SC6: the three wraith singles of one look, cut out (nothing mirrored) and placed by hand on a plain night
gradient, in the positions of the round 14 head-on picture: king left and further back, lantern-bearer in the middle
and nearest, reaper right, diving.
Each layout is image 1 of its scene picture. Usage: make_layout15.py [SC4 SC5 SC6]"""
import json, os, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 2752, 1536
R14 = os.path.join(os.path.dirname(HERE), "round-14", "gen", "SC1-goblin-scene.png")
MEAS = json.load(open(os.path.join(HERE, "final", "measures.json")))

def cut(code):
    """The cut-out written by finish15.py, with the last small pockets of background made transparent as well: pixels that
    are light (but not pure white, which is the glow), colourless and close to the picture's own background colour, in patches of at most 4000 px. (For the layout
    only; the delivered single-creature pictures are not treated this way.)"""
    im = Image.open(os.path.join(HERE, "work", f"cut-{code}.png")).convert("RGBA"); a = np.asarray(im).astype(np.float32)
    bg = np.array(MEAS[code]["background_rgb_as_generated"], np.float32); rgb = a[..., :3]
    cand = (np.abs(rgb - bg).max(2) <= 14) & ((rgb.max(2) - rgb.min(2)) <= 14) & (rgb.max(2) <= 249) & (a[..., 3] > 0)
    lab, n = ndi.label(cand)
    if n:
        area = ndi.sum(cand, lab, np.arange(1, n + 1)); small = np.isin(lab, [i + 1 for i, ar in enumerate(area) if ar <= 4000])
        soft = ndi.gaussian_filter(ndi.binary_dilation(small, iterations=1).astype(np.float32), 0.8)
        a[..., 3] = a[..., 3] * (1 - np.clip(soft * 1.4, 0, 1))
    return Image.fromarray(np.clip(np.rint(a), 0, 255).astype(np.uint8), "RGBA")

def paste(canvas, code, hpx, x, y, haze=0.0, mist=(60, 72, 92)):
    c = cut(code); s = hpx / c.size[1]; c = c.resize((round(c.size[0] * s), hpx), Image.LANCZOS)
    a = np.asarray(c).astype(np.float32); rgb, al = a[..., :3], a[..., 3:] / 255.0
    rgb = rgb * (1 - haze) + np.array(mist, np.float32) * haze
    w, h = c.size; xa, ya = max(0, x), max(0, y); xb, yb = min(W, x + w), min(H, y + h)
    sub = (slice(ya - y, yb - y), slice(xa - x, xb - x)); dst = (slice(ya, yb), slice(xa, xb))
    canvas[dst] = canvas[dst] * (1 - al[sub]) + rgb[sub] * al[sub]
    return dict(box=[x, y, x + w, y + h], height_px=hpx, haze=haze, cropped_by_frame=bool(x < 0 or y < 0 or x + w > W or y + h > H))

def night():
    y = np.linspace(0, 1, H)[:, None]
    top, fog, low = np.array([16, 20, 34], np.float32), np.array([62, 74, 96], np.float32), np.array([14, 16, 22], np.float32)
    hz = 0.80
    t = np.clip(y / hz, 0, 1) ** 1.8; up = top + (fog - top) * t[..., None]
    g = np.clip((y - hz) / (1 - hz), 0, 1) ** 0.9; dn = fog + (low - fog) * g[..., None]
    return np.repeat(np.where(y[..., None] < hz, up, dn), W, axis=1).astype(np.float32)

# SC4: what is taken out of the round 14 picture (polygons in its pixels)
OUT = dict(
 thief=[(0, 550), (610, 550), (610, 872), (735, 884), (735, 1120), (0, 1170)],
 thief_shadow=[(0, 1185), (640, 1185), (640, 1300), (590, 1490), (0, 1490)],
 sneak=[(1265, 965), (1335, 950), (1392, 985), (1400, 912), (1562, 912), (1582, 958), (1684, 926), (1694, 1004), (1640, 1062),
        (1720, 1092), (1985, 1140), (1985, 1536), (1265, 1536)],
)
# code, cut-out height, left x, top y, haze
PLACE = {
 "SC4": [("G5", 600, 30, 600, 0.0), ("G1", 480, 1560, 15, 0.0)],
 "SC5": [("WA1", 1000, 20, 30, 0.12), ("WA3", 760, 1930, 20, 0.12), ("WA2", 1240, 680, 170, 0.0)],
 "SC6": [("WB1", 980, 10, 30, 0.12), ("WB3", 880, 1960, 20, 0.12), ("WB2", 1240, 690, 170, 0.0)],
}

def build(name):
    placed = {}
    if name == "SC4":
        base = np.asarray(Image.open(R14).convert("RGB")).astype(np.float32)
        m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
        for poly in OUT.values(): d.polygon(poly, fill=255)
        rem = np.asarray(m) > 0
        big = ndi.binary_dilation(rem, iterations=8)
        k = 8; small = cv2.resize(base.astype(np.uint8), (W // k, H // k), interpolation=cv2.INTER_AREA)
        msmall = (cv2.resize(big.astype(np.uint8) * 255, (W // k, H // k), interpolation=cv2.INTER_AREA) > 0).astype(np.uint8) * 255
        fill = cv2.inpaint(small, msmall, 6, cv2.INPAINT_TELEA)
        fill = cv2.GaussianBlur(cv2.resize(fill, (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 18).astype(np.float32)
        al = ndi.gaussian_filter(big.astype(np.float32), 12)[..., None]
        canvas = base * (1 - al) + fill * al
        placed["taken_out"] = {k: v for k, v in OUT.items()}
    else:
        canvas = night()
    for code, hpx, x, y, haze in PLACE[name]:
        placed[code] = paste(canvas, code, hpx, x, y, haze)
    im = Image.fromarray(np.clip(np.rint(canvas), 0, 255).astype(np.uint8))
    os.makedirs(os.path.join(HERE, "layout"), exist_ok=True)
    im.save(os.path.join(HERE, "layout", f"{name}-layout.jpg"), quality=93, subsampling=0)
    json.dump(placed, open(os.path.join(HERE, "layout", f"{name}-layout.json"), "w"), indent=1)
    im.resize((1376, 768), Image.LANCZOS).save(os.path.join(HERE, "view", f"{name}-layout-small.jpg"), quality=90)
    print(name, im.size, json.dumps(placed))

if __name__ == "__main__":
    for n in (sys.argv[1:] or list(PLACE)): build(n)
