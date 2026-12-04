"""Crops at one size, same box in each: front | placed views.   python3 look.py CODE x y w h zoom name1 name2 ..."""
import sys, glob
from PIL import Image
V = '/home/user/workspace/mw/views/'   # the front picture comes from vcommon.front (vcommon.front_source)
code = sys.argv[1]; x, y, w, h = map(int, sys.argv[2:6]); z = float(sys.argv[6]); names = sys.argv[7:]
import sys as _s; _s.path.insert(0, '/home/user/workspace/mw/views/tools'); import vcommon; f = Image.fromarray(vcommon.front(code)[0])
ims = [f.crop((x, y, x + w, y + h))] + [Image.open(V + code + '/work/' + n + '.png').convert('RGB').crop((x, y, x + w, y + h)) for n in names]
W, H = int(w * z), int(h * z); s = Image.new('RGB', ((W + 6) * len(ims) - 6, H))
for i, im in enumerate(ims): s.paste(im.resize((W, H), Image.LANCZOS), (i * (W + 6), 0))
p = '/tmp/look_%s_%d_%d.jpg' % (code, x, y); s.save(p, quality=90); print(p, s.size)
