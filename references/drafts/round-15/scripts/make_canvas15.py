#!/usr/bin/env python3
"""Round 15: the round 14 troll scene (SC3) on a slightly larger canvas, so the cut-off end of the club has room.
SC3 is scaled to 86 percent and set at the bottom centre of a 2752x1536 frame; the bands above and at the sides are
filled with the flat mean colour of SC3's own top edge."""
import os
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(os.path.dirname(HERE), "round-14", "gen", "SC3-troll-scene.png")
im = Image.open(src).convert("RGB"); W, H = im.size; s = 0.86
sm = im.resize((round(W * s), round(H * s)), Image.LANCZOS)
edge = np.asarray(im)[:40].reshape(-1, 3).mean(0)
can = Image.new("RGB", (W, H), tuple(int(v) for v in edge))
x, y = (W - sm.size[0]) // 2, H - sm.size[1]
can.paste(sm, (x, y)); can.save(os.path.join(HERE, "layout", "SC7-troll-canvas.jpg"), quality=94, subsampling=0)
can.resize((1376, 768), Image.LANCZOS).save(os.path.join(HERE, "view", "SC7-troll-canvas-small.jpg"), quality=90)
print("canvas", can.size, "SC3 at", (x, y, x + sm.size[0], y + sm.size[1]), "band colour", tuple(int(v) for v in edge))
