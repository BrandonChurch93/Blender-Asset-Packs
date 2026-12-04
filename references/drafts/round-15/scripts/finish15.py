#!/usr/bin/env python3
"""Round 15: prepare the eight new single-creature pictures for upload to an image-to-3D tool (the same treatment as the
round 13 finals: background to pure white without touching the figure, the figure fitted to at most 0.88 of a
2100 x 2100 square), write a cut-out of each for the scene layouts, and write the measures.
Usage: finish15.py"""
import json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
HERE = os.path.dirname(os.path.abspath(__file__))
R13 = os.path.join(os.path.dirname(HERE), "round-13")
sys.path.insert(0, R13)
import finish_finals as ff
TITLE = "Fantasy RPG Enemies (Pack 3)"
S = 2100
FINALS = [  # code, source take, name, what the take is
    ("WA1", "WA1-king.png", "Wraith King (Look A)", "take 2 (legs removed)"),
    ("WA2", "WA2-lantern.png", "Wraith Lantern-Bearer (Look A)", "take 2 (legs removed)"),
    ("WA3", "WA3-reaper.png", "Wraith Reaper (Look A)", "take 2 (boot removed)"),
    ("WB1", "WB1-king.png", "Wraith King (Look B)", "take 1"),
    ("WB2", "WB2-lantern.png", "Wraith Lantern-Bearer (Look B)", "take 2 (leg bones removed, lantern replaced)"),
    ("WB3", "WB3-reaper.png", "Wraith Reaper (Look B)", "take 2 (robe tails completed inside the frame)"),
    ("G1", "G1-sneak-dive.png", "Goblin Sneak", "take 1"),
    ("G5", "G5-thief-sprint.png", "Goblin Thief", "take 1"),
]

def holes(a, out, B, tol=16, min_area=120):
    """Second pass, for pictures whose background came back as a soft gradient: pockets of background enclosed by the figure
    (between robe tails, inside chain links) that the round 13 rule left grey because they differ from the border colour by
    more than its tolerance. A pocket is cleared only if it is light, colourless, smooth and close to the border colour."""
    h, w = a.shape[:2]
    border = np.concatenate([a[:30].reshape(-1, 3), a[-30:].reshape(-1, 3), a[:, :30].reshape(-1, 3), a[:, -30:].reshape(-1, 3)])
    bg = np.median(border, axis=0)
    dev = np.abs(a - bg).max(2); sat = a.max(2) - a.min(2); g = a.mean(2)
    mean = ndi.uniform_filter(g, 5); std = np.sqrt(np.maximum(ndi.uniform_filter(g * g, 5) - mean * mean, 0))
    cand = (dev <= tol) & (sat <= 12) & (a.min(2) >= bg.min() - tol) & ~B
    lab, n = ndi.label(cand)
    if not n: return out, B, 0
    idx = np.arange(1, n + 1); area = ndi.sum(cand, lab, idx); mstd = ndi.median(std, lab, idx)
    keep = [int(i) for i, ar, sd in zip(idx, area, mstd) if ar >= min_area and sd <= 2.5]
    if not keep: return out, B, 0
    Hm = np.isin(lab, keep); B2 = B | Hm
    dist = ndi.distance_transform_edt(~B2)
    alpha = np.where(B2, 1.0, np.where(dist <= 2.0, ndi.gaussian_filter(B2.astype(np.float32), 0.8), 0.0)).astype(np.float32)[..., None]
    return a * (1 - alpha) + 255.0 * alpha, B2, len(keep)

def cutout(a, B):
    """RGBA cut-out of everything that is not background (parts of at least 300 px), cropped to its box."""
    fg = ndi.binary_erosion(~B, iterations=1)
    lab, n = ndi.label(fg); sizes = ndi.sum(fg, lab, range(1, n + 1))
    fg = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s >= 300])
    alpha = ndi.gaussian_filter(fg.astype(np.float32), 0.8)
    x0, y0, x1, y1 = ff.box_of(fg)
    rgba = np.dstack([a, alpha * 255.0])[y0:y1, x0:x1]
    return Image.fromarray(np.clip(np.rint(rgba), 0, 255).astype(np.uint8), "RGBA"), len([s for s in sizes if s >= 300])

if __name__ == "__main__":
    out_dir = os.path.join(HERE, "final"); os.makedirs(out_dir, exist_ok=True)
    for f in os.listdir(out_dir): os.remove(os.path.join(out_dir, f))
    os.makedirs(os.path.join(HERE, "work"), exist_ok=True)
    M = {}
    for code, src, name, take in FINALS:
        a = np.asarray(Image.open(os.path.join(HERE, "gen", src)).convert("RGB")).astype(np.float32)
        out, B, m1 = ff.clean(a, False)
        out, B, extra = holes(a, out, B); m1["enclosed_pockets_cleared_in_second_pass"] = extra
        im, m2 = ff.fit(out)
        b = np.asarray(im).astype(np.float32)
        far = b[~ndi.binary_dilation(np.abs(b - 255.0).max(2) > 12, iterations=25)]
        fname = f"{TITLE} - Round 15 {code} {name} - {S}x{S}.png"
        im.save(os.path.join(out_dir, fname), optimize=True)
        cut, parts = cutout(a, B); cut.save(os.path.join(HERE, "work", f"cut-{code}.png"))
        M[code] = dict(file=fname, source_take=src, take=take, name=name, **m1, **m2,
                       background_delivered_darkest_far_from_figure=int(far.min()), cutout_px=list(cut.size), cutout_parts=parts)
        im.resize((1050, 1050), Image.LANCZOS).save(os.path.join(HERE, "view", f"final-{code}.jpg"), quality=90)
        print(code, json.dumps(M[code]))
    json.dump(M, open(os.path.join(out_dir, "measures.json"), "w"), indent=1)
