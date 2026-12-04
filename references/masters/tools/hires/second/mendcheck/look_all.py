#!/usr/bin/env python3
"""Sheets for the look after a mendcheck run:  python3 look_all.py TAG [--before DIR] CODE [CODE ...]
Per weapon, from results/TAG.json: the three places with the most changed pixels at 400 % (before | after | approved
plainly enlarged) and together on one sheet at 100 % (before | after | changed pixels in magenta); the worst place of
every condition that fails and of the grey-pit check at 800 %. Reads only; writes into look/."""
import sys, os, json, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import look as lk, mendcheck as mc

def centre(b): return (b[0] + b[2]) // 2, (b[1] + b[3]) // 2

def hundred(code, tag, bdir, boxes):
    B, A, U, M, named = lk.load(code, bdir)
    S = 256; gap = 8
    im = Image.new("RGB", (3 * S + 4 * gap, 20 + len(boxes) * (S + 22)), (255, 255, 255)); d = ImageDraw.Draw(im)
    d.text((gap, 2), "%s at 100 %% (%s): before | after | after dimmed, changed pixels magenta" % (code, tag), fill=(0, 0, 0), font=lk.F)
    for n, b in enumerate(boxes):
        cx, cy = centre(b)
        x0 = int(min(max(0, cx - S // 2), A.shape[1] - S)); y0 = int(min(max(0, cy - S // 2), A.shape[0] - S))
        b_ = B[y0:y0 + S, x0:x0 + S]; a_ = A[y0:y0 + S, x0:x0 + S]
        ch = (b_ != a_).any(axis=2); mk = (a_.astype(np.float32) * 0.5 + 64).astype(np.uint8); mk[ch] = (255, 0, 255)
        top = 20 + n * (S + 22)
        d.text((gap, top), "[%d, %d, %d, %d]  changed here: %d px" % (x0, y0, x0 + S, y0 + S, int(ch.sum())), fill=(0, 0, 0), font=lk.F)
        for i, P in enumerate((b_, a_, mk)):
            im.paste(Image.fromarray(P), (gap + i * (S + gap), top + 18))
    p = mc.HERE + "look/%s_%s_three_places_100.png" % (code, tag); im.save(p); return p

if __name__ == "__main__":
    a = sys.argv[1:]; tag = a[0]; a = a[1:]; bdir = mc.HERE + "before/"
    if a[0] == "--before": bdir = a[1] if a[1].endswith("/") else a[1] + "/"; a = a[2:]
    R = json.load(open(mc.HERE + "results/%s.json" % tag))
    for code in a:
        r = R[code]; out = []
        pl = r.get("places_most_changed", [])
        if pl:
            out.append(hundred(code, tag, bdir, [p["box"] for p in pl]))
            for p in pl:
                out.append(lk.at(code, tag, bdir, *centre(p["box"]), 4, 3)[0])
        extra = []
        for key, nm in (("cond1", "cond1"), ("cond2", "cond2"), ("cond4", "cond4")):
            for p in r.get(key, {}).get("places", [])[:1]: extra.append((nm, p["box"]))
        for p in r.get("grey_pits", {}).get("dent_places", [])[:2]: extra.append(("dent", p["box"]))
        for p in r.get("cond5", {}).get("places_left_speck4", [])[:1]: extra.append(("speck_left", p["box"]))
        for nm, b in extra:
            out.append(lk.at(code, tag + "_" + nm, bdir, *centre(b), 8, 3)[0])
        print(code, len(out), "sheets"); [print("  ", o) for o in out]
        lk._cache.clear()
