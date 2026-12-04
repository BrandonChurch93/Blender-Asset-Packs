"""The out files of one weapon: the side view PNG and the three-column sheet.
  python3 sheet.py CODE      (after landmarks.py; the kept take is "side" in landmarks/<CODE>.json)
Columns: FRONT | SIDE (the placed take) | BACK: the front mirrored by script, not a picture of the back. Guide lines at the front's landmark rows.
A lying weapon (3840x2160) gets three rows instead: FRONT / TOP / BACK mirrored, guide lines at the landmark columns.
Shared script: only the tools' owner edits it."""
import sys, json, os, glob, numpy as np, cv2
sys.path.insert(0, '/home/user/workspace/mw/views/tools')
import vcommon
from PIL import Image, ImageDraw, ImageFont
V = vcommon.V; G = vcommon.G
code = sys.argv[1]; cfg = vcommon.settings(code); lm = json.load(open(V + code + '/work/landmarks_out.json'))
if lm['side'] != cfg['side']: raise SystemExit('landmarks_out.json is for %s, settings say %s: run landmarks.py again' % (lm['side'], cfg['side']))
base = vcommon.base(code); out = V + code + '/out/'; os.makedirs(out, exist_ok=True); lying = vcommon.landscape(code)
view = cfg.get('view_name', 'top' if lying else 'side')
frgb, fmask, ffile = vcommon.front(code)
side = cv2.cvtColor(cv2.imread(V + code + '/work/' + cfg['side'] + '.png'), cv2.COLOR_BGR2RGB); m = cv2.imread(V + code + '/work/' + cfg['side'] + '_mask.png', 0) > 127
size = '3840x2160' if lying else '2160x3840'
dst = out + base + ' %s view - %s.png' % (view, size)
Image.fromarray(vcommon.from_work(side, code)).save(dst)
ng = (side != G).any(2); d = cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 3)
chk = dict(file=os.path.basename(dst), size=list(Image.open(dst).size), mode=Image.open(dst).mode, soft_edge_px=int((ng & ~m).sum()), soft_edge_reach_px=round(float(d[ng & ~m].max()) if (ng & ~m).any() else 0.0, 1),
           not_ground_farther_than_8px=int((ng & (d > 8)).sum()), corners_exact=bool(all((side[y, x] == G).all() for y, x in ((0, 0), (0, -1), (-1, 0), (-1, -1)))))
json.dump(chk, open(V + code + '/work/ground_check.json', 'w'), indent=1); print(chk)
strict = cfg.get('front') == 'strict'
if strict:   # the accepted strict front take is an out file too
    sm = cv2.imread(V + code + '/work/' + cfg['strict_front'] + '_mask.png', 0) > 127; dst2 = out + base + ' strict front view - 2160x3840.png'; Image.fromarray(frgb).save(dst2)
    ng2 = (frgb != G).any(2); d2 = cv2.distanceTransform((~sm).astype(np.uint8), cv2.DIST_L2, 3)
    chk2 = dict(file=os.path.basename(dst2), size=list(Image.open(dst2).size), mode='RGB', soft_edge_px=int((ng2 & ~sm).sum()), soft_edge_reach_px=round(float(d2[ng2 & ~sm].max()) if (ng2 & ~sm).any() else 0.0, 1), not_ground_farther_than_8px=int((ng2 & (d2 > 8)).sum()))
    json.dump(chk2, open(V + code + '/work/ground_check_strict.json', 'w'), indent=1); print(chk2)
if chk['not_ground_farther_than_8px']: print('GROUND CHECK FAILS: pixels off the ground colour farther than 8 px from the weapon; look for a flare or a speck')
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', n); FB = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', n)
ink, pale, yel, dark = (235, 235, 235), (190, 190, 190), (255, 235, 60), (24, 24, 26)
cols = ([('APPROVED picture (its close-up\'s view, not square-on)', vcommon.front(code, approved=True)[0])] if cfg.get('front') == 'strict' else []) + [('STRICT FRONT - picture-model take' if cfg.get('front') == 'strict' else ('FRONT (approved picture)' if vcommon.front_note(code) is None else 'FRONT (NOT approved; made ahead of Brandon\'s pick)'), frgb),
        (cfg.get('side_title') or '%s (camera 90 degrees %s) - picture-model take' % (view.upper(), 'up' if lying else 'to the ' + cfg.get('direction', 'right')), side),
        ('BACK: the %s mirrored %sby script. Not a picture of the back.' % ('strict front' if cfg.get('front') == 'strict' else vcommon.front_word(code), 'top to bottom ' if lying else ''), frgb[:, ::-1])]
