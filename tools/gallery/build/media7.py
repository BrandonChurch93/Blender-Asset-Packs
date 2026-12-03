"""Gallery pictures for round 7: a thumbnail (gallery/t) and a large view (gallery/f) of every round-7 sheet, made from
the lossless PNGs with the same settings as thumbs.py and full.py. Skips pictures that are already up to date, so it
can be re-run after a new wave."""
import json, glob, os, sys, time
from PIL import Image
R7 = "/home/user/workspace/fwp2/round-7"; GAL = "/home/user/workspace/fwp2/gallery"

def fresh(dst, src):
    return os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src)

def job(code):
    src = f"{R7}/raw/{code}.png"; t = f"{GAL}/t/{code}.webp"; f = f"{GAL}/f/{code}.webp"
    if fresh(t, src) and fresh(f, src):
        return False
    im = Image.open(src).convert("RGB"); w, h = im.size
    if not fresh(f, src):
        L = 1920
        sz = (L, round(h * L / w)) if w >= h else (round(w * L / h), L)
        im.resize(sz, Image.LANCZOS).save(f + ".tmp", "WEBP", quality=80, method=4); os.replace(f + ".tmp", f)
    if not fresh(t, src):
        tw = 800 if w >= h else 520
        im.resize((tw, round(h * tw / w)), Image.LANCZOS).save(t + ".tmp", "WEBP", quality=76, method=4); os.replace(t + ".tmp", t)
    return True

if __name__ == "__main__":
    codes = sorted(os.path.basename(p)[:-5] for p in glob.glob(f"{R7}/sheets/*.json"))
    codes = [c for c in codes if os.path.exists(f"{R7}/raw/{c}.png")]
    print(len(codes), "sheets", flush=True); n = 0; t0 = time.time()
    for i, c in enumerate(codes):
        n += job(c)
        if i % 100 == 0: print(i, f"{time.time()-t0:.0f}s", flush=True)
    print("done", n, "made", f"{time.time()-t0:.0f}s", flush=True)
