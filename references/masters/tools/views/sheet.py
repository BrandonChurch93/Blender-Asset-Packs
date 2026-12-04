"""Front | side | back at one scale with guide lines at the landmark rows, and the out files with their names.
  python3 sheet.py CODE      (needs <CODE>/work/landmarks_out.json from landmarks.py; kept takes named in landmarks.json)"""
import sys, glob, json, shutil, os, numpy as np
from PIL import Image, ImageDraw, ImageFont
A = '/home/user/workspace/wap2/references/approved/'; V = '/home/user/workspace/mw/views/'
code = sys.argv[1]; cfg = json.load(open(V + 'tools/landmarks.json'))[code]; lm = json.load(open(V + code + '/work/landmarks_out.json'))
base = 'Fantasy RPG Weapon Pack 2 - %s %s' % (code, cfg['name']); out = V + code + '/out/'; os.makedirs(out, exist_ok=True)
front = glob.glob(A + base + ' final picture - 2160x3840.png')[0]
files = {'front': front, 'side': V + code + '/work/' + cfg['side'] + '.png', 'back': V + code + '/work/' + cfg['back'] + '.png'}
for v in ('side', 'back'):
    dst = out + base + ' %s view - 2160x3840.png' % v; shutil.copyfile(files[v], dst)
    a = np.array(Image.open(dst).convert('RGB')); m = np.array(Image.open(files[v][:-4] + '_mask.png').convert('L')) > 127
    g = a[~m]; print(v, a.shape, 'ground pixels outside the weapon:', len(g), 'not exactly 110,110,112:', int((g != np.array([110, 110, 112])).any(1).sum()), 'corners', [tuple(a[y, x]) for y, x in ((0, 0), (0, -1), (-1, 0), (-1, -1))])
z = 0.5; cw, ch = 1080, 1920; gut, top, lab = 430, 100, 56; W, H = gut + 3 * cw, top + lab + ch
S = Image.new('RGB', (W, H), (24, 24, 26)); d = ImageDraw.Draw(S)
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', n); FB = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', n)
d.text((24, 16), '%s %s - front, side and back views' % (code, cfg['name']), font=FB(38), fill=(235, 235, 235))
d.text((24, 64), 'Build aid, not a final picture. Side and back are picture-model takes placed on the front\'s rows; lines sit at the FRONT\'s landmark rows.', font=F(22), fill=(190, 190, 190))
for i, (k, t) in enumerate((('front', 'FRONT (approved picture)'), ('side', 'SIDE (camera 90 degrees to the right) - model take'), ('back', 'BACK (camera 180 degrees) - model take'))):
    S.paste(Image.open(files[k]).convert('RGB').resize((cw, ch), Image.LANCZOS), (gut + i * cw, top + lab))
    d.text((gut + i * cw + 16, top + 12), t, font=FB(26), fill=(235, 235, 235))
    if i: d.line([(gut + i * cw, top), (gut + i * cw, H)], fill=(24, 24, 26), width=2)
d.rectangle([0, top + lab, gut - 1, H], fill=(24, 24, 26))
for r in lm['rows']:
    y = top + lab + int(round(r['row']['front'] * z)); d.line([(gut - 14, y), (W, y)], fill=(255, 235, 60), width=1)
    d.text((10, y - 13), '%s  row %d' % (r['name'], r['row']['front']), font=F(17), fill=(255, 235, 60))
p = out + base + ' front, side and back views - %dx%d.jpg' % (W, H); S.save(p, quality=90); print(p, S.size, os.path.getsize(p))
