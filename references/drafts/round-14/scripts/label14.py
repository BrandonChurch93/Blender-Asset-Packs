#!/usr/bin/env python3
"""Round 14: put a title band above each scene picture (the picture itself is not touched) and write the files
that go to Brandon. Usage: label14.py"""
import os, sys
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/user/work/pack2/tools/refs")
import label_round as L
TITLE = "Fantasy RPG Enemies (Pack 3)"      # working title, Brandon's to name
BAND = 150
JOBS = [
 ("SC1-goblin-scene", "Round 14 SC1 Goblin Scene (First Look)", "Round 14 SC1: the goblin scene (first look; no place or background chosen yet)", "final"),
 ("SC2-wraith-scene-take2", "Round 14 SC2 Wraith Scene (First Look)", "Round 14 SC2: the wraith scene (first look; no place or background chosen yet)", "final"),
 ("SC3-troll-scene", "Round 14 SC3 Troll Scene (First Look)", "Round 14 SC3: the troll scene (first look; no place or background chosen yet)", "final"),
 ("SC2-wraith-scene", "Round 14 SC2 Wraith Scene Take 1 (Not Used)", "Round 14 SC2, take 1: NOT USED. Head-on, but the designs changed: skull faces, legs on the king, swapped hands", "final-unused"),
]
for slug, name, sub, folder in JOBS:
    im = Image.open(os.path.join(HERE, "gen", slug + ".png")).convert("RGB"); w, h = im.size
    out = Image.new("RGB", (w, h + BAND), L.BAND); out.paste(im, (0, BAND))
    d = ImageDraw.Draw(out)
    d.text((28, 20), TITLE, font=L.font("Bold", 58), fill=L.WHITE)
    d.text((28, 96), sub, font=L.font("SemiBold", 32), fill=L.YELLOW if "NOT USED" in sub else L.MUTED)
    os.makedirs(os.path.join(HERE, folder), exist_ok=True); os.makedirs(os.path.join(HERE, "send"), exist_ok=True)
    f = f"{TITLE} - {name} - {w}x{h + BAND}.jpg"
    out.save(os.path.join(HERE, folder, f), quality=92, subsampling=0)
    out.save(os.path.join(HERE, "send", f), quality=92, subsampling=0)
    out.crop((0, 0, w, 200)).resize((1376, 100), Image.LANCZOS).save(os.path.join(HERE, "view", f"band-{slug}.jpg"), quality=90)
    print(f, out.size, round(os.path.getsize(os.path.join(HERE, "send", f)) / 1e6, 2), "MB")
