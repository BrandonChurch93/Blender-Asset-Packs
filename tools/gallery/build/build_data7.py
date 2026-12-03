"""Write gallery/data.js (window.GALLERY) with round 7 added to the overnight-options gallery.

The 1,001 sheets of rounds 5 and 6 are kept exactly as they were: they are read from data_r56.json, a copy of the
payload build_data.py wrote (saved the first time this script runs). Round 7 comes from round-7/sheets/*.json, the
thumbnails in gallery/t and the clean file names in the repo.

Usage: python3 build_data7.py [--sha <commit>] [--allow-missing]
  --sha            commit the full-size links point at (default: HEAD of the local clone)
  --allow-missing  do not stop when a round-7 picture is not in that commit yet (for test builds while packaging runs)
"""
import json, glob, os, re, sys, subprocess, collections
from urllib.parse import quote
from PIL import Image

R7 = "/home/user/workspace/fwp2/round-7"
GAL = "/home/user/workspace/fwp2/gallery"
SRC = "/home/user/workspace/fwp2/gallery-src"
REPO = "/home/user/workspace/repos/pack2"
RAWROOT = "https://raw.githubusercontent.com/BrandonChurch93/Weapon-Asset-Pack2-Blender-/{}/references/drafts/"
REL = "references/drafts/round-7/clean"

# Set order follows the two projects: three girly packs, then Bardic, Trickster and the pack picked to go with them.
SETS = [
    ("SW", "Sweetheart", "sweetheart", "girly", False, ""),
    ("PT", "Pearl Tide", "pearl-tide", "girly", True,
     "New overnight. A mermaid queen's armoury: mother-of-pearl, shells, coral, sea glass and gold. Picked by Computer from the ten first looks."),
    ("FW", "Faewing", "faewing", "girly", True,
     "New overnight. A fairy court's armoury: translucent wings, silver birch, leaves, bellflowers and dewdrop moonstones. You said you liked Faewing in round 1; Computer picked it again from the ten first looks."),
    ("BD", "Bardic", "bardic", "other", False, ""),
    ("TR", "Trickster", "trickster", "other", False, ""),
    ("AL", "Alchemist", "alchemist", "other", True,
     "New overnight. A battle alchemist's armoury: blown glass, glowing liquids, hammered copper, cork and wax seals. Picked by Computer from the ten first looks to go with Bardic and Trickster."),
    ("LK", "Other first looks", "first-looks", "", True,
     "The seven first looks that were not taken further. Any of them can replace one of the three packs Computer picked."),
]
PROJECTS = [
    {"id": "girly", "title": "Project one: three girly packs", "sets": ["SW", "PT", "FW"],
     "note": "Sweetheart, with the two new girly packs."},
    {"id": "other", "title": "Project two: Bardic, Trickster and a third", "sets": ["BD", "TR", "AL"],
     "note": "Bardic and Trickster, with the new pack picked to go with them."},
]
LK_ORDER = ["NC1", "PC1", "SN1", "QB1", "CS1", "AT1", "FG1"]
KORD = {"look": -1, "lineup": 0, "choose": 0.5, "new": 1, "guns": 2, "versions": 3, "hero": 4, "turn": 4.5, "fxbase": 5, "fx": 6, "seq": 7, "reveal": 8}
LOOKS_GROUP = {"id": "looks", "title": "First looks",
               "note": "One sheet per idea, six weapons each, numbered left to right. All ten were sent at 11:59 PM on December 2."}
SETNAMES = "Pearl Tide|Faewing|Alchemist|Nocturne|Porcelain|Snow Queen|Queen Bee|Atelier|Forgemaster|Corsair"


def num(code):
    m = re.match(r"([A-Z]+?)(FX)?(\d+)$", code)
    return (m.group(2) or "", int(m.group(3)))


def cname(n):
    n = re.sub(r"\beffect \d+\b", "effect", n)
    n = n.replace(",", "")
    return re.sub(r"\s+", " ", n).strip()


def cap1(t):
    return t[:1].upper() + t[1:] if t else t


def kind_of(s):
    n = s["name"].lower()
    if s["kind"] == "fx" and "four effects on" in n:
        return "seq"
    if s["kind"] == "reveal" and "four finalists" in n:
        return "seq"
    return s["kind"]


