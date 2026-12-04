"""Bardic backgrounds, round 2: BDBG4 as picked beside the two stronger auroras, with the floor strips and the drift.

    python3 /home/user/workspace/mw/bdbg2/make_sheet.py "<stamp, read from the clock>"

Needs raw/BDBG4A.png, raw/BDBG4B.png and drift.json (drift.py). Writes out/: the sheet, two JPEG copies, sheet.json.
"""
import sys, os, json, glob
from PIL import Image, ImageDraw, ImageFont

HERE = '/home/user/workspace/mw/bdbg2'
P = 'Fantasy RPG Weapon Pack 2'
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', int(n))
FB = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(n))
BG = (18, 18, 20); BAND = (34, 34, 38); INK = (236, 234, 228); DIM = (170, 168, 162); GOLD = (232, 190, 96); AMBER = (240, 170, 60)
PW = 1260; PH = round(PW * 1536 / 2752); M = 36
CAP_H = 12 + 46 + 34 + 16; FOOT_LINE = 32

PICS = [
    ('BDBG4', '/home/user/workspace/mw/bdbg/raw/BDBG4.png', 'As you picked it',
     'Five ribbons with small notes cross a starry sky. A faint aurora hangs on the right.'),
    ('BDBG4A', HERE + '/raw/BDBG4A.png', 'Smaller step',
     'Two tall green and teal curtains with blue-violet tops hang across the sky.'),
    ('BDBG4B', HERE + '/raw/BDBG4B.png', 'Larger step',
     'Rayed emerald, teal and violet curtains fill the sky, with a burst of rays high in the middle.'),
]
D = json.load(open(HERE + '/drift.json'))
W6 = ['BD195', 'BD191', 'BD197', 'BD201', 'BD77', 'BD140']
shifts = sorted({tuple(D[v][c]['shift_px']) for v in D for c in W6})
lo = min(D[v][c]['mean_diff'] for v in D for c in W6); hi = max(D[v][c]['mean_diff'] for v in D for c in W6)
fl = {'BDBG4': D['BDBG4A']['_floor_mean_rgb_BDBG4'], 'BDBG4A': D['BDBG4A']['_floor_mean_rgb_BDBG4A'], 'BDBG4B': D['BDBG4B']['_floor_mean_rgb_BDBG4B']}
rgb = lambda c: ', '.join(str(round(v)) for v in fl[c])
assert shifts == [(0, 0)], shifts
MEASURED = [
    'MEASURED by code against BDBG4 as picked',
    'No weapon moved: 0 px in both, all six.',
    'Sky outside the weapons, mean colour change of 255: %d in A, %d in B. B is the larger change.' % (round(D['BDBG4A']['_sky_mean_diff']), round(D['BDBG4B']['_sky_mean_diff'])),
    'Floor, mean red, green, blue of 255: %s as picked; %s in A; %s in B.' % (rgb('BDBG4'), rgb('BDBG4A'), rgb('BDBG4B')),
    'Inside the weapons, mean colour change %d to %d of 255 in both: the stand-in weapons were redrawn in light and fine detail.' % (round(lo), round(hi)),
]
BY_EYE = [
    'BY EYE at full size',
    'A reads partly as hanging cloth: smooth sheets with bright folded hems near the floor and one hard straight edge at the upper right.',
    'B reads as northern lights: fine upright rays with soft edges.',
    'The seven notes (one a beamed pair) and the treble clef are in the same places in both; none added, none lost. '
    'The floor still mirrors ribbons and weapons in both, and now the aurora too.',
]
NAMED = ("Named: all three carry the seven music notes and the treble clef that were asked for in round 1. The bell's band of small raised notes belongs to the approved bell; it is redrawn a little differently in each. "
         "The staff's shaft marks are redrawn stand-ins about 20 px tall: in BDBG4 the third reads like a small letter E; in A and B they are a ring over a bar, a crescent, a ring over a bar and a plain oval "
         "that can read as a zero or the letter O. The small dark spiked shape on the bottom edge under the bell is the floor reflection of the flail's spiked ball, in all three. Nothing else reads as writing.")
STAND_IN = ('The weapons in these pictures are stand-ins redrawn by the picture model from the approved pictures, not the designs. In the film the built models stand here.')


