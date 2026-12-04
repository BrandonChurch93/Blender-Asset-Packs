#!/usr/bin/env python3
"""Round 15: put a title band above each scene picture (the picture itself is not touched) and write the files
that go to Brandon. Usage: label15.py"""
import os, sys
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/user/work/pack2/tools/refs")
import label_round as L
TITLE = "Fantasy RPG Enemies (Pack 3)"      # working title, Brandon's to name
BAND = 150
JOBS = [
 ("SC4-goblin-scene", "Round 15 SC4 Goblin Scene", "Round 15 SC4: the goblin scene. Place: a sunken forest road at dusk", "final"),
 ("SC5-wraith-scene-look-A", "Round 15 SC5 Wraith Scene (Look A)", "Round 15 SC5: the wraith scene, look A (armour, no faces, blue-white fire). Place: the graveyard of a ruined abbey at night", "final"),
 ("SC6-wraith-scene-look-B", "Round 15 SC6 Wraith Scene (Look B)", "Round 15 SC6: the wraith scene, look B (bone, green ghostfire). Place: the graveyard of a ruined abbey at night", "final"),
 ("SC7-troll-scene", "Round 15 SC7 Troll Scene", "Round 15 SC7: the troll scene. Place: an old stone bridge in a mountain gorge", "final"),
 ("SC4-goblin-scene-take1", "Round 15 SC4 Goblin Scene Take 1 (Not Used)", "Round 15 SC4, take 1: NOT USED. All five goblins came back redrawn: other faces, other outfits, daggers in other hands", "final-unused"),
]
for slug, name, sub, folder in JOBS:
    im = Image.open(os.path.join(HERE, "gen", slug + ".png")).convert("RGB"); w, h = im.size
    out = Image.new("RGB", (w, h + BAND), L.BAND); out.paste(im, (0, BAND))
    d = ImageDraw.Draw(out)
    d.text((28, 20), TITLE, font=L.font("Bold", 58), fill=L.WHITE)
    f2 = L.font("SemiBold", 32)
    assert d.textlength(sub, font=f2) < w - 56, (slug, d.textlength(sub, font=f2))
    d.text((28, 96), sub, font=f2, fill=L.YELLOW if "NOT USED" in sub else L.MUTED)
    os.makedirs(os.path.join(HERE, folder), exist_ok=True); os.makedirs(os.path.join(HERE, "send"), exist_ok=True)
    f = f"{TITLE} - {name} - {w}x{h + BAND}.jpg"
    out.save(os.path.join(HERE, folder, f), quality=92, subsampling=0)
    out.save(os.path.join(HERE, "send", f), quality=92, subsampling=0)
    out.crop((0, 0, w, 200)).resize((1376, 100), Image.LANCZOS).save(os.path.join(HERE, "view", f"band-{slug}.jpg"), quality=90)
    print(f, out.size, round(os.path.getsize(os.path.join(HERE, "send", f)) / 1e6, 2), "MB")