def group_of(s, k):
    if s["set"] not in ("PT", "FW", "AL"):
        return "looks"
    if k in ("look", "lineup", "choose", "new"):
        return "lineups"
    if k == "versions":
        return "versions"
    if k == "hero":
        return {"9:16": "closeups", "3:4": "closeups-wide"}[s["aspect_ratio"]]
    if k == "turn":
        return "turns"
    if k == "reveal" or (k == "seq" and "FX" not in s["code"]):
        return "reveals"
    return "fx"


# ---------------------------------------------------------------- captions
LOOK_NOTE = {
    "PT1": "Computer picked it at 12:12 AM, when no reply had come.",
    "FW1": "Computer picked it at 12:12 AM, when no reply had come. You said you liked Faewing in round 1.",
    "AL1": "Computer picked it at 12:12 AM, when no reply had come, to go with Bardic and Trickster.",
    "NC1": "Not taken further. Runner-up for the girly packs.",
    "CS1": "Not taken further. Runner-up for the pack that goes with Bardic and Trickster.",
}
CAPS = {
    "PT182": "Line-up 6A, second pass: Computer's first choice of six for Pearl Tide, every weapon in its all-out version. Same six as PT180 with cleaner spacing.",
    "PT180": "Line-up 6A, first pass. PT182 shows the same six with cleaner spacing.",
    "PT181": "Line-up 6B: an alternative six for Pearl Tide, built from the newest weapons. Holds a crossbow (the Empress scallop arbalest).",
    "FW186": "Line-up 6A, second pass: Computer's first choice of six for Faewing, every weapon in its all-out version. Same six as FW184 with cleaner spacing.",
    "FW184": "Line-up 6A, first pass. FW186 shows the same six with cleaner spacing.",
    "FW185": "Line-up 6B: an alternative six for Faewing, built from the newest weapons.",
    "AL186": "Line-up 6A: Computer's first choice of six for Alchemist, every weapon in its all-out version.",
    "AL187": "Line-up 6B: an alternative six for Alchemist, built from the newest weapons.",
    # waves 11 and 12: captions reworded after judging
    "PT220": "Line-up 6A with the Empress trident in place of the High-tide glaive, first pass. PT233 is the second pass, which keeps the other five exactly as they are in PT182.",
    "AL228": "Set reveal idea on line-up 6B: the apothecary, second pass. A place instead of the studio: an old apothecary's shop at night, its shelves crowded with jars to the ceiling. Film only.",
    "AL238": "Line-up 6A with plain metal: the small engraved marks are taken off and the wax seals left plain. Made from AL186.",
    "AL239": "Line-up 6B with plain metal: the engraved signs and the six-point star are taken off and the wax seals left plain. Made from AL187; the six designs are unchanged.",
    "FW237": "Close-up of the spider-silk great bow at full finish, made from the bow in line-up 6C (FW222).",
    "PT224": "The same weapon from three sides, for the 3D build. From close-up PT192. The three views look alike because the staff is the same all the way round.",
    "FW227": "The same weapon from three sides, for the 3D build. From close-up FW168. A dragonfly and two luna moths sit on the stem.",
    # four-to-choose-from sheets that also hold a weapon of line-up 6C (same crops as the 6C sheets were made from)
    "PT228": "Four swords to choose from, side by side. The first is in line-up 6A; the third is in line-up 6C.",
    "PT229": "Four staffs to choose from, side by side. The first is in line-up 6A; the second is in line-up 6C.",
    "FW232": "Four hammers to choose from, side by side. The first is in line-up 6A; the second is in line-up 6C.",
    "AL233": "Four swords to choose from, side by side. The first is in line-up 6A, the second in line-up 6B and the fourth in line-up 6C.",
    "AL235": "Four hammers to choose from, side by side. The first is in line-up 6A; the second is in line-up 6C.",
    "AL237": "Four axes and a trident to choose from, side by side. The first is in line-up 6A, the second in line-up 6C and the third in line-up 6B.",
}
PLAIN = {"six-weapon line-up.", "four new weapons."}


