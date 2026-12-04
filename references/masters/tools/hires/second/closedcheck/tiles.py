"""a region of the closed mask at 100 % in tiles (raised pixels red), for looking:  python3 tiles.py CODE x0 y0 x1 y1 NAME [tile=880]"""
import sys, pics, numpy as np, cv2
a = sys.argv[1:]; code = a[0]; x0, y0, x1, y1 = [int(v) for v in a[1:5]]; name = a[5]; T = int(a[6]) if len(a) > 6 else 880
data = pics.load(code); nx = -(-(x1 - x0) // T); ny = -(-(y1 - y0) // T); tw = -(-(x1 - x0) // nx); th = -(-(y1 - y0) // ny)
for j in range(ny):
    for i in range(nx):
        b = [x0 + i * tw, y0 + j * th, min(x1, x0 + (i + 1) * tw), min(y1, y0 + (j + 1) * th)]
        pics.panel(code, b, 1, '%s_r%dc%d' % (name, j + 1, i + 1), parts='c', data=data)
# the whole region reduced, plain beside closed; raised pixels drawn 3 px fat before reducing so that they stay visible
pic, plain, closed = data; m = plain[y0:y1, x0:x1]; c = closed[y0:y1, x0:x1]; r = cv2.dilate((c > m).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
k = max(1, -(-max(x1 - x0, (y1 - y0)) // 440)); M = cv2.cvtColor(m, cv2.COLOR_GRAY2BGR); C = cv2.cvtColor(c, cv2.COLOR_GRAY2BGR)
sm = lambda im: cv2.resize(im, ((x1 - x0) // k, (y1 - y0) // k), interpolation=cv2.INTER_AREA)
Ms, Cs = sm(M), sm(C); Cs[cv2.resize(r.astype(np.uint8), ((x1 - x0) // k, (y1 - y0) // k), interpolation=cv2.INTER_AREA) > 0] = (40, 40, 255)
cv2.imwrite(pics.CC + 'pics/%s_%s_whole_reduced.png' % (code, name), np.hstack([Ms, np.full((Ms.shape[0], 6, 3), (200, 0, 200), np.uint8), Cs])); print('reduced 1 /', k, nx, 'x', ny, 'tiles of', tw, 'x', th)
