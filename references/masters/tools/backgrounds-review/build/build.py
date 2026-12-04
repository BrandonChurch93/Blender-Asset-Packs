#!/usr/bin/env python3
"""Backgrounds review page, Fantasy RPG Weapon Pack 2: build the picture copies and data.js.

Reads (never writes) the main repo: references/drafts/README.md (round 4 tables), tools/gallery/build/data_r56.json
(rounds 5 and 6, as the Generations chat wrote it), the kept sheets in references/drafts/round-4, round-5/clean,
round-6/clean, and the reduced final pictures in references/masters/. Writes site/t (small), site/f (large),
site/w (the 18 weapons) and site/data.js.

    python3 build.py --repo /path/to/Blender-Asset-Packs --sha <commit the full-size links point at> [--site ../site]
"""
import argparse, json, os, re, sys, urllib.parse
from multiprocessing import Pool
from PIL import Image

SETS = {"SW": "Sweetheart", "BD": "Bardic", "TR": "Trickster"}
R4_BOX = (0, 210, 2752, 1746)     # the picture inside a round 4 sheet (2752x1946 with a title and a caption strip), MEASURED
SMALL_W, LARGE_W = 720, 1600

# The 18 weapons of the pack (Brandon, December 3, 2026, 10:56 PM MT: the 19 picks without SW87 Rose bouquet mace).
WEAPONS = {
    "SW": [("SW184", "Archangel scythe"), ("SW190", "Armillary staff"), ("SW218", "Triple heart flail"),
           ("SW127", "Prism scimitar"), ("SW187", "Seraph's oath long sword"), ("SW216", "Rose in bloom great axe")],
    "BD": [("BD195", "Eclipse staff"), ("BD191", "Pride of lions hammer"), ("BD197", "Cathedral bell flail"),
           ("BD201", "Lion's fanfare hand cannon"), ("BD77", "Harp great bow"), ("BD140", "Treble-clef great sword")],
    "TR": [("TR251", "Harvest moon sabre"), ("TR287", "Carousel charger war axe"), ("TR284", "Spring trap great maul"),
           ("TR157", "Mirror-shard daggers"), ("TR94", "Strongman's great mallet"), ("TR54", "Masked sabre")],
}

# What Brandon has said he likes (his words are in references/drafts/README.md). None is a final choice.
LIKED = {
    "SWFX41": "You said \"SWFX41 looks great\" (December 2, 1:04 PM MT).",
    "BDFX2": "You said \"I like the idea of music notes particles for the bards\" (December 2, 2:29 AM MT). This is the first picture of that idea.",
    "TR17": "You said \"I like reveal an and b for the trickster\" (December 2, 2:29 AM MT). This is reveal A.",
    "TR18": "You said \"I like reveal an and b for the trickster\" (December 2, 2:29 AM MT). This is reveal B.",
}
# "Start here" per set: what he liked, then the sheets the Generations chat put forward on December 2 as closest to
# it and as its finalists (its judging, taken from the decisions in data_r56.json; not Brandon's choices).
START = {
    "SW": ["SWFX41", "SWFX26", "SWFX51", "SWFX57", "SW70", "SWFX79", "SWFX75", "SWFX72",
           "SW211", "SW205", "SW206", "SW208", "SW207", "SW204"],
    "BD": ["BDFX2", "BDFX143", "BDFX144", "BDFX95", "BDFX161", "BDFX155",
           "BD221", "BD214", "BD216", "BD215", "BD217", "BD218"],
    "TR": ["TR17", "TR18", "TR232", "TR233", "TR264", "TR265",
           "TR280", "TR273", "TR274", "TR275", "TR276", "TRFX74", "TRFX69", "TRFX70"],
}


def short_name(name, kind, rnd):
    n = name
    for s in SETS.values():
        if n.startswith(s + " "):
            n = n[len(s) + 1:]
    if kind == "off":
        n = re.sub(r"^effects off ?", "", n)
        return "Effects off" + (", " + n if n else "")
    n = re.sub(r"^effect \d+ ", "", n) if rnd == 4 else n
    n = re.sub(r"^(effect|reveal|storyboard) ", "", n)
    return n[:1].upper() + n[1:]


def round4(repo):
    out = []
    for line in open(f"{repo}/references/drafts/README.md", encoding="utf-8"):
        m = re.match(r"\| ((SW|BD|TR)(FX)?\d+) \|", line)
        if not m or "`round-4/" not in line:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        code, name, cap, path = cells[0], cells[1], cells[-2], cells[-1].strip("`")
        if m.group(3):
            kind = "off" if "effects off" in name else "fx"
        elif "set reveal" in name:
            kind = "reveal"
        else:
            continue
        out.append({"c": code, "name": name, "s": m.group(2), "k": kind, "r": 4, "cap": cap, "p": path})
    return out