def caption(s, k):
    code = s["code"]
    if code in CAPS:
        return CAPS[code]
    c = (s.get("caption") or "").strip()
    w = s.get("weapons") or []
    if k == "look":
        idea = (s.get("style") or "").split(". ")[0].strip().rstrip(".")
        return f"First look at six weapons: {idea}. " + LOOK_NOTE.get(code, "Not taken further.")
    if w and k in ("lineup", "choose", "new", "versions"):
        tail = ", ".join(w) + "."
        if c.endswith(tail):
            c = c[: -len(tail)].strip()
        if c.endswith("Same six weapons:"):
            c = c[: -len("Same six weapons:")].strip()
    c = re.sub(rf"^(?:{SETNAMES}): ", "", c)
    if k == "versions":
        m = re.match(r"^.*?, three (?:bolder|all-out) versions\.?\s*$", c)
        if m:
            return ""
        c = re.sub(r"^.*?, (three (?:bolder|all-out) versions)", r"\1", c)
    if k == "turn":
        c = re.sub(r"^.*?front, side and back\.\s*", "", c)
    if c in PLAIN:
        return ""
    c = c.replace("I rate", "Computer rates")
    if re.search(r"\b(I|my|me|mine|we|our)\b", c) or re.search(r"approv", c, re.I):
        sys.exit(f"caption of {code} needs rewording: {c}")
    return cap1(c)


