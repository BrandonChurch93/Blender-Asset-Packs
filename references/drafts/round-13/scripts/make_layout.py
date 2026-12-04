#!/usr/bin/env python3
"""Round 13: a rough layout collage of the frozen moment, built from the nine posed finals.

Why: the first three moment pictures (M1 to M3) were drawn from words and the line-up sheets, and each came back as an
evenly spaced row at one distance. Here the composition is set by hand: every creature is cut out of its own final and
placed at a chosen size, position and depth, with overlaps, on a plain misty backdrop. The collage is image 1 of the
next moment picture (M4); the model is asked to keep the placement and make one coherent frame of it.
Nothing is mirrored: each cut-out is the statue as drawn, so the collage is an honest preview of placing the nine models.
Usage: make_layout.py [name]   (name picks a layout from LAYOUTS; default M4)"""
import json, os, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import finish_finals as ff
W, H = 2752, 1536
MIST = np.array([168, 172, 178], np.float32)
SRC = {c: s for c, s, _, _ in ff.FINALS}; FLOOR = {c: f for c, _, _, f in ff.FINALS}

def cutout(code):
    a = np.asarray(Image.open(os.path.join(HERE, "gen", SRC[code])).convert("RGB")).astype(np.float32)
    _, B, _ = ff.clean(a, FLOOR[code])
    fg = ndi.binary_erosion(~B, iterations=1)
    lab, n = ndi.label(fg); sizes = ndi.sum(fg, lab, range(1, n + 1)); fg = lab == (1 + int(np.argmax(sizes)))
    alpha = ndi.gaussian_filter(fg.astype(np.float32), 0.8)
    x0, y0, x1, y1 = ff.box_of(fg)
    rgba = np.dstack([a, alpha * 255.0])[y0:y1, x0:x1]
    return Image.fromarray(np.clip(np.rint(rgba), 0, 255).astype(np.uint8), "RGBA")

# code, height in px, left x, top y, haze (0 = near and crisp, larger = further back), on the ground
LAYOUTS = {
 "M4": [
  ("W2", 700, 1520, 30, 0.28, False),
  ("W3", 760, 14, 96, 0.26, False),
  ("T1", 1290, 560, 140, 0.12, True),
  ("W1", 700, 2062, 16, 0.12, False),
  ("G5", 385, 1850, 885, 0.07, True),
  ("G4", 545, 870, 978, 0.0, True),
  ("G1", 500, 1385, 1030, 0.0, True),
  ("G3", 680, 2062, 850, 0.0, True),
  ("G2", 880, 60, 640, 0.0, False),
 ],
}

def backdrop():
    y = np.linspace(0, 1, H)[:, None]
    top, hor, low = np.array([104, 109, 118], np.float32), np.array([176, 180, 186], np.float32), np.array([58, 56, 54], np.float32)
    hz = 0.52
    t = np.clip(y / hz, 0, 1) ** 1.6; sky = top + (hor - top) * t[..., None]
    g = np.clip((y - hz) / (1 - hz), 0, 1) ** 0.8; ground = hor + (low - hor) * g[..., None]
    img = np.where(y[..., None] < hz, sky, ground)
    return np.repeat(img, W, axis=1).astype(np.float32)

def build(name):
    canvas = backdrop(); placed = {}
    for code, hpx, x, y, haze, ground in LAYOUTS[name]:
        cut = cutout(code); s = hpx / cut.size[1]
        cut = cut.resize((round(cut.size[0] * s), hpx), Image.LANCZOS)
        c = np.asarray(cut).astype(np.float32); rgb, al = c[..., :3], c[..., 3:] / 255.0
        rgb = rgb * (1 - haze) + MIST * haze
        w, h = cut.size
        if ground:   # a soft dark patch under the feet, so the creature stands on the ground and not in front of it
            sh = np.zeros((H, W), np.float32); cy = y + h - 6; ry = max(10, int(h * 0.045)); rx = int(w * 0.46); cx = x + w // 2
            yy, xx = np.ogrid[:H, :W]; sh[((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1] = 0.55
            sh = ndi.gaussian_filter(sh, 14)[..., None]; canvas = canvas * (1 - sh) + np.array([20, 20, 22], np.float32) * sh
        xa, ya = max(0, x), max(0, y); xb, yb = min(W, x + w), min(H, y + h)
        sub = (slice(ya - y, yb - y), slice(xa - x, xb - x)); dst = (slice(ya, yb), slice(xa, xb))
        canvas[dst] = canvas[dst] * (1 - al[sub]) + rgb[sub] * al[sub]
        placed[code] = dict(box=[x, y, x + w, y + h], height_px=hpx, haze=haze, on_ground=ground, cropped_by_frame=bool(x < 0 or y < 0 or x + w > W or y + h > H))
    im = Image.fromarray(np.clip(np.rint(canvas), 0, 255).astype(np.uint8))
    os.makedirs(os.path.join(HERE, "layout"), exist_ok=True)
    im.save(os.path.join(HERE, "layout", f"{name}-layout.jpg"), quality=93, subsampling=0)
    json.dump(placed, open(os.path.join(HERE, "layout", f"{name}-layout.json"), "w"), indent=1)
    im.resize((1376, 768), Image.LANCZOS).save(os.path.join(HERE, "view", f"{name}-layout-small.jpg"), quality=90)
    print(name, im.size, json.dumps(placed))

if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "M4")
