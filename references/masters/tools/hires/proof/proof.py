"""Proof sheets for Brandon: the front views at high resolution beside the approved pictures, per set.
   python3 proof.py [Sweetheart Bardic Trickster]      (no name: all three)
Reads, when it runs: mw/hires/<CODE>/out/"... front view at rendered resolution - WxH.png" (whatever is there), the approved picture in
wap2/references/approved/, and picks.json beside this script (which places, in pixels of the high-resolution picture; change it and run again).
Writes one JPG per set to mw/hires/proof/out/. Changes nothing else. No picture model is called.
Each cell: the whole weapon small, with two boxes; for each box a pair at 100 % of the high-resolution picture:
left the approved picture enlarged to that size (Pillow Lanczos, the whole picture by 5/3, then cut), right the high-resolution picture.
picks.json, per weapon: "places" (x, y = middle of the cut, "what" = the line under the pair); optional "dir" (folder under mw/hires/ if not
the code), "note" (a line shown in amber), "base" + "base_label" (a picture that is not in approved/ to stand on the left, and its label).
A weapon with no high-resolution picture in out/ gets a plain cell with its note."""
import glob, json, os, sys
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS = None
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
HIRES = '/home/user/workspace/mw/hires/'
APPROVED = '/home/user/workspace/wap2/references/approved/'
PACK = 'Fantasy RPG Weapon Pack 2'
FOOT = ('Same picture at 3600x6400 instead of 2160x3840 (the hand cannon 6400x3600). Finer edges and surface as the picture model rendered them; '
        'no part added. The gain is modest: this is a finer picture, not a pixel-sharp one.')
FD = '/usr/share/fonts/truetype/dejavu/'
def font(size, bold=False): return ImageFont.truetype(FD + ('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'), size)
PAGE, CELL, INK, DIM, WARN = (20, 20, 22), (33, 33, 37), (238, 238, 238), (176, 176, 182), (255, 190, 90)
MARK = [(255, 214, 64), (96, 214, 255)]          # box 1, box 2
CW, PAD, THUMB_W, GAP = 788, 12, 212, 12        # cell width, padding, width of the small whole weapon, gap
HEAD, LAB, CAP = 42, 22, 34                     # header, label above a pair, line under a pair

def fit(d, text, f_size, width, bold=False, least=10):
    """the largest font up to f_size at which text fits width"""
    while f_size > least and d.textlength(text, font=font(f_size, bold)) > width: f_size -= 1
    return font(f_size, bold)
def wrap(d, text, f, width):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= width or not cur: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]

def find_hires(folder):
    g = sorted(glob.glob(HIRES + folder + '/out/*front view at rendered resolution*.png'))
    return g[-1] if g else None
def find_approved(code):
    g = sorted(glob.glob(APPROVED + '*' + code + ' *final picture*.png'))
    return g[-1] if g else None