# ---------------------------------------------------------------- flaws noted while judging (Computer's judging)
FLAWS = {
    # wave 2
    "PT4": "Looks drawn rather than rendered (PT18 shows the same six as finished renders).",
    "FW3": "Looks drawn rather than rendered (FW18 shows the same six as finished renders).",
    "FW5": "Looks drawn rather than rendered (FW19 shows the same four as finished renders).",
    "FW6": "Looks drawn rather than rendered (FW20 shows the same four as finished renders).",
    "FW9": "Looks drawn rather than rendered (FW21 shows the same four as finished renders).",
    "PT5": "The Hammerhead maul reads as a shark on a stick.",
    "PT10": "The hafts run off the bottom edge.",
    "PT11": "The hafts run off the bottom edge.",
    "PT13": "The hafts run off the bottom edge.",
    "FW10": "The background is split into three bands.",
    "FW14": "The hafts run off the bottom edge.",
    "AL15": "The hafts run off the bottom edge.",
    "AL2": "Gauges on the hammer and the sword, and lettering on the glaive's blade.",
    "AL4": "The Balance-scale flail reads as a pair of scales on a stick.",
    "AL6": "The background is split into bands, and the trident carries two gauges.",
    "AL17": "A gauge and handwheels crept in (AL37 is the second pass without them).",
    # waves 3 to 8
    "FW64": "The wings of light read as solid moth and butterfly wings.",
    "FW97": "The guard is a butterfly, and butterflies are a Sweetheart motif.",
    "AL94": "The ring carries rune-like lettering.",
    "PTFX20": "The sabre changes size and angle between panels, and panel 3 puts a full moon behind it.",
    "FWFX20": "The briars curl into heart shapes and carry roses, both Sweetheart motifs.",
    "ALFX19": "Panel 4 draws a six-point star inside a circle, and the weapon is small in every panel.",
    "ALFX26": "The arcs read as lightning.",
    "PT74": "The sea creatures read as dragons.",
    "PT105": "Reads as dragons.",
    "AL110": "Small symbols are etched on the blade.",
    "AL117": "Reads as a symbol circle.",
    "PT129": "The background is split into bands.",
    "PT130": "The Three-crescent glaive is built from moons, and moons are a Trickster motif.",
    "FW133": "Small butterflies sit on the staffs, and butterflies are a Sweetheart motif.",
    "PT139": "Plain beside the other close-ups.",
    "AL139": "A small symbol sits on the collar.",
    "AL140": "A small symbol sits on the collar.",
    "AL141": "Flames are lit at the guard, so the effects are not fully off, and a pipe elbow at the guard drips.",
    "AL142": "Shows the flail's head three times at nearly the same angle, not a true front, side and back.",
    "ALFX43": "Draws the hammer head twice.",
    "FW147": "A full moon fills the frame (moons are a Trickster motif) and the moths read as butterflies.",
    "FW153": "The weapons are small and dark in every frame.",
    "AL153": "The Scale-pan twin flail reads as a pair of scales on a stand.",
    "PT153": "The Sand-dollar ring blades are plain.",
    "AL177": "The views show the fire lit, so the effects are not off.",
    "FW161": "The Great daffodil hammer carries a small butterfly.",
    # wave 9
    "PT182": "The High-tide glaive is built on a crescent moon, and moons also appear in Trickster and among the Sweetheart options.",
    "PT183": "The Twin-fluke great axe reads like butterfly wings.",
    "FW188": "Small butterflies sit on the axes, and butterflies are a Sweetheart motif.",
    "FW190": "Small butterflies sit on the clubs, and butterflies are a Sweetheart motif.",
    "FW189": "The maces carry moth-like wings.",
    "AL188": "The flames are drawn lit, so the effects are not off.",
    "AL189": "One highlight is heart-shaped, and a spark is drawn lit.",
    "AL191": "A small flame is drawn lit.",
    "AL206": "Small marks on the tail segments.",
    "FW204": "Drawn small.",
    "FWFX69": "Printed captions appear inside the panels.",
    "FWFX72": "A stray mushroom sits at a panel edge.",
    "FWFX75": "Panel 3 is a leaf swirl, close to Sweetheart's petal swirl.",
    "AL216": "Dim.",
    # wave 10
    "FWFX82": "The light trails end in arrowheads, so it reads like a diagram (FWFX88 is the second pass with soft round ends).",
    "AL221": "A full moon hangs in the sky, and moons are a Trickster motif (AL227 is the second pass without it).",
    "AL222": "Small rune-like marks on the scythe's shaft and on the bell jar's base (AL242 is the third pass without them).",
    "FWFX86": "A ribbon of scent, and Sweetheart already has a ribbon effect.",
    "ALFX77": "The crack in the blade already glows with the effects off.",
    # found in wave 11 on an earlier sheet
    "AL187": "A six-point star is engraved on the bell jar's base, and a row of rune-like signs runs down the scythe's shaft (AL239 shows the same six with plain metal).",
    # waves 11 and 12
    "PT220": "The whole row was redrawn instead of kept: the sword is single-edged, the maul stands head-down, and the scythe and the trident are plainer than in PT182 (PT233 is the second pass).",
    "FW222": "The bow's arrow lies level and points at the twinblade.",
    "AL223": "The candle flame and the salamander's flame are drawn lit.",
    "AL228": "Still carries rune-like marks on the scythe's shaft, the spear's grip and the bell jar's base (AL242 is the third pass without them).",
    "AL230": "The shafts run off the bottom edge.",
    "PT228": "The background is split into bands.",
    "PT229": "The background is split into bands.",
    "FW229": "The Snowdrop great scythe carries its blade at the foot.",
    "FW231": "The fireflies are drawn lit.",
    "AL233": "The background shifts tone between the weapons.",
    "AL234": "The background shifts tone between the weapons, and the ouroboros staff's ring carries rune-like lettering.",
    "AL238": "The Cabinet hammer's two rows of small drawers became one wide drawer, the red wax seal on the still above it is gone, and the sword's pommel keeps three small raised triangles.",
    "AL239": "One small diamond-shaped mark is left on a copper band of the scythe's shaft.",
    "AL240": "The candle flame and the salamander's flame are drawn lit, as in AL223.",
    "FW237": "Adds sprigs of foxglove, thistle, fern and bluebell that the bow in line-up 6C does not carry.",
}
SECOND_PASS_REASON = {
    "came out flat and drawn": "Came out flat and drawn",
    "showed the heads only": "Shows the heads only",
    "cut the shafts off": "Cuts the shafts off",
    "came out in boxed panels": "Came out in boxed panels",
    "came out tangled and cut off": "Came out tangled and cut off",
}

