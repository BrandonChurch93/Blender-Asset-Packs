"""Lead check: rows where a side view's hard mask is clearly narrower than what the picture shows.
  python3 lead/mask_narrow.py [CODE ...]
Per connected piece of the mask (grown by 10 px), per row: picture pixels more than 12 levels off the exact ground
that the mask does not hold ("excess"), against the mask's own pixels in that row. Lists row ranges (20 rows up)
where the excess is at least 5 px and at least 25 % of the mask's width."""
import sys, json, glob, numpy as np, cv2
from PIL import Image
CODES = sys.argv[1:] or ['SW184','SW218','SW127','SW187','SW216','BD191','BD197','BD201','BD77','BD140','TR251','TR287','TR284','TR157','TR94','TR54','SW190']
G = np.array([110,110,112]); out = {}
for c in CODES:
    L = json.load(open(glob.glob(f'profiles/out/{c}/*landmarks.json')[0]))
    for view, f in L['files'].items():
        m = np.asarray(Image.open(f['mask']).convert('L'))
        if not set(np.unique(m).tolist()) <= {0, 255}: continue
        p = np.asarray(Image.open(f['picture']).convert('RGB')).astype(np.int16)
        if p.shape[:2] != m.shape: m = np.ascontiguousarray(m.T[::-1])
        d = np.abs(p - G).max(2)
        near = cv2.dilate((m > 0).astype(np.uint8), np.ones((21, 21), np.uint8))
        n, lab = cv2.connectedComponents(near, connectivity=8)
        found = []
        for i in range(1, n):
            reg = lab == i
            ys, xs = np.where(reg)
            if len(ys) < 400: continue
            y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
            R = reg[y0:y1, x0:x1]
            mk = (m[y0:y1, x0:x1] > 0) & R
            ex = (d[y0:y1, x0:x1] > 12) & R & ~mk
            wm = mk.sum(1); we = ex.sum(1)
            bad = (we >= 5) & (we >= 0.25 * np.maximum(wm, 1))
            # runs of bad rows
            r = 0
            while r < len(bad):
                if bad[r]:
                    s = r
                    while r < len(bad) and bad[r]: r += 1
                    if r - s >= 20:
                        cols = np.where(ex[s:r].any(0))[0]
                        found.append({'rows': [int(y0 + s), int(y0 + r - 1)], 'cols': [int(x0 + cols.min()), int(x0 + cols.max())],
                                      'mask_width_median': float(np.median(wm[s:r])), 'missed_px_per_row_median': float(np.median(we[s:r]))})
                else: r += 1
        out[f'{c} {view}'] = found
        print(c, view, len(found), 'places')
        for q in found: print('    rows', q['rows'], 'cols', q['cols'], '| mask width', q['mask_width_median'], 'px, picture shows', q['missed_px_per_row_median'], 'px more')
json.dump(out, open('lead/mask_narrow.json', 'w'), indent=1)
