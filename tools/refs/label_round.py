#!/usr/bin/env python3
"""Label a round of quick-look sheets and build its overview page.

Reads references/drafts/round-N/looks.json and the clean sheets in
references/drafts/round-N/clean/, and writes into references/drafts/round-N/:
  - one labelled copy per sheet: the clean picture, untouched, under a dark
    band that carries the code and the name (the band is added above the
    picture, so no weapon is ever covered). If looks.json lists the weapons
    of a sheet, a second band below the picture numbers them left to right;
    if it gives a caption instead, the band below carries that sentence;
  - the overview page named in looks.json: every sheet of the round on one page,
    or several pages when looks.json lists "overviews" (each with its own
    file name, subtitle, codes and column count).

The clean pictures are never changed. looks.json may set "labelled_format"
to "jpg": the labelled copies and overview pages are then saved as JPEG
(quality 92), for big rounds where a second full-size PNG of every picture
would bloat the repo. looks.json may also set "clean_format" to "jpg" when
the clean copies in the repo are JPEGs (round 5 on: the lossless PNGs of very
big rounds stay out of the repo).

A sheet with "rows": true in looks.json shows its items one above the other
(the gun sheets), so its number band reads top to bottom.

An overview page fits every picture inside its tile, whatever its shape; the
tile is as tall as the tallest picture on that page, so keep wide sheets and
tall close-ups on separate pages.

Run from the repo root:
    python3 tools/refs/label_round.py 2
    python3 tools/refs/label_round.py 5 --overviews-only
    python3 tools/refs/label_round.py 5 --out /some/folder --png
        everything this run writes goes to that folder instead of the round
        folder; --png saves it as PNG whatever looks.json says (quick, lightly
        compressed files for handing over, not for the repo)
    python3 tools/refs/label_round.py 5 --clean /folder/of/lossless --clean-ext png
        read the clean pictures from another folder (same file names, other
        extension), for example the lossless originals kept outside the repo
"""
import json
import os
import sys
from multiprocessing import Pool

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DRAFTS = os.path.join(ROOT, "references", "drafts")

PROJECT = "Fantasy RPG Weapon Pack 2"


def load(n):
    rnd = os.path.join(DRAFTS, f"round-{n}")
    with open(os.path.join(rnd, "looks.json")) as f:
        cfg = json.load(f)
    cfg["dir"] = rnd
    cfg["clean"] = os.path.join(rnd, "clean")
    cfg["pairs"] = [(l["code"], l["name"]) for l in cfg["looks"]]
    cfg["weapons"] = {l["code"]: l.get("weapons") for l in cfg["looks"]}
    cfg["captions"] = {l["code"]: l.get("caption") for l in cfg["looks"]}
    cfg["rows"] = {l["code"]: bool(l.get("rows")) for l in cfg["looks"]}
    global SUFFIX, CLEAN_EXT
    SUFFIX = cfg.get("sheet_suffix", "quick look sheet")
    CLEAN_EXT = "." + (OPT["clean_ext"] or cfg.get("clean_format", "png"))
    if OPT["clean"]:
        cfg["clean"] = OPT["clean"]
    return cfg


# command-line options, set in main() and handed to the worker processes
OPT = {"clean": None, "clean_ext": None, "png": False, "out": None}


BAND = (16, 16, 18)
WHITE = (255, 255, 255)
YELLOW = (240, 200, 80)
MUTED = (154, 154, 162)

FONT_DIRS = [
    os.environ.get("LABEL_FONT_DIR", ""),
    "/usr/local/share/fonts/asi-document",
    "/usr/share/fonts/truetype/montserrat",
]
FALLBACK = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(weight, size):
    for d in FONT_DIRS:
        p = os.path.join(d, f"Montserrat-{weight}.ttf") if d else ""
        if p and os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.truetype(FALLBACK, size)


SUFFIX = "quick look sheet"
CLEAN_EXT = ".png"


def clean_name(code, name):
    return f"{code} - {name} {SUFFIX}{CLEAN_EXT}"


def out_name(code, name):
    return f"{code} - {name} {SUFFIX}.png"


