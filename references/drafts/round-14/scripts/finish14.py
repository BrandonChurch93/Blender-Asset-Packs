#!/usr/bin/env python3
"""Round 14: write the record into the repo's round-14 folder: the three scene first looks (labelled and clean), the
position sketches, the take that was not used with its prompt, prompts.json, measures.json and the scripts.
IDEAS.md is written by hand beside them. checks.json stays in this folder (check/)."""
import json, os, shutil, datetime, zoneinfo
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
RND = "/home/user/work/pack2/references/drafts/round-14"
TITLE = "Fantasy RPG Enemies (Pack 3)"
MT = zoneinfo.ZoneInfo("America/Boise")
def made(path):
    return datetime.datetime.fromtimestamp(os.path.getmtime(path), MT).strftime("%Y-%m-%d, %-I:%M %p Mountain Time")
def jpg(src, dst, q=92):
    Image.open(src).convert("RGB").save(dst, quality=q, subsampling=0 if q >= 90 else 2, optimize=True)

T1_RESULT = ("not used: asked to turn every wraith to the lens, the model redrew all three head-on and changed the designs. "
             "A skull face in the hood of the king and of the reaper, and eyes in a face above the lantern-bearer's veil (the designs have no faces). "
             "Legs and booted feet on the king (the designs have no legs or feet). The lantern in the lantern-bearer's right hand and the sickle in its left "
             "(the design has them the other way round). A round storm lantern in place of the six-sided one. The reaper's arms spread with the scythe "
             "in one hand (the design has both hands on it), and its shaft slightly curved.")
# code -> (name, [(take, gen file, prompt json, used, result)])
S = {
 "SC1": ("Goblin Scene", [("1", "gen/SC1-goblin-scene.png", "one/SC1-goblin-scene.json", True, "shown as a first look")]),
 "SC2": ("Wraith Scene", [("1", "gen/SC2-wraith-scene.png", "one/SC2-wraith-scene.json", False, T1_RESULT),
                          ("2", "gen/SC2-wraith-scene-take2.png", "one/SC2-wraith-scene-take2.json", True,
                           "shown as a first look: a new picture from the same position sketch, asked to keep every wraith as the sketch shows it; nothing is turned to the lens")]),
 "SC3": ("Troll Scene", [("1", "gen/SC3-troll-scene.png", "one/SC3-troll-scene.json", True, "shown as a first look")]),
}
HOW = {
 "SC1": "the five posed goblin finals of round 13 were cut out and placed by hand on a grey gradient as a position sketch (layout/SC1 position sketch.jpg; nothing is mirrored). The model was given the sketch and the five finals, and asked to keep the placement, to turn every goblin to the lens and to light them as one scene.",
 "SC2": "the three posed wraith finals of round 13 were cut out and placed by hand on a grey gradient as a position sketch (layout/SC2 position sketch.jpg; nothing is mirrored). The model was given the sketch and the three finals. Take 1 asked for every wraith to be turned to the lens; take 2 asked for every wraith to be kept as the sketch shows it.",
 "SC3": "no sketch. The model was given the troll's posed final of round 13 alone and asked to show the same troll in the same lunge from in front, with every piece of gear named by the troll's side and by the side of the picture.",
}
CHECK = {
 "SC1": "Five goblins, each where the position sketch puts it: the thief at the far left in the air, the scrapper left of centre in the air and the largest, the bone-wearer in the centre at the back and the smallest, the sneak right of centre at the bottom, the brute at the right. The prompt asked for every goblin to be turned to come straight at the lens; the picture keeps the three-quarter views of the finals instead. The scrapper, the bone-wearer and the sneak look at the viewer; the thief looks toward the right of the frame and the brute toward the left, so both face the middle. Gear and sides are as in the finals: the scrapper's saw-toothed dagger in its right hand, its pauldron on its left shoulder, crossed straps, wrist wraps; the bone-wearer's obsidian dagger raised in its left hand, skull cap, fur mantle, tooth necklace, red wraps, fur loincloth with a small skull; the sneak's stiletto in its left hand, hood, rope belt, one pouch; the brute's dagger in its left hand and its right hand reaching, pot helmet, breastplate, chain belt; the thief's two daggers, red velvet doublet, gold chains, belt with a brass buckle, cream cuffs, smirk. Two differences from the finals: both of the bone-wearer's eyes are red-orange, where its final has one milky eye (the prompt says the goblins' eyes are red-orange and does not name the milky eye), and its ear ring cannot be seen. The two goblins in the air cast large shadows on the ground at the lower left. Clods of mud hang in the air; bare wet earth with small stones and puddles; grey mist behind. No blood: the red-brown on the scrapper's and the sneak's blades and on the brute's breastplate is rust, as in the finals. No writing.",
 "SC2": "Take 2. Three wraiths, each where the position sketch puts it and posed as in its final: the king at the left, the lantern-bearer in the centre and the largest, the reaper at the right. King: spiked crown on the hood, the sword raised in its right hand, its left bone hand reaching, rusted pauldrons, breastplate and bracers, teal robe, belt with tassets, cape and ribbon hems streaming toward the right of the frame. Lantern-bearer: veil with a band, the six-sided lantern in its left hand (right side of the picture), the sickle in its right hand (left side of the picture), a ring of keys at its left hip. Reaper: pointed hood, both bone hands on the scythe, the shaft straight from end to end, chains on both wrists and round the waist. No wraith has a face: each hood holds darkness and two pale-blue points of light. No wraith has legs or feet. The white patch round the lantern in the sketch is gone; the lantern gives a pale-blue glow. A strip of wet earth under mist runs along the bottom; grey mist behind. No blood, no writing. The lantern-bearer faces the viewer. The king is turned a little toward the right of the frame and the reaper dives toward the left of the frame: the two outer wraiths close on the middle, not on the lens. Take 2 did not ask for any wraith to be turned or re-posed.",
 "SC3": "One troll, seen from in front, in the lunge of its final. Its right arm (left side of the picture) reaches at the lens, the hand open with four fingers and a thumb as in the final; the iron bracer with leather straps is on that forearm. Its left hand (right side of the picture) holds the club above the head, the thick end uppermost, with two iron bands and nails as in the final. The thick end is cut by the top edge of the frame (measured: see measures.json); the prompt asked for the end of the club inside the frame. The head is thrust forward, the mouth open in a roar, with two tusks, pointed ears and moss on the shoulders as in the final. Its right foot is planted ahead and breaks the ground; clods and stones hang in the air; its left foot is on the ground behind. The cauldron hangs on its chain at the left hip (right side of the picture); rope belt; stitched hide loincloth. The ground is churned, rocky mud with a little moss and puddles, where the prompt asked for flat earth with small stones. Grey mist behind. No blood, no writing.",
}
for d in ("", "clean", "layout", "unused", "scripts"):
    os.makedirs(os.path.join(RND, d), exist_ok=True)
