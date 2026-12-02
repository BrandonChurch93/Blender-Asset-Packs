"""Write gallery/data.js (window.GALLERY) for the overnight-options gallery: every kept sheet of rounds 5 and 6.
Reads round-5/sheets/*.json (waves 1-15 = round 5, wave 16 = round 6), the thumbnails in gallery/t and the clean file
names in the repo. Does not touch the repo or the wave scripts."""
import json, glob, os, re, sys, collections
from urllib.parse import quote
from PIL import Image

R5 = "/home/user/workspace/fwp2/round-5"
GAL = "/home/user/workspace/fwp2/gallery"
REPO = "/home/user/workspace/repos/pack2"
SHA = "8ac65118d370228c788b6ef007a99365bc1a8e73"
RAW = f"https://raw.githubusercontent.com/BrandonChurch93/Weapon-Asset-Pack2-Blender-/{SHA}/references/drafts/"
SETS = [("SW", "Sweetheart"), ("BD", "Bardic"), ("TR", "Trickster")]
KORD = {"lineup": 0, "new": 1, "guns": 2, "versions": 3, "hero": 4, "turn": 4.5, "fxbase": 5, "fx": 6, "seq": 7, "reveal": 8}


def num(code):
    m = re.match(r"([A-Z]+?)(FX)?(\d+)$", code)
    return (m.group(2) or "", int(m.group(3)))


def cname(n):
    n = re.sub(r"\beffect \d+\b", "effect", n)
    n = n.replace(",", "")
    return re.sub(r"\s+", " ", n).strip()


def six(s):
    return s["kind"] == "reveal" or (s["kind"] == "seq" and "six " in s["prompt"][:400].lower())


GROUPS = [
    ("lineups", "Line-ups and new weapons", "Proposed sets of six, then sheets of new weapon ideas. Weapons are numbered left to right."),
    ("versions", "Bolder versions", "Three versions of one weapon on each sheet, left to right."),
    ("closeups", "Close-ups", "Single weapons shown alone at a higher finish."),
    ("closeups-wide", "Close-ups of pairs and flails", "Pairs, flails and other wide weapons at a higher finish."),
    ("closeups-guns", "Close-ups of guns", "Guns at a higher finish."),
    ("turns", "Front, side and back views", "Three views of one weapon, drawn for the build."),
    ("fx", "Single-weapon effects", "Effects on one weapon: effects-off pictures first, then the effects, then storyboards."),
    ("reveals", "Set reveals", "Effects across the whole set of six: storyboards first, then single frames."),
]


def group_of(s):
    k = s["kind"]
    if k in ("lineup", "new", "guns"):
        return "lineups"
    if k == "versions":
        return "versions"
    if k == "hero":
        return {"9:16": "closeups", "3:4": "closeups-wide", "16:9": "closeups-guns"}[s["aspect_ratio"]]
    if k == "turn":
        return "turns"
    # A storyboard or reveal of the whole set has a plain code (SW, BD, TR); one weapon's effect has FX in its code.
    # (The six() test of build5.py also caught six single-weapon sheets whose wording mentions "six wings".)
    if k == "reveal" or (k == "seq" and "FX" not in s["code"]):
        return "reveals"
    return "fx"


# Wording fix: Brandon said he liked reveals A and B; he did not approve them.
CAPFIX = [
    ("loud (the approved look)", "loud (the look you liked)"),
    ("the reveal you approved", "the reveal you liked"),
]

