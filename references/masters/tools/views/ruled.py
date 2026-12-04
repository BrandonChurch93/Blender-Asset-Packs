"""Ruled strips for reading landmark rows by eye: the front and one placed view side by side at half size,
a line every 100 rows with its row number, a tick every 20 rows.
  python3 ruled.py CODE VIEW_NAME [pieces]   -> work/ruled_<VIEW_NAME>_<n>.jpg"""
import sys, glob, numpy as np
from PIL import Image, ImageDraw, ImageFont
V = '/home/user/workspace/mw/views/'   # the front picture comes from vcommon.front (vcommon.front_source)
code, name = sys.argv[1:3]; pieces = int(sys.argv[3]) if len(sys.argv) > 3 else 3
import sys as _s; _s.path.insert(0, '/home/user/workspace/mw/views/tools'); import vcommon; f = Image.fromarray(vcommon.front(code)[0])
v = Image.open(V + code + '/work/' + name + '.png').convert('RGB')
def cols(im):
    a = np.abs(np.asarray(im).astype(int) - [110, 110, 112]).max(2) > 3; c = np.where(a.any(0))[0]; r = np.where(a.any(1))[0]
    return max(0, c[0] - 20), min(2160, c[-1] + 20), r[0], r[-1]
fc, vc = cols(f), cols(v); top, bot = fc[2] - 30, fc[3] + 30
font = ImageFont.load_default()
for i in range(pieces):
    y0 = top + i * (bot - top) // pieces - 20; y1 = top + (i + 1) * (bot - top) // pieces + 20
    a = f.crop((fc[0], y0, fc[1], y1)); b = v.crop((vc[0], y0, vc[1], y1))
    W = a.width + b.width + 80; s = Image.new('RGB', (W, y1 - y0), (40, 40, 40)); s.paste(a, (0, 0)); s.paste(b, (a.width + 80, 0))
    s = s.resize((W // 2, (y1 - y0) // 2), Image.LANCZOS); d = ImageDraw.Draw(s)
    for y in range((y0 // 20 + 1) * 20, y1, 20):
        yy = (y - y0) // 2
        if y % 100 == 0:
            d.line([(0, yy), (W // 2, yy)], fill=(255, 255, 0), width=1); d.text((a.width // 2 + 4, yy - 11), str(y), fill=(255, 255, 255), font=font)
        else:
            d.line([(a.width // 2, yy), (a.width // 2 + 40, yy)], fill=(200, 200, 200), width=1)
    p = V + code + '/work/ruled_%s_%d.jpg' % (name, i + 1); s.save(p, quality=88); print(p, s.size)
