"""Overview sheets for Brandon: one picture per set, every weapon's approved front beside its side view.

Run again at any time to pick up newly finished views:
    python3 /home/user/workspace/mw/views/sheets/make_sheets.py              (all three sets)
    python3 /home/user/workspace/mw/views/sheets/make_sheets.py Bardic       (one set)

Reads (never writes): wap2/references/approved/, mw/views/<CODE>/out/, mw/views/lead/status.json.
Writes only mw/views/sheets/out/.
A view is shown only when the weapon has an entry in lead/status.json (the lead has taken it); until then its
slot is grey and says "in work", even if a file already lies in <CODE>/out/.
"""
import sys, os, glob, json, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont

V = '/home/user/workspace/mw/views/'
APPROVED = '/home/user/workspace/wap2/references/approved/'
OUT = V + 'sheets/out/'
STATUS = V + 'lead/status.json'
G = (110, 110, 112)                      # the flat ground
DARK = (22, 22, 24); WHITE = (240, 240, 240); SOFT = (190, 190, 192); AMBER = (255, 200, 90)
SLOT = (96, 96, 98); SLOT_EDGE = (62, 62, 64); DIV = (40, 40, 42)
MAX_H, MAX_W, MAX_BYTES = 2100, 4000, 3_000_000
MARGIN = 40                              # px of ground kept round the weapon, in the pictures' own pixels
SETS = {
    'Sweetheart': [('S1', 'SW184'), ('S2', 'SW190'), ('S3', 'SW218'), ('S4', 'SW127'), ('S6', 'SW187'), ('S7', 'SW216')],
    'Bardic':     [('B2', 'BD191'), ('B3', 'BD197'), ('B4', 'BD201'), ('B5', 'BD77'), ('B6', 'BD140'),
                   ('B1', 'BD195')],      # approved with shaft version B, Dec 4, 2026, 1:42 PM MT (Brandon, STATED by the lead); until then this entry said it waited for his choice
    'Trickster':  [('T1', 'TR251'), ('T2', 'TR287'), ('T3', 'TR284'), ('T4', 'TR157'), ('T5', 'TR94'), ('T6', 'TR54')],
}
STRICT = {'BD191', 'TR94'}               # shown as approved | strict front | side
LYING = {'BD201'}                        # 3840x2160: front stacked over its top view
WORDS = (('PASS', 'passes its measure'), ('NOT PASSED', 'did not pass: kept, named'), ('One line fails', 'one line fails: named'))

F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', int(n))
FB = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(n))


def load(path):
    return np.asarray(Image.open(path).convert('RGB'))


def box(a):
    """rows and columns of everything more than 12 levels off the ground"""
    m = np.abs(a.astype(np.int16) - np.array(G, np.int16)).max(2) > 12
    r = np.where(m.any(1))[0]; c = np.where(m.any(0))[0]
    return int(r[0]), int(r[-1]), int(c[0]), int(c[-1])


def front_file(code):
    f = sorted(glob.glob(APPROVED + '* %s *final picture*.png' % code))
    if not f: return None
    a = [x for x in f if 'recut blade A' in x]
    return a[0] if a else min(f, key=len)


def view_file(code, kind):
    f = sorted(glob.glob(V + code + '/out/*%s view - *.png' % kind))
    if kind == 'side': f = [x for x in f if 'strict' not in x]
    return f[0] if f else None


def verdict(gate):
    if gate is None: return 'in work', SOFT
    for start, words in WORDS:
        if gate.startswith(start): return words, (WHITE if start == 'PASS' else AMBER)
    return 'see the notes', AMBER


