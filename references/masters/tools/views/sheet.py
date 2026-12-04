"""The out files of one weapon: the side view PNG and the three-column sheet.
  python3 sheet.py CODE      (after landmarks.py; the kept take is "side" in landmarks/<CODE>.json)
  python3 sheet.py CODE DIR  the same, but PNG, sheet and ground check are written into DIR and nothing in <CODE>/out/ or work/ is touched (a dry run to compare)
No title is cut: a column title wider than its column is set smaller until it fits (measured). A front that is not approved gets its own
sentence ("line" in fronts_not_approved.json) in yellow in the header band right of the title.
Columns: FRONT | SIDE (the placed take) | BACK: the front mirrored by script, not a picture of the back. Guide lines at the front's landmark rows.
A lying weapon (3840x2160) gets three rows instead: FRONT / TOP / BACK mirrored, guide lines at the landmark columns.
Left labels (upright sheets): no label reaches a picture column. Each label is measured. One wider than its room (392 px: x 10 to 402; the lane
403-416 carries lead lines, the guide line starts at 416, the first picture at 430) would be set smaller in steps by fit(), the same way as the
titles, but never under 9 px when the sheet is shown 1,400 px wide; where that floor is already passed it goes onto two lines at full size instead
("row N" kept whole, second line set in). Labels that would overlap are pushed down by their real height; a label pushed more than 3 px off its
guide line gets a thin lead line from its first line to the start of its guide line. Every wrap, shrink and lead line is printed.
Owner of this script since 2:18 AM MT Dec 4 2026 (lead's order): trickster_b_worker.  Before that: the tools' owner, trickster_a_worker."""
import sys, json, os, glob, numpy as np, cv2
sys.path.insert(0, '/home/user/workspace/mw/views/tools')
import vcommon
from PIL import Image, ImageDraw, ImageFont
V = vcommon.V; G = vcommon.G
code = sys.argv[1]; cfg = vcommon.settings(code); lm = json.load(open(V + code + '/work/landmarks_out.json'))
if lm['side'] != cfg['side']: raise SystemExit('landmarks_out.json is for %s, settings say %s: run landmarks.py again' % (lm['side'], cfg['side']))
dry = sys.argv[2].rstrip('/') + '/' if len(sys.argv) > 2 else None
base = vcommon.base(code); out = dry or V + code + '/out/'; os.makedirs(out, exist_ok=True); lying = vcommon.landscape(code)
view = cfg.get('view_name', 'top' if lying else 'side')
frgb, fmask, ffile = vcommon.front(code)
side = cv2.cvtColor(cv2.imread(V + code + '/work/' + cfg['side'] + '.png'), cv2.COLOR_BGR2RGB); m = cv2.imread(V + code + '/work/' + cfg['side'] + '_mask.png', 0) > 127
size = '3840x2160' if lying else '2160x3840'
dst = out + base + ' %s view - %s.png' % (view, size)
Image.fromarray(vcommon.from_work(side, code)).save(dst)
ng = (side != G).any(2); d = cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 3)
chk = dict(file=os.path.basename(dst), size=list(Image.open(dst).size), mode=Image.open(dst).mode, soft_edge_px=int((ng & ~m).sum()), soft_edge_reach_px=round(float(d[ng & ~m].max()) if (ng & ~m).any() else 0.0, 1),
           not_ground_farther_than_8px=int((ng & (d > 8)).sum()), corners_exact=bool(all((side[y, x] == G).all() for y, x in ((0, 0), (0, -1), (-1, 0), (-1, -1)))))
json.dump(chk, open((dry or V + code + '/work/') + 'ground_check.json', 'w'), indent=1); print(chk)
strict = cfg.get('front') == 'strict'
if strict:   # the accepted strict front take is an out file too
    sm = cv2.imread(V + code + '/work/' + cfg['strict_front'] + '_mask.png', 0) > 127; dst2 = out + base + ' strict front view - 2160x3840.png'; Image.fromarray(frgb).save(dst2)
    ng2 = (frgb != G).any(2); d2 = cv2.distanceTransform((~sm).astype(np.uint8), cv2.DIST_L2, 3)
    chk2 = dict(file=os.path.basename(dst2), size=list(Image.open(dst2).size), mode='RGB', soft_edge_px=int((ng2 & ~sm).sum()), soft_edge_reach_px=round(float(d2[ng2 & ~sm].max()) if (ng2 & ~sm).any() else 0.0, 1), not_ground_farther_than_8px=int((ng2 & (d2 > 8)).sum()))
    json.dump(chk2, open((dry or V + code + '/work/') + 'ground_check_strict.json', 'w'), indent=1); print(chk2)
