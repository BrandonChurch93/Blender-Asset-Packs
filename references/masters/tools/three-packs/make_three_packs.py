"""One sheet for Brandon: the three sets side by side with the approved weapons of each.

    python3 /home/user/workspace/mw/packs3/make_three_packs.py "December 4, 2026, 10:45 AM Mountain Time" [notes.json]

Reads (never writes): wap2/references/approved/ (the approved final pictures). All 18 are approved since
December 4, 2026, 1:42 PM Mountain Time (B1 BD195 Eclipse staff with shaft version B). A weapon that is not in
approved/ would be read from mw/views/fronts_not_approved.json and framed as not approved, as the staff was before.
Writes only mw/packs3/out/.
Every weapon is cut to its own box on the flat ground (110,110,112) and scaled to the same height; the hand
cannon lies on its side and is scaled by width instead. Nothing is redrawn.
"""
import sys, os, glob, json, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont

APPROVED = '/home/user/workspace/wap2/references/approved/'
NOTAP = '/home/user/workspace/mw/views/fronts_not_approved.json'
OUT = '/home/user/workspace/mw/packs3/out/'
G = (110, 110, 112)
DARK = (22, 22, 24); BAND = (34, 34, 37); WHITE = (242, 242, 242); SOFT = (196, 196, 198); AMBER = (255, 200, 90)
DIV = (40, 40, 42); INK = (20, 20, 22)
H = 671            # picture height of every upright weapon (684 until the row with the main weapon that is not approved needed a second badge line)
CANNON_W = 1.02    # the lying hand cannon: its width as a share of H
GAP = 58; PAD = 44; MARGIN = 14
TITLE_H = 104; HEAD_H = 232; CAP_H = 150; ROW_GAP = 22; FOOT_H = 62
BADGE2 = 38        # added under a row in which one weapon carries two badges (main weapon and not approved)
SPARE = 19         # with every weapon approved no row needs BADGE2; its 38 rows are split under the two rows, so the sheet keeps its size (and its file name)

SETS = [
    dict(name='SWEETHEART', sub='6 of 6 approved',
         rows=[[('S1', 'SW184'), ('S2', 'SW190'), ('S4', 'SW127')], [('S3', 'SW218'), ('S6', 'SW187'), ('S7', 'SW216')]],
         main='SW184'),
    dict(name='BARDIC', sub='6 of 6 approved',
         rows=[[('B1', 'BD195'), ('B2', 'BD191'), ('B3', 'BD197')], [('B4', 'BD201'), ('B5', 'BD77'), ('B6', 'BD140')]],
         main='BD195'),
    dict(name='TRICKSTER', sub='6 of 6 approved',
         rows=[[('T1', 'TR251'), ('T2', 'TR287'), ('T3', 'TR284')], [('T4', 'TR157'), ('T5', 'TR94'), ('T6', 'TR54')]],
         main='TR251'),
]
DEFAULT_NOTES = {
    'SWEETHEART': ['Main weapon: S1 SW184 Archangel scythe', 'Set reveal background: SW207, shooting stars', 'Main weapon background: SWFX41, halo, column of light and feathers'],
    'BARDIC': ['Main weapon: B1 BD195 Eclipse staff, approved with shaft version B', 'Set reveal background: BDBG4B Aurora of song, the larger aurora', 'Main weapon background: BDBG15, the eclipse'],
    'TRICKSTER': ['Main weapon: T1 TR251 Harvest moon sabre', 'Set reveal background: TR274, violet smoke, gold stars and moons, five spotlights', 'Main weapon background: TRFX74 top right panel (four lights), not confirmed yet'],
}
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', int(n))
FB = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(n))


def front(code):
    f = sorted(glob.glob(APPROVED + '* %s *final picture*.png' % code))
    if f:
        a = [x for x in f if 'recut blade A' in x]
        p = a[0] if a else min(f, key=len)
        return p, re.search(r' %s (.+?) final picture' % code, os.path.basename(p)).group(1), True
    lst = json.load(open(NOTAP))
    p = lst[code]['picture']
    return p, re.search(r' %s (.+?) final picture' % code, os.path.basename(p)).group(1), False


