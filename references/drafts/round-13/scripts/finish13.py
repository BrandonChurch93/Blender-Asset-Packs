#!/usr/bin/env python3
"""Round 13: write the record into the repo's round-13 folder: the nine posed finals, the page, the moment picture
(labelled and clean), the takes as generated, the layout collage, the design crops used as references, the takes not
used with their prompts, prompts.json, measures.json and the scripts. checks.json stays in this folder (check/)."""
import json, os, shutil, datetime, zoneinfo
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
RND = "/home/user/work/pack2/references/drafts/round-13"
TITLE = "Fantasy RPG Enemies (Pack 3)"
MT = zoneinfo.ZoneInfo("America/Boise")
def made(path):
    t = datetime.datetime.fromtimestamp(os.path.getmtime(path), MT)
    return t.strftime("%Y-%m-%d, %-I:%M %p Mountain Time")
def jpg(src, dst, q=92, max_side=None):
    im = Image.open(src).convert("RGB")
    if max_side: im.thumbnail((max_side, max_side))
    im.save(dst, quality=q, subsampling=0 if q >= 90 else 2, optimize=True)
REF = {"G1-sneak.jpg": "goblin 1 cut from the round 12 GB1 sheet, take 3 as generated (design only)",
       "G2-scrapper.jpg": "goblin 2 cut from the round 12 GB1 sheet, take 3 as generated (design only)",
       "G3-brute.jpg": "goblin 3 cut from the round 12 GB1 sheet, take 3 as generated (design only)",
       "G4-bonewearer.jpg": "goblin 4 cut from the round 12 GB1 sheet, take 3 as generated (design only)",
       "G5-thief.jpg": "goblin 5 cut from the round 12 GB1 sheet, take 3 as generated (design only)",
       "W1-reaper.jpg": "wraith 1 cut from the round 12 WR1 sheet (design only)",
       "W2-king.jpg": "wraith 2 cut from the round 12 WR1 sheet (design only)",
       "W3-lantern.jpg": "wraith 3 cut from the round 12 WR1 sheet (design only)",
       "T1-troll.jpg": "the troll cut from the round 12 TL1 sheet, take 2 as generated (design only)",
       "W1-reaper-take1.jpg": "round 13 W1 take 1 (the picture to correct)",
       "GROUP-goblins.jpg": "the five goblins of the round 12 GB1 sheet in a row, the grey scale figure cut away",
       "GROUP-wraiths.jpg": "the three wraiths of the round 12 WR1 sheet in a row, the grey scale figure cut away",
       "M4-layout.jpg": "the layout collage of the nine posed finals (layout/M4 layout collage.jpg)",
       "detail-goblins.jpg": "the five posed goblin finals on one white sheet",
       "detail-wraiths.jpg": "the three posed wraith finals on one white sheet",
       "detail-troll.jpg": "the posed troll final on white"}
