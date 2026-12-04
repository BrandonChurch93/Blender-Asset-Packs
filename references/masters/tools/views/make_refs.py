"""Make the reference pictures for the picture model from the approved front picture (read only).
ref_front.jpg = front, reduced to 1152x2048; ref_front_mirror.jpg = the same, left and right swapped."""
import sys, glob
from PIL import Image, ImageOps
code = sys.argv[1]
A = '/home/user/workspace/wap2/references/approved/'
f = glob.glob(A + 'Fantasy RPG Weapon Pack 2 - %s * final picture - 2160x3840.png' % code)[0]
d = '/home/user/workspace/mw/views/%s/' % code
im = Image.open(f).convert('RGB').resize((1152, 2048), Image.LANCZOS)
im.save(d + 'ref_front.jpg', quality=95)
ImageOps.mirror(im).save(d + 'ref_front_mirror.jpg', quality=95)
print(f)
