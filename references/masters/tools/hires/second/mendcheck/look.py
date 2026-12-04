#!/usr/bin/env python3
"""Look sheets for mendcheck: before | after | the approved picture plainly enlarged (Lanczos, 4 lobes), true pixels.
  python3 look.py CODE TAG [--before DIR] [--scale 4] x0,y0,x1,y1 [more boxes]      tiles that cover each box
  python3 look.py CODE TAG --whole x0,y0,x1,y1                                       one sheet at 100 % with the changed pixels marked
Enlarged by repeating pixels (no smoothing). Ticks in the margin mark where a named box of mend.json begins and ends.
Sheets are at most 1072 px so that the viewer shows them at full size. Reads only; writes into look/."""
import sys, os, json, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mendcheck as mc
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
_cache = {}

def load(code, bdir):
    k = (code, bdir)
    if k not in _cache:
        pb, mb, _ = mc.three(bdir + code + "/"); pa, ma, _ = mc.three((os.environ["MENDCHECK_AFTER"].rstrip("/") + "/" + code + "/") if os.environ.get("MENDCHECK_AFTER") else mc.HIRES + code + "/out/")   # MENDCHECK_AFTER=DIR looks at DIR/<CODE>/ instead of out/
        B = mc.rgb(pb); A = mc.rgb(pa); Ap = mc.rgb(mc.approved_file(code))
        U = np.clip(cv2.resize(Ap.astype(np.float32), (A.shape[1], A.shape[0]), interpolation=cv2.INTER_LANCZOS4) + 0.5, 0, 255).astype(np.uint8)
        mp = mc.HIRES + "mend.json"
        named = [j["box"] for j in json.load(open(mp)).get(code, [])] if os.path.exists(mp) else []
        _cache[k] = (B, A, U, mc.grey(ma), named)
    return _cache[k]

def big(a, s):
    return np.repeat(np.repeat(a, s, axis=0), s, axis=1)

def sheet(code, tag, bdir, box, scale, name, labels=("before (2:16 AM)", "after", "approved, plainly enlarged"), panels=3):
    B, A, U, M, named = load(code, bdir)
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    pw, ph = w * scale, h * scale; gap = 8; top = 38
    W = panels * pw + (panels + 1) * gap; H = top + ph + gap
    im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
    d.text((gap, 3), "%s  box [%d, %d, %d, %d] at %d %%  (%s)" % (code, x0, y0, x1, y1, scale * 100, tag), fill=(0, 0, 0), font=F)
    for i, (P, lab) in enumerate(list(zip((B, A, U), labels))[:panels]):
        px = gap + i * (pw + gap)
        im.paste(Image.fromarray(big(P[y0:y1, x0:x1], scale)), (px, top))
        d.text((px, 20), lab, fill=(0, 0, 0), font=F)
        for b in named:                                   # ticks where a named box begins and ends
            for xv in (b[0], b[2]):
                if x0 <= xv <= x1 and b[1] < y1 and b[3] > y0:
                    d.line([(px + (xv - x0) * scale, top - 5), (px + (xv - x0) * scale, top - 1)], fill=(255, 0, 0), width=2)
                    d.line([(px + (xv - x0) * scale, top + ph), (px + (xv - x0) * scale, top + ph + 5)], fill=(255, 0, 0), width=2)
            for yv in (b[1], b[3]):
                if y0 <= yv <= y1 and b[0] < x1 and b[2] > x0:
                    d.line([(px - 5, top + (yv - y0) * scale), (px - 1, top + (yv - y0) * scale)], fill=(255, 0, 0), width=2)
    p = mc.HERE + "look/%s_%s_%s.png" % (code, tag, name)
    im.save(p); return p, im.size

