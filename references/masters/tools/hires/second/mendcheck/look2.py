#!/usr/bin/env python3
"""Two panels, true pixels repeated: the hi-res picture in out/ | the approved picture plainly enlarged (Lanczos, 4 lobes).
  python3 look2.py CODE NAME x0,y0,x1,y1 [scale]   wide boxes are stacked, tall ones side by side; at most 1072 px. Reads only; writes look/."""
import sys, numpy as np
from PIL import Image, ImageDraw
code, name, bs = sys.argv[1:4]; scale = int(sys.argv[4]) if len(sys.argv) > 4 else 5; sys.argv = sys.argv[:1]
import look, mendcheck as mc
x0, y0, x1, y1 = [int(v) for v in bs.split(",")]
B, A, U, M, named = look.load(code, mc.HERE + "before/")
w, h = (x1 - x0) * scale, (y1 - y0) * scale; stack = w > h
W, H = (w + 16, 2 * h + 62) if stack else (2 * w + 24, h + 46)
assert W <= 1072 and H <= 1072, (W, H)
im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
d.text((8, 3), "%s  box [%d, %d, %d, %d] at %d %%   %s: hi-res picture in out/, %s: approved, plainly enlarged" % (code, x0, y0, x1, y1, scale * 100, "top" if stack else "left", "below" if stack else "right"), fill=(0, 0, 0), font=look.F)
for i, P in enumerate((A, U)):
    im.paste(Image.fromarray(look.big(P[y0:y1, x0:x1], scale)), (8, 24 + i * (h + 14)) if stack else (8 + i * (w + 8), 24))
p = mc.HERE + "look/%s_%s.png" % (code, name); im.save(p); print(p, im.size)
