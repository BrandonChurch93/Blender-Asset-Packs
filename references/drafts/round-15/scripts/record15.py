#!/usr/bin/env python3
"""Round 15: write the round's record into the main repo (references/drafts/round-15/): the pictures under their repo
names, the layouts, the takes not used, prompts.json, measures.json and the scripts. IDEAS.md is written by hand.
Usage: record15.py"""
import glob, hashlib, json, os, shutil, sys
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/user/work/pack2/references/drafts/round-15"
sys.path.insert(0, "/home/user/work/pack2/tools/refs")
import label_round as L
T = "Fantasy RPG Enemies (Pack 3)"
J = lambda p: json.load(open(os.path.join(HERE, p)))
one = lambda s: J(f"one/{s}.json")
for d in ("", "as-generated", "clean", "layout", "unused", "scripts"): os.makedirs(os.path.join(REPO, d), exist_ok=True)
def jpg(src, dst, q=92):
    Image.open(os.path.join(HERE, src)).convert("RGB").save(os.path.join(REPO, dst), quality=q, subsampling=0)
def cp(src, dst): shutil.copyfile(os.path.join(HERE, src), os.path.join(REPO, dst))
def same_pixels(a, b):
    return bool(np.array_equal(np.asarray(Image.open(a).convert("RGB")), np.asarray(Image.open(b).convert("RGB"))))
FM = J("final/measures.json"); CM = J("check/measures.json")