def wrap(d, text, font, maxw):
    out, line = [], ''
    for w in text.split():
        t = (line + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: line = t
        else: out.append(line); line = w
    if line: out.append(line)
    return out


def main():
    stamp = sys.argv[1]
    out = HERE + '/out'; os.makedirs(out, exist_ok=True)
    for f in glob.glob(out + '/*.jpg'): os.remove(f)
    full = {}; small = {}
    for code, path, use, cap in PICS:
        im = Image.open(path).convert('RGB'); assert im.size == (2752, 1536), (code, im.size)
        full[code] = im; small[code] = im.resize((PW, PH), Image.LANCZOS)
    for code, lab in (('BDBG4A', 'smaller step'), ('BDBG4B', 'larger step')):
        full[code].save(f'{out}/{P} - Bardic backgrounds round 2 {code} Aurora of song {lab} - 2752x1536.jpg', quality=90, subsampling=0)
    W = 2 * PW + 3 * M
    probe = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    title = f'{P}  ·  Bardic backgrounds, round 2  ·  Aurora of song'
    assert probe.textlength(title, font=FB(40)) + 40 < W - 2 * M - probe.textlength(stamp, font=F(25)), 'title runs into the stamp'
    sub = wrap(probe, 'You picked BDBG4 behind the whole Bardic set and asked for a cooler-looking aurora, with the floor reflections kept. '
                      'Two strengths of that one change, each made in one take from BDBG4. Pick BDBG4, BDBG4A or BDBG4B.', F(28), W - 2 * M)
    TITLE_H = 82 + len(sub) * 38 + 18
    foot = wrap(probe, NAMED, F(23), W - 2 * M) + wrap(probe, STAND_IN, F(23), W - 2 * M)
    FOOT_H = 20 + len(foot) * FOOT_LINE + 16
    SH = round(296 * PW / 2752)
    box = []                                   # the fourth cell's text, laid out first so the row can grow to hold it
    for block in (MEASURED, BY_EYE):
        for j, t in enumerate(block):
            font = FB(25) if j == 0 else F(25)
            for line in wrap(probe, t, font, PW): box.append((line, font, GOLD if j == 0 else INK, 33))
            box.append((None, None, None, 5 if j else 3))
        box.append((None, None, None, 10))
    cell4 = 46 + 3 * (SH + 10) + 8 + sum(b[3] for b in box)
    ROW2 = max(PH + CAP_H, cell4)
    H = TITLE_H + (PH + CAP_H) + ROW2 + FOOT_H
    assert H <= 2100, H
    s = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(s)
    d.text((M, 23), title, font=FB(40), fill=INK)
    d.text((W - M - d.textlength(stamp, font=F(25)), 34), stamp, font=F(25), fill=DIM)
    for j, line in enumerate(sub): d.text((M, 82 + j * 38), line, font=F(28), fill=DIM)
    cells = [(M, TITLE_H), (M + PW + M, TITLE_H), (M, TITLE_H + PH + CAP_H)]
    for (x, y), (code, path, use, cap) in zip(cells, PICS):
        s.paste(small[code], (x, y))
        ty = y + PH + 12
        d.text((x, ty), code, font=FB(36), fill=INK)
        d.text((x + d.textlength(code, font=FB(36)) + 18, ty + 8), use, font=F(27), fill=GOLD)
        lines = wrap(d, cap, F(26), PW); assert len(lines) == 1, (code, lines)
        d.text((x, ty + 48), lines[0], font=F(26), fill=INK)
    # fourth cell: the floor of each picture, then what was measured and what was seen
    x = M + PW + M; y = TITLE_H + PH + CAP_H
    d.text((x, y), 'THE FLOOR OF EACH PICTURE', font=FB(30), fill=GOLD)
    d.text((x + d.textlength('THE FLOOR OF EACH PICTURE', font=FB(30)) + 16, y + 5), 'the bottom strip, full width, same size', font=F(25), fill=DIM)
    y += 46
    for code, path, use, cap in PICS:
        strip = full[code].crop((0, 1240, 2752, 1536)).resize((PW, SH), Image.LANCZOS)
        s.paste(strip, (x, y))
        lab = code + ('  as picked' if code == 'BDBG4' else '')
        tw = d.textlength(lab, font=FB(24))
        d.rectangle([x, y, x + tw + 20, y + 34], fill=(18, 18, 20))
        d.text((x + 10, y + 3), lab, font=FB(24), fill=INK)
        y += SH + 10
    y += 8
    for line, font, col, adv in box:
        if line: d.text((x, y), line, font=font, fill=col)
        y += adv
    fy = TITLE_H + (PH + CAP_H) + ROW2 + 14
    for j, line in enumerate(foot): d.text((M, fy + j * FOOT_LINE), line, font=F(23), fill=DIM)
    name = f'{P} - Bardic backgrounds round 2 BDBG4 Aurora of song as picked and two stronger auroras - {W}x{H}.jpg'
    s.save(f'{out}/{name}', quality=90, subsampling=0)
    json.dump({'stamp': stamp, 'sheet': name, 'pictures': [dict(code=c, use=u, caption=k) for c, _, u, k in PICS], 'measured': MEASURED, 'by_eye': BY_EYE, 'named': NAMED, 'stand_in': STAND_IN},
              open(out + '/sheet.json', 'w'), indent=1, ensure_ascii=False)
    print(name, os.path.getsize(f'{out}/{name}') // 1024, 'KB')


if __name__ == '__main__':
    main()
