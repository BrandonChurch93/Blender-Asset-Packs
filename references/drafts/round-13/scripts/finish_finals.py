#!/usr/bin/env python3
"""Round 13: prepare the nine posed finals for upload to an image-to-3D tool, and one page that shows them together.

For each final:
1. Background to pure white. The model was asked for pure white and returned light grey on four pictures, two of them
   with a soft floor shadow. Only pixels that belong to the background are changed: the region connected to the picture
   edge whose colour is within a small tolerance of the border colour (plus enclosed holes of that same colour, and, on
   the two pictures with a floor shadow, smooth colourless light pixels in the floor zone). The figure is not repainted;
   the script asserts that no pixel further than 2 px inside the figure changes.
2. Fit. Tripo's help page names 70 to 90 percent of the frame. The model was asked for 85 percent and returned up to
   94. A figure whose longer side is above 0.89 of 2100 px is scaled down (Lanczos, a few percent) to 0.88; the others
   are not resampled. Everything is centred on a white 2100 x 2100 square.
3. Measures before and after go into final/measures.json.
Usage: finish_finals.py"""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/user/work/pack2"
sys.path.insert(0, os.path.join(REPO, "tools", "refs"))
import label_round as L
TITLE = "Fantasy RPG Enemies (Pack 3)"      # working title, Brandon's to name
S, MAXFILL, FIT = 2100, 0.89, 0.88
FINALS = [  # code, source take, name, floor shadow to clear
    ("G1", "G1-sneak.png", "Goblin Sneak", False),
    ("G2", "G2-scrapper.png", "Goblin Scrapper", False),
    ("G3", "G3-brute.png", "Goblin Brute", True),
    ("G4", "G4-bonewearer.png", "Goblin Bone-Wearer", False),
    ("G5", "G5-thief.png", "Goblin Thief", False),
    ("W1", "W1-reaper-take2.png", "Wraith Reaper", False),
    ("W2", "W2-king.png", "Wraith King", False),
    ("W3", "W3-lantern.png", "Wraith Lantern-Bearer", False),
    ("T1", "T1-troll.png", "Troll", True),
]

def figure(a, bg, thr=22):
    diff = np.abs(a - bg).max(2); sat = a.max(2) - a.min(2)
    fg = ndi.binary_opening((diff > thr) | (sat > 16), iterations=1)
    lab, n = ndi.label(ndi.binary_dilation(fg, iterations=6)); sizes = ndi.sum(fg, lab, range(1, n + 1))
    return fg & (lab == (1 + int(np.argmax(sizes))))

def box_of(m):
    ys, xs = np.where(m)
    return int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1

def clean(a, floor):
    """Returns the picture with its background set to white, the background mask, and what was measured."""
    h, w = a.shape[:2]
    border = np.concatenate([a[:30].reshape(-1, 3), a[-30:].reshape(-1, 3), a[:, :30].reshape(-1, 3), a[:, -30:].reshape(-1, 3)])
    bg = np.median(border, axis=0)
    dev = np.abs(a - bg).max(2); sat = a.max(2) - a.min(2)
    fig = figure(a, bg); x0, y0, x1, y1 = box_of(fig)
    near = dev <= 10
    if floor:   # the soft floor shadow: light, colourless and smooth, in the lowest part of the picture only
        g = a.mean(2)
        mean = ndi.uniform_filter(g, 7); std = np.sqrt(np.maximum(ndi.uniform_filter(g * g, 7) - mean * mean, 0))
        zone = np.zeros((h, w), bool); zone[int(y1 - 0.20 * (y1 - y0)):] = True
        near |= zone & (a.min(2) >= 120) & (sat <= 12) & (std <= 3.0)
    lab, n = ndi.label(near)
    edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])); edge = edge[edge > 0]
    B = np.isin(lab, edge)
    if floor:   # second pass: thin lines the shadow leaves behind (its edge is not smooth), light and colourless, next to cleared floor
        cand = zone & (a.min(2) >= 200) & (sat <= 12)
        B = ndi.binary_dilation(B, structure=np.ones((3, 3), bool), mask=B | cand, iterations=40)
    holes = 0
    if n:
        idx = np.arange(1, n + 1); area = ndi.sum(near, lab, idx); mdev = ndi.mean(dev, lab, idx)
        keep = [int(i) for i, ar, md in zip(idx, area, mdev) if i not in set(edge.tolist()) and ar >= 300 and md <= 4.0]
        if keep:
            H = np.isin(lab, keep); B |= H; holes = len(keep)
    dist = ndi.distance_transform_edt(~B)
    alpha = np.where(B, 1.0, np.where(dist <= 2.0, ndi.gaussian_filter(B.astype(np.float32), 0.8), 0.0)).astype(np.float32)[..., None]
    out = a * (1 - alpha) + 255.0 * alpha
    inside = dist > 2.0
    changed_inside = float(np.abs(out - a)[inside].max()) if inside.any() else 0.0
    return out, B, dict(background_rgb_as_generated=[int(round(float(x))) for x in bg], background_darkest_far_from_figure=int(a[~ndi.binary_dilation(fig, iterations=25)].min()),
                        enclosed_background_holes=holes, largest_change_2px_inside_figure=round(changed_inside, 2),
                        background_pixels_share=round(float(B.mean()), 4))