# ------------------------------------------------------------------ the eight single-creature pictures
SINGLES = [
 # code, slug, repo name, delivered name, take used, why take 2
 ("G1", "G1-sneak-dive", "Goblin Sneak", "G1 Goblin Sneak", 1, None),
 ("G5", "G5-thief-sprint", "Goblin Thief", "G5 Goblin Thief", 1, None),
 ("WA1", "WA1-king", "Wraith King look A", "WA1 Wraith King (Look A)", 2, "legs, not used"),
 ("WA2", "WA2-lantern", "Wraith Lantern-Bearer look A", "WA2 Wraith Lantern-Bearer (Look A)", 2, "legs, not used"),
 ("WA3", "WA3-reaper", "Wraith Reaper look A", "WA3 Wraith Reaper (Look A)", 2, "boot, not used"),
 ("WB1", "WB1-king", "Wraith King look B", "WB1 Wraith King (Look B)", 1, None),
 ("WB2", "WB2-lantern", "Wraith Lantern-Bearer look B", "WB2 Wraith Lantern-Bearer (Look B)", 2, "leg bones and storm lantern, not used"),
 ("WB3", "WB3-reaper", "Wraith Reaper look B", "WB3 Wraith Reaper (Look B)", 2, "robe cut by the frame, not used"),
]
CHECK = {
 "G1": ("One goblin in the air, leaning toward the lower left of the picture, both knees bent, bare clawed feet. Hood up, ragged brown cloak flaring "
        "behind it toward the right, rope belt with one pouch, ragged loincloth, as in its round 13 picture. The rusty dagger is raised in its left "
        "hand (right side of the picture), point down; its right hand (left side of the picture) reaches forward and down with the claws spread. "
        "Plain white background, nothing cropped.",
        "The prompt asked for a dive; the picture reads as a lunge in mid-air."),
 "G5": ("One goblin running straight at the viewer, one bare foot forward with its sole toward the viewer, the other leg bent behind. Red velvet "
        "coat with gold buttons and cream cuffs, gold chains, a belt with a brass buckle, a grin, as in its round 13 picture. A straight dagger in "
        "each hand: the one in its right hand (left side of the picture) points across the picture, the one in its left hand (right side of the "
        "picture) points down. Plain white background, nothing cropped.",
        "None found."),
 "WA1": ("Take 2. One wraith, upright, floating. A closed helm with a crown of long spikes and light behind its two eye slits, a mail collar, a dark fur "
         "collar, pauldrons, a fluted breastplate with one crack of blue-white light, a belt with two tassets, a midnight-blue cloak and black robes "
         "that end in torn tails. No legs and no feet. The great sword with glowing runes is in its right hand (left side of the picture), held out "
         "to the side with the point up; its left hand reaches toward the viewer. Plain white background, nothing cropped.",
         "The prompt asked for the sword raised above the head; it is held out to the side."),
 "WA2": ("Take 2. One wraith, floating, leaning toward the left of the picture. A black hood with a veil of chain mail under a spiked circlet, two points of "
         "light behind the veil, a yoke across the shoulders, a collar of large keys with a padlock, a second padlock on a chain, a belt with a "
         "pouch, chains, layered black and midnight-blue robes that end in torn tails. No legs and no feet. An iron cage lantern with blue-white "
         "fire hangs from its left hand (right side of the picture), held out to the side; a saw-toothed reaping hook is in its right hand (left "
         "side of the picture), held low. Plain white background, nothing cropped.",
         "The prompt asked for the lantern in the right hand and the hook in the left; they are the other way round."),
 "WA3": ("Take 2. One wraith diving toward the lower left of the picture. A riveted iron helm with light behind its eye slits, black armour wound with heavy "
         "chains, one crack of blue-white light in the breastplate, black robes and loose chains streaming up and to the right. No legs and no feet. "
         "Both hands hold a war scythe that has a curved blade at each end, both blades with glowing runes. Plain white background, nothing cropped.",
         "The prompt asked for a leather hood and for one blade; the picture has a helm and a blade at both ends of the shaft."),
 "WB1": ("Take 1. One wraith, upright, floating, leaning toward the right of the picture. A crowned skull in a grey hood, green fire in the eye sockets and "
         "above the crown, an ermine collar with a chain, a split bronze breastplate over a ribcage lit green from inside, gold-bordered grave robes and a "
         "long torn cloak. No legs and no feet. The corroded great sword is raised in its right hand (left side of the picture); its left bone hand "
         "reaches toward the viewer. Plain white background, nothing cropped.",
         "Green flames stand above the crown; the prompt did not ask for them."),
 "WB2": ("Take 2. One wraith, floating. A skull under a grey gauze veil with a thin circlet, clusters of burning candles on both shoulders, an ash-grey "
         "shroud torn open over a ribcage full of green fire, a rope belt with a ring of large keys; the shroud ends in torn tails. No legs, no feet "
         "and no leg bones. A six-sided bronze lantern, green with verdigris, with a pointed roof and one green flame, hangs by a ring and a short "
         "chain from its left hand (right side of the picture); a reaping hook is in its right hand (left side of the picture), with a shackle and "
         "a short chain on that wrist. Plain white background, nothing cropped.",
         "The prompt asked for the lantern in the right hand and the hook in the left; they are the other way round."),
 "WB3": ("Take 2. One wraith diving head first toward the lower left of the picture. A skull in a black cowl, green fire in the eye sockets, a bare "
         "ribcage lit green from inside, rusted chains with padlocks on both wrists, a rope round the waist, an hourglass at the belt. Both bone hands "
         "hold a scythe with one blade. The long black robe streams up toward the upper right and ends in ragged points inside the picture. No legs and "
         "no feet. Plain white background, nothing cropped.",
         "The scythe's shaft bows slightly; the prompt asked for a straight shaft."),
}
FIXWHY = {
 "WA1": "Take 1 came back with two armoured legs with boots below the robes. A wraith has no legs. Take 2 is take 1 fed back in with that one correction.",
 "WA2": "Take 1 came back with two armoured legs with boots below the robes. Take 2 is take 1 fed back in with that one correction.",
 "WA3": "Take 1 came back with one armoured boot under the robes. Take 2 is take 1 fed back in with that one correction.",
 "WB2": ("Take 1 came back with two bone feet below the shroud and a knee and thigh showing through it, and with a pressed-tin storm lantern with a glass "
         "globe, a nineteenth-century object. Take 2 is take 1 fed back in with those two corrections."),
 "WB3": ("In take 1 the robe's tails ran out of the top of the frame, which spoils the picture as an input for an image-to-3D tool. Take 1 was placed at "
         "84 percent on a white canvas and fed back in with one correction: complete the tails inside the picture."),
}
MADE1, MADE1B, MADE2, MADE2B = ("2026-12-04, about 1:04 PM Mountain Time", "2026-12-04, 1:07 PM Mountain Time",
                                "2026-12-04, 1:21 PM Mountain Time", "2026-12-04, 1:29 PM Mountain Time")
