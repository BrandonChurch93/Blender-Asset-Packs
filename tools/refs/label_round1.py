#!/usr/bin/env python3
"""Label the round 1 quick-look sheets and build the nine-up overview.

Reads the clean sheets in references/drafts/round-1/clean/ and writes, into
references/drafts/round-1/:
  - one labelled copy per sheet: the clean picture, untouched, under a dark
    band that carries the code and the name (the band is added above the
    picture, so no weapon is ever covered);
  - "ALL - nine quick looks overview.png": all nine on one page.

The clean pictures are never changed. Run from the repo root:
    python3 tools/refs/label_round1.py
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ROUND = os.path.join(ROOT, "references", "drafts", "round-1")
CLEAN = os.path.join(ROUND, "clean")

PROJECT = "Fantasy RPG Weapon Pack 2"
LOOKS = [
    ("A", "Sweetheart"),
    ("B", "Confection"),
    ("C", "Faewing"),
    ("D", "Bloodrose"),
    ("E", "Clockwork"),
    ("F", "Glacier"),
    ("G", "Pharaoh"),
    ("H", "Jade Dynasty"),
    ("J", "Relic"),
]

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


def clean_name(code, name):
    return f"{code} - {name} quick look sheet.png"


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
    d.text((x, base), name, font=f_name, fill=YELLOW, anchor="ls")
    name_end = x + d.textlength(name, font=f_name)
    if right_text:
        w = d.textlength(right_text, font=f_note)
        rx = width - round(60 * k) - w
        if rx > name_end + round(60 * k):
            d.text((rx, base), right_text, font=f_note, fill=MUTED, anchor="ls")
    return im


def labelled_sheet(code, name):
    src = Image.open(os.path.join(CLEAN, clean_name(code, name))).convert("RGB")
    w, h = src.size
    bh = round(210 * w / 2752)
    out = Image.new("RGB", (w, h + bh), BAND)
    out.paste(band(w, bh, code, name, "Round 1 rough draft", w / 2752), (0, 0))
    out.paste(src, (0, bh))
    return out


def overview():
    W = 3840
    gut = 36
    tw = (W - 4 * gut) // 3
    first = Image.open(os.path.join(CLEAN, clean_name(*LOOKS[0])))
    th = round(tw * first.size[1] / first.size[0])
    k = tw / 2752 * 1.62
    bh = round(210 * k)
    head = 200
    H = head + 3 * (th + bh) + 4 * gut
    page = Image.new("RGB", (W, H), (38, 38, 42))
    d = ImageDraw.Draw(page)
    d.text((gut + 8, 122), PROJECT, font=font("Black", 86), fill=WHITE, anchor="ls")
    x = gut + 8 + d.textlength(PROJECT, font=font("Black", 86)) + 56
    d.text((x, 122), "Round 1 quick looks, nine rough drafts. Pick three by letter.",
           font=font("SemiBold", 50), fill=YELLOW, anchor="ls")
    for i, (code, name) in enumerate(LOOKS):
        r, c = divmod(i, 3)
        x0 = gut + c * (tw + gut)
        y0 = head + gut + r * (th + bh + gut) - gut // 2
        src = Image.open(os.path.join(CLEAN, clean_name(code, name))).convert("RGB")
        page.paste(band(tw, bh, code, name, "", k), (x0, y0))
        page.paste(src.resize((tw, th), Image.LANCZOS), (x0, y0 + bh))
    return page


def main():
    missing = [clean_name(c, n) for c, n in LOOKS
               if not os.path.exists(os.path.join(CLEAN, clean_name(c, n)))]
    if missing:
        sys.exit("missing clean sheets: " + ", ".join(missing))
    for code, name in LOOKS:
        im = labelled_sheet(code, name)
        p = os.path.join(ROUND, clean_name(code, name))
        im.save(p, optimize=True)
        print(os.path.relpath(p, ROOT), f"{im.size[0]}x{im.size[1]}")
    ov = overview()
    p = os.path.join(ROUND, "ALL - nine quick looks overview.png")
    ov.save(p, optimize=True)
    print(os.path.relpath(p, ROOT), f"{ov.size[0]}x{ov.size[1]}")


if __name__ == "__main__":
    main()