# Known flaws, taken from the round 5 and round 6 notes in references/drafts/README.md.
FLAWS = {
    "SW57": "The Heartbreaker versions are drawn squat (a second take came out the same).",
    "SW58": "Soft, and looks drawn rather than rendered.",
    "SW65": "Drawn point-down.",
    "SW67": "A faint darker patch at the right edge.",
    "SW107": "Lost the wings and spike of the axe on SW94 and reads like a hand mirror.",
    "SW112": "The Cathedral version reads as an object on a stick.",
    "BD130": "The Concert grand version reads as an object on a stick.",
    "SW128": "Reads as a candle stand.",
    "SW133": "Reads as a flower on a staff.",
    "BD72": "Three bells where five were asked, a mace that reads like an abacus, and long hard shadows.",
    "BD75": "The War harp is a literal harp with a foot blade.",
    "BD78": "Reads short.",
    "BD106": "Reads as a French horn first.",
    "BD129": "The Grand staff version shows strings or frets, close to the guitar look you ruled out.",
    "BD140": "Shows strings or frets, close to the guitar look you ruled out.",
    "BD95": "Shows strings or frets, close to the guitar look you ruled out.",
    "BD147": "Very busy, with fine curling wires.",
    "BD202": "Long and thin on a wide sheet.",
    "TR89": "The Five-point cap version reads less as an axe.",
    "TR93": "Reads as a two-pronged sword.",
    "TR140": "Reads as a carousel horse on a pole.",
    "TR159": "Drawn in slight perspective.",
    "TR163": "The Overwound version has a curled blade.",
    "TR225": "The handle leans.",
    "SW19": "Shows five items where four were asked.",
    "SW30": "The great sword is drawn point-down.",
    "BD39": "One mace is drawn in two pieces.",
    "TR36": "The gauntlets' teeth are drawn as wind-up teeth.",
    "SW76": "The Ice-skate hand axes do not read as what they are named.",
    "SW134": "The Bow-knot tonfa do not read as what they are named.",
    "BD87": "The Scroll-head war club does not read as what it is named.",
    "BD92": "Does not read as what it is named.",
    "BD108": "The Crescendo war fork does not read as what it is named.",
    "BD148": "The Bellows war fans do not read as what they are named.",
    "TR161": "The Kite glaive does not read as what it is named.",
    "TR185": "The boomerang repeats the moon sabre's face.",
    "TR281": "The hafts are drawn short and the three columns have slightly different greys (TR284 to TR286 show the same mauls at full length).",
    "TR282": "The hafts touch the bottom edge.",
    "BD109": "Shows three three-quarter turns, not a true front, side and back.",
    "TR146": "Shows three three-quarter turns, not a true front, side and back.",
    "TR145": "The side view invents a second face.",
    "TR147": "The side view drops the handle.",
    "BD112": "The top view is drawn standing upright.",
    "SW100": "The middle view is a three-quarter view.",
    "SW99": "No bowstring.",
    "BD149": "The two dots of the clef float free and would need a thin link when built.",
    "SW211": "The snow-globe panel shows four of the six weapons (SW208 and SW179 show the globe with all six).",
    "SW208": "The top of the globe runs out of the picture.",
    "SW175": "The scythe's glass jar is drawn in two parts.",
    "SW84": "Covers the feet of some weapons.",
    "TR130": "Covers the feet of some weapons.",
    "SW49": "Crops the scythe.",
    "TR60": "Crops the cloths.",
    "TRFX35": "Draws the axe three times.",
    "BDFX64": "Redraws the muzzle.",
    "BDFX91": "The third panel turns the whole bow gold.",
    "TR217": "Five of the six weapons get a top hat, not all six.",
    "TR175": "The crystal ball swallows two weapons.",
    "BD119": "A tangle of hoops.",
    "BD167": "A near twin of BD168.",
    "BD168": "A near twin of BD167.",
    "BDFX81": "Some notes are malformed.",
    "BDFX85": "Reads close to plain gold.",
    "BDFX100": "The half note is drawn with a filled head.",
    "BDFX117": "Very quiet.",
    "BDFX164": "The gun is drawn larger than in its effects-off frame.",
    "TRFX66": "The rings fill the last two panels.",
    "TRFX77": "The foot of the sabre is hidden in smoke.",
    "TRFX78": "The bolt is thin.",
    "SW178": "The castle resembles a well-known theme-park castle, so the film would need its own design.",
    "SWFX37": "The magic circle holds a five-point star that may read as a pentagram.",
    "SW33": "The last two weapons (the war fans above the claw gauntlets) are stacked in one column.",
    "BD131": "The weapons stand close and overlap a little.",
    "BD161": "The weapons stand close and overlap a little.",
    "SW224": "The long sword is drawn smaller than the weapons beside it, and the scythe's wing comes close to the left edge.",
    "SW225": "The Twin swan bow reads as one swan.",
    "BD235": "Crowded: the weapons stand close together.",
    "TR293": "Crowded: the weapons stand close together, and the moon sabre comes close to the left edge.",
    "TR294": "A flatter finish than TR293.",
}
for c in "TR267 SW199 BD186 BD188 TR239".split():
    FLAWS[c] = "The weapons are drawn small."