if chk['not_ground_farther_than_8px']: print('GROUND CHECK FAILS: pixels off the ground colour farther than 8 px from the weapon; look for a flare or a speck')
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', n); FB = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', n)
ink, pale, yel, dark = (235, 235, 235), (190, 190, 190), (255, 235, 60), (24, 24, 26)
cols = ([('%s (its close-up\'s view, not square-on)' % ('APPROVED picture' if vcommon.front_source(code)['approved'] else 'FRONT, NOT APPROVED'), vcommon.front(code, approved=True)[0])] if cfg.get('front') == 'strict' else []) + [('STRICT FRONT - picture-model take' if cfg.get('front') == 'strict' else ('FRONT (approved picture)' if vcommon.front_note(code) is None else 'FRONT (NOT approved; made ahead of Brandon\'s pick)'), frgb),
        (cfg.get('side_title') or '%s (camera 90 degrees %s) - picture-model take' % (view.upper(), 'up' if lying else 'to the ' + cfg.get('direction', 'right')), side),
        ('BACK: the %s mirrored %sby script. Not a picture of the back.' % ('strict front' if cfg.get('front') == 'strict' else vcommon.front_word(code), 'top to bottom ' if lying else ''), frgb[:, ::-1])]
title = '%s %s - front, %s and back views' % (code, vcommon.name_of(code), view)
sub = 'Build aid, not a final picture. Guide lines sit at the %s landmark %s. %s: see the notes for what must not be mirrored.' % ('STRICT FRONT\'s' if cfg.get('front') == 'strict' else 'FRONT\'s', 'columns' if lying else 'rows', 'The back row is the front flipped top to bottom so the guide columns still line up; turn it half a turn for the back as seen with the weapon the right way up' if lying else 'The back column is the front flipped')
z = 0.5
def fit(dr, t, size, room, bold=True, least=12, what='title'):
    """the font for text t: `size`, or the largest smaller size at which t is no wider than `room` px (measured); says so when it had to shrink"""
    f0 = size; f = (FB if bold else F)(size)
    while dr.textlength(t, font=f) > room and size > least: size -= 1; f = (FB if bold else F)(size)
    if dr.textlength(t, font=f) > room: print('%s STILL TOO WIDE at size %d (%d px for %d): "%s"' % (what.upper(), size, dr.textlength(t, font=f), room, t))
    elif size != f0: print('%s set at size %d instead of %d to fit %d px: "%s"' % (what, size, f0, room, t))
    return f