# code -> (name, [(take label, gen file, prompt json, used, result)])
F = {
 "G1": ("Goblin Sneak", [("1", "gen/G1-sneak.png", "one/G1-sneak.json", True, "used")]),
 "G2": ("Goblin Scrapper", [("1", "gen/G2-scrapper.png", "one/G2-scrapper.json", True, "used")]),
 "G3": ("Goblin Brute", [("1", "gen/G3-brute.png", "one/G3-brute.json", True, "used")]),
 "G4": ("Goblin Bone-Wearer", [("1", "gen/G4-bonewearer.png", "one/G4-bonewearer.json", True, "used")]),
 "G5": ("Goblin Thief", [("1", "gen/G5-thief.png", "one/G5-thief.json", True, "used")]),
 "W1": ("Wraith Reaper", [("1", "gen/W1-reaper.png", "one/W1-reaper.json", False, "not used: the scythe's shaft is bent in a curve, like a bow; the sheet shows a straight shaft"),
                          ("2", "gen/W1-reaper-take2.png", "one/W1-reaper-take2.json", True, "used: an edit of take 1 that straightens the shaft and keeps the rest")]),
 "W2": ("Wraith King", [("1", "gen/W2-king.png", "one/W2-king.json", True, "used")]),
 "W3": ("Wraith Lantern-Bearer", [("1", "gen/W3-lantern.png", "one/W3-lantern.json", True, "used")]),
 "T1": ("Troll", [("1", "gen/T1-troll.png", "one/T1-troll.json", True, "used")]),
}
ROW = "not used: the nine creatures stand spread out evenly in a row across the frame, not as one layered attack"
M = {
 "M1": ("The moment, seen through the victim's eyes", "unused", "gen/M1-victims-eyes.png", "one/M1-victims-eyes.json", False, ROW),
 "M2": ("The moment, from a raised view", "unused", "gen/M2-raised-view.png", "one/M2-raised-view.json", False, ROW),
 "M3": ("The moment, from a low side view", "unused", "gen/M3-low-side-view.png", "one/M3-low-side-view.json", False, ROW),
 "M4": ("The moment, built from the nine posed finals", "shown", "gen/M4-layered-ambush.png", "one/M4-layered-ambush.json", True,
        "shown as a first look: the nine finals were placed by hand as a collage (layout/), and the model was asked to light them as one scene and keep every creature where it is"),
}
CHECK = {
 "G1": "A low dart. Hood with holes, rope belt, one belt pouch (the sheet shows two), a narrow face of its own. The stiletto is in the left hand; the sheet and the prompt have it in the right. Background pure white as generated.",
 "G2": "In the air in mid-leap. The saw-edged dagger is raised in the right hand, the pauldron is on the left shoulder; crossed straps, wrist wraps, scars. Background pure white as generated.",
 "G3": "Charging at a run. Pot helmet, breastplate, chain belt, loincloth, warts, and the face of the sheet, bellowing. The dagger is in the left hand; the sheet and the prompt have it in the right. Came back on light grey (242) with a floor shadow.",
 "G4": "Standing wide with the obsidian dagger raised. Skull cap, fur mantle, tooth necklace, red wraps on both forearms, the left upper arm and the right shin, a fur loincloth with a small skull and a rat tail, ash on the face, one milky eye. The dagger is in the left hand; the sheet and the prompt have it in the right. The free hand is an open claw; the prompt asked for a pointing hand. Background pure white as generated.",
 "G5": "Running, a dagger in each hand. Velvet doublet, two gold chains, belt with a brass buckle, cream cuffs, long nose, smirk. The ear ring and the split hanging sleeves of the sheet cannot be seen in this view. Background pure white as generated.",
 "W1": "Take 2. Diving, the scythe held in both hands, its shaft straight from the butt through both hands to the head. Pointed hood, no face, two pale-blue points of light, shoulder mantle, sash, chains on both forearms and on the sash, bone hands, ribbon hems, no feet. Came back on light grey (240).",
 "W2": "Sword raised in the right hand, the left bone hand reaching. Spiked crown on the hood, no face, rusted pauldrons, breastplate and bracers, teal robe, belt with tassets, ribbon hems, no feet. Came back on light grey (244).",
 "W3": "Lantern held out in the left hand, sickle in the right, a ring of keys at the left hip. Veil with a band, no face, no feet. A faint bluish haze round the lantern. The pose is calmer than the prompt asked. Background pure white as generated.",
 "T1": "Lunging. The club is raised behind the head in the left (far) hand; the right (near) forearm, with the bracer, reaches forward with the hand open. Cauldron and chain at the left hip, rope belt, stitched hide loincloth, tusks, moss. Matches the sheet. Came back on light grey (239) with a floor shadow.",
 "M1": "Nine creatures, evenly spaced in a row across the frame.",
 "M2": "Nine creatures, evenly spaced in a row across the frame.",
 "M3": "Nine creatures, evenly spaced in a row across the frame.",
 "M4": "Nine creatures, each where the layout collage puts it: the troll in the centre, lunging toward the right of the frame with the club raised behind its head in its left hand and its right hand reaching; the scrapper in the air at the left front; the bone-wearer, the sneak and the brute along the bottom; the thief behind the brute; the lantern-bearer at the upper left, the king at the upper middle and the reaper at the upper right. Gear and sides are as in the finals: the scrapper's pauldron on its left shoulder, the bone-wearer's red wraps, the reaper's straight shaft, the king's sword in the right hand, the lantern in the left hand with the keys at the left hip, the troll's bracer on its right forearm and its cauldron at the left hip. The thief's second dagger is hidden behind the brute. The wraiths have no faces and no feet. No blood: the red-brown on the scrapper's blade and on the brute's breastplate is rust, as in the finals. Wet trampled earth with clods frozen in the air, grey mist, nothing else behind. The scene is seen a little from the side: the scrapper, the bone-wearer and the lantern-bearer face the viewer; the troll, the sneak, the thief and the brute move across the frame. The goblins are 385 to 880 px tall in the layout, set by hand to give depth, not measured against the scale of 90, 210 and 320 cm.",
}
for d in ("", "as-generated", "clean", "layout", "ref", "unused", "scripts"):
    os.makedirs(os.path.join(RND, d), exist_ok=True)
