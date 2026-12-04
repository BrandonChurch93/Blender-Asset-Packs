#!/usr/bin/env python3
"""Round 12, Tripo format test: prepare the four pictures for upload and one page that shows them together.
- Each picture gets a plain margin added (no resampling), so the subject fills less than 90 percent of the frame,
  the upper end of what Tripo's help page names (70 to 90 percent). The three goblin views get the same margin, so their scale stays equal.
- Measures every picture (frame, subject box, fill, background) and writes measures.json.
Usage: finish_tripo.py"""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/user/work/pack2"
sys.path.insert(0, os.path.join(REPO, "tools", "refs"))
import label_round as L
TITLE = "Fantasy RPG Enemies (Pack 3)"      # working title, Brandon's to name
STEM = TITLE + " - Round 12 Tripo Format Test GB1 Goblin 3"
PICS = [  # key, source take, pad left/right, pad top/bottom, caption
    ("Front", "GB1-3-front.png", 26, 26, "FRONT"),
    ("Side", "GB1-3-side-take2.png", 26, 26, "SIDE (its right side)"),
    ("Back", "GB1-3-back.png", 26, 26, "BACK"),
    ("Dagger", "GB1-3-dagger.png", 128, 72, "DAGGER (separate picture)"),
]

def measure(a, thr=28):
    h, w = a.shape[:2]
    border = np.concatenate([a[:40].reshape(-1, 3), a[-40:].reshape(-1, 3), a[:, :40].reshape(-1, 3), a[:, -40:].reshape(-1, 3)])
    bg = np.median(border, axis=0)
    diff = np.abs(a - bg).max(2); sat = a.max(2) - a.min(2)
    fg = ndi.binary_opening((diff > thr) | (sat > 18), iterations=1)
    lab, n = ndi.label(fg); sizes = ndi.sum(fg, lab, range(1, n + 1)); m = lab == (1 + int(np.argmax(sizes)))
    ys, xs = np.where(m)
    far = a[~ndi.binary_dilation(fg, iterations=25)]
    bw, bh = int(xs.max() - xs.min() + 1), int(ys.max() - ys.min() + 1)
    return dict(frame=[w, h], subject_box=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())], subject_px=[bw, bh],
                fill_of_width=round(bw / w, 3), fill_of_height=round(bh / h, 3),
                margins_px=dict(left=int(xs.min()), top=int(ys.min()), right=int(w - 1 - xs.max()), bottom=int(h - 1 - ys.max())),
                background_rgb=[int(round(float(x))) for x in bg], background_darkest=int(far.min()), background_brightest=int(far.max()))

def pad(a, plr, ptb):
    out = np.pad(a, ((ptb, ptb), (plr, plr), (0, 0)), mode="edge").astype(np.float32)
    sm = np.stack([ndi.uniform_filter(out[..., k], size=31, mode="nearest") for k in range(3)], -1)
    mask = np.ones(out.shape[:2], bool); mask[ptb:-ptb, plr:-plr] = False
    out[mask] = sm[mask]
    return np.clip(np.rint(out), 0, 255).astype(np.uint8)

os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
for f in os.listdir(os.path.join(HERE, "out")):
    os.remove(os.path.join(HERE, "out", f))
M, panels = {}, []
for key, src, plr, ptb, cap in PICS:
    a = np.asarray(Image.open(os.path.join(HERE, "gen", src)).convert("RGB"))
    before = measure(a.astype(np.float32))
    b = pad(a, plr, ptb)
    assert np.array_equal(b[ptb:-ptb, plr:-plr], a), "the picture itself must stay untouched"
    after = measure(b.astype(np.float32))
    im = Image.fromarray(b)
    name = f"{STEM} - {key} - {im.size[0]}x{im.size[1]}.png"
    im.save(os.path.join(HERE, "out", name), optimize=True)
    M[key] = dict(file=name, source_take=src, margin_added_px=dict(left_right=plr, top_bottom=ptb), as_generated=before, as_delivered=after)
    panels.append((key, cap, im))
    print(key, im.size, "fill w/h", after["fill_of_width"], after["fill_of_height"], "bg", after["background_rgb"], os.path.getsize(os.path.join(HERE, "out", name)) // 1024, "KB")

# one page with all four
W, gut, head, capH, P = 3840, 48, 210, 150, 900
k = 1.0
page = Image.new("RGB", (W, head + P + capH + gut), L.BAND)
d = ImageDraw.Draw(page)
f1, f2, f3, f4 = L.font("Black", 78), L.font("SemiBold", 40), L.font("Bold", 44), L.font("SemiBold", 32)
d.text((gut, 78), "TRIPO FORMAT TEST", font=f1, fill=L.WHITE, anchor="lm")
x = gut + d.textlength("TRIPO FORMAT TEST", font=f1) + 48
d.text((x, 82), "Goblin 3 of look 1 (GB1), the one with the pot helmet", font=L.font("Bold", 56), fill=L.YELLOW, anchor="lm")
d.text((gut, 160), "One goblin alone, arms out, hands empty, three views, dagger as its own picture. A test of the format, not a pick.",
       font=f2, fill=L.MUTED, anchor="lm")
tw = (W - 5 * gut) // 4
for i, (key, cap, im) in enumerate(panels):
    x0 = gut + i * (tw + gut)
    cell = Image.new("RGB", (tw, P), L.BAND)   # the picture keeps its own shape; nothing is painted around it
    s = min(tw / im.size[0], P / im.size[1]); t = im.resize((round(im.size[0] * s), round(im.size[1] * s)), Image.LANCZOS)
    cell.paste(t, ((tw - t.size[0]) // 2, (P - t.size[1]) // 2)); page.paste(cell, (x0, head))
    d.text((x0, head + P + 46), cap, font=f3, fill=L.WHITE, anchor="lm")
    md = M[key]["as_delivered"]; big = max(md["fill_of_width"], md["fill_of_height"])
    d.text((x0, head + P + 100), f"{md['frame'][0]} x {md['frame'][1]} px, subject fills {round(big * 100)}% of the frame", font=f4, fill=L.MUTED, anchor="lm")
pname = f"{STEM} - Three Views and Dagger - {page.size[0]}x{page.size[1]}.jpg"
page.save(os.path.join(HERE, "out", pname), quality=92, subsampling=0, optimize=True)
M["page"] = dict(file=pname, size=list(page.size))
json.dump(M, open(os.path.join(HERE, "measures.json"), "w"), indent=1)
print("page", page.size, os.path.getsize(os.path.join(HERE, "out", pname)) // 1024, "KB")