def label(dr, name, tail, size, room, W, inset=16):
    """a left label as (font, lines) no wider than `room` px (measured): one line at `size`; else set smaller by fit() down to the size that is 9 px when
    the sheet is shown 1,400 px wide; else, where that floor is already passed, two lines at `size` with `tail` ("row N") kept whole and line 2 set in"""
    t = name + '  ' + tail; f = F(size); floor = -(-9 * W // 1400)
    if dr.textlength(t, font=f) <= room: return f, [t]
    if size > floor and dr.textlength(t, font=F(floor)) <= room: return fit(dr, t, size, room, bold=False, least=floor, what='label'), [t]
    w = name.split(' '); a = [w.pop(0)]
    while w and dr.textlength(' '.join(a + w[:1]), font=f) <= room: a.append(w.pop(0))
    l1 = ' '.join(a); l2 = (' '.join(w) + '  ' if w else '') + tail
    print('label on two lines (%d px wide for %d; size %d is %.1f px when the sheet is shown 1,400 px wide, the floor is 9, so it is not set smaller): "%s" / "%s"' % (dr.textlength(t, font=f), room, size, size * 1400.0 / W, l1, l2))
    if dr.textlength(l1, font=f) > room or dr.textlength(l2, font=f) > room - inset:   # last resort: two lines AND smaller, said aloud
        f = min((fit(dr, l1, size, room, bold=False, what='label'), fit(dr, l2, size, room - inset, bold=False, what='label')), key=lambda q: q.size)
    return f, [l1, l2]
def header(dr, W, big):
    """title, and for a front that is not approved its sentence in yellow right of the title"""
    dr.text((24, 16), title, font=FB(big), fill=ink); ln = vcommon.front_line(code)
    if ln: x0 = 24 + int(dr.textlength(title, font=FB(big))) + 60; dr.text((x0, 26), ln, font=fit(dr, ln, 20, W - 20 - x0), fill=yel)
if not lying:
    cw, ch = 1080, 1920; gut, top, lab = 430, 100, 56; W, H = gut + len(cols) * cw, top + lab + ch
    S = Image.new('RGB', (W, H), dark); dr = ImageDraw.Draw(S)
    header(dr, W, 38); dr.text((24, 64), sub, font=F(22), fill=pale)
    for i, (t, a) in enumerate(cols):
        S.paste(Image.fromarray(np.ascontiguousarray(a)).resize((cw, ch), Image.LANCZOS), (gut + i * cw, top + lab)); dr.text((gut + i * cw + 16, top + 12), t, font=fit(dr, t, 24 if len(cols) == 3 else 22, cw - 32), fill=ink)
        if i: dr.line([(gut + i * cw, top), (gut + i * cw, H)], fill=dark, width=2)
    ly = -99; n = 1; lx, x1, lane, pitch = 10, gut - 14, gut - 25, 19; boxes = []   # label left edge, guide line start, lead-line lane start, line pitch
    for r in sorted(lm['rows'], key=lambda r: r['row']['front']):
        y = top + lab + int(round(r['row']['front'] * z)); dr.line([(x1, y), (W, y)], fill=yel, width=1)
        f, ls = label(dr, r['name'], 'row %d' % r['row']['front'], 17, lane - 3 - lx, W)
        ly = max(y - 13, ly + pitch * n); n = len(ls)   # labels that would overlap are pushed down, by the real height of the label above
        for k, t in enumerate(ls): dr.text((lx + 16 * (k > 0), ly + pitch * k), t, font=f, fill=yel)
        xe = lx + int(round(dr.textlength(ls[0], font=f))); push = ly - (y - 13)
        if push > 3:   # pushed off its guide line: a lead line from the label's first line, through the lane, to the start of the guide line
            dr.line([(xe + 4, ly + 13), (lane, ly + 13), (x1, y)], fill=yel, width=1); print('lead line: "%s" sits %d px under its guide line' % (r['name'], push))
        boxes.append(dict(name=r['name'], row=r['row']['front'], line_y=y, x0=lx, x1=lx + max(int(round(dr.textlength(t, font=f))) + 16 * (k > 0) for k, t in enumerate(ls)), y0=ly, y1=ly + pitch * n, lines=ls, size=f.size, push=push))
    if boxes and boxes[-1]['y1'] > H - 4: print('LABEL CUT AT THE FOOT: "%s" ends at %d, the sheet is %d high' % (boxes[-1]['name'], boxes[-1]['y1'], H))
    if dry: json.dump(dict(sheet=[W, H], room=[lx, lane - 3], lane=[lane, x1], picture_from=gut, labels=boxes), open(dry + 'labels.json', 'w'), indent=1)   # dry run only: where each label was drawn
else:   # lying weapon: three rows, each 1920x1080; a landmark's working row r is column r of the out picture
    cw, ch = 1920, 1080; gut, top, lab, foot = 0, 100, 44, 300; W, H = cw, top + 3 * (lab + ch) + foot
    S = Image.new('RGB', (W, H), dark); dr = ImageDraw.Draw(S)
    header(dr, W, 34); h1, h2 = sub.split('. The back row'); dr.text((24, 58), h1 + '.', font=F(16), fill=pale); dr.text((24, 78), 'The back row' + h2, font=F(16), fill=pale)
    for i, (t, a) in enumerate(cols):
        y0 = top + i * (lab + ch); S.paste(Image.fromarray(vcommon.from_work(np.ascontiguousarray(a), code)).resize((cw, ch), Image.LANCZOS), (0, y0 + lab)); dr.text((16, y0 + 8), t, font=fit(dr, t, 22, cw - 32), fill=ink)
    yb = top + 3 * (lab + ch)
    for j, r in enumerate(lm['rows']):
        x = int(round(r['row']['front'] * z)); dr.line([(x, top + lab), (x, yb + 8 + 26 * (j % 10))], fill=yel, width=1)
        t = '%s  col %d' % (r['name'], r['row']['front']); tw = dr.textlength(t, font=F(16)); dr.text((min(max(4, x + 5), W - tw - 4), yb + 8 + 26 * (j % 10)), t, font=F(16), fill=yel)
for old in glob.glob(out + base + ' front, * and back views - *.jpg'): os.remove(old)
p = out + base + ' front, %s and back views - %dx%d.jpg' % (view, W, H); S.save(p, quality=90); print(p, S.size, os.path.getsize(p))