P, PU, M = [], [], {}
for code, slug, rname, dname, used, why in SINGLES:
    fin = f"final/{T} - Round 15 {dname} - 2100x2100.png"; repo_file = f"{code} - {rname} posed final.png"
    cp(fin, repo_file)
    jpg(f"gen/{slug}.png", f"as-generated/{code} take {used} as generated.jpg")
    j1 = one(slug); takes = []
    t1 = dict(take="1", made=MADE1, references=j1.get("references") or "none: drawn from words alone", prompt=j1["prompt"])
    if code == "G5":
        t1["note"] = ("The first call for this picture failed with a connection error and returned no picture; the same call was sent again. "
                      "A failed call is not a take.")
    if used == 2:
        jf = one(slug + "-fix")
        jpg(f"gen/{slug}-take1.png", f"unused/{code} take 1 ({why}).jpg")
        t1["result"] = "not used: " + FIXWHY[code]; t1["file"] = f"unused/{code} take 1 ({why}).jpg"
        PU.append(dict(code=code, name=rname, **t1))
        takes = [dict(take="1", made=MADE1, result="not used; its prompt is in unused/prompts-unused.json", file=t1["file"]),
                 dict(take="2", made=MADE1B, references=jf.get("references"), prompt=jf["prompt"], why=FIXWHY[code])]
    else:
        takes = [t1]
    m = FM[code]
    P.append(dict(code=code, name=rname, kind="single-creature picture in its attack pose, one figure on white, 1:1; also the input picture for the image-to-3D tool",
                  file=repo_file, as_generated_file=f"as-generated/{code} take {used} as generated.jpg",
                  delivered_as=os.path.basename(fin), size=[2100, 2100], model="nano_banana_pro", aspect_ratio="1:1",
                  made_in="3d Asset Manager chat", take_used=str(used), takes_made=used, takes=takes,
                  factual_check=CHECK[code][0], differs_from_the_prompt=CHECK[code][1]))
    M[code] = dict(m, repo_file=repo_file, delivered_file=os.path.basename(fin),
                   delivered_bytes_equal_repo_file=hashlib.md5(open(os.path.join(HERE, fin), "rb").read()).hexdigest() ==
                   hashlib.md5(open(os.path.join(REPO, repo_file), "rb").read()).hexdigest())