out, unused, meas, calls = [], [], {}, 0
for code, (name, takes_in) in S.items():
    takes, used = [], None
    for label, f, pj, is_used, result in takes_in:
        calls += 1
        path = os.path.join(HERE, f); assert os.path.exists(path), path
        d = json.load(open(os.path.join(HERE, pj)))
        w, h = Image.open(path).size
        t = dict(take=label, references=d["references"], made=made(path), size=[w, h], result=result)
        meas[f"{code} take {label}"] = dict(size=[w, h], made=made(path),
            file_written_utc=datetime.datetime.fromtimestamp(os.path.getmtime(path), datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S"))
        if is_used:
            lab = [x for x in os.listdir(os.path.join(HERE, "final")) if f"Round 14 {code} " in x]; assert len(lab) == 1, lab
            fname = f"{code} - {name} first look.jpg"
            shutil.copy2(os.path.join(HERE, "final", lab[0]), os.path.join(RND, fname))
            jpg(path, os.path.join(RND, "clean", fname), q=93)
            sent = os.path.join(HERE, "send", lab[0])
            same = bool((np.asarray(Image.open(sent).convert("RGB")) == np.asarray(Image.open(os.path.join(RND, fname)).convert("RGB"))).all())
            meas[f"{code} take {label}"]["delivered_file"] = lab[0]
            meas[f"{code} take {label}"]["delivered_pixels_equal_repo_labelled_file"] = same
            used = (label, d, t["made"], fname, lab[0], [w, h])
        else:
            un = f"{code} take {label} (not used).jpg"
            jpg(path, os.path.join(RND, "unused", un), q=90)
            lab = [x for x in os.listdir(os.path.join(HERE, "final-unused")) if f"Round 14 {code} " in x]; assert len(lab) == 1, lab
            t["file"] = "unused/" + un
            unused.append(dict(code=code, name=name, take=label, file="unused/" + un, size=[w, h], model=d["model"], aspect_ratio=d["aspect_ratio"],
                               made=t["made"], shown_to_brandon_as=lab[0] + " (with a band that says it is not used)",
                               references=d["references"], result=result, prompt=d["prompt"]))
        takes.append(t)
    label, d, when, fname, lab, size = used
    out.append(dict(code=code, name=name, kind="scene first look, one 16:9 picture, no place or background chosen", file=fname,
                    clean_file="clean/" + fname, delivered_as=lab, size=size, model=d["model"], aspect_ratio=d["aspect_ratio"],
                    made_in="3d Asset Manager chat", made=when, take_used=label, takes_made=len(takes), takes=takes,
                    how_made=HOW[code], references=d["references"], after_generation="none: the picture is as generated; the labelled file adds a 150 px band above it",
                    check=CHECK[code], prompt=d["prompt"]))
# the club at the top edge of SC3 (measured on the generated file)
im = np.asarray(Image.open(os.path.join(HERE, "gen", "SC3-troll-scene.png")).convert("RGB")).astype(int)
lum = im[0].sum(axis=1) / 3; mist = float(np.median(lum[2100:2700])); dark = np.where(lum[1346:1800] < mist - 45)[0] + 1346
meas["SC3 club at the top edge"] = dict(row=0, mist_brightness=round(mist, 1), rule="pixels of row 0 between x 1346 and 1800 darker than the mist by more than 45",
                                        pixels=int(len(dark)), x_from=int(dark.min()), x_to=int(dark.max()))
for n in ("SC1", "SC2"):
    shutil.copy2(os.path.join(HERE, "layout", f"{n}-layout.jpg"), os.path.join(RND, "layout", f"{n} position sketch.jpg"))
    shutil.copy2(os.path.join(HERE, "layout", f"{n}-layout.json"), os.path.join(RND, "layout", f"{n}-layout.json"))
    meas[f"{n} position sketch"] = json.load(open(os.path.join(HERE, "layout", f"{n}-layout.json")))
for f in ("make_layout14.py", "build_prompts14.py", "tiles14.py", "label14.py", "finish14.py"):
    shutil.copy2(os.path.join(HERE, f), os.path.join(RND, "scripts", f))
json.dump(meas, open(os.path.join(RND, "measures.json"), "w"), indent=1, ensure_ascii=False)
json.dump(out, open(os.path.join(RND, "prompts.json"), "w"), indent=1, ensure_ascii=False)
json.dump(unused, open(os.path.join(RND, "unused", "prompts-unused.json"), "w"), indent=1, ensure_ascii=False)
json.dump(dict(checks=CHECK, takes={c: [(t[0], t[4]) for t in v[1]] for c, v in S.items()}, picture_calls=calls, failed_calls=[]),
          open(os.path.join(HERE, "check", "checks.json"), "w"), indent=1, ensure_ascii=False)
# the run log of the chat: add the wraith scene's second take
rj = os.path.join(HERE, "gen", "results.json"); r = json.load(open(rj))
if not any(x["code"] == "SC2-wraith-scene-take2" for x in r["rows"]):
    p = os.path.join(HERE, "gen", "SC2-wraith-scene-take2.png")
    r["rows"].append(dict(code="SC2-wraith-scene-take2", take=2, ok=True, w=2752, h=1536,
        file_written_utc=datetime.datetime.fromtimestamp(os.path.getmtime(p), datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")))
    json.dump(r, open(rj, "w"), indent=1)
print("pictures made", calls, "| shown", len(out), "| unused", len(unused))
for e in out: print(e["code"], "take", e["take_used"], "of", e["takes_made"], "|", e["made"], "|", e["file"], "|", len(e["prompt"]))
print(json.dumps(meas["SC3 club at the top edge"]))
print({k: v.get("delivered_pixels_equal_repo_labelled_file") for k, v in meas.items() if "take" in k})
tot = 0
for r_, _, fs in os.walk(RND):
    for f in fs: tot += os.path.getsize(os.path.join(r_, f))
print("round-14 folder", round(tot / 1e6, 1), "MB")
