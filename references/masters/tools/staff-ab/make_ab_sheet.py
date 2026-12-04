"""B1 BD195 Eclipse staff: version A and version B side by side, whole and enlarged, every mark named.

    python3 /home/user/workspace/mw/BD195/ab/make_ab_sheet.py "<stamp, read from the clock>"

Nothing is generated here: both pictures are the existing final pictures, cut and enlarged in code (Lanczos).
The numbers on the sheet are measured in this script from the two pictures.
"""
import sys, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont

D = '/home/user/workspace/mw/BD195/'
PA = D + 'Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff final picture - 2160x3840.png'
PB = D + 'Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff final picture with invented marks - 2160x3840.png'
OUT = D + 'ab/'
P = 'Fantasy RPG Weapon Pack 2'
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', int(n))
FB = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(n))
BG = (18, 18, 20); BAND = (34, 34, 38); INK = (236, 234, 228); DIM = (170, 168, 162); GOLD = (232, 190, 96); AMBER = (240, 170, 60)

stamp = sys.argv[1]
A = Image.open(PA).convert('RGB'); B = Image.open(PB).convert('RGB')
a = np.asarray(A).astype(int); b = np.asarray(B).astype(int)
diff = np.abs(a - b).sum(2) > 0
ys, xs = np.nonzero(diff)
box = (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))       # the only place the two pictures differ
npx = int(diff.sum()); total = A.size[0] * A.size[1]
alpha = np.asarray(Image.open(D + 'final_alpha.png').convert('L'))
my, mx = np.nonzero(alpha > 8)
sb = (int(mx.min()), int(my.min()), int(mx.max()), int(my.max()))        # the staff's own box

def mark_rows(arr):
    """Rows of the four marks: bright inlay pixels inside the differing strip, grouped by the four known positions."""
    strip = arr[box[1]:box[3] + 1, box[0]:box[2] + 1]
    rows = np.nonzero((strip.sum(2) > 480).any(1))[0] + box[1]
    return rows
ra = mark_rows(a)
# the four positions, from version A (one unbroken shape each)
groups = []; s = p = ra[0]
for r in ra[1:]:
    if r - p > 12: groups.append((int(s), int(p))); s = r
    p = r
groups.append((int(s), int(p)))
assert len(groups) == 4, groups

NAMES = {
    'A': ['like the fehu rune', 'the othala rune', 'a short bar', 'like the uruz rune'],
    'B': ['a sun over a wave', 'a crescent moon', 'sound spreading from a dot', 'an eclipse ring, a dot above and below'],
}
NOTE2 = {'A': ["in the ADL's hate symbols", 'database; see the note below'], 'B': []}
HEADS = {'A': ('A', 'the marks as in your picked close-up'), 'B': ('B', 'invented marks')}

M = 44
WH_H = 1600                                   # height of the whole-staff panels
cw = (sb[0] - 46, sb[1] - 46, sb[2] + 46, sb[3] + 46)                     # whole-staff crop
ws = WH_H / (cw[3] - cw[1]); WH_W = round((cw[2] - cw[0]) * ws)
zc = (box[0] - 40, box[1] - 26, box[2] + 41, box[3] + 27)                  # enlarged crop: the shaft with a little ground
zs = WH_H / (zc[3] - zc[1]); Z_W = round((zc[2] - zc[0]) * zs)
LAB_W = 470; GAP = 26; COL_GAP = 64
COL_W = WH_W + GAP + Z_W + 18 + LAB_W
W = M * 2 + COL_W * 2 + COL_GAP
TOP = 150; HEAD_H = 64; PY = TOP + HEAD_H + 14
FOOT_Y = PY + WH_H + 26

foot = [
    ('A', "keeps the four marks exactly as they are in your picked round 5 close-up. They read as real runes. The second is the othala rune, which the ADL lists in its hate symbols database "
          "while noting that such symbols must be judged in context (adl.org/resources/hate-symbol/othala-rune)."),
    ('B', "is the same picture with only that strip of the shaft redrawn: %s of %s pixels differ, all inside the box (MEASURED). Same four places, same size, same inlay colour. "
          "No letters or runes. In doubt: the third mark can read like today's signal icon turned upside down." % (format(npx, ','), format(total, ','))),
    ('', "The Building chat would take B, because nothing on it reads as a real rune. Until you pick, the staff is not approved. The side view and the build files were made ahead of your pick from B; the band is the only thing that changes."),
]

