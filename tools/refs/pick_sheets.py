#!/usr/bin/env python3
"""Build the side-by-side sheets of Brandon's picks for one round.

Reads references/drafts/round-N/picks.json and writes one JPEG per set into
references/drafts/round-N/picks/. Each sheet shows the picked weapons in one
row at the same height (number, his name, picture code, weapon type), a few
lines on what the line-up covers, and a smaller row of pictures that already
exist and were not picked.

The pictures come from a folder of single-weapon pictures named <code>.<ext>
(the full-size originals are kept outside the repo):

    python3 tools/refs/pick_sheets.py 8 --src /folder/of/originals --ext webp

No picture is generated or changed; this only arranges existing ones.
"""
import json
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from label_round import BAND, DRAFTS, MUTED, PROJECT, WHITE, YELLOW, font, wrap  # noqa: E402

W, M, G = 3840, 48, 16


def load_pic(src, ext, code):
    return Image.open(os.path.join(src, f"{code}.{ext}")).convert("RGB")


def row_height(pics, cap):
    usable = W - 2 * M - G * (len(pics) - 1)
    return min(cap, int(usable / sum(p.width / p.height for p in pics)))


def meta_lines(d, code, kind, f, max_w):
    one = f"{code}  ·  {kind}"
    return [one] if d.textlength(one, font=f) <= max_w else [code, kind]


def sheet(cfg, src, ext):
    picks = cfg["picks"]
    fill = cfg.get("fill", [])
    scratch = ImageDraw.Draw(Image.new("RGB", (8, 8)))

    # row 1: the picks, all at one height
    p1 = [load_pic(src, ext, p["code"]) for p in picks]
    h1 = row_height(p1, 1100)
    t1 = [im.resize((round(im.width * h1 / im.height), h1), Image.LANCZOS) for im in p1]
    f_num, f_name, f_meta = font("Bold", 76), font("SemiBold", 42), font("SemiBold", 30)
    lab1 = []
    for p, t in zip(picks, t1):
        nw = scratch.textlength(str(p["n"]), font=f_num) + 18
        names = wrap(scratch, p["name"], f_name, t.width - nw - 6)
        metas = meta_lines(scratch, p["code"], p["type"], f_meta, t.width - nw - 6)
        lab1.append((nw, names, metas))
    lab1_h = 26 + max(len(n) * 50 + 8 + len(m) * 38 for _, n, m in lab1) + 24

    # row 2: already drawn, not picked
    if fill:
        p2 = [load_pic(src, ext, p["code"]) for p in fill]
        h2 = row_height(p2, 620)
        t2 = [im.resize((round(im.width * h2 / im.height), h2), Image.LANCZOS) for im in p2]
        g_code, g_name, g_meta = font("Bold", 30), font("SemiBold", 30), font("SemiBold", 26)
        lab2 = [wrap(scratch, p["name"], g_name, t.width - 8) for p, t in zip(fill, t2)]
        lab2_h = 16 + 38 + max(len(l) for l in lab2) * 38 + 36 + 16
    else:
        h2 = lab2_h = 0

    # text lines
    f_key, f_val = font("Bold", 40), font("SemiBold", 40)
    key_w = max(scratch.textlength(k, font=f_key) for k, _ in cfg["lines"]) + 28
    lines = [(k, wrap(scratch, v, f_val, W - 2 * M - key_w)) for k, v in cfg["lines"]]
    lines_h = 30 + sum(len(v) * 56 + 10 for _, v in lines) + 20

    head_h = 160
    fill_head = 96 if fill else 0
    H = head_h + h1 + lab1_h + lines_h + fill_head + h2 + lab2_h + 30
    im = Image.new("RGB", (W, H), BAND)
    d = ImageDraw.Draw(im)

    # header
    f_title = font("Bold", 84)
    d.text((M, 112), PROJECT, font=f_title, fill=WHITE, anchor="ls")
    x = M + d.textlength(PROJECT, font=f_title) + 56
    size = 46
    while size > 26 and x + d.textlength(cfg["subtitle"], font=font("SemiBold", size)) > W - M:
        size -= 2
    d.text((x, 112), cfg["subtitle"], font=font("SemiBold", size), fill=YELLOW, anchor="ls")

    # row 1
    y = head_h
    x = M + (W - 2 * M - sum(t.width for t in t1) - G * (len(t1) - 1)) // 2
    for p, t, (nw, names, metas) in zip(picks, t1, lab1):
        im.paste(t, (x, y))
        ty = y + h1 + 26
        d.text((x + 2, ty - 10), str(p["n"]), font=f_num, fill=WHITE, anchor="la")
        for i, ln in enumerate(names):
            d.text((x + nw, ty + i * 50), ln, font=f_name, fill=YELLOW, anchor="la")
        my = ty + len(names) * 50 + 8
        for i, ln in enumerate(metas):
            d.text((x + nw, my + i * 38), ln, font=f_meta, fill=MUTED, anchor="la")
        x += t.width + G
    y += h1 + lab1_h

    # lines
    d.line((M, y, W - M, y), fill=(52, 52, 58), width=2)
    ty = y + 30
    for k, vals in lines:
        d.text((M, ty), k, font=f_key, fill=WHITE, anchor="la")
        for i, ln in enumerate(vals):
            d.text((M + key_w, ty + i * 56), ln, font=f_val, fill=YELLOW, anchor="la")
        ty += len(vals) * 56 + 10
    y += lines_h

    # row 2
    if fill:
        d.line((M, y, W - M, y), fill=(52, 52, 58), width=2)
        d.text((M, y + 66), cfg["fill_title"], font=font("SemiBold", 40), fill=WHITE, anchor="ls")
        y += fill_head
        x = M
        for p, t, names in zip(fill, t2, lab2):
            im.paste(t, (x, y))
            ty = y + h2 + 16
            d.text((x + 2, ty), p["code"], font=g_code, fill=WHITE, anchor="la")
            for i, ln in enumerate(names):
                d.text((x + 2, ty + 38 + i * 38), ln, font=g_name, fill=YELLOW, anchor="la")
            d.text((x + 2, ty + 38 + len(names) * 38 + 2), p["type"], font=g_meta, fill=MUTED, anchor="la")
            x += t.width + G
    return im


def main():
    args = sys.argv[1:]
    if not args or "--src" not in args:
        sys.exit("usage: pick_sheets.py ROUND --src DIR [--ext webp]")
    n = args[0]
    src = args[args.index("--src") + 1]
    ext = args[args.index("--ext") + 1] if "--ext" in args else "webp"
    rnd = os.path.join(DRAFTS, f"round-{n}")
    with open(os.path.join(rnd, "picks.json")) as f:
        data = json.load(f)
    out = os.path.join(rnd, "picks")
    os.makedirs(out, exist_ok=True)
    for cfg in data["sets"]:
        im = sheet(cfg, src, ext)
        p = os.path.join(out, cfg["file"])
        im.save(p, quality=92, subsampling=0, optimize=True)
        print(p, f"{im.width}x{im.height}")


if __name__ == "__main__":
    main()
