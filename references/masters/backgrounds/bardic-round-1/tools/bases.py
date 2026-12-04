"""Bardic backgrounds, round 1: the starting pictures the picture model is given.

    python3 /home/user/workspace/mw/bdbg/bases.py

Made in code only, from the approved final pictures (wap2/references/approved/) and their cut-out alphas
(mw/<CODE>/final_alpha.png); the Eclipse staff, not approved yet, is taken from the picture named in
mw/views/fronts_not_approved.json (shaft marks B). Writes mw/bdbg/base/:
  lineup.png          the six Bardic weapons in slot order B1 to B6 on a plain dark stage, 2752x1536
  one_<CODE>.png      one weapon alone on the same stage, 2752x1536
Nothing here is redrawn: every weapon is the approved picture, cut out, scaled and set on the stage.
"""
import glob, json, os, re
import numpy as np
from PIL import Image, ImageFilter

MW = '/home/user/workspace/mw/'
APPROVED = '/home/user/workspace/wap2/references/approved/'
OUT = MW + 'bdbg/base/'
W, HT = 2752, 1536
FLOOR = 1300                      # the line the weapons stand on
ROW_H = 838                       # height of every upright weapon in the line-up
ORDER = ['BD195', 'BD191', 'BD197', 'BD201', 'BD77', 'BD140']     # slots B1 to B6, left to right


def picture(code):
    f = sorted(glob.glob(APPROVED + '* %s *final picture*.png' % code))
    if f: return min(f, key=len)
    return json.load(open(MW + 'views/fronts_not_approved.json'))[code]['picture']


def cutout(code):
    rgb = np.asarray(Image.open(picture(code)).convert('RGB')).astype(np.float32)
    al = np.asarray(Image.open(MW + code + '/final_alpha.png').convert('L')).astype(np.float32) / 255.0
    assert al.shape == rgb.shape[:2], (code, al.shape, rgb.shape)
    g = np.array((110, 110, 112), np.float32)
    a3 = al[..., None]
    fg = np.where(a3 > 0.02, (rgb - g * (1 - a3)) / np.maximum(a3, 0.02), rgb)      # take the grey ground out of the soft edge
    fg = np.clip(fg, 0, 255)
    ys = np.where(al.max(1) > 0.5)[0]; xs = np.where(al.max(0) > 0.5)[0]
    y0, y1, x0, x1 = ys[0] - 6, ys[-1] + 7, xs[0] - 6, xs[-1] + 7
    y0, x0 = max(0, y0), max(0, x0)
    rgba = np.dstack([fg, al * 255.0]).astype(np.uint8)[y0:y1, x0:x1]
    return Image.fromarray(rgba, 'RGBA')


def stage(FLOOR=FLOOR):
    """plain dark stage: near-black wall, a soft horizon, a slightly glossy floor"""
    y = np.arange(HT, dtype=np.float32)[:, None]
    x = np.arange(W, dtype=np.float32)[None, :]
    horizon = FLOOR - 70
    wall = 15 + 13 * np.exp(-((y - horizon) / 330.0) ** 2) * np.exp(-((x - W / 2) / 1500.0) ** 2)
    floor = 9 + 15 * np.exp(-((y - horizon) / 150.0) ** 2) * np.exp(-((x - W / 2) / 1300.0) ** 2)
    v = np.where(y < horizon, wall, floor)
    a = np.dstack([v, v, v * 1.07])
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGB')


def place(img, cut, cx, bottom, FLOOR=FLOOR):
    """set a cut-out with its bottom on the given line, and its mirror image fading into the floor"""
    x = int(round(cx - cut.width / 2)); y = int(round(bottom - cut.height))
    ref = cut.transpose(Image.FLIP_TOP_BOTTOM)
    a = np.asarray(ref).astype(np.float32)
    fade = np.clip(1 - np.arange(a.shape[0], dtype=np.float32) / 300.0, 0, 1)[:, None] * 0.30
    a[..., 3] *= fade
    ref = Image.fromarray(a.astype(np.uint8), 'RGBA').filter(ImageFilter.GaussianBlur(2.2))
    img.paste(ref, (x, int(round(2 * FLOOR - bottom + 4))), ref)
    img.paste(cut, (x, y), cut)
    return (x, y, x + cut.width, y + cut.height)


def main():
    os.makedirs(OUT, exist_ok=True)
    cuts = {c: cutout(c) for c in ORDER}
    # ---- the line-up
    sized = {}
    for c in ORDER:
        im = cuts[c]
        if im.width > im.height: s = (ROW_H * 0.60) / im.width          # the hand cannon lies level and is smaller
        else: s = ROW_H / im.height
        sized[c] = im.resize((int(round(im.width * s)), int(round(im.height * s))), Image.LANCZOS)
    used = sum(sized[c].width for c in ORDER)
    gap = (W - 2 * 84 - used) / (len(ORDER) - 1)
    img = stage(); x = 84.0; boxes = {}
    for c in ORDER:
        im = sized[c]
        bottom = FLOOR if im.height > im.width else FLOOR - ROW_H * 0.36
        boxes[c] = place(img, im, x + im.width / 2, bottom)
        x += im.width + gap
    img.save(OUT + 'lineup.png')
    json.dump(dict(size=[W, HT], floor=FLOOR, row_h=ROW_H, gap=round(gap, 1), order=ORDER, boxes=boxes,
                   pictures={c: os.path.basename(picture(c)) for c in ORDER}), open(OUT + 'lineup.json', 'w'), indent=1)
    print('lineup', img.size, 'gap %.1f' % gap, boxes)
    # ---- one weapon alone
    for c in ORDER:
        im = cuts[c]
        if im.width > im.height: s = 1500 / im.width; bottom = 1010
        else: s = 1130 / im.height; bottom = 1352
        im = im.resize((int(round(im.width * s)), int(round(im.height * s))), Image.LANCZOS)
        one = stage(1352)
        b = place(one, im, W / 2, bottom, 1352)
        one.save(OUT + 'one_%s.png' % c)
        print('one', c, b)


main()
