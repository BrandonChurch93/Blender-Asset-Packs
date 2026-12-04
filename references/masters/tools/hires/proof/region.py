# helper: python3 region.py CODE:cx:cy ...  -> work/region.jpg (each 1000x1000 hi-res px shown at half size, grid every 100)
import sys, glob
from PIL import Image, ImageDraw, ImageFont
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 11)
tiles = []
for a in sys.argv[1:]:
    code, cx, cy = a.split(':'); cx, cy = int(cx), int(cy)
    p = glob.glob(f'/home/user/workspace/mw/hires/{code}/out/*front view at rendered resolution*.png')[0]
    im = Image.open(p).convert('RGB')
    x0, y0 = max(0, min(im.width-1000, cx-500)), max(0, min(im.height-1000, cy-500))
    t = im.crop((x0, y0, x0+1000, y0+1000)).resize((500, 500), Image.LANCZOS)
    d = ImageDraw.Draw(t)
    for g in range((x0//100+1)*100, x0+1000, 100):
        d.line([((g-x0)//2, 0), ((g-x0)//2, 500)], fill=(255, 255, 0)); d.text(((g-x0)//2+2, 2), str(g), fill=(255, 255, 0), font=f)
    for g in range((y0//100+1)*100, y0+1000, 100):
        d.line([(0, (g-y0)//2), (500, (g-y0)//2)], fill=(0, 255, 255)); d.text((2, (g-y0)//2+2), str(g), fill=(0, 255, 255), font=f)
    d.text((200, 485), code, fill=(255, 255, 255), font=f)
    tiles.append(t)
n = len(tiles); cols = min(3, n); rows = (n+cols-1)//cols
s = Image.new('RGB', (cols*504, rows*504), (0, 0, 0))
for i, t in enumerate(tiles): s.paste(t, ((i % cols)*504, (i//cols)*504))
s.save('work/region.jpg', quality=90)
