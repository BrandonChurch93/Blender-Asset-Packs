#!/usr/bin/env python3
"""Round 13: cut each of the nine picked creatures out of its round-12 first-look sheet, as the design reference
for its final picture. Sources are the pictures as the model made them (before any scale fix), so nothing I changed
in post is fed back in. Fragments of neighbours at a crop's edges are painted out with the local background."""
import json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
HERE = os.path.dirname(os.path.abspath(__file__))
R12 = os.path.join(HERE, "..", "round-12")
SRC = {"G": os.path.join(R12, "gen", "take3", "GB1-take3.png"),
       "W": os.path.join(R12, "gen", "WR1.png"),
       "T": os.path.join(R12, "gen", "take2", "TL1-take2.png")}
# left limit of the creatures (right of the grey scale figure), read from scalefix.json and the sheets
XMIN = {"G": 402, "W": 540, "T": 800}
NAMES = {"G": ["G1-sneak", "G2-scrapper", "G3-brute", "G4-bonewearer", "G5-thief"],
         "W": ["W1-reaper", "W2-king", "W3-lantern"], "T": ["T1-troll"]}
UP = {"G": 2.0, "W": 1.25, "T": 1.0}

def plate(a, d=8, deg=4):
    H, W = a.shape[:2]; h, w = H // d, W // d
    small = np.asarray(Image.fromarray(a.astype(np.uint8)).resize((w, h), Image.BOX), dtype=np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    x = xx / (w - 1) * 2 - 1; y = yy / (h - 1) * 2 - 1
    A = np.stack([(x ** i * y ** j).ravel() for i in range(deg + 1) for j in range(deg + 1 - i)], 1)
    M = np.ones(h * w, bool)
    for thr in (40, 25, 15, 10, 7, 5, 4, 4):
        coef = np.stack([np.linalg.lstsq(A[M], small[..., c].ravel()[M], rcond=None)[0] for c in range(3)], 1)
        fit = (A @ coef).reshape(h, w, 3)
        M = (np.abs(small - fit).max(2) < thr).ravel()
    return np.asarray(Image.fromarray(np.clip(fit, 0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), dtype=np.float32)

out = {}
for key, src in SRC.items():
    im = Image.open(src).convert("RGB"); a = np.asarray(im).astype(np.float32)
    H, W = a.shape[:2]
    B = plate(a); D = np.abs(a - B).max(2)
    fg = D > 16
    fg[:, :XMIN[key]] = False
    fg = ndi.binary_opening(fg, iterations=1)
    fg = ndi.binary_closing(fg, iterations=3)
    lab, n = ndi.label(fg)
    sizes = ndi.sum(fg, lab, range(1, n + 1))
    order = np.argsort(sizes)[::-1]
    want = len(NAMES[key])
    if key == "G":
        # the goblins' floor shadows join them into one blob: label the row with the floor strip cut away,
        # then give each goblin its own feet back (the columns under its lower legs)
        FLOOR = 1156
        CUT = 60
        up = (D > 24); up[:, :XMIN[key]] = False
        up = ndi.binary_closing(ndi.binary_opening(up, iterations=1), iterations=3); up[FLOOR - CUT:] = False
        labu, nu = ndi.label(up)
        su = ndi.sum(up, labu, range(1, nu + 1)); ou = np.argsort(su)[::-1][:want]
        lab = np.zeros(fg.shape, np.int32); main = []
        legs = {}
        for j, i in enumerate(sorted(int(i) + 1 for i in ou)):
            lab[labu == i] = j + 1; main.append(j + 1)
        for k in main:
            ys, xs = np.where(lab[FLOOR - 200:FLOOR - CUT] == k)
            legs[k] = (int(xs.min()) - 45, int(xs.max()) + 46)
        for k in main:
            x0, x1 = legs[k]
            strip = fg[FLOOR - CUT:, x0:x1]
            lab[FLOOR - CUT:, x0:x1][strip & (lab[FLOOR - CUT:, x0:x1] == 0)] = k
        n = want
    else:
        # the largest blobs are the creatures
        main = [int(i) + 1 for i in order[:want]]
    boxes = []
    for k in main:
        ys, xs = np.where(lab == k); boxes.append([int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1, k])
    boxes.sort(key=lambda b: b[0])
    print(key, "blobs", n, "largest", [int(sizes[i]) for i in order[:want + 3]])
    for name, (x0, y0, x1, y1, k) in zip(NAMES[key], boxes):
        m = 40
        bx = (max(XMIN[key] + 6 if key == "G" else 0, x0 - m), max(0, y0 - m), min(W, x1 + m), min(H, y1 + m))
        c = a[bx[1]:bx[3], bx[0]:bx[2]].copy()
        l = lab[bx[1]:bx[3], bx[0]:bx[2]]
        f = fg[bx[1]:bx[3], bx[0]:bx[2]]
        other = f & (l != k)
        # keep small attached-looking things that are not other creatures (shadows are below; other creatures are in `main`)
        wipe = np.zeros(f.shape, bool)
        for kk in main:
            if kk != k: wipe |= (l == kk)
        wipe = ndi.binary_dilation(wipe, iterations=8)
        bgc = B[bx[1]:bx[3], bx[0]:bx[2]]
        c[wipe] = bgc[wipe]
        o = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8))
        if UP[key] != 1.0:
            o = o.resize((round(o.size[0] * UP[key]), round(o.size[1] * UP[key])), Image.LANCZOS)
        p = os.path.join(HERE, "ref", name + ".jpg"); o.save(p, quality=94)
        out[name] = dict(source=os.path.relpath(src, HERE), box=list(bx), figure_box=[x0, y0, x1, y1], upscale=UP[key], size=list(o.size),
                         painted_out_px=int(wipe.sum()))
        print(" ", name, "figure", (x0, y0, x1, y1), "crop", bx, "->", o.size, "painted out", int(wipe.sum()))
json.dump(out, open(os.path.join(HERE, "refs.json"), "w"), indent=1)
# contact pages for checking
def page(names, fn, h=760):
    ims = [Image.open(os.path.join(HERE, "ref", n + ".jpg")) for n in names]
    ims = [i.resize((round(i.size[0] * h / i.size[1]), h), Image.LANCZOS) for i in ims]
    Wt = sum(i.size[0] for i in ims) + 10 * (len(ims) - 1)
    pg = Image.new("RGB", (Wt, h), (20, 20, 20)); x = 0
    for i in ims: pg.paste(i, (x, 0)); x += i.size[0] + 10
    if Wt * h > 1_150_000:
        s = (1_150_000 / (Wt * h)) ** 0.5; pg = pg.resize((int(Wt * s), int(h * s)), Image.LANCZOS)
    pg.save(os.path.join(HERE, "view", fn), quality=90); print(fn, pg.size)
page(NAMES["G"], "refs-goblins.jpg"); page(NAMES["W"] + NAMES["T"], "refs-wraiths-troll.jpg")
