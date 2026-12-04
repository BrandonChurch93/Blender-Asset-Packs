"""bardic_worker, Dec 4 2026. 400 % looks for the closed-mask test. Left: the picture. Right: the plain mask in grey (black 0, white 255)
with the pixels closed_from_plain raised drawn red. One picture pixel = 4x4 screen pixels, no smoothing.
    python3 closedlook.py CODE x0 y0 x1 y1 name      (box in hi-res px; a box larger than 180 x 185 is cut into tiles, the 3 with most red kept)
Reads the raised set kept by closedtest.py in closedtest_tmp/. Writes look4_<CODE>_<name>[_n].png here."""
import sys, glob, numpy as np
from PIL import Image, ImageDraw
Image.MAX_IMAGE_PIXELS = None
HI = '/home/user/workspace/mw/hires/'; ME = '/home/user/workspace/mw/build_aids/check/'
TW, TH, Z = 180, 185, 4
def load(code):
    od = HI + code + '/out/'
    pm = [p for p in glob.glob(od + '* front view outline mask* - *.png') if 'closed for tracing' not in p][0]
    pp = glob.glob(od + '* front view at rendered resolution* - *.png')[0]
    z = np.load(ME + 'closedtest_tmp/' + code + '.npz'); shape = tuple(z['shape'])
    raised = np.unpackbits(z['raised'])[:shape[0] * shape[1]].reshape(shape).astype(bool)
    return Image.open(pp).convert('RGB'), Image.open(pm), raised
def tile(pic, plain, raised, x0, y0, out, mark=None):
    H, W = raised.shape
    x0 = max(0, min(W - TW, x0)); y0 = max(0, min(H - TH, y0)); bx = (x0, y0, x0 + TW, y0 + TH)
    a = np.array(pic.crop(bx)); m = np.array(plain.crop(bx)); r = raised[y0:y0 + TH, x0:x0 + TW]
    g = np.stack([m, m, m], 2); g[r] = (255, 0, 0)
    up = lambda v: np.repeat(np.repeat(v, Z, 0), Z, 1)
    canvas = np.full((TH * Z, TW * Z * 2 + 10, 3), 40, np.uint8); canvas[:, :TW * Z] = up(a); canvas[:, TW * Z + 10:] = up(g)
    im = Image.fromarray(canvas)
    if mark:
        d = ImageDraw.Draw(im)
        for off in (0, TW * Z + 10):
            d.rectangle([off + (mark[0] - x0) * Z - 3, (mark[1] - y0) * Z - 3, off + (mark[2] - x0) * Z + 2, (mark[3] - y0) * Z + 2], outline=(0, 255, 255))
    im.save(out); print(out, 'box', bx, 'red px', int(r.sum()))
if __name__ == '__main__':
    code = sys.argv[1]; x0, y0, x1, y1 = map(int, sys.argv[2:6]); name = sys.argv[6]
    pic, plain, raised = load(code)
    if x1 - x0 <= TW - 8 and y1 - y0 <= TH - 8:
        tile(pic, plain, raised, (x0 + x1) // 2 - TW // 2, (y0 + y1) // 2 - TH // 2, ME + 'look4_%s_%s.png' % (code, name), mark=(x0, y0, x1, y1) if '--mark' in sys.argv else None)
    else:
        ts = []
        for ty in range(y0 - 4, y1, TH - 10):
            for tx in range(x0 - 4, x1, TW - 10):
                ts.append((int(raised[max(0, ty):ty + TH, max(0, tx):tx + TW].sum()), tx, ty))
        ts.sort(reverse=True)
        for i, (n, tx, ty) in enumerate(ts[:3]): tile(pic, plain, raised, tx, ty, ME + 'look4_%s_%s_%d.png' % (code, name, i + 1))
