#!/usr/bin/env python3
"""Round 13: measure every generated picture and cut full-size check tiles (each at most 1.15 MP, the size the
image reader shows without shrinking). Finals: tiles of the subject box. Moments: a 2 x 2 grid of the frame.
Usage: tiles.py [code ...]"""
import json, math, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
HERE = os.path.dirname(os.path.abspath(__file__))
LIMIT = 1_150_000

def measure(a, thr=22):
    h, w = a.shape[:2]
    border = np.concatenate([a[:30].reshape(-1, 3), a[-30:].reshape(-1, 3), a[:, :30].reshape(-1, 3), a[:, -30:].reshape(-1, 3)])
    bg = np.median(border, axis=0)
    diff = np.abs(a - bg).max(2); sat = a.max(2) - a.min(2)
    fg = ndi.binary_opening((diff > thr) | (sat > 16), iterations=1)
    lab, n = ndi.label(ndi.binary_dilation(fg, iterations=6)); sizes = ndi.sum(fg, lab, range(1, n + 1))
    order = np.argsort(sizes)[::-1]
    main = lab == (1 + int(order[0]))
    others = [int(sizes[i]) for i in order[1:6] if sizes[i] > 150]
    ys, xs = np.where(fg & main); ya, xa = np.where(fg)
    far = a[~ndi.binary_dilation(fg, iterations=25)]
    near = ndi.binary_dilation(fg, iterations=40) & ~ndi.binary_dilation(fg, iterations=6)
    bw, bh = int(xs.max() - xs.min() + 1), int(ys.max() - ys.min() + 1)
    return dict(frame=[w, h], box=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())], box_all=[int(xa.min()), int(ya.min()), int(xa.max()), int(ya.max())],
                subject_px=[bw, bh], fill_w=round(bw / w, 3), fill_h=round(bh / h, 3), other_blobs_px=others,
                margins=dict(left=int(xs.min()), top=int(ys.min()), right=int(w - 1 - xs.max()), bottom=int(h - 1 - ys.max())),
                bg_rgb=[int(round(float(x))) for x in bg], bg_far_min=int(far.min()) if far.size else None,
                halo_mean_rgb=[round(float(x), 1) for x in a[near].mean(0)] if near.any() else None)

def strips(im, box, name):
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0
    n = max(1, math.ceil(w * h / LIMIT)); out = []
    while True:
        ov = 50 if n > 1 else 0
        if h >= w:
            step = (h + ov * (n - 1)) / n; cuts = [(x0, round(y0 + i * (step - ov)), x1, round(y0 + i * (step - ov) + step)) for i in range(n)]
        else:
            step = (w + ov * (n - 1)) / n; cuts = [(round(x0 + i * (step - ov)), y0, round(x0 + i * (step - ov) + step), y1) for i in range(n)]
        if all((c[2] - c[0]) * (c[3] - c[1]) <= LIMIT for c in cuts): break
        n += 1
    for i, c in enumerate(cuts):
        f = os.path.join(HERE, "check", f"{name}-t{i + 1}of{n}.jpg"); im.crop(c).save(f, quality=93); out.append((os.path.basename(f), c))
    return out

codes = sys.argv[1:] or [f[:-4] for f in sorted(os.listdir(os.path.join(HERE, "gen"))) if f.endswith(".png")]
M = {}
for c in codes:
    im = Image.open(os.path.join(HERE, "gen", c + ".png")).convert("RGB"); W, H = im.size
    for f in os.listdir(os.path.join(HERE, "check")):
        if f.startswith(c + "-t"): os.remove(os.path.join(HERE, "check", f))
    if c.startswith("M"):
        hw, hh, ov = W // 2, H // 2, 30
        cuts = [(0, 0, hw + ov, hh + ov), (hw - ov, 0, W, hh + ov), (0, hh - ov, hw + ov, H), (hw - ov, hh - ov, W, H)]
        t = []
        for i, cc in enumerate(cuts):
            f = f"{c}-t{i + 1}of4.jpg"; im.crop(cc).save(os.path.join(HERE, "check", f), quality=93); t.append((f, cc))
        M[c] = dict(frame=[W, H], tiles=t)
    else:
        m = measure(np.asarray(im).astype(np.float32))
        x0, y0, x1, y1 = m["box_all"]; box = (max(0, x0 - 24), max(0, y0 - 24), min(W, x1 + 25), min(H, y1 + 25))
        m["tiles"] = strips(im, box, c); M[c] = m
    print(c, json.dumps({k: v for k, v in M[c].items() if k != "tiles"}), "tiles", [(t[0], (t[1][2] - t[1][0], t[1][3] - t[1][1])) for t in M[c]["tiles"]])
old = {}
p = os.path.join(HERE, "check", "measures.json")
if os.path.exists(p): old = json.load(open(p))
old.update(M); json.dump(old, open(p, "w"), indent=1)