for c in "TR120 TR127 TR213 TR221 TR223 TR240 TR241 TR243 TR268 BD64 BD70 BD152 BD154 BD189 SW180".split():
    FLAWS[c] = "Busy or hard to read."
for c in "SW26 SW44 SW55 BD69 BD71".split():
    FLAWS[c] = "Weak, or too quiet to read at a glance."

# ---------------------------------------------------------------- start here and decisions
LIKED = {"SWFX41": "You said it looks great (December 2, 1:04 PM MT)."}
LIKED_RELATED = ["SWFX41", "SWFX22", "SWFX26", "SWFX57", "SWFX51", "SW70", "SWFX79"]
LINEUPS = {
    "SW": ["SW224", "SW225", "SW202", "SW203", "SW150", "SW151", "SW114", "SW115", "SW32", "SW33"],
    "BD": ["BD234", "BD235", "BD212", "BD213", "BD161", "BD162", "BD131", "BD132", "BD45", "BD46"],
    "TR": ["TR293", "TR294", "TR271", "TR272", "TR209", "TR210", "TR164", "TR165", "TR51", "TR52"],
}
ALLOUT = {
    "SW": ["SW169", "SW170", "SW171", "SW212", "SW213", "SW214"],
    "BD": ["BD177", "BD178", "BD179", "BD180", "BD222", "BD223", "BD224"],
    "TR": ["TR228", "TR229", "TR230", "TR281", "TR282", "TR283"],
}
FAB_GUIDE = "https://dev.epicgames.com/documentation/en-us/fab/publishing-assets-for-sale-or-free-download-in-fab"
GLTF_MANUAL = "https://docs.blender.org/manual/en/latest/addons/scene_gltf2.html"

