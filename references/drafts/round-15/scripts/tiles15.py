#!/usr/bin/env python3
"""Round 15: cut full-size check tiles of every scene picture (a 2 x 2 grid with 30 px overlap, each tile under
1.15 MP, the size the image reader shows without shrinking). Usage: tiles15.py [slug ...]"""
import json, os, sys, time
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
slugs = sys.argv[1:] or ["SC4-goblin-scene", "SC5-wraith-scene-look-A", "SC6-wraith-scene-look-B"]
mp = os.path.join(HERE, "check", "measures.json")
M = json.load(open(mp)) if os.path.exists(mp) else {}
for c in slugs:
    p = os.path.join(HERE, "gen", c + ".png"); im = Image.open(p).convert("RGB"); W, H = im.size
    hw, hh, ov = W // 2, H // 2, 30
    cuts = [(0, 0, hw + ov, hh + ov), (hw - ov, 0, W, hh + ov), (0, hh - ov, hw + ov, H), (hw - ov, hh - ov, W, H)]
    t = []
    for i, cc in enumerate(cuts):
        f = f"{c}-t{i + 1}of4.jpg"; im.crop(cc).save(os.path.join(HERE, "check", f), quality=93); t.append((f, cc))
    M[c] = dict(frame=[W, H], tiles=t, file_written_utc=time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime(os.path.getmtime(p))))
    print(c, M[c]["frame"], M[c]["file_written_utc"])
json.dump(M, open(mp, "w"), indent=1)