def cut(path):
    a = np.asarray(Image.open(path).convert('RGB'))
    m = np.abs(a.astype(np.int16) - np.array(G, np.int16)).max(2) > 12
    r = np.where(m.any(1))[0]; c = np.where(m.any(0))[0]
    y0, y1, x0, x1 = max(0, r[0] - MARGIN * 4), min(a.shape[0], r[-1] + 1 + MARGIN * 4), max(0, c[0] - MARGIN * 4), min(a.shape[1], c[-1] + 1 + MARGIN * 4)
    return Image.fromarray(a[y0:y1, x0:x1])


def wrap(d, text, font, maxw):
    words = text.split(); lines = []; cur = ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines


def pill(d, cx, y, text, font, fill, ink):
    w = d.textlength(text, font=font); h = font.size + 12
    d.rounded_rectangle([cx - w / 2 - 14, y, cx + w / 2 + 14, y + h], radius=h // 2, fill=fill)
    d.text((cx, y + h / 2), text, font=font, fill=ink, anchor='mm')
    return h


def main():
    stamp = sys.argv[1]
    notes = dict(DEFAULT_NOTES)
    if len(sys.argv) > 2: notes.update(json.load(open(sys.argv[2])))
    cols = []
    for s in SETS:
        rows = []
        for row in s['rows']:
            items = []
            for slot, code in row:
                p, name, ok = front(code)
                im = cut(p)
                if im.width > im.height:                     # the lying hand cannon
                    w = int(round(H * CANNON_W)); h = int(round(im.height * w / im.width))
                else:
                    h = H; w = int(round(im.width * h / im.height))
                items.append(dict(slot=slot, code=code, name=name, ok=ok, im=im.resize((w, h), Image.LANCZOS), src=os.path.basename(p)))
            rows.append(items)
        width = max(sum(i['im'].width for i in r) + GAP * (len(r) - 1) for r in rows) + 2 * PAD
        cols.append(dict(s=s, rows=rows, w=width))
    W = sum(c['w'] for c in cols) + 2 * (len(cols) - 1)
    caps = [CAP_H + (BADGE2 if any((not i['ok']) and i['code'] == c['s']['main'] for c in cols for i in c['rows'][r]) else 0) for r in range(2)]
    n_ok = sum(i['ok'] for c in cols for r in c['rows'] for i in r); n_all = sum(len(r) for c in cols for r in c['rows'])
    if n_ok == n_all: caps = [c + SPARE for c in caps]
    HT = TITLE_H + HEAD_H + 2 * H + sum(caps) + ROW_GAP + FOOT_H
    assert HT <= 2100, HT
    sheet = Image.new('RGB', (W, HT), G); d = ImageDraw.Draw(sheet)
    d.rectangle([0, 0, W, TITLE_H], fill=DARK)
    d.text((PAD, TITLE_H / 2), 'Fantasy RPG Weapon Pack 2', font=FB(48), fill=WHITE, anchor='lm')
    tw = d.textlength('Fantasy RPG Weapon Pack 2', font=FB(48))
    d.text((PAD + tw + 28, TITLE_H / 2 + 3), 'approved weapons, all three sets', font=F(38), fill=SOFT, anchor='lm')
    d.text((W - PAD, TITLE_H / 2 + 3), '%d of %d approved   ·   ' % (n_ok, n_all) + stamp, font=F(32), fill=SOFT, anchor='rm')
    x = 0
    for k, c in enumerate(cols):
        s = c['s']
        d.rectangle([x, TITLE_H, x + c['w'], TITLE_H + HEAD_H], fill=BAND)
        d.text((x + PAD, TITLE_H + 20), s['name'], font=FB(54), fill=WHITE)
        nw = d.textlength(s['name'], font=FB(54))
        f = F(30)
        while d.textlength(s['sub'], font=f) > c['w'] - 2 * PAD - nw - 26 and f.size > 18: f = F(f.size - 1)
        d.text((x + PAD + nw + 26, TITLE_H + 20 + 36), s['sub'], font=f, fill=(AMBER if 'waits' in s['sub'] else SOFT), anchor='lm')
        yy = TITLE_H + 98
        for line in notes[s['name']]:
            f = F(28)
            while d.textlength(line, font=f) > c['w'] - 2 * PAD and f.size > 17: f = F(f.size - 1)
            d.text((x + PAD, yy), line, font=f, fill=(AMBER if 'not ' in line else SOFT)); yy += 41
        y = TITLE_H + HEAD_H
        for rn, r in enumerate(c['rows']):
            used = sum(i['im'].width for i in r)
            gap = (c['w'] - 2 * PAD - used) / (len(r) - 1)
            cx0 = x + PAD
            for i in r:
                im = i['im']
                top = y + 16 + (H - im.height) // 2
                sheet.paste(im, (int(cx0), top))
                cellw = im.width + gap - 18
                cx = cx0 + im.width / 2
                cx = min(max(cx, x + 12 + cellw / 2), x + c['w'] - 12 - cellw / 2) if cellw < c['w'] else cx
                ty = y + 16 + H + 8
                head = '%s  %s' % (i['slot'], i['code'])
                d.text((cx, ty), head, font=FB(36), fill=WHITE, anchor='ma'); ty += 45
                for ln in wrap(d, i['name'], F(28), cellw)[:2]:
                    d.text((cx, ty), ln, font=F(28), fill=SOFT, anchor='ma'); ty += 33
                if i['code'] == s['main']:
                    ty += pill(d, cx, ty + 5, 'MAIN WEAPON', FB(21), AMBER, INK) + 7
                if not i['ok']:
                    d.rounded_rectangle([cx0 - 22, y + 8, cx0 + im.width + 22, y + 16 + H + caps[rn] - 6], radius=12, outline=AMBER, width=3)
                    pill(d, cx, ty + 5, 'NOT APPROVED: SHAFT A OR B', FB(19), AMBER, INK)
                cx0 += im.width + gap
            y += H + caps[rn] + ROW_GAP
        if k < len(cols) - 1:
            d.rectangle([x + c['w'], TITLE_H, x + c['w'] + 1, HT - FOOT_H], fill=DIV)
        x += c['w'] + 2
    d.rectangle([0, HT - FOOT_H, W, HT], fill=DARK)
    foot = 'Cut on December 3: S5 SW87 Rose bouquet mace.   B1 BD195 Eclipse staff was approved on December 4 with shaft version B.   S4 Prism scimitar is shown with recut blade A.'
    if n_ok != n_all: foot = 'Cut on December 3: S5 SW87 Rose bouquet mace.   Framed in amber: not approved yet.   S4 Prism scimitar is shown with recut blade A.'
    assert d.textlength(foot, font=F(27)) <= W - 2 * PAD, 'the foot line does not fit'
    d.text((PAD, HT - FOOT_H / 2), foot, font=F(27), fill=SOFT, anchor='lm')
    for f in glob.glob(OUT + '*.jpg'): os.remove(f)
    name = OUT + 'Fantasy RPG Weapon Pack 2 - Approved weapons of all three sets - %dx%d.jpg' % (W, HT)
    q = 92
    while True:
        sheet.save(name, quality=q, subsampling=0, optimize=True)
        if os.path.getsize(name) <= 3_000_000 or q <= 70: break
        q -= 3
    print(name, sheet.size, os.path.getsize(name), 'q', q)
    for c in cols:
        for r in c['rows']:
            for i in r: print(' ', i['slot'], i['code'], i['name'], '| approved' if i['ok'] else '| NOT APPROVED', '|', i['im'].size, '|', i['src'][:70])


main()