def wrap(d, text, font, maxw):
    out, line = [], ''
    for w in text.split():
        t = (line + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: line = t
        else: out.append(line); line = w
    if line: out.append(line)
    return out

tmp = ImageDraw.Draw(Image.new('RGB', (10, 10)))
ff = F(27); FL = 38
flines = []
for k, t in foot:
    ind = 44 if k else 0
    for j, l in enumerate(wrap(tmp, t, ff, W - 2 * M - ind)): flines.append((k if j == 0 else None, ind, l))
    flines.append(('gap', 0, ''))
H = FOOT_Y + sum(14 if k == 'gap' else FL for k, _, _ in flines) + 20

img = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(img)
d.text((M, 24), f'{P}  ·  B1 BD195 Eclipse staff  ·  shaft version A or B', font=FB(44), fill=INK)
d.text((W - M - d.textlength(stamp, font=F(25)), 38), stamp, font=F(25), fill=DIM)
d.text((M, 88), 'One staff, two versions. They are the same picture except for the four small marks inlaid on the upper shaft (boxed in gold, enlarged beside each staff). '
                'Pick A or B.', font=F(28), fill=DIM)

for n, (v, im) in enumerate((('A', A), ('B', B))):
    x0 = M + n * (COL_W + COL_GAP)
    d.rectangle([x0, TOP, x0 + COL_W, TOP + HEAD_H - 8], fill=BAND)
    big, small = HEADS[v]
    d.text((x0 + 16, TOP + 4), big, font=FB(42), fill=GOLD)
    d.text((x0 + 16 + d.textlength(big, font=FB(42)) + 22, TOP + 13), small, font=F(30), fill=INK)
    # whole staff
    whole = im.crop(cw).resize((WH_W, WH_H), Image.LANCZOS)
    img.paste(whole, (x0, PY))
    bx = [x0 + (box[0] - cw[0]) * ws, PY + (box[1] - cw[1]) * ws, x0 + (box[2] + 1 - cw[0]) * ws, PY + (box[3] + 1 - cw[1]) * ws]
    pad = 7
    d.rectangle([bx[0] - pad, bx[1] - pad, bx[2] + pad, bx[3] + pad], outline=GOLD, width=4)
    cap = 'the whole staff, version ' + v
    d.rectangle([x0, PY + WH_H - 52, x0 + d.textlength(cap, font=F(26)) + 28, PY + WH_H], fill=(18, 18, 20))
    d.text((x0 + 14, PY + WH_H - 44), cap, font=F(26), fill=(236, 234, 228))
    # enlarged band
    zx = x0 + WH_W + GAP
    zoom = im.crop(zc).resize((Z_W, WH_H), Image.LANCZOS)
    img.paste(zoom, (zx, PY))
    d.rectangle([zx, PY, zx + Z_W - 1, PY + WH_H - 1], outline=GOLD, width=4)
    # leader lines from the box on the whole staff to the enlarged view
    d.line([bx[2] + pad, bx[1] - pad, zx, PY], fill=GOLD, width=2)
    d.line([bx[2] + pad, bx[3] + pad, zx, PY + WH_H - 1], fill=GOLD, width=2)
    # the four marks, named
    lx = zx + Z_W + 18
    for k, (g0, g1) in enumerate(groups):
        cy = PY + ((g0 + g1) / 2 - zc[1]) * zs
        d.line([zx + Z_W, cy, lx + 6, cy], fill=GOLD, width=3)
        d.ellipse([lx + 6, cy - 27, lx + 60, cy + 27], fill=GOLD)
        num = str(k + 1); tw = d.textlength(num, font=FB(34))
        d.text((lx + 33 - tw / 2, cy - 21), num, font=FB(34), fill=(20, 20, 22))
        name = NAMES[v][k]
        lines = wrap(d, name, FB(30), LAB_W - 78)
        extra = NOTE2[v] if (v == 'A' and k == 1) else []
        hh = len(lines) * 38 + len(extra) * 32
        ty = cy - hh / 2
        for j, l in enumerate(lines): d.text((lx + 74, ty + j * 38), l, font=FB(30), fill=INK)
        for j, l in enumerate(extra): d.text((lx + 74, ty + len(lines) * 38 + 2 + j * 32), l, font=F(24), fill=AMBER)
    d.text((lx + 8, PY + 6), 'the boxed part, %.1f times larger' % (zs / ws), font=F(24), fill=DIM)
    d.text((lx + 8, PY + 38), 'than in the whole staff beside it', font=F(24), fill=DIM)

y = FOOT_Y
for k, ind, l in flines:
    if k == 'gap': y += 14; continue
    if k: d.text((M, y - 3), k, font=FB(30), fill=GOLD)
    d.text((M + ind, y), l, font=ff, fill=INK if ind or not k else INK)
    y += FL

name = f'{P} - B1 BD195 Eclipse staff shaft version A and version B - {W}x{H}.jpg'
img.save(OUT + name, quality=93, subsampling=0)
json.dump(dict(file=name, size=[W, H], stamp=stamp, differing_box=box, differing_px=npx, picture_px=total, staff_box=sb, mark_rows=groups,
               whole_scale=round(ws, 4), zoom_scale=round(zs, 4), names=NAMES), open(OUT + 'sheet.json', 'w'), indent=1)
print(name, 'whole', WH_W, 'zoom', Z_W, 'scale', round(ws, 3), round(zs, 3), 'groups', groups)