# ------------------------------------------------------------------ the four scenes
SCENES = [
 ("SC4", "SC4-goblin-scene", "Goblin Scene", "SC4 Goblin Scene", 2, "SC4-goblin-scene-take2", "a sunken forest road at dusk"),
 ("SC5", "SC5-wraith-scene-look-A", "Wraith Scene look A", "SC5 Wraith Scene (Look A)", 1, "SC5-wraith-scene-look-A", "the graveyard of a ruined abbey at night"),
 ("SC6", "SC6-wraith-scene-look-B", "Wraith Scene look B", "SC6 Wraith Scene (Look B)", 1, "SC6-wraith-scene-look-B", "the graveyard of a ruined abbey at night"),
 ("SC7", "SC7-troll-scene", "Troll Scene", "SC7 Troll Scene", 1, "SC7-troll-scene", "an old stone bridge in a mountain gorge"),
]
SCHECK = {
 "SC4": ("Take 2. Five goblins, each where the layout collage puts it, in the pose of its single picture: the thief at the left, running, on the leaf litter at "
         "the foot of the left bank; the scrapper left of centre, in the air, the largest; the bone-wearer in the centre at the back, the smallest, standing "
         "on the road; the sneak at the upper right, in the air, touching nothing; the brute at the right, running. Gear and sides as in the single pictures: "
         "the scrapper screams, its saw-toothed dagger in its right hand (left side of the picture), its pauldron on its left shoulder; the bone-wearer's "
         "obsidian dagger aloft in its left hand, skull cap, fur mantle, tooth necklace, red wraps; the sneak's dagger raised in its left hand, hood, cloak, "
         "rope belt and pouch; the brute's upturned cooking pot, breastplate, chain belt and its dagger in its left hand; the thief's two daggers, red "
         "velvet coat and gold chains. All five are barefoot. The place: a sunken road of dark earth with wheel ruts, puddles and fallen oak leaves, between "
         "two earth banks laced with roots, ferns and moss; old mossy oaks on both banks with boughs over the road; blue-green forest and mist behind; a "
         "patch of evening sky at the top. Warm low light on the leaves and the right bank. Leaves and a few clods hang in the air. No blood, no writing.",
         "The cast shadows of the two goblins in the air cannot be told apart from the shadow that lies across the road. Boughs pass behind the scrapper's "
         "and the sneak's dagger hands. The bone-wearer's milky eye and ear ring are too small to check at this size."),
 "SC5": ("Three wraiths, each where the layout collage puts it, in the pose of its single picture: the king at the left, the lantern-bearer in the centre and "
         "the largest, the reaper at the upper right, diving. King: spiked crown on a closed helm, light behind the eye slits, fur collar, breastplate with "
         "a crack of light, the rune sword in its right hand (left side of the picture), its left hand reaching. Lantern-bearer: mail veil under a spiked "
         "circlet, yoke, collar of keys and padlocks, the cage lantern with blue-white fire in its left hand (right side of the picture), the saw-toothed "
         "hook in its right hand. Reaper: riveted helm, chains, both hands on the scythe with a rune blade at each end. No wraith has a face, legs or feet; "
         "the robes end in torn tails above the grass. The place: a graveyard in long grass with low fog, leaning headstones, stone crosses, a table tomb "
         "with a cracked lid, a length of rusted iron railing, a bare dead tree, and behind them the roofless shell of a church with pointed arches and a "
         "round window with stone tracery and no glass. Heavy night cloud; a full moon between the king and the lantern-bearer. Thin trails of fog rise "
         "below the reaper. No blood.",
         "One headstone at the lower left carries faint carving that cannot be read; the prompt asked for no writing."),
 "SC6": ("Three wraiths, each where the layout collage puts it, in the pose of its single picture: the king at the left, the lantern-bearer in the centre and "
         "the largest, the reaper at the right, diving head first. King: crowned skull, green fire in the sockets and above the crown, ermine collar, split "
         "breastplate over a lit ribcage, the sword raised in its right hand (left side of the picture), its left bone hand reaching. Lantern-bearer: veiled "
         "skull, candles on both shoulders, lit ribcage, rope belt with keys, the six-sided bronze lantern with a green flame in its left hand (right side "
         "of the picture), the hook in its right hand. Reaper: skull in a black cowl, lit ribcage, chains and padlocks on the wrists, hourglass, both bone "
         "hands on the scythe, the robe streaming up. No wraith has legs or feet. The place: the same kind of graveyard as SC5, drawn anew: headstones, "
         "stone crosses, a table tomb with a cracked lid, a bare dead tree, low fog, the roofless shell of a church with pointed arches and an empty "
         "traceried window; heavy night cloud; a full moon between the king and the lantern-bearer. The lantern throws green light on the fog and the "
         "nearest stones. No blood, no writing.",
         "There is no iron railing; the prompt asked for one. The graveyard is not the same drawing as in SC5: the stones and the ruin stand differently."),
 "SC7": ("One troll, the troll of round 14 SC3 in the same lunge: its right hand (left side of the picture) open and reaching at the lens, the iron bracer on "
         "that forearm; the club in its left hand above the head, whole and inside the frame, with two iron bands and nails and sky above it; the cauldron "
         "on its chain at the left hip; rope belt and hide loincloth; the roar. Its leading foot breaks the paving: cracked slabs, with stones and grit in "
         "the air. The troll is at 86 percent of its size in round 14 SC3. The place: a causeway of large worn stone blocks with low broken parapets, moss "
         "and puddles; the gorge falls away on both sides; grey cliffs with pines; a thin waterfall at the left; the mouth of a cave at the far end, on the "
         "right; grey cloud. No grey bands and no seams are left from the larger canvas. No blood, no writing.",
         "None found."),
}
for code, slug, rname, dname, used, used_slug, place in SCENES:
    lab = f"final/{T} - Round 15 {dname} - 2752x1686.jpg"; repo_file = f"{code} - {rname}.jpg"
    cp(lab, repo_file); jpg(f"gen/{slug}.png", f"clean/{code} - {rname}.jpg")
    j = one(used_slug)
    if code == "SC4":
        j1 = one("SC4-goblin-scene"); why = ("not used: all five goblins came back redrawn. One common face; boots, breeches and other outfits; the brute in a real "
              "helmet with no breastplate; the bone-wearer's dagger in its right hand; the sneak hanging from a bough by its left hand with the dagger in its "
              "right; the thief and the scrapper in each other's places. The designs of the five goblins were already fixed, so the scene was drawn again.")
        jpg("gen/SC4-goblin-scene-take1.png", "unused/SC4 take 1 (not used).jpg"); jpg("layout/SC4-layout.jpg", "unused/SC4 take 1 layout.jpg")
        cp("layout/SC4-layout.json", "unused/SC4-take-1-layout.json")
        PU.append(dict(code="SC4", name=rname, take="1", made=MADE2, references=j1["references"], prompt=j1["prompt"], result=why,
                       file="unused/SC4 take 1 (not used).jpg", layout="unused/SC4 take 1 layout.jpg",
                       shown_to_brandon=f"{T} - Round 15 SC4 Goblin Scene Take 1 (Not Used) - 2752x1686.jpg"))
        takes = [dict(take="1", made=MADE2, result="not used; its prompt is in unused/prompts-unused.json", file="unused/SC4 take 1 (not used).jpg"),
                 dict(take="2", made=MADE2B, references=j["references"], prompt=j["prompt"],
                      why="Take 1 damaged designs that were already fixed. What changed for take 2: a clean collage of the five single pictures on a plain "
                          "gradient as image 1, no bough, and bare feet, the cooking pot and each goblin's own face said in words.")]
    else:
        takes = [dict(take="1", made=MADE1 if code == "SC7" else MADE2, references=j["references"], prompt=j["prompt"])]
    P.append(dict(code=code, name=rname, kind="scene, one 16:9 picture, in its own place", place=place, file=repo_file, clean_file=f"clean/{code} - {rname}.jpg",
                  delivered_as=os.path.basename(lab), size=[2752, 1536], model="nano_banana_pro", aspect_ratio="16:9", made_in="3d Asset Manager chat",
                  take_used=str(used), takes_made=used, takes=takes, factual_check=SCHECK[code][0], differs_from_the_prompt=SCHECK[code][1]))
    M[code] = dict(size=[2752, 1536], file_written_utc=CM.get(used_slug, CM.get(slug, {})).get("file_written_utc"),
                   repo_file=repo_file, delivered_file=os.path.basename(lab),
                   delivered_pixels_equal_repo_file=same_pixels(os.path.join(HERE, "send", os.path.basename(lab)), os.path.join(REPO, repo_file)))
