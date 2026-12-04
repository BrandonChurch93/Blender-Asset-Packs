"""Lead check: where a side view's picture shows the weapon but its hard mask does not.
  python3 lead/mask_miss.py [CODE ...]
For every view in profiles/out/<CODE>/... landmarks.json 'files' that has a hard mask (0/255):
  S = picture pixels more than T levels (largest channel) off the exact ground 110,110,112
  D = distance (px) from the mask.  Reports S pixels with D > 3 (beyond the soft fringe), clusters and boxes."""
import sys, json, glob, numpy as np, cv2
from PIL import Image
CODES = sys.argv[1:] or ['SW184','SW190','SW218','SW127','SW187','SW216','BD191','BD197','BD201','BD77','BD140','TR251','TR287','TR284','TR157','TR94','TR54']
G = np.array([110,110,112])
out = {}
for c in CODES:
    L = json.load(open(glob.glob(f'profiles/out/{c}/*landmarks.json')[0]))
    for view, f in L['files'].items():
        m = np.asarray(Image.open(f['mask']).convert('L'))
        hard = set(np.unique(m).tolist()) <= {0, 255}
        if not hard: continue
        p = np.asarray(Image.open(f['picture']).convert('RGB')).astype(np.int16)
        if p.shape[:2] != m.shape: m = np.ascontiguousarray(m.T[::-1])   # a lying weapon: the work mask is turned back as profiles.py does (rot90)
        d = np.abs(p - G).max(2)
        D = cv2.distanceTransform((m == 0).astype(np.uint8), cv2.DIST_L2, 5)
        res = {}
        for T in (12, 6):
            S = (d > T) & (D > 3)
            n, lab, st, cen = cv2.connectedComponentsWithStats(S.astype(np.uint8), 8)
            big = [(int(st[i,4]), [int(st[i,0]), int(st[i,1]), int(st[i,0]+st[i,2]), int(st[i,1]+st[i,3])], round(float(D[lab==i].max()),1)) for i in range(1,n) if st[i,4] >= 30]
            big.sort(reverse=True)
            res[T] = {'px': int(S.sum()), 'clusters_30px_up': len(big), 'largest': big[:8]}
        res['mask_px'] = int((m>0).sum()); res['support_px'] = int((d>0).sum())
        out[f'{c} {view}'] = res
        print(c, view, 'mask px', res['mask_px'], '| picture >12 levels off ground and >3 px from the mask:', res[12]['px'], 'px,', res[12]['clusters_30px_up'], 'clusters of 30 px up |', '>6 levels:', res[6]['px'], 'px,', res[6]['clusters_30px_up'], 'clusters')
        for a, box, far in res[12]['largest'][:5]: print('     ', a, 'px', box, 'farthest', far, 'px from the mask')
json.dump(out, open('lead/mask_miss.json','w'), indent=1)