# ---------------------------------------------------------------- start page and decisions for round 7
SHORT7 = {
    "PT": ["PT182", "PT233", "PT181", "PT219", "PT222", "PT213", "PT154", "PT158", "PT184", "PTFX66", "PTFX69", "PTFX72",
           "PTFX64", "PTFX67", "PTFX70", "PTFX79", "PT204", "PT205", "PT206", "PT216", "PT217",
           "PT169", "PT167", "PT171"],
    "FW": ["FW186", "FW185", "FW222", "FW224", "FW216", "FW157", "FW158", "FWFX81", "FWFX84", "FWFX87",
           "FWFX70", "FWFX73", "FWFX83", "FWFX85", "FW208", "FW209", "FW210", "FW213", "FW218", "FW220",
           "FW169", "FW168", "FW171", "FW166"],
    "AL": ["AL186", "AL187", "AL239", "AL223", "AL217", "AL155", "AL157", "AL190", "ALFX69", "ALFX72", "ALFX81",
           "ALFX67", "ALFX70", "ALFX73", "ALFX85", "AL209", "AL210", "AL211", "AL219", "AL220", "AL242",
           "AL167", "AL169", "AL166"],
}
# Line-ups 6A, 6B and 6C of each new pack: three different sixes.
NEWEST7 = {"PT": ["PT182", "PT181", "PT219"], "FW": ["FW186", "FW185", "FW222"], "AL": ["AL186", "AL187", "AL223"]}
LINEUPS7 = {
    "PT": ["PT182", "PT181", "PT219", "PT122", "PT123", "PT97", "PT98", "PT56", "PT57", "PT16", "PT17"],
    "FW": ["FW186", "FW185", "FW222", "FW126", "FW127", "FW103", "FW104", "FW86", "FW62", "FW16", "FW17"],
    "AL": ["AL186", "AL187", "AL223", "AL124", "AL125", "AL101", "AL102", "AL58", "AL59", "AL16", "AL37"],
}
# Made after line-ups 6A to 6C (waves 11 and 12): a swap, plain metal, the candidates for each slot, colour options.
SWAP7 = {
    "PT": [("Line-up 6A with the Empress trident in place of the High-tide glaive", ["PT233"])],
    "FW": [],
    "AL": [("Line-ups 6A, 6B and 6C with plain metal, without the small engraved marks", ["AL238", "AL239", "AL240"])],
}
CHOOSE7 = {
    "PT": ["PT227", "PT228", "PT229", "PT230", "PT231", "PT232"],
    "FW": ["FW229", "FW230", "FW231", "FW232", "FW233", "FW234"],
    "AL": ["AL232", "AL233", "AL234", "AL235", "AL236", "AL237"],
}
COLOURS7 = {
    "PT": ("lagoon, abyss and sunset reef", ["PT221", "PT222", "PT223"]),
    "FW": ("autumn court, night court and midsummer court", ["FW223", "FW224", "FW225"]),
    "AL": ("gold-maker, poisoner and quicksilver", ["AL224", "AL225", "AL226"]),
}
ALLOUT7 = {
    "PT": ["PT154", "PT155", "PT156", "PT157", "PT158", "PT183", "PT184", "PT185"],
    "FW": ["FW157", "FW158", "FW159", "FW161", "FW187", "FW188", "FW189", "FW190"],
    "AL": ["AL155", "AL156", "AL157", "AL158", "AL159", "AL188", "AL189", "AL190"],
}
FOURUP7 = {
    "PT": ["PTFX84", "PTFX81", "PTFX78", "PTFX72", "PTFX69", "PTFX66"],
    "FW": ["FWFX87", "FWFX84", "FWFX81", "FWFX75", "FWFX72", "FWFX69"],
    "AL": ["ALFX87", "ALFX84", "ALFX81", "ALFX75", "ALFX72", "ALFX69"],
}
SINGLE7 = {
    "PT": ["PTFX64", "PTFX65", "PTFX67", "PTFX70", "PTFX79", "PTFX83"],
    "FW": ["FWFX70", "FWFX71", "FWFX73", "FWFX83", "FWFX85", "FWFX88"],
    "AL": ["ALFX67", "ALFX70", "ALFX73", "ALFX74", "ALFX79", "ALFX80", "ALFX85"],
}
REVEAL7 = {
    "PT": (["PT213", "PT204", "PT205", "PT207", "PT208"], ["PT206", "PT209", "PT212", "PT216", "PT217", "PT218", "PT234"]),
    "FW": (["FW216", "FW208", "FW209", "FW210", "FW211"], ["FW213", "FW215", "FW218", "FW220", "FW221", "FW235"]),
    "AL": (["AL217", "AL209", "AL210", "AL211", "AL212"], ["AL219", "AL242", "AL220", "AL213", "AL215", "AL241"]),
}
FIRST = {"picked": ["PT1", "FW1", "AL1"], "girly": ["NC1", "PC1", "SN1", "QB1"], "other": ["CS1", "AT1", "FG1"]}
NAME = {"PT": "Pearl Tide", "FW": "Faewing", "AL": "Alchemist"}
SIX_NOTE = {
    "PT": " The High-tide glaive in 6A is built on a crescent moon; PT233 shows 6A with the Empress trident in its place. 6B holds a crossbow and 6C a great bow; if the bow stays in, the question of whether an arrow ships with it applies here too.",
    "FW": " Small butterflies and moth wings crept onto a few Faewing weapons; those sheets are marked. 6C holds a great bow; if it stays in, the question of whether an arrow ships with it applies here too.",
    "AL": " Alchemist is kept free of gauges, dials, gears and lettering; the sheets where they crept in are marked. The small engraved marks on the metal were asked for in the pack's style text and can be left off: AL238, AL239 and AL240 show the three line-ups with plain metal. The bell jar in 6B carries a six-point star, which is gone in AL239.",
}
DEC_GROUPS = [
    {"id": "new", "title": "The three new packs",
     "note": "Choices for Pearl Tide, Faewing and Alchemist, made overnight on December 3. Every pick and rating in them is Computer's, not yours."},
    {"id": "old", "title": "Sweetheart, Bardic and Trickster",
     "note": "Unchanged from the earlier rounds. You said you already know what you want to do with these three and will send the exact pictures, so they stay listed until you do."},
]