# layouts
for src, dst in (("layout/SC4B-layout.jpg", "layout/SC4 layout collage.jpg"), ("layout/SC5-layout.jpg", "layout/SC5 layout collage.jpg"),
                 ("layout/SC6-layout.jpg", "layout/SC6 layout collage.jpg"), ("layout/SC7-troll-canvas.jpg", "layout/SC7 canvas.jpg")): jpg(src, dst, 90)
cp("layout/SC4B-layout.json", "layout/SC4-layout.json"); cp("layout/SC5-layout.json", "layout/SC5-layout.json"); cp("layout/SC6-layout.json", "layout/SC6-layout.json")
M["layouts"] = dict(SC4=J("layout/SC4B-layout.json"), SC5=J("layout/SC5-layout.json"), SC6=J("layout/SC6-layout.json"),
                    SC7="round 14 SC3 at 86 percent on a 2752x1536 canvas, grey bands above and at the sides (make_canvas15.py)")
M["calls"] = dict(part_1=J("gen/results-part1.json"), part_1b_corrections=J("gen/results-part1b.json"), part_2_scenes=J("gen/results-part2.json"),
                  part_2b_goblin_scene_take_2=J("gen/results-part2b.json"))
for k in M["calls"].values():
    for r in (k if isinstance(k, list) else [k]):
        if "paths" in r: r["paths"] = [os.path.basename(p) for p in r["paths"]]
        if "error" in r: r["error"] = r["error"].split("details = ")[-1][:90]
