"""Side by side crops at one size: front | front mirrored | placed views.   python3 cmp.py CODE x y w h zoom name1 name2 ...
x is given in the FRONT picture; the mirrored front and the back views are cropped at the mirrored columns... no: all are cropped at the same box, the mirrored front is shown so that a back view can be compared with it."""
import sys, glob
from PIL import Image, ImageOps
V = '/home/user/workspace/mw/views/'   # the front picture comes from vcommon.front (vcommon.front_source)
code = sys.argv[1]; x, y, w, h = map(int, sys.argv[2:6]); z = float(sys.argv[6]); names = sys.argv[7:]
import sys as _s; _s.path.insert(0, '/home/user/workspace/mw/views/tools'); import vcommon; f = Image.fromarray(vcommon.front(code)[0])
ims = [f.crop((2160 - x - w, y, 2160 - x, y + h)), ImageOps.mirror(f).crop((x, y, x + w, y + h))] + [Image.open(V + code + '/work/' + n + '.png').convert('RGB').crop((x, y, x + w, y + h)) for n in names]
W, H = int(w * z), int(h * z); s = Image.new('RGB', ((W + 6) * len(ims) - 6, H))
for i, im in enumerate(ims): s.paste(im.resize((W, H), Image.LANCZOS), (i * (W + 6), 0))
p = '/tmp/cmp_%s_%d_%d.jpg' % (code, x, y); s.save(p, quality=90); print(p, s.size)