def decisions7():
    out = [{
        "id": "picks", "set": "", "grp": "new", "title": "Keep or swap the three new packs",
        "text": "You asked for ten first looks (six girly, four others) and said to pick three if no reply came within ten minutes. None came, so at 12:12 AM Computer picked Pearl Tide and Faewing for the girly project and Alchemist to go with Bardic and Trickster. The runner-ups were Nocturne and Corsair. Any of the other seven can be taken further instead.",
        "blocks": [{"label": "The three picked", "codes": FIRST["picked"]},
                   {"label": "Girly first looks not picked", "codes": FIRST["girly"]},
                   {"label": "Other first looks not picked", "codes": FIRST["other"]}],
    }]
    for k in ("PT", "FW", "AL"):
        low = k.lower()
        fin, more = REVEAL7[k]
        out.append({
            "id": f"six-{low}", "set": k, "grp": "new", "title": f"{NAME[k]}: which six",
            "text": "Eleven proposed line-ups, newest first. 6A is Computer's first choice; 6B and 6C are alternatives, each built from six other weapons. Each is a starting point, and any weapon can be swapped for any other weapon in the gallery. The four-to-choose-from sheets put the candidates for one place in the six side by side. The colour sheets show 6A in three other colour schemes; nobody asked for them, and they are there in case the pack should sit further from the others. The version sheets show three versions of each of the newest weapons." + SIX_NOTE[k],
            "blocks": [{"label": "Line-ups 6A, 6B, 6C, 5A, 5B, 4A, 4B, 3A, 3B, 2A, 2B", "codes": LINEUPS7[k]}]
                      + [{"label": lab, "codes": codes} for lab, codes in SWAP7[k]]
                      + [{"label": "Four to choose from, one sheet for each place in the six", "codes": CHOOSE7[k]},
                         {"label": "Line-up 6A in three other colour schemes: " + COLOURS7[k][0], "codes": COLOURS7[k][1]},
                         {"label": "Three versions of each of the newest weapons", "codes": ALLOUT7[k]}],
        })
        out.append({
            "id": f"fx-{low}", "set": k, "grp": "new", "title": f"{NAME[k]}: the effect on a single weapon",
            "text": "Each sheet shows four effects on one weapon from line-ups 6A and 6B, newest first. The single effects are the ones Computer rates highest. All of them are for the film only.",
            "blocks": [{"label": "Four effects per sheet", "codes": FOURUP7[k]},
                       {"label": "Single effects Computer rates highest", "codes": SINGLE7[k]}],
        })
        out.append({
            "id": f"reveal-{low}", "set": k, "grp": "new", "title": f"{NAME[k]}: the set reveal",
            "text": "Four finalists on one sheet, then each of them full size, then the other reveals Computer rates highest; the last of those shows one of the ideas behind line-up 6C. All of them are for the film only.",
            "blocks": [{"label": "Finalists, then each one full size", "codes": fin},
                       {"label": "More candidates", "codes": more}],
        })
    out.append({
        "id": "crossbow", "set": "", "grp": "new", "title": "Whether a crossbow counts as a gun",
        "text": "You said one gun is enough and that it is on the Bardic set. Each of the three new packs has a crossbow somewhere among its sheets. A crossbow is not a gun, but it is a ranged weapon with a stock and a trigger. Only one is in a line-up: the Empress scallop arbalest in Pearl Tide line-up 6B. The Fern arbalest (Faewing) and the Vial arbalest (Alchemist) are among the new weapons and are not in any line-up. Say if you want them out.",
        "blocks": [{"label": "Pearl Tide: the line-up, the sheet it comes from, three versions, close-ups and effects", "codes": ["PT181", "PT124", "PT156", "PT200", "PT159", "PTFX75", "PTFX82", "PTFX83", "PTFX84"]},
                   {"label": "Faewing: the sheet it comes from, then the close-up", "codes": ["FW156", "FW204"]},
                   {"label": "Alchemist: the sheet it comes from", "codes": ["AL24"]}],
    })
    return out