M["delivered"] = "2026-12-04, about 1:32 PM (the eight single pictures) and about 1:34 PM (the four scenes and the goblin scene's take 1, marked not used), Mountain Time"
json.dump(P, open(os.path.join(REPO, "prompts.json"), "w"), indent=1)
json.dump(PU, open(os.path.join(REPO, "unused", "prompts-unused.json"), "w"), indent=1)
json.dump(M, open(os.path.join(REPO, "measures.json"), "w"), indent=1)

# ------------------------------------------------------------------ one sheet of the eight single pictures
cell, gap, band, cap = 680, 8, 150, 64
W = 4 * cell + 5 * gap; H = band + 2 * (cell + cap) + 3 * gap
sheet = Image.new("RGB", (W, H), L.BAND); d = ImageDraw.Draw(sheet)
d.text((28, 20), T, font=L.font("Bold", 58), fill=L.WHITE)
d.text((28, 96), "Round 15: the eight new single-creature pictures (two goblins redrawn; the wraiths in look A and look B)", font=L.font("SemiBold", 32), fill=L.MUTED)
order = ["G1", "WA1", "WA2", "WA3", "G5", "WB1", "WB2", "WB3"]; names = {c: n for c, _, n, _, _, _ in SINGLES}
for i, c in enumerate(order):
    x = gap + (i % 4) * (cell + gap); y = band + gap + (i // 4) * (cell + cap + gap)
    im = Image.open(glob.glob(os.path.join(REPO, f"{c} - *posed final.png"))[0]).convert("RGB").resize((cell, cell), Image.LANCZOS)
    sheet.paste(im, (x, y)); d.text((x + 14, y + cell + 12), f"{c} · {names[c]}", font=L.font("SemiBold", 30), fill=L.WHITE)
sheet.save(os.path.join(REPO, "ALL - round 15 eight posed finals.jpg"), quality=90, subsampling=0)
sheet.resize((W * 2 // 5, H * 2 // 5), Image.LANCZOS).save(os.path.join(HERE, "view", "ALL-sheet-small.jpg"), quality=88)
# scripts
for f in sorted(glob.glob(os.path.join(HERE, "*.py"))): shutil.copyfile(f, os.path.join(REPO, "scripts", os.path.basename(f)))
tot = 0
for root, _, files in os.walk(REPO):
    for f in files: tot += os.path.getsize(os.path.join(root, f))
print(len(P), "pictures;", len(PU), "takes not used;", round(tot / 1e6, 1), "MB;", sheet.size)
print({k: v.get("delivered_bytes_equal_repo_file", v.get("delivered_pixels_equal_repo_file")) for k, v in M.items() if isinstance(v, dict) and "repo_file" in v})
