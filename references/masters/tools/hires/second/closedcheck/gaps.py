"""300 % panels of closed gaps: picture | plain | closed with raised px red and put-back bridge px blue.  python3 gaps.py CODE  -> picks 3 compact raised places and the largest bridge"""
import sys, numpy as np, cv2, pics
sys.path.insert(0, pics.HI + 'tools'); import closed as C
code = sys.argv[1]; pic, plain, closed = pics.load(code); raised = closed > plain
adds = C.closing_adds(plain >= 128, 2); back = adds & ~raised
def panel(box, zoom, name):
    x0, y0, x1, y1 = box; P = pic[y0:y1, x0:x1]; M = cv2.cvtColor(plain[y0:y1, x0:x1], cv2.COLOR_GRAY2BGR); Cc = cv2.cvtColor(closed[y0:y1, x0:x1], cv2.COLOR_GRAY2BGR)
    Cc[raised[y0:y1, x0:x1]] = (40, 40, 255); Cc[back[y0:y1, x0:x1]] = (255, 120, 0)
    t = [cv2.resize(a, None, fx=zoom, fy=zoom, interpolation=cv2.INTER_NEAREST) for a in (P, M, Cc)]; sep = np.full((t[0].shape[0], 6, 3), (200, 0, 200), np.uint8)
    cv2.imwrite(pics.CC + 'pics/%s_%s.png' % (code, name), np.hstack([t[0], sep, t[1], sep, t[2]]))
    print(code, name, 'box %d,%d-%d,%d' % tuple(box), 'zoom', zoom, 'raised', int(raised[y0:y1, x0:x1].sum()), 'put back', int(back[y0:y1, x0:x1].sum()))
def around(st, i, half=45):
    cx = st[i, 0] + st[i, 2] // 2; cy = st[i, 1] + st[i, 3] // 2; H, W = plain.shape
    x0 = int(min(max(0, cx - half), W - 2 * half)); y0 = int(min(max(0, cy - half), H - 2 * half)); return [x0, y0, x0 + 2 * half, y0 + 2 * half]
if len(sys.argv) > 2:
    for k in range(2, len(sys.argv), 5): panel([int(v) for v in sys.argv[k:k + 4]], 3, sys.argv[k + 4])
else:
    n, lab, st, _ = cv2.connectedComponentsWithStats(raised.astype(np.uint8), connectivity=8)
    ok = [i for i in range(1, n) if st[i, 2] <= 70 and st[i, 3] <= 70]; ok.sort(key=lambda i: -st[i, 4]); took = []
    for i in ok:
        if all(abs(st[i, 0] - st[j, 0]) + abs(st[i, 1] - st[j, 1]) > 300 for j in took): took.append(i)
        if len(took) == 3: break
    for k, i in enumerate(took): print('place', st[i, 4], 'px'); panel(around(st, i), 3, 'gap%d_300' % (k + 1))
    n, lab, st, _ = cv2.connectedComponentsWithStats(back.astype(np.uint8), connectivity=4)
    if n > 1: i = 1 + int(np.argmax(st[1:, 4])); print('bridge', st[i, 4], 'px, box', st[i, :4]); panel(around(st, i), 3, 'bridge_300')
