#!/usr/bin/env python3
"""Round 15, part 1b: one correction pass on five of the six wraith pictures.

Why a second pass is allowed here: a wraith floats and has no legs and no feet. That is part of the enemy type Brandon
picked from the round 12 sheet, and four first takes came back with legs or feet (WA1, WA2, WA3, WB2). On WB3 the
robe tails ran out of the top of the frame, which spoils it as an image-to-3D input. Each picture is fed back in and
only the named things are corrected; the first takes are kept in gen/ as *-take1.png.
WB2 gets one more correction in the same pass: its lantern came back as a pressed-tin storm lantern with a glass globe
(a nineteenth-century object); it becomes the bronze lantern with a pointed roof that the brief asked for.
Not corrected, because they are not damage to anything locked (they are named in the round record instead): the
lantern and the reaping hook in the other hands on WA2 and WB2, the sword held out to the side on WA1, a helmet instead
of a leather hood and a second blade at the other end of the scythe on WA3, flames above the crown on WB1, a slightly
bowed scythe shaft on WB3."""
import json, os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
KEEP = ("Everything else stays exactly as it is in image 1: the creature's design, every piece of its gear, its pose, the view, "
        "the light, the plain white background, and the creature's place and size in the picture. Do not redesign anything, do not "
        "add anything and do not change the pose. One figure only; no text, no labels, no floor, no shadow on the background.")
HEAD = ("Image 1 is a finished picture of one enemy creature for a fantasy game, a wraith, alone on a plain light background. Make "
        "the same picture again with the correction named here. ")
def legs(what, cloth):
    return (f"Correction: a wraith floats and has no legs and no feet. In image 1 {what}. Remove them completely: no thighs, no "
            f"knees, no shins, no boots, no feet, no leg bones. Where they were there is only what hangs from the waist: {cloth}, "
            "which runs down into long, heavy, torn tails that end in ragged points in the air, with the plain background below "
            "them. Through the gaps and the holes in the cloth one sees only the plain background or more cloth, never a leg.")
FIX = {
 "WA1-king": legs("two armoured legs with boots hang down below the robes", "the layered black robes and the long midnight-blue cloak"),
 "WA2-lantern": legs("two armoured legs with boots hang down below the robes", "the layered black and midnight-blue robes, with the chains among them"),
 "WA3-reaper": legs("one armoured boot shows under the robes at the lower right", "the long black robes, with the chains among them"),
 "WB2-lantern": legs("two bone feet hang down below the shroud, and a bony knee and thigh show through the torn shroud on the right side of the picture",
                     "the ash-grey burial shroud") +
    (" Below the ribcage there is nothing but the shroud and the rope belt. Second correction: the lantern. In image 1 it is a "
     "modern storm lantern of pressed tin with a glass globe and a wire guard. Replace it by an ancient lantern of the same size, "
     "hanging from the same hand by the same ring and short chain: six-sided, of corroded bronze, green with verdigris, with a "
     "pointed roof, a ring on top and panes of thin, cracked, yellowed horn; inside it burns one tall tongue of green fire."),
 "WB3-reaper": ("Correction: in image 1 the picture has been placed on a larger white canvas. The long torn tails of the robe run up "
                "to a straight horizontal line near the top, where they are cut off flat: that line was the edge of an earlier, "
                "smaller frame. Complete the tails: each one runs on a little further upward and ends in ragged, torn points, well "
                "inside the picture, with clear white space above and beside them. No tail touches an edge of the picture and "
                "none ends in a straight cut."),
}
# WB3: the first take at 84 percent on a white 2048 canvas, bottom centre, so the cut tails have room above them
src = os.path.join(HERE, "gen", "WB3-reaper.png"); im = Image.open(src).convert("RGB"); S = im.size[0]; k = 0.84
sm = im.resize((round(S * k), round(S * k)), Image.LANCZOS); bg = im.getpixel((8, S - 8))
can = Image.new("RGB", (S, S), bg); can.paste(sm, ((S - sm.size[0]) // 2, S - sm.size[1]))
os.makedirs(os.path.join(HERE, "work"), exist_ok=True); cpath = os.path.join(HERE, "work", "WB3-reaper-canvas.png"); can.save(cpath)
print("WB3 canvas", can.size, "background", bg)
for slug, fix in FIX.items():
    old = json.load(open(os.path.join(HERE, "one", slug + ".json")))
    ref = cpath if slug == "WB3-reaper" else os.path.join(HERE, "gen", slug + "-take1.png")
    j = dict(code=old["code"], slug=slug + "-fix", name=old["name"], look=old["look"], take=2, prompt=HEAD + fix + "\n\n" + KEEP,
             reference_paths=[ref], references=[f"round 15 {old['code']} first take" + (" at 84 percent on a white canvas" if slug == "WB3-reaper" else "")],
             model="nano_banana_pro", aspect_ratio="1:1", gen_file=os.path.join(HERE, "gen", slug))
    json.dump(j, open(os.path.join(HERE, "one", slug + "-fix.json"), "w"), indent=1)
    print(j["code"], j["slug"], len(j["prompt"]), "chars")
