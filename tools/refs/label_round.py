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
would bloat the repo. The clean PNGs stay the lossless originals.
Run from the repo root:
    python3 tools/refs/label_round.py 2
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
    global SUFFIX
    SUFFIX = cfg.get("sheet_suffix", "quick look sheet")
    return cfg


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


def clean_name(code, name):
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


def caption_band(width, weapons, k):
    """A dark band for under the picture: the weapons numbered left to right."""
    height = round(200 * k)
    im = Image.new("RGB", (width, height), BAND)
    d = ImageDraw.Draw(im)
    f_num = font("Black", round(76 * k))
    f_name = font("SemiBold", round(40 * k))
    cell = width / len(weapons)
    for i, name in enumerate(weapons):
        cx = cell * (i + 0.5)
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
    """
    im = Image.new("RGB", (width, height), BAND)
    d = ImageDraw.Draw(im)
    f_code = font("Black", round(170 * k))
    f_name = font("Bold", round(104 * k))
    f_note = font("SemiBold", round(50 * k))
    base = round(height * 0.775)
    x = round(60 * k)
    d.text((x, base), code, font=f_code, fill=WHITE, anchor="ls")
    x += d.textlength(code, font=f_code) + round(52 * k)
    size = round(104 * k)
    while size > 20 and x + d.textlength(name, font=f_name) > width - round(40 * k):
        size -= 2
        f_name = font("Bold", size)
    d.text((x, base), name, font=f_name, fill=YELLOW, anchor="ls")
    name_end = x + d.textlength(name, font=f_name)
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
    cap = caption_band(w, weapons, w / 2752) if weapons else None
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
    first = Image.open(os.path.join(cfg["clean"], clean_name(*pairs[0])))
    th = round(tw * first.size[1] / first.size[0])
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
        page.paste(src.resize((tw, th), Image.LANCZOS), (x0, y0 + bh))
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
    if cfg.get("labelled_format") == "jpg":
        p = png_path[:-4] + ".jpg"
        im.save(p, quality=92, subsampling=0, optimize=True)
        return p
    im.save(png_path, optimize=True)
    return png_path


def _one(args):
    n, code, name = args
    cfg = load(n)
    im = labelled_sheet(cfg, code, name)
    p = os.path.join(cfg["dir"], clean_name(code, name))
    p = save(im, p, cfg)
    return os.path.relpath(p, ROOT), im.size


def main():
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        sys.exit("usage: label_round.py <round number>")
    n = int(sys.argv[1])
    cfg = load(n)
    missing = [clean_name(c, m) for c, m in cfg["pairs"]
               if not os.path.exists(os.path.join(cfg["clean"], clean_name(c, m)))]
    if missing:
        sys.exit("missing clean sheets: " + ", ".join(missing))
    with Pool(min(8, len(cfg["pairs"]))) as pool:
        for rel, size in pool.map(_one, [(n, c, m) for c, m in cfg["pairs"]]):
            print(rel, f"{size[0]}x{size[1]}")
    groups = cfg.get("overviews") or [None]
    for g in groups:
        ov = overview(cfg, g)
        p = os.path.join(cfg["dir"], g["file"] if g else cfg["overview_file"])
        p = save(ov, p, cfg)
        print(os.path.relpath(p, ROOT), f"{ov.size[0]}x{ov.size[1]}")


if __name__ == "__main__":
    main()
