"""Make the reference picture for the picture model from the approved front picture (read only).
  python3 make_refs.py CODE     -> <CODE>/ref_front.jpg, the approved picture reduced to 1152x2048 (or 2048x1152 if it is 3840x2160);
  with "strict_front" set in landmarks/<CODE>.json and that take placed, also <CODE>/ref_strict_front.jpg"""
import sys, os
sys.path.insert(0, '/home/user/workspace/mw/views/tools')
import vcommon
from PIL import Image
code = sys.argv[1]; f = vcommon.approved_file(code); d = vcommon.V + code + '/'
for s in ('takes', 'work', 'out'): os.makedirs(d + s, exist_ok=True)
im = Image.open(f).convert('RGB'); im = im.resize((2048, 1152) if im.size[0] > im.size[1] else (1152, 2048), Image.LANCZOS)
im.save(d + 'ref_front.jpg', quality=95); print(f, '->', d + 'ref_front.jpg', im.size)
S = vcommon.settings(code)
if S.get('strict_front'):   # the strict front take, once placed: the reference for the side view of a strict-front weapon
    p = d + 'work/' + S['strict_front'] + '.png'
    if os.path.exists(p):
        Image.open(p).convert('RGB').resize((1152, 2048), Image.LANCZOS).save(d + 'ref_strict_front.jpg', quality=95); print(p, '->', d + 'ref_strict_front.jpg')
