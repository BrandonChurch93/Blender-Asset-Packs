"""pictures for the closed-mask check: picture | plain mask | closed mask with the raised pixels coloured (red), same box, same zoom.
  python3 pics.py CODE x0 y0 x1 y1 ZOOM NAME [gap]   -> pics/CODE_NAME.png   (box in file pixels; ZOOM 1 = 100 %, 3 = 300 %, nearest neighbour)"""
import sys, glob, json, numpy as np, cv2
HI = '/home/user/workspace/mw/hires/'; CC = HI + 'second/closedcheck/'
def load(code, gap=2, guard='cuts'):
    od = HI + code + '/out/'
    pm = [p for p in glob.glob(od + '* front view outline mask* - *.png') if 'closed for tracing' not in p][0]
    pic = cv2.imread(glob.glob(od + '* front view at rendered resolution* - *.png')[0], cv2.IMREAD_COLOR)
    d = CC + code + '/' + ('' if (gap, guard) == (2, 'cuts') else 'gap%d_value255_%s/' % (gap, guard))
    return pic, cv2.imread(pm, 0), cv2.imread(glob.glob(d + '*closed for tracing*.png')[0], 0)
def panel(code, box, zoom, name, gap=2, parts='pmc', data=None):
    pic, plain, closed = data or load(code, gap); x0, y0, x1, y1 = box
    P = pic[y0:y1, x0:x1]; m = plain[y0:y1, x0:x1]; c = closed[y0:y1, x0:x1]; r = c > m
    M = cv2.cvtColor(m, cv2.COLOR_GRAY2BGR); C = cv2.cvtColor(c, cv2.COLOR_GRAY2BGR); C[r] = (40, 40, 255)
    tiles = [dict(p=P, m=M, c=C)[k] for k in parts]
    tiles = [cv2.resize(t, None, fx=zoom, fy=zoom, interpolation=cv2.INTER_NEAREST) for t in tiles]
    sep = np.full((tiles[0].shape[0], 6, 3), (200, 0, 200), np.uint8); row = []
    for t in tiles: row += [t, sep]
    out = np.hstack(row[:-1]); cv2.imwrite(CC + 'pics/%s_%s.png' % (code, name), out)
    print(code, name, 'box', box, 'zoom', zoom, 'raised px in box', int(r.sum()), 'image', out.shape[1], 'x', out.shape[0])
if __name__ == '__main__':
    a = sys.argv[1:]; panel(a[0], [int(v) for v in a[1:5]], float(a[5]), a[6], int(a[7]) if len(a) > 7 else 2)
