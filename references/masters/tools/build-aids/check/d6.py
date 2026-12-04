# job D part d: SW218 rows 3306 to 3476, the band of 171 rows with the highest share over all 17 (but each weapon's lowest), BD195's highest band; TR157 row 5985. Reads only.
import json, numpy as np, cv2
B = '/home/user/workspace/access-test/lead/references/build-aids'; I = json.load(open(B + '/index.json')); out = {}
def steps(a):
    p = np.pad(a, 1, mode='edge'); H, Wd = a.shape; lo = np.min([p[dy:dy + H, dx:dx + Wd] for dy in range(3) for dx in range(3)], axis=0)
    edge = (a >= 128) & (lo < 128); return edge.sum(axis=1).astype(np.int64), (edge & (a >= 250) & (lo <= 5)).sum(axis=1).astype(np.int64)
def best_band(e, s, minpx=300):
    ce = np.concatenate([[0], np.cumsum(e)]); cs = np.concatenate([[0], np.cumsum(s)]); n = len(e) - 170; E = ce[171:] - ce[:n]; S = cs[171:] - cs[:n]
    sh = np.where(E >= minpx, S / np.maximum(E, 1), -1); i = int(sh.argmax()); return [i, i + 170, int(S[i]), int(E[i]), round(100 * float(sh[i]), 2)]
for c, w in I['weapons'].items():
    a = cv2.imread(B + '/' + w['folder'].rstrip('/') + '/' + w['views']['front']['mask'], 0); e, s = steps(a); ys = np.nonzero((a >= 128).any(axis=1))[0]
    out[c] = dict(lowest_row=int(ys[-1]), highest_band_rows_steps_outline_percent=best_band(e, s))
    if c == 'SW218': out[c]['rows_3306_to_3476'] = [int(s[3306:3477].sum()), int(e[3306:3477].sum()), round(100.0 * s[3306:3477].sum() / e[3306:3477].sum(), 2)]
    print(c, out[c], flush=True)
w = I['not_approved']['BD195']; a = cv2.imread(B + '/' + w['folder'].rstrip('/') + '/' + w['views']['front']['mask'], 0); e, s = steps(a); ys = np.nonzero((a >= 128).any(axis=1))[0]
out['BD195'] = dict(lowest_row=int(ys[-1]), highest_band_rows_steps_outline_percent=best_band(e, s), lowest_171_rows=[int(s[ys[-1] - 170:ys[-1] + 1].sum()), int(e[ys[-1] - 170:ys[-1] + 1].sum())]); print('BD195', out['BD195'])
v = I['weapons']['TR157']; d = B + '/' + v['folder'].rstrip('/') + '/'; P = cv2.imread(d + v['views']['front']['picture_hires'], cv2.IMREAD_COLOR)
for x0, y0, x1, y1 in ([860, 5890, 1070, 5990], [2600, 5880, 2810, 5980]):
    b = (P[y0:y1, x0:x1] == 0).all(axis=2); r = b.sum(axis=1); out['TR157 %d,%d' % (x0, y0)] = dict(pure_black_px=int(b.sum()), most_in_one_row=[int(r.argmax()) + y0, int(r.max())]); print(out['TR157 %d,%d' % (x0, y0)])
json.dump(out, open('res_d6.json', 'w'), indent=1)