def wrap(d, text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if cur and d.textlength(t, font=f) > max_w:
            lines.append(cur)
            cur = w
        else:
            cur = t
    lines.append(cur)
    return lines


def caption_band(width, weapons, k, rows=False):
    """A dark band for under the picture: the weapons numbered left to right,
    or top to bottom when the sheet stacks its items in rows."""
    height = round(200 * k)
    im = Image.new("RGB", (width, height), BAND)
    d = ImageDraw.Draw(im)
    f_num = font("Black", round(76 * k))
    f_name = font("SemiBold", round(40 * k))
    left = 0
    if rows:
        f_note = font("SemiBold", round(34 * k))
        left = round(330 * k)
        d.text((round(60 * k), height / 2 - round(22 * k)), "TOP TO", font=f_note, fill=MUTED, anchor="lm")
        d.text((round(60 * k), height / 2 + round(22 * k)), "BOTTOM", font=f_note, fill=MUTED, anchor="lm")
    cell = (width - left) / len(weapons)
    for i, name in enumerate(weapons):
        cx = left + cell * (i + 0.5)
        num = str(i + 1)
        nw = d.textlength(num, font=f_num)
        gap = round(22 * k)
        lines = wrap(d, name, f_name, cell - nw - gap - round(50 * k))
        tw = max(d.textlength(l, font=f_name) for l in lines)
        x0 = cx - (nw + gap + tw) / 2
        d.text((x0, height / 2), num, font=f_num, fill=WHITE, anchor="lm")
        lh = round(50 * k)
        y = height / 2 - lh * (len(lines) - 1) / 2
        for l in lines:
            d.text((x0 + nw + gap, y), l, font=f_name, fill=YELLOW, anchor="lm")
            y += lh
    return im


def band(width, height, code, name, right_text, k):
    """A dark band: big white code, yellow name, small muted note at right.

    k scales every size, so the sheet band and the overview tile band match.
    The name is never cut off: it shrinks to fit on one line, and when that
    would make it too small to read it goes on two lines instead (a name too
    long even for that ends in an ellipsis).
    """
    im = Image.new("RGB", (width, height), BAND)
    d = ImageDraw.Draw(im)
    f_code = font("Black", round(170 * k))
    f_note = font("SemiBold", round(50 * k))
    base = round(height * 0.775)
    x = round(60 * k)
    d.text((x, base), code, font=f_code, fill=WHITE, anchor="ls")
    x += d.textlength(code, font=f_code) + round(52 * k)
    avail = width - round(40 * k) - x
    size = round(104 * k)
    one_min = max(round(44 * k), 14)
    f_name = font("Bold", size)
    while size > one_min and d.textlength(name, font=f_name) > avail:
        size -= 2
        f_name = font("Bold", size)
    if d.textlength(name, font=f_name) <= avail:
        d.text((x, base), name, font=f_name, fill=YELLOW, anchor="ls")
        name_end = x + d.textlength(name, font=f_name)
    else:
        size = round(60 * k)
        two_min = max(round(30 * k), 15)
        while True:
            f_name = font("Bold", size)
            lines = wrap(d, name, f_name, avail)
            if len(lines) <= 2 or size <= two_min:
                break
            size -= 1
        if len(lines) > 2:
            lines = [lines[0], " ".join(lines[1:])]
            while d.textlength(lines[1] + "\u2026", font=f_name) > avail and " " in lines[1]:
                lines[1] = lines[1].rsplit(" ", 1)[0]
            lines[1] += "\u2026"
        lh = round(size * 1.2)
        y = height / 2 - lh * (len(lines) - 1) / 2
        for l in lines:
            d.text((x, y), l, font=f_name, fill=YELLOW, anchor="lm")
            y += lh
        name_end = x + max(d.textlength(l, font=f_name) for l in lines)
    if right_text:
        w = d.textlength(right_text, font=f_note)
        rx = width - round(60 * k) - w
        if rx > name_end + round(60 * k):
            d.text((rx, base), right_text, font=f_note, fill=MUTED, anchor="ls")
    return im


def text_band(width, text, k):
    """A dark band for under the picture: one or two lines of plain text."""
    im = Image.new("RGB", (width, round(200 * k)), BAND)
    d = ImageDraw.Draw(im)
    f = font("SemiBold", round(44 * k))
    lines = wrap(d, text, f, width - round(160 * k))[:3]
    lh = round(56 * k)
    y = im.size[1] / 2 - lh * (len(lines) - 1) / 2
    for l in lines:
        d.text((round(80 * k), y), l, font=f, fill=YELLOW, anchor="lm")
        y += lh
    return im


def labelled_sheet(cfg, code, name):
    src = Image.open(os.path.join(cfg["clean"], clean_name(code, name))).convert("RGB")
    w, h = src.size
    bh = round(210 * w / 2752)
    weapons = cfg["weapons"].get(code)
    cap = caption_band(w, weapons, w / 2752, cfg["rows"].get(code)) if weapons else None
    if cap is None and cfg["captions"].get(code):
        cap = text_band(w, cfg["captions"][code], w / 2752)
    out = Image.new("RGB", (w, h + bh + (cap.size[1] if cap else 0)), BAND)
    out.paste(band(w, bh, code, name, cfg["band_note"], w / 2752), (0, 0))
    out.paste(src, (0, bh))
    if cap:
        out.paste(cap, (0, bh + h))
    return out


def overview(cfg, group=None):
    pairs = cfg["pairs"]
    cols = 3
    subtitle = cfg.get("subtitle", "")
    if group:
        pairs = [p for p in pairs if p[0] in group["codes"]]
        cols = group.get("cols", 3)
        subtitle = group["subtitle"]
    rows = -(-len(pairs) // cols)
    W = 3840
    gut = 36
    tw = (W - (cols + 1) * gut) // cols
    th = 0
    for pair in pairs:
        w0, h0 = Image.open(os.path.join(cfg["clean"], clean_name(*pair))).size
        th = max(th, round(tw * h0 / w0))
    k = tw / 2752 * 1.62
    bh = round(210 * k)
    head = 200
    H = head + rows * (th + bh) + (rows + 1) * gut
    page = Image.new("RGB", (W, H), (38, 38, 42))
    d = ImageDraw.Draw(page)
    d.text((gut + 8, 122), PROJECT, font=font("Black", 86), fill=WHITE, anchor="ls")
    x = gut + 8 + d.textlength(PROJECT, font=font("Black", 86)) + 56
    size = 50
    while size > 24 and x + d.textlength(subtitle, font=font("SemiBold", size)) > W - gut:
        size -= 2
    d.text((x, 122), subtitle, font=font("SemiBold", size), fill=YELLOW, anchor="ls")

    def cell(i):
        r, c = divmod(i, cols)
        return gut + c * (tw + gut), head + gut + r * (th + bh + gut) - gut // 2

    for i, (code, name) in enumerate(pairs):
        x0, y0 = cell(i)
        src = Image.open(os.path.join(cfg["clean"], clean_name(code, name))).convert("RGB")
        page.paste(band(tw, bh, code, name, "", k), (x0, y0))
        # fit inside the tile, keeping the picture's own shape (rounds can mix
        # wide sheets and tall close-ups)
        s = min(tw / src.size[0], th / src.size[1])
        fw, fh = max(1, round(src.size[0] * s)), max(1, round(src.size[1] * s))
        if (fw, fh) != (tw, th):
            page.paste(Image.new("RGB", (tw, th), BAND), (x0, y0 + bh))
        page.paste(src.resize((fw, fh), Image.LANCZOS), (x0 + (tw - fw) // 2, y0 + bh + (th - fh) // 2))
    note = cfg.get("empty_cell_note")
    if note and len(pairs) % cols:
        x0, y0 = cell(len(pairs))
        f = font("SemiBold", 54)
        y = y0 + bh + 40
        for line in note:
            d.text((x0 + 30, y), line, font=f, fill=MUTED if line and not line.startswith("*") else YELLOW)
            y += 78
    return page


def save(im, png_path, cfg):
    """Save as PNG, or as JPEG when looks.json asks for it. Returns the path."""
    if OPT["png"]:
        im.save(png_path, compress_level=3)
        return png_path
    if cfg.get("labelled_format") == "jpg":
        p = png_path[:-4] + ".jpg"
        im.save(p, quality=92, subsampling=0, optimize=True)
        return p
    im.save(png_path, optimize=True)
    return png_path


def _one(args):
    n, code, name, outdir, opt = args
    OPT.update(opt)
    cfg = load(n)
    im = labelled_sheet(cfg, code, name)
    p = os.path.join(outdir or cfg["dir"], out_name(code, name))
    p = save(im, p, cfg)
    return (p if outdir else os.path.relpath(p, ROOT)), im.size


def main():
    args = sys.argv[1:]
    outdir = None
    if "--out" in args:
        i = args.index("--out")
        outdir = os.path.abspath(args[i + 1])
        os.makedirs(outdir, exist_ok=True)
        del args[i:i + 2]
    for flag, key in (("--clean", "clean"), ("--clean-ext", "clean_ext")):
        if flag in args:
            i = args.index(flag)
            OPT[key] = os.path.abspath(args[i + 1]) if key == "clean" else args[i + 1].lstrip(".")
            del args[i:i + 2]
    OPT["png"] = "--png" in args
    ov_only = "--overviews-only" in args
    sheets_only = "--sheets-only" in args
    args = [a for a in args if a not in ("--overviews-only", "--sheets-only", "--png")]
    if len(args) != 1 or not args[0].isdigit():
        sys.exit("usage: label_round.py <round number> [--out DIR] [--png] [--clean DIR] "
                 "[--clean-ext EXT] [--overviews-only | --sheets-only]")
    n = int(args[0])
    cfg = load(n)
    missing = [clean_name(c, m) for c, m in cfg["pairs"]
               if not os.path.exists(os.path.join(cfg["clean"], clean_name(c, m)))]
    if missing:
        sys.exit("missing clean sheets: " + ", ".join(missing))
    if not ov_only:
        with Pool(min(8, len(cfg["pairs"]))) as pool:
            for rel, size in pool.map(_one, [(n, c, m, outdir, dict(OPT)) for c, m in cfg["pairs"]]):
                print(rel, f"{size[0]}x{size[1]}")
    if sheets_only:
        return
    groups = cfg.get("overviews") or [None]
    for g in groups:
        ov = overview(cfg, g)
        name = g["file"] if g else cfg["overview_file"]
        p = os.path.join(outdir or cfg["dir"], name[:-4] + ".png")
        p = save(ov, p, cfg)
        print(p if outdir else os.path.relpath(p, ROOT), f"{ov.size[0]}x{ov.size[1]}")


if __name__ == "__main__":
    main()