def gather(entry, status, log):
    """one weapon: list of panels (label, picture array or None), the caption lines, and how it is laid out"""
    num, code = entry[0], entry[1]
    na = None                                            # a front that is not approved yet (the lead's list), shown under that label
    if len(entry) > 2:                                   # a slot that waits for a decision
        nap = V + 'fronts_not_approved.json'
        lst = json.load(open(nap)) if os.path.exists(nap) else {}
        if code in status and code in lst and not front_file(code): na = lst[code]['picture']
        else: return dict(code=code, line1='%s %s %s' % (num, code, entry[2]), line2a='', line2b=entry[3], col=AMBER, kind='empty', note=entry[3])
    ff = na or front_file(code)
    name = entry[2] if na else (re.search(r' %s (.+?) final picture' % code, os.path.basename(ff)).group(1) if ff else '?')
    st = status.get(code); done = st is not None
    words, col = verdict(st.get('gate') if done else None)
    if na: words, col = 'NOT APPROVED: shaft A or B to pick. Side view did not pass', AMBER
    lying = code in LYING
    wanted = (['strict front'] if code in STRICT else []) + (['top'] if lying else ['side'])
    panels = [('front, version B' if na else ('approved' if code in STRICT else 'front'), load(ff) if ff else None)]
    for k in wanted:
        vf = view_file(code, k)
        if vf and not done: log.append('%s: a %s view file exists but the weapon is not in status.json yet: shown as "in work"' % (code, k))
        if done and not vf: log.append('%s: in status.json but no %s view file in out/: shown as "in work"' % (code, k))
        panels.append((k, load(vf) if (vf and done) else None))
    if lying: l2 = 'front over top view'
    else: l2 = ' | '.join(p[0] for p in panels)
    log.append('%s %s: %s -> %s' % (num, code, ', '.join('%s %s' % (p[0], 'shown' if p[1] is not None else 'IN WORK') for p in panels), words))
    # crop: upright weapons share their rows, each picture keeps its own columns; a lying weapon shares its columns
    have = [p[1] for p in panels if p[1] is not None]
    bx = [box(a) for a in have]
    if lying:
        c0 = max(0, min(b[2] for b in bx) - MARGIN); c1 = min(have[0].shape[1], max(b[3] for b in bx) + MARGIN + 1)
        crops = [(lab, a[max(0, box(a)[0] - MARGIN):box(a)[1] + MARGIN + 1, c0:c1] if a is not None else None) for lab, a in panels]
    else:
        r0 = max(0, min(b[0] for b in bx) - MARGIN); r1 = min(have[0].shape[0], max(b[1] for b in bx) + MARGIN + 1)
        crops = [(lab, a[r0:r1, max(0, box(a)[2] - MARGIN):box(a)[3] + MARGIN + 1] if a is not None else None) for lab, a in panels]
    return dict(code=code, line1='%s %s %s' % (num, code, name), line2a=l2, line2b=words, col=col, kind='lying' if lying else 'upright', crops=crops, na=bool(na))


def tw(text, font):
    return int(np.ceil(font.getlength(text)))


def measure(w, s, fonts, pic_h):
    """size of one weapon's slot at picture scale s"""
    f1, f2 = fonts; pad = int(round(f1.size * 0.8)); gap = int(round(f1.size * 0.6))
    cap_w = max(tw(w['line1'], f1), tw(w['line2a'], f2) + (tw('   ', f2) if w['line2a'] else 0) + tw(w['line2b'], f2))
    if w['kind'] == 'empty':
        parts = [('slot', int(pic_h * 0.30), pic_h, w['note'])]
    elif w['kind'] == 'lying':
        hs = [c[1].shape[0] for c in w['crops'] if c[1] is not None]; cw = [c[1].shape[1] for c in w['crops'] if c[1] is not None][0]
        n = len(w['crops']); hh = max(hs)
        s2 = min(s, (pic_h - (n - 1) * gap) / float(n * hh))
        parts = [('pic', int(round(cw * s2)), int(round((c[1].shape[0] if c[1] is not None else hh) * s2)), c) for c in w['crops']]
    else:
        hh = [c[1].shape[0] for c in w['crops'] if c[1] is not None][0]
        parts = [('pic', int(round(c[1].shape[1] * s)) if c[1] is not None else int(round(hh * s * 0.22)), int(round(hh * s)), c) for c in w['crops']]
    if w['kind'] == 'lying': pw = max(p[1] for p in parts)
    else: pw = sum(p[1] for p in parts) + gap * (len(parts) - 1)
    return dict(w=max(pw, cap_w) + 2 * pad, pw=pw, parts=parts, pad=pad, gap=gap)