DECISIONS = [
    {"id": "count", "set": "", "title": "How many weapons in each set",
     "text": "Every line-up here assumes six weapons per set. You have not fixed the number yet, so say if you want more or fewer.",
     "blocks": []},
    {"id": "six-sw", "set": "SW", "title": "Sweetheart: which six",
     "text": "Ten proposed line-ups, newest first. Each is a starting point: any weapon can be swapped for any other weapon in the gallery. The all-out sheets show three versions of each weapon in line-up 5A.",
     "blocks": [{"label": "Line-ups 6A, 6B, 5A, 5B, 4A, 4B, 3A, 3B, 2A, 2B", "codes": LINEUPS["SW"]},
                {"label": "Three all-out versions of each weapon", "codes": ALLOUT["SW"]}]},
    {"id": "sword-sw", "set": "SW", "title": "Sweetheart: which long sword you meant",
     "text": "You said you like the long sword. That was read as the long slim winged sword, and it could instead mean the winged great sword. The line-ups use the slim one.",
     "blocks": [{"label": "The slim sword, the great sword, then the sheets they come from", "codes": ["SW36", "SW37", "SW170", "SW30"]}]},
    {"id": "fx-sw", "set": "SW", "title": "Sweetheart: the effect on a single weapon",
     "text": "Each sheet shows four effects on one weapon: the newest scythe, the staff and the scythe before it. The halo descent you liked is alongside for comparison.",
     "blocks": [{"label": "Four effects per sheet, then the halo descent", "codes": ["SWFX79", "SWFX75", "SWFX72", "SWFX41"]}]},
    {"id": "reveal-sw", "set": "SW", "title": "Sweetheart: the set reveal",
     "text": "Four finalists on one sheet, then each of them full size on line-up 5A, with one more candidate.",
     "blocks": [{"label": "Finalists, then each one full size", "codes": ["SW211", "SW205", "SW206", "SW208", "SW207", "SW204"]}]},
    {"id": "six-bd", "set": "BD", "title": "Bardic: which six",
     "text": "Ten proposed line-ups, newest first. Each is a starting point: any weapon can be swapped for any other weapon in the gallery. The all-out sheets show three versions of each weapon in line-up 5A, and of the scythe used in 6B.",
     "blocks": [{"label": "Line-ups 6A, 6B, 5A, 5B, 4A, 4B, 3A, 3B, 2A, 2B", "codes": LINEUPS["BD"]},
                {"label": "Three all-out versions of each weapon", "codes": ALLOUT["BD"]}]},
    {"id": "gun-bd", "set": "BD", "title": "Bardic: which gun",
     "text": "Bardic is the only set with a gun, and it gets one. Sheets of three guns each are numbered top to bottom; the close-ups show single guns at a higher finish.",
     "blocks": [{"label": "Gun sheets, newest first", "codes": ["BD180", "BD107", "BD73", "BD41", "BD40", "BD27", "BD26", "BD25"]},
                {"label": "Close-ups of single guns, newest first", "codes": ["BD200", "BD201", "BD202", "BD121", "BD122", "BD123", "BD94", "BD95", "BD53", "BD54", "BD55", "BD56", "BD57", "BD58", "BD59", "BD60"]}]},
    {"id": "notes-bd", "set": "BD", "title": "Bardic: how the music notes look",
     "text": "You asked for the music-note particles to be refined. Four questions, each with four options on one sheet: the style, the colour, how many notes, and how they leave the weapon.",
     "blocks": [{"label": "Style, colour, amount, then form on two weapons", "codes": ["BDFX143", "BDFX144", "BDFX95", "BDFX161", "BDFX155"]}]},
    {"id": "reveal-bd", "set": "BD", "title": "Bardic: the set reveal",
     "text": "Four finalists on one sheet, then each of them full size on line-up 5A, with one more candidate.",
     "blocks": [{"label": "Finalists, then each one full size", "codes": ["BD221", "BD214", "BD216", "BD215", "BD217", "BD218"]}]},
    {"id": "six-tr", "set": "TR", "title": "Trickster: which six",
     "text": "Ten proposed line-ups, newest first. Each is a starting point: any weapon can be swapped for any other weapon in the gallery. The all-out sheets show three versions of each weapon in line-up 5A.",
     "blocks": [{"label": "Line-ups 6A, 6B, 5A, 5B, 4A, 4B, 3A, 3B, 2A, 2B", "codes": LINEUPS["TR"]},
                {"label": "Three all-out versions of each weapon", "codes": ALLOUT["TR"]}]},
    {"id": "reveal-tr", "set": "TR", "title": "Trickster: reveals A and B",
     "text": "You liked reveals A and B. Open questions: how big each one is, whether the film uses one or both, and which is the set reveal. The storyboard shows B building and A landing on the hit.",
     "blocks": [{"label": "Sizes of A and of B", "codes": ["TR232", "TR233"]},
                {"label": "Using both: the storyboard, then both at once", "codes": ["TR264", "TR265"]},
                {"label": "Set reveal finalists, then full-size versions on line-up 5A", "codes": ["TR280", "TR273", "TR274", "TR275", "TR276"]}]},
    {"id": "fx-tr", "set": "TR", "title": "Trickster: the effect on a single weapon",
     "text": "Each sheet shows four effects on one weapon: the sabre, the shears and the bolt sword.",
     "blocks": [{"label": "Four effects per sheet", "codes": ["TRFX74", "TRFX69", "TRFX70"]}]},
    {"id": "ship", "set": "", "title": "Film-only effects, or solid pieces that ship",
     "text": "Light and particle effects can appear in the film and the listing pictures, but they do not travel inside a downloaded model file. Solid pieces, such as notes modelled in brass or crystal, could ship as extra models. Captions marked \u201cFilm only\u201d and \u201ccould ship\u201d say which is which.",
     "links": [{"label": "Fab publishing guide", "url": FAB_GUIDE}, {"label": "Blender manual on glTF export", "url": GLTF_MANUAL}],
     "blocks": [{"label": "Notes as solid pieces: three materials and the note kit", "codes": ["BDFX85", "BDFX86", "BDFX87", "BDFX100", "BDFX151"]}]},
    {"id": "arrow", "set": "", "title": "Whether an arrow ships with each bow",
     "text": "The Sweetheart and Bardic bows are each drawn with one arrow beside them. Trickster has no bow.",
     "blocks": [{"label": "The bows, then the arrow effects", "codes": ["SW214", "BD223", "SWFX86", "BDFX167", "SWFX54", "BDFX84"]}]},
]


