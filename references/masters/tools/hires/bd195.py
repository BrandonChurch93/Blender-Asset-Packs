"""B1 BD195 Eclipse staff, made ahead of Brandon's pick. Neither version is approved.

The tool is given each picture by path (they are not in references/approved and are not moved or renamed):
  BD195A  mw/BD195/... final picture - 2160x3840.png                      (shaft as picked)
  BD195B  mw/BD195/... final picture with invented marks - 2160x3840.png  (shaft with invented marks)
Both have the same outline (mw/BD195/final_alpha.png).
Takes: the six sections of mw/BD195/join.json for both. For B also the shaft take that work/alt_marks.py laid in
(mw/BD195/alt/alt_t<take>.png, region x 855, y 2150, 450x600 frame pixels), inside the strip that it changed only.
alt.json does not record that take's fit: `bd195_take.py check` runs the lay step again, gets the fit, proves that the
re-laid picture is the delivered one, and writes the take with the picture's tone steps (mw/hires/BD195B/work/).
"""
import json, os
import hires

CODES = {"BD195A": dict(what="final picture", tag="shaft as picked"),
         "BD195B": dict(what="final picture with invented marks", tag="shaft with invented marks")}
BASE = "BD195"
NAME = "Eclipse staff"
REGION = (855, 2150, 450, 600)      # alt_marks.py RX, RY, RW, RH


def picture_path(code):
    return os.path.join(hires.MW, BASE, f"Fantasy RPG Weapon Pack 2 - {BASE} {NAME} {CODES[code]['what']} - 2160x3840.png")


def alpha_path():
    return os.path.join(hires.MW, BASE, "final_alpha.png")


def toned_take_path():
    return os.path.join(hires.OUT, "BD195B", "work", "alt_take_toned.png")


def sources(code):
    out = hires.sources(BASE)
    for s in out:
        s["label"] = f"{s['label']} (the six sections)"
    if code == "BD195B":
        alt = json.load(open(os.path.join(hires.MW, BASE, "alt", "alt.json")))
        fit_p = os.path.join(hires.OUT, "BD195B", "work", "alt_fit.json")
        if not (os.path.exists(fit_p) and os.path.exists(toned_take_path())):
            raise SystemExit("BD195B: run `bd195_take.py check` first (it gets the shaft take's fit and applies its tone steps)")
        fit = json.load(open(fit_p))
        x, y, w, h = REGION
        out.append(dict(path=toned_take_path(), x=x, y=y, w=w, h=h, affine=fit["affine"], n=7,
                        label=f"alt_t{alt['take']}.png with its tone steps (shaft take with the invented marks)", fails=False, ecc=fit["ecc"],
                        only=fit["strip"]))        # counts inside the strip that alt_marks.py changed, nowhere else
    return out