def grey_slot(wd, ht, text, font):
    im = Image.new('RGB', (wd, ht), SLOT); d = ImageDraw.Draw(im); d.rectangle([0, 0, wd - 1, ht - 1], outline=SLOT_EDGE, width=3)
    t = Image.new('RGBA', (tw(text, font) + 8, font.size + 14), (0, 0, 0, 0)); ImageDraw.Draw(t).text((4, 2), text, font=font, fill=WHITE + (255,))
    if t.width > wd - 16: t = t.rotate(90, expand=True)              # too long to lie flat: stand it up
    if t.height > ht - 16 or t.width > wd - 8:                          # still too long: make it smaller
        k = min((ht - 16) / float(t.height), (wd - 8) / float(t.width)); t = t.resize((max(1, int(t.width * k)), max(1, int(t.height * k))), Image.LANCZOS)
    im.paste(t, ((wd - t.width) // 2, (ht - t.height) // 2), t)
    return im


def draw_weapon(sheet, d, w, m, x0, y0, col_w, pic_h, fonts):
    f1, f2 = fonts
    x = x0 + (col_w - m['pw']) // 2
    if w['kind'] == 'lying':
        tot = sum(p[2] for p in m['parts']) + m['gap'] * (len(m['parts']) - 1); y = y0 + (pic_h - tot) // 2
        for _, pw_, ph_, c in m['parts']:
            im = Image.fromarray(c[1]).resize((pw_, ph_), Image.LANCZOS) if c[1] is not None else grey_slot(pw_, ph_, '%s view: in work' % c[0], f2)
            sheet.paste(im, (x0 + (col_w - pw_) // 2, y)); y += ph_ + m['gap']
    else:
        for kind, pw_, ph_, c in m['parts']:
            y = y0 + (pic_h - ph_) // 2
            if kind == 'slot': im = grey_slot(pw_, ph_, c, f2)
            elif c[1] is None: im = grey_slot(pw_, ph_, ('%s view: in work' % c[0]) if c[0] != 'strict front' else 'strict front: in work', f2)
            else: im = Image.fromarray(c[1]).resize((pw_, ph_), Image.LANCZOS)
            sheet.paste(im, (x, y)); x += pw_ + m['gap']
    return


def caption(d, w, x0, y, col_w, fonts):
    f1, f2 = fonts
    d.text((x0 + (col_w - tw(w['line1'], f1)) // 2, y), w['line1'], font=f1, fill=WHITE)
    a = w['line2a'] + ('   ' if w['line2a'] else ''); full = tw(a, f2) + tw(w['line2b'], f2); x = x0 + (col_w - full) // 2; y2 = y + int(f1.size * 1.45)
    d.text((x, y2), a, font=f2, fill=SOFT); d.text((x + tw(a, f2), y2), w['line2b'], font=f2, fill=w['col'])


def plan(ws, rows, width_guess):
    """lay the weapons out in `rows` rows; returns the plan with the largest picture scale that fits"""
    fs = max(20, int(round(width_guess / 1400.0 * 12.5)))             # 12.5 px when the sheet is shown 1,400 px wide
    fonts = (FB(fs), F(fs)); ft = FB(int(fs * 1.3)); fsm = F(fs)
    title_h = int(fs * 1.3 * 1.5 + fs * 1.5 + fs * 0.9); cap_h = int(fs * 1.45 + fs * 1.3 + fs * 1.0); top_pad = int(fs * 0.7)
    pic_h = (MAX_H - title_h - rows * (cap_h + top_pad)) // rows
    per = (len(ws) + rows - 1) // rows; grid = [ws[i * per:(i + 1) * per] for i in range(rows)]
    tall = max(c[1].shape[0] for w in ws if w['kind'] == 'upright' for c in w['crops'] if c[1] is not None)
    s = pic_h / float(tall)
    while True:
        ms = [[measure(w, s, fonts, int(tall * s)) for w in row] for row in grid]
        cols = [max(ms[r][i]['w'] for r in range(rows) if i < len(ms[r])) for i in range(per)]
        W = sum(cols) + 3 * (per - 1)
        if W <= MAX_W or s < 0.05: break
        s *= 0.985
    return dict(rows=rows, s=s, W=W, H=title_h + rows * (int(tall * s) + cap_h + top_pad), pic_h=int(tall * s), cols=cols, ms=ms, grid=grid, fonts=fonts, ft=ft, fsm=fsm, fs=fs,
                title_h=title_h, cap_h=cap_h, top_pad=top_pad)


def make(set_name):
    status = json.load(open(STATUS)) if os.path.exists(STATUS) else {}
    log = []; ws = [gather(e, status, log) for e in SETS[set_name]]
    best = None
    for rows in (1, 2):
        p = plan(ws, rows, MAX_W if rows == 1 else 2800)
        p = plan(ws, rows, max(p['W'], 1400))                           # text size from the width the sheet really has
        if p['W'] > MAX_W: p = plan(ws, rows, MAX_W)
        p['shown_h'] = p['pic_h'] * 1400.0 / max(p['W'], 1400)         # weapon height when the sheet is shown 1,400 px wide
        log.append('layout %d row(s): sheet %dx%d, pictures %d px tall (%.0f px when shown 1,400 wide), text %d px' % (rows, p['W'], p['H'], p['pic_h'], p['shown_h'], p['fs']))
        p['fits'] = p['W'] <= MAX_W and p['s'] >= 0.05
        if not p['fits']: log[-1] += ' -> does NOT fit (the captions alone are wider than %d px)' % MAX_W
        # one row only if it fits and the weapons are still at least 450 px tall when shown 1,400 px wide; else two rows of three
        if rows == 1 and p['fits'] and p['shown_h'] >= 450: best = p
        if rows == 2 and best is None: best = p
    p = best; log.append('chosen: %d row(s)' % p['rows'])
    W, H = p['W'], p['H']; sheet = Image.new('RGB', (W, H), G); d = ImageDraw.Draw(sheet)
    d.rectangle([0, 0, W, p['title_h'] - 1], fill=DARK)
    t1 = 'Fantasy RPG Weapon Pack 2 - %s: approved front and side view of each weapon' % set_name
    t2 = "Side views are build aids from the picture model, placed on the front's rows. Not final pictures."
    if any(w.get('na') for w in ws): t2 += " The Eclipse staff's front is NOT approved yet: shown is version B, made ahead of Brandon's pick."
    ft = p['ft']
    while tw(t1, ft) > W - 2 * p['fs']: ft = FB(ft.size - 1)
    fsm = p['fsm']
    while tw(t2, fsm) > W - 2 * p['fs']: fsm = F(fsm.size - 1)
    d.text((p['fs'], int(p['fs'] * 0.45)), t1, font=ft, fill=WHITE); d.text((p['fs'], int(p['fs'] * 0.45 + p['fs'] * 1.3 * 1.4)), t2, font=fsm, fill=SOFT)
    y = p['title_h']
    for r, row in enumerate(p['grid']):
        x = 0
        d.rectangle([0, y + p['top_pad'] + p['pic_h'], W, y + p['top_pad'] + p['pic_h'] + p['cap_h'] - 1], fill=DARK)
        for i, w in enumerate(row):
            draw_weapon(sheet, d, w, p['ms'][r][i], x, y + p['top_pad'], p['cols'][i], p['pic_h'], p['fonts'])
            caption(d, w, x, y + p['top_pad'] + p['pic_h'] + int(p['fs'] * 0.45), p['cols'][i], p['fonts'])
            x += p['cols'][i]
            if i < len(p['cols']) - 1: d.rectangle([x, y, x + 2, y + p['top_pad'] + p['pic_h'] + p['cap_h'] - 1], fill=DIV); x += 3
        y += p['top_pad'] + p['pic_h'] + p['cap_h']
    for old in glob.glob(OUT + 'Fantasy RPG Weapon Pack 2 - %s approved front and side views - *.jpg' % set_name): os.remove(old)
    path = OUT + 'Fantasy RPG Weapon Pack 2 - %s approved front and side views - %dx%d.jpg' % (set_name, W, H)
    for q in (92, 88, 84, 80, 75, 70):
        sheet.save(path, quality=q, subsampling=0 if q >= 88 else 2)
        if os.path.getsize(path) < MAX_BYTES: break
    log.append('%s | %dx%d | %d bytes | JPG quality %d' % (path, W, H, os.path.getsize(path), q))
    print('\n'.join(['== ' + set_name] + log))


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for name in (sys.argv[1:] or list(SETS)):
        make(name)