meas = json.load(open(os.path.join(HERE, "final", "measures.json")))
out, unused, calls = [], [], 0
for code, (name, takes_in) in F.items():
    takes, used = [], None
    for label, f, pj, is_used, result in takes_in:
        calls += 1
        path = os.path.join(HERE, f); assert os.path.exists(path), path
        d = json.load(open(os.path.join(HERE, pj)))
        refs = [REF[os.path.basename(p)] for p in d["reference_paths"]]
        t = dict(take=label, references=refs, made=made(path), result=result)
        if is_used:
            ag = f"{code} take {label} as generated.jpg"
            jpg(path, os.path.join(RND, "as-generated", ag))
            t["as_generated_file"] = "as-generated/" + ag
            used = (label, d["prompt"], refs, made(path))
        else:
            un = f"{code} take {label} (not used).jpg"
            jpg(path, os.path.join(RND, "unused", un), q=85, max_side=1376)
            t["file"] = "unused/" + un
            unused.append(dict(code=code, name=name, take=label, file="unused/" + un, references=refs, result=result, prompt=d["prompt"]))
        takes.append(t)
    m = meas[code]
    fname = f"{code} - {name} posed final.png"
    shutil.copy2(os.path.join(HERE, "final", m["file"]), os.path.join(RND, fname))
    post = dict(background_as_generated_rgb=m["background_rgb_as_generated"], floor_shadow_cleared=m["floor_shadow_cleared"],
                scale_applied=m["scale"], fill_of_width=m["fill_of_width"], fill_of_height=m["fill_of_height"],
                largest_change_2px_inside_figure=m["largest_change_2px_inside_figure"])
    out.append(dict(code=code, name=name, kind="posed final, one creature alone on white", file=fname, delivered_as=m["file"],
                    size=[2100, 2100], model="nano_banana_pro", aspect_ratio="1:1", made_in="3d Asset Manager chat",
                    made=used[3], take_used=used[0], takes_made=len(takes), takes=takes, references=used[2],
                    after_generation=post, check=CHECK[code], prompt=used[1]))
for code, (name, state, f, pj, is_used, result) in M.items():
    calls += 1
    path = os.path.join(HERE, f); assert os.path.exists(path), path
    d = json.load(open(os.path.join(HERE, pj)))
    refs = [REF[os.path.basename(p)] for p in d["reference_paths"]]
    if is_used:
        lab = [x for x in os.listdir(os.path.join(HERE, "final-moment")) if "M4" in x]; assert len(lab) == 1
        shutil.copy2(os.path.join(HERE, "final-moment", lab[0]), os.path.join(RND, "M4 - The Moment first look.jpg"))
        jpg(path, os.path.join(RND, "clean", "M4 - The Moment first look.jpg"), q=93)
        out.append(dict(code=code, name=name, kind="the moment, one 16:9 picture", file="M4 - The Moment first look.jpg",
                        clean_file="clean/M4 - The Moment first look.jpg", delivered_as=lab[0], size=[2752, 1536],
                        model=d["model"], aspect_ratio=d["aspect_ratio"], made_in="3d Asset Manager chat", made=made(path),
                        take_used="1", takes_made=1, takes=[dict(take="1", references=refs, made=made(path), result=result)],
                        references=refs, check=CHECK[code], prompt=d["prompt"]))
    else:
        un = f"{code} {name} (not used).jpg"
        jpg(path, os.path.join(RND, "unused", un), q=85, max_side=1376)
        unused.append(dict(code=code, name=name, take="1", file="unused/" + un, references=refs, made=made(path), result=result,
                           check=CHECK[code], prompt=d["prompt"]))
page = [x for x in os.listdir(os.path.join(HERE, "final")) if "Nine Posed Finals" in x]; assert len(page) == 1
shutil.copy2(os.path.join(HERE, "final", page[0]), os.path.join(RND, "ALL - round 13 nine posed finals.jpg"))
shutil.copy2(os.path.join(HERE, "layout", "M4-layout.jpg"), os.path.join(RND, "layout", "M4 layout collage.jpg"))
shutil.copy2(os.path.join(HERE, "layout", "M4-layout.json"), os.path.join(RND, "layout", "M4-layout.json"))
for f in sorted(os.listdir(os.path.join(HERE, "ref"))):
    shutil.copy2(os.path.join(HERE, "ref", f), os.path.join(RND, "ref", f))
shutil.copy2(os.path.join(HERE, "refs.json"), os.path.join(RND, "ref", "refs.json"))
for f in ("make_refs.py", "build_prompts.py", "tiles.py", "finish_finals.py", "make_layout.py", "finish13.py"):
    shutil.copy2(os.path.join(HERE, f), os.path.join(RND, "scripts", f))
json.dump(meas, open(os.path.join(RND, "measures.json"), "w"), indent=1, ensure_ascii=False)
json.dump(out, open(os.path.join(RND, "prompts.json"), "w"), indent=1, ensure_ascii=False)
json.dump(unused, open(os.path.join(RND, "unused", "prompts-unused.json"), "w"), indent=1, ensure_ascii=False)
os.makedirs(os.path.join(HERE, "check"), exist_ok=True)
json.dump(dict(checks=CHECK, takes={c: [(t[0], t[4]) for t in v[1]] for c, v in F.items()},
               moment={c: v[5] for c, v in M.items()}, picture_calls=calls, failed_calls=[]),
          open(os.path.join(HERE, "check", "checks.json"), "w"), indent=1, ensure_ascii=False)
print("pictures made", calls, "| shown", len(out), "| unused", len(unused))
for e in out:
    print(e["code"], "take", e["take_used"], "of", e["takes_made"], "|", e["made"], "|", e["file"], "|", len(e["prompt"]))
tot = 0
for r, _, fs in os.walk(RND):
    for f in fs: tot += os.path.getsize(os.path.join(r, f))
print("round-13 folder", round(tot / 1e6, 1), "MB")