def tiles(code, tag, bdir, box, scale):
    x0, y0, x1, y1 = box
    tw = (1072 - 32) // 3 // scale; th = (1072 - 46) // scale
    out = []
    nx = -(-(x1 - x0) // tw); ny = -(-(y1 - y0) // th)
    for j in range(ny):
        for i in range(nx):
            ax = x0 + i * tw if nx == 1 or i < nx - 1 else x1 - tw
            ay = y0 + j * th if ny == 1 or j < ny - 1 else y1 - th
            bx = [max(0, ax), max(0, ay), min(ax + tw, max(x1, ax + min(tw, x1 - x0))), min(ay + th, max(y1, ay + min(th, y1 - y0)))]
            if nx == 1: bx[2] = min(x1, bx[0] + tw)
            if ny == 1: bx[3] = min(y1, bx[1] + th)
            if os.environ.get("LOOK_CHANGED_ONLY"):          # skip tiles in which no pixel changed
                B, A = load(code, bdir)[:2]
                if not (B[bx[1]:bx[3], bx[0]:bx[2]] != A[bx[1]:bx[3], bx[0]:bx[2]]).any(): continue
            out.append(sheet(code, tag, bdir, bx, scale, "%d_%d_x%d_r%dc%d" % (x0, y0, scale, j, i)))
    return out

def whole(code, tag, bdir, box):
    """100 %: before | after | after with the changed pixels in magenta."""
    B, A, U, M, named = load(code, bdir)
    x0, y0, x1, y1 = box
    ch = (B[y0:y1, x0:x1] != A[y0:y1, x0:x1]).any(axis=2)
    mark = (A[y0:y1, x0:x1].astype(np.float32) * 0.5 + 64).astype(np.uint8); mark[ch] = (255, 0, 255)
    w, h = x1 - x0, y1 - y0; gap = 8; top = 38
    side = 3 * w + 4 * gap <= 1072
    W = (3 * w + 4 * gap) if side else (w + 2 * gap); H = (top + h + gap) if side else (3 * (h + 22) + 24)
    im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
    d.text((gap, 3), "%s  box [%d, %d, %d, %d] at 100 %%  (%s)  changed pixels: %d" % (code, x0, y0, x1, y1, tag, int(ch.sum())), fill=(0, 0, 0), font=F)
    for i, (P, lab) in enumerate(((B[y0:y1, x0:x1], "before (2:16 AM)"), (A[y0:y1, x0:x1], "after"), (mark, "after, dimmed; changed pixels magenta"))):
        pos = (gap + i * (w + gap), top) if side else (gap, 22 + i * (h + 22) + 16)
        im.paste(Image.fromarray(P), pos); d.text((pos[0], pos[1] - 17), lab, fill=(0, 0, 0), font=F)
    p = mc.HERE + "look/%s_%s_%d_%d_100.png" % (code, tag, x0, y0)
    im.save(p); return p, im.size

def at(code, tag, bdir, x, y, scale, panels=2):
    """One sheet centred on a point: before | after (| plain enlargement), as large as fits."""
    B, A, U, M, named = load(code, bdir)
    w = (1072 - 8 * (panels + 1)) // panels // scale; h = (1072 - 46) // scale
    x0 = int(min(max(0, x - w // 2), A.shape[1] - w)); y0 = int(min(max(0, y - h // 2), A.shape[0] - h))
    return sheet(code, tag, bdir, [x0, y0, x0 + w, y0 + h], scale, "at_%d_%d_x%d" % (x, y, scale), panels=panels)


if __name__ == "__main__":
    a = sys.argv[1:]; code, tag = a[0], a[1]; a = a[2:]
    bdir = mc.HERE + "before/"; scale = 4; wh = False
    while a and a[0].startswith("--"):
        if a[0] == "--before": bdir = a[1] if a[1].endswith("/") else a[1] + "/"; a = a[2:]
        elif a[0] == "--scale": scale = int(a[1]); a = a[2:]
        elif a[0] == "--whole": wh = True; a = a[1:]
        elif a[0] == "--at":                       # --at x,y[,panels] ...  (the rest are points)
            for s_ in a[1:]:
                v = [int(q) for q in s_.split(",")]
                print(*at(code, tag, bdir, v[0], v[1], scale, v[2] if len(v) > 2 else 2))
            a = []
    for s in a:
        b = [int(v) for v in s.split(",")]
        for p, sz in ([whole(code, tag, bdir, b)] if wh else tiles(code, tag, bdir, b, scale)):
            print(p, sz)
