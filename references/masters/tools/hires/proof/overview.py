"""Helper for picking the places: the hi-res fronts reduced, with a ruled grid in hi-res pixels. Reads only; writes work/overview_<n>.jpg.
   python3 overview.py CODE [CODE ...]      (three weapons to a file)"""
import glob, sys
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS = None
H = '/home/user/workspace/mw/hires/'
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
def one(code, s=0.16):
    f = glob.glob(H + code + '/out/*front view at rendered resolution*.png')[0]
    im = Image.open(f).convert('RGB'); W, Hh = im.size
    sm = im.resize((round(W * s), round(Hh * s)), Image.LANCZOS); d = ImageDraw.Draw(sm)
    for x in range(400, W, 400):
        d.line([(x * s, 0), (x * s, sm.size[1])], fill=(255, 255, 255) if x % 800 == 0 else (70, 70, 70), width=1); d.text((x * s + 2, 2), str(x), font=F, fill=(255, 255, 0))
    for y in range(400, Hh, 400):
        d.line([(0, y * s), (sm.size[0], y * s)], fill=(255, 255, 255) if y % 800 == 0 else (70, 70, 70), width=1); d.text((2, y * s + 1), str(y), font=F, fill=(255, 255, 0))
    d.text((6, sm.size[1] - 18), code, font=F, fill=(255, 255, 255))
    return sm
codes = sys.argv[1:]
for i in range(0, len(codes), 3):
    ims = [one(c) for c in codes[i:i + 3]]
    w = sum(m.size[0] for m in ims) + 8 * (len(ims) - 1); h = max(m.size[1] for m in ims)
    out = Image.new('RGB', (w, h), (20, 20, 22)); x = 0
    for m in ims: out.paste(m, (x, 0)); x += m.size[0] + 8
    p = H + 'proof/work/overview_%s.jpg' % '_'.join(codes[i:i + 3]); out.save(p, quality=90); print(p, out.size)