def fit(out):
    fig = np.abs(out - 255.0).max(2) > 12
    fig = ndi.binary_opening(fig, iterations=1)
    x0, y0, x1, y1 = box_of(fig); bw, bh = x1 - x0, y1 - y0; long = max(bw, bh)
    crop = Image.fromarray(np.clip(np.rint(out[y0:y1, x0:x1]), 0, 255).astype(np.uint8))
    scale = 1.0
    if long > MAXFILL * S:
        scale = FIT * S / long
        crop = crop.resize((round(bw * scale), round(bh * scale)), Image.LANCZOS)
    canvas = Image.new("RGB", (S, S), (255, 255, 255))
    px, py = (S - crop.size[0]) // 2, (S - crop.size[1]) // 2
    canvas.paste(crop, (px, py))
    return canvas, dict(subject_px_as_generated=[bw, bh], scale=round(scale, 4), subject_px_delivered=list(crop.size),
                        fill_of_width=round(crop.size[0] / S, 3), fill_of_height=round(crop.size[1] / S, 3),
                        margins_px=dict(left=px, top=py, right=S - px - crop.size[0], bottom=S - py - crop.size[1]))

if __name__ == "__main__":
    out_dir = os.path.join(HERE, "final"); os.makedirs(out_dir, exist_ok=True)
    for f in os.listdir(out_dir):
        os.remove(os.path.join(out_dir, f))
    os.makedirs(os.path.join(HERE, "view"), exist_ok=True)
    M, cells = {}, []
    for code, src, name, floor in FINALS:
        a = np.asarray(Image.open(os.path.join(HERE, "gen", src)).convert("RGB")).astype(np.float32)
        out, B, m1 = clean(a, floor)
        assert m1["largest_change_2px_inside_figure"] == 0.0, (code, m1)
        im, m2 = fit(out)
        b = np.asarray(im).astype(np.float32)
        far = b[~ndi.binary_dilation(np.abs(b - 255.0).max(2) > 12, iterations=25)]
        fname = f"{TITLE} - Round 13 {code} {name} - {S}x{S}.png"
        im.save(os.path.join(out_dir, fname), optimize=True)
        M[code] = dict(file=fname, source_take=src, name=name, floor_shadow_cleared=floor, **m1, **m2,
                       background_delivered_darkest_far_from_figure=int(far.min()))
        cells.append((code, name, im))
        if floor or m1["background_rgb_as_generated"][0] < 250:   # before and after, lowest third, to look at
            h = a.shape[0]; y = int(h * 0.62)
            pair = Image.new("RGB", (a.shape[1] * 2 + 20, h - y), (255, 0, 255))
            pair.paste(Image.fromarray(a[y:].astype(np.uint8)), (0, 0)); pair.paste(Image.fromarray(np.clip(np.rint(out[y:]), 0, 255).astype(np.uint8)), (a.shape[1] + 20, 0))
            pair.save(os.path.join(HERE, "view", f"clean-{code}-low.jpg"), quality=92)
        print(code, json.dumps(M[code]))
    json.dump(M, open(os.path.join(out_dir, "measures.json"), "w"), indent=1)
    # one page: 3 x 3, a caption under each
    cell, cap, gut, head = 590, 52, 12, 104
    W = 3 * cell + 4 * gut; H = head + 3 * (cell + cap) + 4 * gut
    page = Image.new("RGB", (W, H), L.BAND); d = ImageDraw.Draw(page)
    d.text((gut + 6, 22), TITLE, font=L.font("Bold", 36), fill=L.WHITE)
    d.text((gut + 6, 66), "Round 13: the nine creatures in their attack poses, each alone on white (the pictures for Tripo)", font=L.font("SemiBold", 21), fill=L.MUTED)
    for i, (code, name, im) in enumerate(cells):
        r, c = divmod(i, 3); x = gut + c * (cell + gut); y = head + gut + r * (cell + cap + gut)
        page.paste(im.resize((cell, cell), Image.LANCZOS), (x, y))
        d.rectangle([x, y + cell, x + cell - 1, y + cell + cap - 1], fill=(30, 30, 34))
        d.text((x + 14, y + cell + cap // 2), code, font=L.font("Black", 30), fill=L.WHITE, anchor="lm")
        d.text((x + 14 + d.textlength(code, font=L.font("Black", 30)) + 14, y + cell + cap // 2), name, font=L.font("Bold", 26), fill=L.YELLOW, anchor="lm")
    pname = f"{TITLE} - Round 13 Nine Posed Finals - {W}x{H}.jpg"
    page.save(os.path.join(out_dir, pname), quality=92, subsampling=0, optimize=True)
    print("page", pname, page.size)