title = '%s %s - front, %s and back views' % (code, vcommon.name_of(code), view)
sub = 'Build aid, not a final picture. Guide lines sit at the %s landmark %s. %s: see the notes for what must not be mirrored.' % ('STRICT FRONT\'s' if cfg.get('front') == 'strict' else 'FRONT\'s', 'columns' if lying else 'rows', 'The back row is the front flipped top to bottom so the guide columns still line up; turn it half a turn for the back as seen with the weapon the right way up' if lying else 'The back column is the front flipped')
z = 0.5
if not lying:
    cw, ch = 1080, 1920; gut, top, lab = 430, 100, 56; W, H = gut + len(cols) * cw, top + lab + ch
    S = Image.new('RGB', (W, H), dark); dr = ImageDraw.Draw(S)
    dr.text((24, 16), title, font=FB(38), fill=ink); dr.text((24, 64), sub, font=F(22), fill=pale)
    for i, (t, a) in enumerate(cols):
        S.paste(Image.fromarray(np.ascontiguousarray(a)).resize((cw, ch), Image.LANCZOS), (gut + i * cw, top + lab)); dr.text((gut + i * cw + 16, top + 12), t, font=FB(24 if len(cols) == 3 else 22), fill=ink)
        if i: dr.line([(gut + i * cw, top), (gut + i * cw, H)], fill=dark, width=2)
    ly = -99
    for r in sorted(lm['rows'], key=lambda r: r['row']['front']):
        y = top + lab + int(round(r['row']['front'] * z)); dr.line([(gut - 14, y), (W, y)], fill=yel, width=1)
        ly = max(y - 13, ly + 19); dr.text((10, ly), '%s  row %d' % (r['name'], r['row']['front']), font=F(17), fill=yel)   # labels that would overlap are pushed down
else:   # lying weapon: three rows, each 1920x1080; a landmark's working row r is column r of the out picture
    cw, ch = 1920, 1080; gut, top, lab, foot = 0, 100, 44, 300; W, H = cw, top + 3 * (lab + ch) + foot
    S = Image.new('RGB', (W, H), dark); dr = ImageDraw.Draw(S)
    dr.text((24, 16), title, font=FB(34), fill=ink); h1, h2 = sub.split('. The back row'); dr.text((24, 58), h1 + '.', font=F(16), fill=pale); dr.text((24, 78), 'The back row' + h2, font=F(16), fill=pale)
    for i, (t, a) in enumerate(cols):
        y0 = top + i * (lab + ch); S.paste(Image.fromarray(vcommon.from_work(np.ascontiguousarray(a), code)).resize((cw, ch), Image.LANCZOS), (0, y0 + lab)); dr.text((16, y0 + 8), t, font=FB(22), fill=ink)
    yb = top + 3 * (lab + ch)
    for j, r in enumerate(lm['rows']):
        x = int(round(r['row']['front'] * z)); dr.line([(x, top + lab), (x, yb + 8 + 26 * (j % 10))], fill=yel, width=1)
        t = '%s  col %d' % (r['name'], r['row']['front']); tw = dr.textlength(t, font=F(16)); dr.text((min(max(4, x + 5), W - tw - 4), yb + 8 + 26 * (j % 10)), t, font=F(16), fill=yel)
for old in glob.glob(out + base + ' front, * and back views - *.jpg'): os.remove(old)
p = out + base + ' front, %s and back views - %dx%d.jpg' % (view, W, H); S.save(p, quality=90); print(p, S.size, os.path.getsize(p))