def main():
    args = sys.argv[1:]
    allow_missing = "--allow-missing" in args
    sha = args[args.index("--sha") + 1] if "--sha" in args else subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=REPO, capture_output=True, text=True, check=True).stdout.strip()
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        sys.exit(f"bad commit: {sha}")

    r56 = f"{SRC}/data_r56.json"
    if not os.path.exists(r56):
        src = open(f"{GAL}/data.js", encoding="utf-8").read()
        old = json.loads(src[len("window.GALLERY = "):].rstrip().rstrip(";"))
        if old["total"] != 1001 or len(old["sets"]) != 3:
            sys.exit("gallery/data.js is not the rounds 5 and 6 payload; restore it before the first run")
        json.dump(old, open(r56, "w", encoding="utf-8"), ensure_ascii=False)
    old = json.load(open(r56, encoding="utf-8"))
    out = list(old["sheets"])
    if len(out) != 1001:
        sys.exit("data_r56.json does not hold 1,001 sheets")

    S = [json.load(open(f)) for f in glob.glob(f"{R7}/sheets/*.json")]
    S = [s for s in S if os.path.exists(f"{R7}/raw/{s['code']}.png")]
    by7 = {s["code"]: s for s in S}
    tree = subprocess.run(["git", "ls-tree", "-r", "-z", "--name-only", sha, REL], cwd=REPO, capture_output=True, text=True)
    in_repo = set(os.path.basename(p) for p in tree.stdout.split("\0") if p) if tree.returncode == 0 else set()
    missing_repo = []
    flaws = dict(FLAWS)
    for s in S:   # second passes name the sheet they replace and why
        m = re.search(r"\(([A-Z]+\d+) ([a-z ]+)\)", s.get("caption") or "")
        if m and m.group(2) in SECOND_PASS_REASON and m.group(1) in by7:
            flaws[m.group(1)] = f"{SECOND_PASS_REASON[m.group(2)]} ({s['code']} is the second pass)."
    flaws["FW89"] = "Drawn with two shafts (FW112 is the second pass)."
    flaws["FW160"] = "Cluttered, with extra objects around the clubs (FW190 is the second pass)."
    shortset = {c for v in SHORT7.values() for c in v}
    for s in S:
        code = s["code"]
        k = kind_of(s)
        nm = cname(s["name"])
        cfile = f"{code} - {nm} sheet.jpg"
        if cfile not in in_repo:
            missing_repo.append(code)
        with Image.open(f"{GAL}/t/{code}.webp") as im:
            tw, th = im.size
        d = {"c": code, "n": nm, "s": s["set"] if s["set"] in ("PT", "FW", "AL") else "LK", "k": k, "r": 7,
             "g": group_of(s, k), "a": {"16:9": "w", "9:16": "t", "3:4": "m"}[s["aspect_ratio"]], "tw": tw, "th": th,
             "u": "round-7/clean/" + quote(cfile)}
        cap = caption(s, k)
        if cap:
            d["cap"] = cap
        if s.get("weapons") and k in ("look", "lineup", "choose", "new", "versions", "turn"):
            d["wp"] = s["weapons"]
            if s.get("rows"):
                d["rows"] = 1
        if code in flaws:
            d["flaw"] = flaws[code]
        if code in shortset:
            d["sl"] = 1
        if not os.path.exists(f"{GAL}/f/{code}.webp"):
            sys.exit(f"no large picture for {code}")
        out.append(d)

    setidx = {k: i for i, (k, *_r) in enumerate(SETS)}
    groups = [LOOKS_GROUP] + old["groups"]
    gidx = {g["id"]: i for i, g in enumerate(groups)}
    lk = {c: i for i, c in enumerate(LK_ORDER)}
    out.sort(key=lambda d: (setidx[d["s"]], gidx[d["g"]], KORD[d["k"]], lk.get(d["c"], 0), num(d["c"])))
    have = {d["c"] for d in out}
    if len(have) != len(out):
        sys.exit("duplicate codes")

    decs = decisions7() + [dict(d, grp="old") for d in old["decisions"]]
    for dec in decs:
        for b in dec["blocks"]:
            bad = [c for c in b["codes"] if c not in have]
            if bad:
                sys.exit(f"decision {dec['id']} has unknown codes {bad}")
    short = dict(old["shortlist"]); short.update(SHORT7)
    newest = dict(old["newest"]); newest.update(NEWEST7)
    checks = list(short.items()) + list(newest.items()) + list(FIRST.items()) + [("flaws", list(flaws))]
    for k, v in checks:
        bad = [c for c in v if c not in have]
        if bad:
            sys.exit(f"{k} has unknown codes {bad}")
        if len(set(v)) != len(v):
            sys.exit(f"{k} repeats a code")
    for k, v in SHORT7.items():
        if len(v) != 24 or any(by7[c]["set"] != k for c in v):
            sys.exit(f"shortlist {k}: {len(v)} codes")
    if missing_repo and not allow_missing:
        sys.exit(f"{len(missing_repo)} round-7 pictures are not in commit {sha[:8]}: {missing_repo[:8]}")

    counts = collections.Counter(d["s"] for d in out)
    data = {
        "total": len(out),
        "rawBase": RAWROOT.format(sha),
        "sets": [dict({"key": k, "name": n, "count": counts[k], "slug": slug},
                      **({"project": p} if p else {}), **({"isNew": 1} if new else {}), **({"about": about} if about else {}))
                 for k, n, slug, p, new, about in SETS],
        "projects": PROJECTS,
        "groups": groups,
        "sheets": out,
        "shortlist": short,
        "likedRelated": old["likedRelated"],
        "newest": newest,
        "firstLooks": FIRST,
        # Start page, one row per new pack: where it began, line-ups 6A, 6B and 6C, the four reveal finalists.
        "lead": {k: [FIRST["picked"][i]] + NEWEST7[k] + [REVEAL7[k][0][0]]
                 for i, k in enumerate(["PT", "FW", "AL"])},
        "decisionGroups": DEC_GROUPS,
        "decisions": decs,
    }
    js = "window.GALLERY = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n"
    open(f"{GAL}/data.js", "w", encoding="utf-8").write(js)
    r7 = [d for d in out if d["r"] == 7]
    print("commit", sha, "| sheets", len(out), dict(counts), "| bytes", len(js.encode()))
    print("round 7:", len(r7), dict(collections.Counter((d["g"], d["k"]) for d in r7)))
    print("round 7 flaws", sum(1 for d in r7 if "flaw" in d), "| shortlist", sum(1 for d in r7 if d.get("sl")),
          "| captions", sum(1 for d in r7 if d.get("cap")), "| weapon lists", sum(1 for d in r7 if d.get("wp")),
          "| decisions", len(decs), "| not in the commit yet", len(missing_repo))
    print("no caption and no weapons:", [d["c"] for d in r7 if not d.get("cap") and not d.get("wp")][:20])


if __name__ == "__main__":
    main()
