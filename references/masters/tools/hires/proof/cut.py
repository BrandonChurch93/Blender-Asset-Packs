"""Helper for the look: cuts a finished sheet into its cells at full size (work/look_<set>_<n>.jpg) so each can be read at 100 %.
   python3 cut.py Sweetheart"""
import glob, sys
from PIL import Image
H = '/home/user/workspace/mw/hires/proof/'
for name in sys.argv[1:]:
    f = glob.glob(H + 'out/*%s front views*' % name)[0]; im = Image.open(f); W, Hh = im.size
    cw = (W - 8) // 3; ch = (Hh - 78 - 44) // 2
    for k in range(6):
        x = (k % 3) * cw; y = 78 + (k // 3) * ch
        im.crop((x, y, x + cw + 8, y + ch)).save(H + 'work/look_%s_%d.jpg' % (name, k + 1), quality=95, subsampling=0)
    im.crop((0, 0, W, 90)).save(H + 'work/look_%s_title.jpg' % name, quality=95); im.crop((0, Hh - 60, W, Hh)).save(H + 'work/look_%s_foot.jpg' % name, quality=95)
    print(f, im.size)
