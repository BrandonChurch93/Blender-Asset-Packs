# job C part f: the README's "hard at the lower end" shares, counted again on the package's approved masks. Reads only.
# The definition is the lead's words: outline pixel = cover 128 or more with a pixel under 128 among its 8 neighbours;
# a step from full straight to none = that pixel at 250 or more and its lowest neighbour at 5 or less; lower end = the weapon's lowest 171 rows.
import json, glob, numpy as np, cv2
B = '/home/user/workspace/access-test/lead/references/build-aids'; I = json.load(open(B + '/index.json')); out = {}
for c, w in I['weapons'].items():
    a = cv2.imread(B + '/' + w['folder'].rstrip('/') + '/' + w['views']['front']['mask'], cv2.IMREAD_GRAYSCALE)
    p = np.pad(a, 1, mode='edge'); H, Wd = a.shape
    lo = np.min([p[dy:dy + H, dx:dx + Wd] for dy in range(3) for dx in range(3)], axis=0)
    edge = (a >= 128) & (lo < 128); step = edge & (a >= 250) & (lo <= 5)
    ys = np.nonzero((a >= 128).any(axis=1))[0]; y0, y1 = int(ys[0]), int(ys[-1])
    rows = np.arange(H)[:, None]; low = (rows >= y1 - 170) & (rows <= y1); top = (rows >= y0) & (rows < y0 + 171)
    def sh(b): n = int((edge & b).sum()); s = int((step & b).sum()); return [s, n, round(100.0 * s / max(n, 1), 3)]
    out[c] = dict(size=[Wd, H], rows=[y0, y1], low=sh(low), not_low=sh(~low), top=sh(top), middle=sh(~low & ~top))
    print(c, out[c], flush=True)
json.dump(out, open('res_fhard.json', 'w'), indent=1)