def main():
    S = [json.load(open(f)) for f in glob.glob(f"{R5}/sheets/*.json")]
    S = [s for s in S if s["kind"] != "test" and s["wave"] <= 16 and os.path.exists(f"{R5}/raw/{s['code']}.png")]
    by = {s["code"]: s for s in S}
    clean = {}
    for rd in (5, 6):
        for f in os.listdir(f"{REPO}/references/drafts/round-{rd}/clean"):
            clean[f.split(" - ")[0]] = (rd, f)
    short = json.load(open(f"{R5}/shortlist.json"))
    shortset = {c for v in short.values() for c in v}
    setidx = {k: i for i, (k, _) in enumerate(SETS)}
    gidx = {g[0]: i for i, g in enumerate(GROUPS)}
    out = []
    for s in S:
        code = s["code"]
        rd = 6 if s["wave"] == 16 else 5
        if code not in clean:
            sys.exit(f"no clean file for {code}")
        crd, cfile = clean[code]
        if crd != rd:
            sys.exit(f"round mismatch for {code}")
        nm = cname(s["name"])
        if cfile != f"{code} - {nm} sheet.jpg":
            sys.exit(f"file name mismatch for {code}: {cfile}")
        cap = (s.get("caption") or "").strip()
        if s["kind"] == "hero" and not cap:
            b = os.path.basename(s["ref_abs"][0]) if s["ref_abs"] else ""
            m = re.match(r"([A-Z]+\d+)_(\d+)", b)
            cap = "Close-up: the same design shown alone, at a higher finish."
            if m and m.group(1) in by and by[m.group(1)].get("weapons"):
                w = by[m.group(1)]["weapons"]
                i = int(m.group(2))
                if 1 <= i <= len(w):
                    cap = f"Close-up of {m.group(1)} number {i} ({w[i-1]}): the same design shown alone, at a higher finish."
        for a, b in CAPFIX:
            cap = cap.replace(a, b)
        if re.search(r"approv", cap, re.I) and code != "BDFX151":
            sys.exit(f"caption of {code} still says approved: {cap}")
        tp = f"{GAL}/t/{code}.webp"
        with Image.open(tp) as im:
            tw, th = im.size
        d = {"c": code, "n": nm, "s": s["set"], "k": s["kind"], "r": rd, "g": group_of(s),
             "a": {"16:9": "w", "9:16": "t", "3:4": "m"}[s["aspect_ratio"]], "tw": tw, "th": th,
             "u": f"round-{rd}/clean/" + quote(cfile)}
        if cap:
            d["cap"] = cap
        if s.get("weapons"):
            d["wp"] = s["weapons"]
            if s.get("rows"):
                d["rows"] = 1
        if code in FLAWS:
            d["flaw"] = FLAWS[code]
        if code in shortset:
            d["sl"] = 1
        if code in LIKED:
            d["liked"] = LIKED[code]
        out.append(d)
    out.sort(key=lambda d: (setidx[d["s"]], gidx[d["g"]], KORD[d["k"]], num(d["c"])))
    have = {d["c"] for d in out}
    missing = [c for c in FLAWS if c not in have]
    if missing:
        sys.exit(f"flaw codes not in the gallery: {missing}")
    for dec in DECISIONS:
        for b in dec["blocks"]:
            bad = [c for c in b["codes"] if c not in have]
            if bad:
                sys.exit(f"decision {dec['id']} has unknown codes {bad}")
    for k, v in list(short.items()) + list(LINEUPS.items()) + list(ALLOUT.items()) + [("liked", LIKED_RELATED)]:
        bad = [c for c in v if c not in have]
        if bad:
            sys.exit(f"{k} has unknown codes {bad}")
    counts = collections.Counter(d["s"] for d in out)
    data = {
        "total": len(out),
        "rawBase": RAW,
        "sets": [{"key": k, "name": n, "count": counts[k]} for k, n in SETS],
        "groups": [{"id": g, "title": t, "note": n} for g, t, n in GROUPS],
        "sheets": out,
        "shortlist": short,
        "likedRelated": LIKED_RELATED,
        "newest": {k: LINEUPS[k][:2] for k, _ in SETS},
        "decisions": DECISIONS,
    }
    js = "window.GALLERY = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n"
    open(f"{GAL}/data.js", "w", encoding="utf-8").write(js)
    print("sheets", len(out), dict(counts), "bytes", len(js.encode()))
    print("groups", dict(collections.Counter(d["g"] for d in out)))
    print("flaws", sum(1 for d in out if "flaw" in d), "shortlist", sum(1 for d in out if d.get("sl")), "captions", sum(1 for d in out if d.get("cap")), "weapon lists", sum(1 for d in out if d.get("wp")))
    print("no caption and no weapons:", [d["c"] for d in out if not d.get("cap") and not d.get("wp")][:20])


if __name__ == "__main__":
    main()