def cell(w, crop, ch):
    """one weapon's cell, CW x ch"""
    cw_, chh = crop
    im = Image.new('RGB', (CW, ch), CELL); d = ImageDraw.Draw(im)
    head = '%s   %s   %s' % (w['n'], w['code'], w['name'])
    d.text((PAD, 9), head, font=fit(d, head, 22, CW - 2 * PAD, True), fill=INK)
    hp = find_hires(w.get('dir', w['code'])); note = w.get('note')
    top = HEAD
    if hp is None:                                # nothing to show: a plain cell with the line
        for i, ln in enumerate(wrap(d, note or 'no high-resolution picture found', font(18), CW - 2 * PAD)):
            d.text((PAD, top + 20 + i * 26), ln, font=font(18), fill=WARN)
        return im, None
    H = Image.open(hp).convert('RGB'); W_, H_ = H.size
    ap = w.get('base') if w.get('base') and os.path.exists(w['base']) else find_approved(w['code'])   # 'base': a picture that is not in approved/
    U = Image.open(ap).convert('RGB').resize((W_, H_), Image.LANCZOS) if ap else None
    places = w.get('places', [])
    # the whole weapon, small
    tw = THUMB_W if places else min(CW - 2 * PAD, int((ch - HEAD - 80) * W_ / H_))
    th = round(tw * H_ / W_)
    if th > ch - HEAD - 60: th = ch - HEAD - 60; tw = round(th * W_ / H_)
    s = tw / W_; small = H.resize((tw, th), Image.LANCZOS); im.paste(small, (PAD, top + LAB))
    d.text((PAD, top + 3), 'whole weapon, high resolution', font=font(12), fill=DIM)
    y_under = top + LAB + th + 8
    if places:
        for i, ln in enumerate(wrap(d, 'The two boxes show where the details on the right are.', font(12), tw)):
            d.text((PAD, y_under + i * 16), ln, font=font(12), fill=DIM)
        y_under += (i + 1) * 16 + 14
    if note:
        for i, ln in enumerate(wrap(d, note, font(15, True), (tw if places else CW - 2 * PAD))):
            d.text((PAD, y_under + i * 21), ln, font=font(15, True), fill=WARN)
    x0 = PAD + THUMB_W + GAP; boxes = []
    for i, p in enumerate(places[:2]):
        bx = min(max(int(p['x'] - cw_ // 2), 0), W_ - cw_); by = min(max(int(p['y'] - chh // 2), 0), H_ - chh)
        boxes.append((bx, by)); col = MARK[i]
        # box on the small picture (never thinner than can be seen)
        r = [PAD + bx * s, top + LAB + by * s, PAD + (bx + cw_) * s, top + LAB + (by + chh) * s]
        d.rectangle(r, outline=(0, 0, 0), width=4); d.rectangle(r, outline=col, width=2)
        d.text((r[2] + 4 if r[2] + 16 < PAD + tw else r[0] - 13, r[1] - 2), str(i + 1), font=font(14, True), fill=col, stroke_width=2, stroke_fill=(0, 0, 0))
        y = top + i * (LAB + chh + CAP + 8)
        la = w.get('base_label', 'approved picture, enlarged to this size'); lb = 'high resolution'
        d.text((x0, y + 3), la, font=fit(d, la, 13, cw_), fill=DIM); d.text((x0 + cw_ + 6, y + 3), lb, font=font(13, True), fill=INK)
        if U is not None: im.paste(U.crop((bx, by, bx + cw_, by + chh)), (x0, y + LAB))
        else:
            d.rectangle([x0, y + LAB, x0 + cw_ - 1, y + LAB + chh - 1], fill=(48, 48, 52))
            d.text((x0 + 10, y + LAB + 10), 'no approved picture', font=font(13), fill=DIM)
        im.paste(H.crop((bx, by, bx + cw_, by + chh)), (x0 + cw_ + 6, y + LAB))
        d.rectangle([x0 - 2, y + LAB - 2, x0 + 2 * cw_ + 7, y + LAB + chh + 1], outline=col, width=2)
        cap = '%d   %s' % (i + 1, p['what'])
        d.text((x0, y + LAB + chh + 8), cap, font=fit(d, cap, 15, 2 * cw_ + 6), fill=col)
    return im, {'code': w['code'], 'hires': os.path.basename(hp), 'size': [W_, H_], 'approved': os.path.basename(ap) if ap else None, 'boxes': boxes}

def sheet(name, weapons, crop):
    ch = HEAD + 2 * (LAB + crop[1] + CAP + 8) + 4
    cols = 3; rows = (len(weapons) + cols - 1) // cols
    TITLE, FOOTH, M = 78, 44, 8
    W = cols * CW + (cols + 1) * M; Hh = TITLE + rows * (ch + M) + FOOTH
    out = Image.new('RGB', (W, Hh), PAGE); d = ImageDraw.Draw(out)
    t = '%s - %s: front views at high resolution beside the approved pictures, details at full size' % (PACK, name)
    d.text((M + 4, 10), t, font=fit(d, t, 26, W - 2 * M - 8, True), fill=INK)
    t2 = 'Every detail is shown at 100 % of the high-resolution picture. Left of each pair: the approved picture, enlarged to this size. Right: high resolution.'
    d.text((M + 4, 46), t2, font=fit(d, t2, 17, W - 2 * M - 8), fill=DIM)
    log = []
    for k, w in enumerate(weapons):
        c, rec = cell(w, crop, ch); out.paste(c, (M + (k % cols) * (CW + M), TITLE + (k // cols) * (ch + M)))
        log.append(rec or {'code': w['code'], 'hires': None})
    d.text((M + 4, Hh - FOOTH + 9), FOOT, font=fit(d, FOOT, 17, W - 2 * M - 8), fill=INK)
    os.makedirs(HERE + 'out', exist_ok=True)
    for old in glob.glob(HERE + 'out/%s - %s front views at high resolution beside the approved pictures, full-size details - *.jpg' % (PACK, name)): os.remove(old)
    p = HERE + 'out/%s - %s front views at high resolution beside the approved pictures, full-size details - %dx%d.jpg' % (PACK, name, W, Hh)
    out.save(p, quality=93, subsampling=0)
    print(p); [print('  ', json.dumps(r)) for r in log]
    return p

if __name__ == '__main__':
    cfg = json.load(open(HERE + 'picks.json')); want = sys.argv[1:] or list(cfg['sets'])
    for name in want: sheet(name, cfg['sets'][name], tuple(cfg['crop']))
