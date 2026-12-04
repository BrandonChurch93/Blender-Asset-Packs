#!/usr/bin/env python3
"""Round 14: position sketches for the goblin scene (SC1) and the wraith scene (SC2).

Brandon, December 4, 12:09 PM Mountain Time: three scenes, one per enemy type, not one scene with all three.
Each sketch is a collage of that type's posed finals of round 13 (cut out, nothing mirrored) on a plain misty backdrop.
It fixes where each creature is, how large it is and which is in front. It is image 1 of the scene picture; the model
is asked to keep the placement and to turn every creature to come straight at the camera.
Placement rule: a creature drawn facing the picture's left stands on the right and the other way round, so that the
group closes on the middle of the frame, where the camera is.
Usage: make_layout14.py [name ...]"""
import json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
HERE = os.path.dirname(os.path.abspath(__file__))
R13 = os.path.join(os.path.dirname(HERE), "round-13")
sys.path.insert(0, R13)
import make_layout as ml          # cutout() of a round 13 final
W, H = 2752, 1536
MIST = np.array([168, 172, 178], np.float32)

# code, height in px, left x, top y, haze (0 = near and crisp), stands on the ground, ground shadow y (for airborne)
LAYOUTS = {
 "SC1": dict(horizon=0.455, items=[
  ("G4", 470, 1420, 559, 0.16, True, None),     # bone-wearer: back, centre, small
  ("G5", 560, 30, 576, 0.05, False, 1300),      # thief: far left, in a low bound
  ("G3", 800, 1900, 500, 0.0, True, None),      # brute: right, charging
  ("G1", 600, 1280, 928, 0.0, True, None),      # sneak: bottom, right of centre, nearest on the ground
  ("G2", 930, 560, 48, 0.0, False, None),       # scrapper: left of centre, in the air, nearest and largest
 ]),
 "SC2": dict(horizon=0.86, items=[
  ("W2", 880, 90, 50, 0.14, False, None),       # king: left, further back
  ("W1", 830, 1925, 30, 0.14, False, None),     # reaper: right, further back, diving
  ("W3", 1180, 832, 250, 0.0, False, None),     # lantern-bearer: centre, nearest and largest
 ]),
}

def backdrop(hz):
    y = np.linspace(0, 1, H)[:, None]
    top, hor, low = np.array([104, 109, 118], np.float32), np.array([176, 180, 186], np.float32), np.array([58, 56, 54], np.float32)
    t = np.clip(y / hz, 0, 1) ** 1.6; sky = top + (hor - top) * t[..., None]
    g = np.clip((y - hz) / (1 - hz), 0, 1) ** 0.8; ground = hor + (low - hor) * g[..., None]
    img = np.where(y[..., None] < hz, sky, ground)
    return np.repeat(img, W, axis=1).astype(np.float32)

def shadow(canvas, cx, cy, rx, ry, k=0.55):
    sh = np.zeros((H, W), np.float32); yy, xx = np.ogrid[:H, :W]
    sh[((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1] = k
    sh = ndi.gaussian_filter(sh, 14)[..., None]
    return canvas * (1 - sh) + np.array([20, 20, 22], np.float32) * sh

def build(name):
    cfg = LAYOUTS[name]; canvas = backdrop(cfg["horizon"]); placed = {}
    for code, hpx, x, y, haze, ground, shy in cfg["items"]:
        cut = ml.cutout(code); s = hpx / cut.size[1]
        cut = cut.resize((round(cut.size[0] * s), hpx), Image.LANCZOS)
        c = np.asarray(cut).astype(np.float32); rgb, al = c[..., :3], c[..., 3:] / 255.0
        rgb = rgb * (1 - haze) + MIST * haze
        w, h = cut.size
        if ground: canvas = shadow(canvas, x + w // 2, y + h - 6, int(w * 0.46), max(10, int(h * 0.045)))
        elif shy: canvas = shadow(canvas, x + w // 2, shy, int(w * 0.36), max(10, int(h * 0.035)), 0.4)
        xa, ya = max(0, x), max(0, y); xb, yb = min(W, x + w), min(H, y + h)
        sub = (slice(ya - y, yb - y), slice(xa - x, xb - x)); dst = (slice(ya, yb), slice(xa, xb))
        canvas[dst] = canvas[dst] * (1 - al[sub]) + rgb[sub] * al[sub]
        placed[code] = dict(box=[x, y, x + w, y + h], height_px=hpx, haze=haze, on_ground=ground,
                            cropped_by_frame=bool(x < 0 or y < 0 or x + w > W or y + h > H))
    im = Image.fromarray(np.clip(np.rint(canvas), 0, 255).astype(np.uint8))
    im.save(os.path.join(HERE, "layout", f"{name}-layout.jpg"), quality=93, subsampling=0)
    json.dump(placed, open(os.path.join(HERE, "layout", f"{name}-layout.json"), "w"), indent=1)
    im.resize((1376, 768), Image.LANCZOS).save(os.path.join(HERE, "view", f"{name}-layout-small.jpg"), quality=90)
    print(name, im.size, json.dumps(placed))

if __name__ == "__main__":
    for n in (sys.argv[1:] or list(LAYOUTS)): build(n)