def rounds56(repo):
    d = json.load(open(f"{repo}/tools/gallery/build/data_r56.json", encoding="utf-8"))
    kmap = {"fx": "fx", "reveal": "reveal", "seq": "seq", "fxbase": "off"}
    out = []
    for s in d["sheets"]:
        if s["g"] not in ("fx", "reveals") or s["s"] not in SETS:
            continue
        e = {"c": s["c"], "name": s["n"], "s": s["s"], "k": kmap[s["k"]], "r": s["r"],
             "cap": s.get("cap", ""), "p": urllib.parse.unquote(s["u"])}
        if s["k"] == "seq":
            e["of"] = "set" if s["g"] == "reveals" else "one"
        if s.get("flaw"):
            e["flaw"] = s["flaw"]
        if s.get("sl"):
            e["sl"] = 1
        out.append(e)
    return out


def weapon_crop(im, ground=(110, 110, 112), tol=22, pad=0.05):
    """Crop a final picture (weapon on the flat grey ground) to the weapon, with a little ground around it."""
    from PIL import ImageChops
    diff = ImageChops.difference(im, Image.new("RGB", im.size, ground)).convert("L").point(lambda v: 255 if v > tol else 0)
    box = diff.getbbox()
    if not box:
        return im
    w, h = im.size
    m = round(pad * max(box[2] - box[0], box[3] - box[1]))
    return im.crop((max(0, box[0] - m), max(0, box[1] - m), min(w, box[2] + m), min(h, box[3] + m)))


def natural(code):
    m = re.match(r"([A-Z]+)(\d+)$", code)
    return (m.group(1), int(m.group(2)))


def picture(job):
    src, box, small, large = job
    if os.path.exists(small) and os.path.exists(large):
        return 0
    im = Image.open(src).convert("RGB")
    if box:
        im = im.crop(box)
    w, h = im.size
    im.resize((LARGE_W, round(h * LARGE_W / w)), Image.LANCZOS).save(large, "WEBP", quality=80, method=4)
    im.resize((SMALL_W, round(h * SMALL_W / w)), Image.LANCZOS).save(small, "WEBP", quality=74, method=4)
    return 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--sha", required=True)
    ap.add_argument("--site", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site"))
    a = ap.parse_args()
    site = os.path.abspath(a.site)
    for d in ("t", "f", "w"):
        os.makedirs(f"{site}/{d}", exist_ok=True)

    items = round4(a.repo) + rounds56(a.repo)
    codes = [i["c"] for i in items]
    assert len(codes) == len(set(codes)), "a code appears twice"
    jobs = []
    for i in items:
        src = f"{a.repo}/references/drafts/{i['p']}"
        if not os.path.exists(src):
            sys.exit(f"missing picture: {src}")
        jobs.append((src, R4_BOX if i["r"] == 4 else None, f"{site}/t/{i['c']}.webp", f"{site}/f/{i['c']}.webp"))
    with Pool(2) as pool:
        made = sum(pool.imap_unordered(picture, jobs, chunksize=8))

    start = {c: n for codes_ in START.values() for n, c in enumerate(codes_)}
    data = []
    for i in sorted(items, key=lambda i: (list(SETS).index(i["s"]), i["r"], natural(i["c"]))):
        e = {"c": i["c"], "n": short_name(i["name"], i["k"], i["r"]), "s": i["s"], "k": i["k"], "r": i["r"],
             "cap": i["cap"], "p": urllib.parse.quote(i["p"])}
        for k in ("of", "flaw", "sl"):
            if k in i:
                e[k] = i[k]
        if i["c"] in LIKED:
            e["liked"] = LIKED[i["c"]]
        if i["c"] in start:
            e["st"] = start[i["c"]]
        data.append(e)
    missing = [c for codes_ in START.values() for c in codes_ if c not in codes] + [c for c in LIKED if c not in codes]
    assert not missing, missing

    weapons = {}
    for s, lst in WEAPONS.items():
        weapons[s] = []
        for code, name in lst:
            hits = [f for f in os.listdir(f"{a.repo}/references/masters")
                    if f.startswith(f"Fantasy RPG Weapon Pack 2 - {code} ") and "final picture - " in f and f.endswith(".jpg")]
            assert len(hits) == 1, (code, hits)
            im = weapon_crop(Image.open(f"{a.repo}/references/masters/{hits[0]}").convert("RGB"))
            im.thumbnail((360, 360), Image.LANCZOS)
            im.save(f"{site}/w/{code}.webp", "WEBP", quality=80, method=4)
            weapons[s].append({"c": code, "n": name, "w": im.size[0], "h": im.size[1]})

    out = {"sets": [{"key": k, "name": v} for k, v in SETS.items()], "weapons": weapons, "items": data,
           "raw": f"https://raw.githubusercontent.com/BrandonChurch93/Blender-Asset-Packs/{a.sha}/references/drafts/",
           "r4box": R4_BOX}
    with open(f"{site}/data.js", "w", encoding="utf-8") as f:
        f.write("window.BG_DATA = " + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + ";\n")
    from collections import Counter
    print("pictures", len(data), "made now", made, dict(Counter((e["s"], e["k"]) for e in data)))


if __name__ == "__main__":
    main()
