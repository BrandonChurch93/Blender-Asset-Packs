#!/usr/bin/env python3
"""Lead's own pair count over every high-resolution front, reads only.
E ("black teeth")  = pixels at exactly 0,0,0 where the plain enlargement's brightest channel is over 8, within 3.0 px of the mask's half-cover line (either side).
P ("pale dots")    = pixels under half cover within 6.0 px of the half-cover line whose value is more than 30 levels above BOTH the plain enlargement and the
                     ground colour in some channel.
Pixels of E and P are joined into places when 41 x 41 squares around them touch. A place "of the kind" has both: E >= 5 and P >= 5.
Writes pair_count.json beside this file."""
import sys, os, glob, json, numpy as np, cv2
W = '/home/user/workspace'; HR = W + '/mw/hires'
sys.path.insert(0, HR + '/tools')
import hires as h
G = np.array([110, 110, 112], np.int16)
res = {}
codes = sys.argv[1:] or sorted(os.path.basename(os.path.dirname(os.path.dirname(p))) for p in glob.glob(HR + '/*/out/measures.json'))
for code in codes:
    p = glob.glob(f'{HR}/{code}/out/*front view at rendered resolution*x*.png')[0]
    mp = [q for q in glob.glob(f'{HR}/{code}/out/*front view outline mask*x*.png') if 'closed' not in q][0]
    H = h.rd(p); A = h.rd(h.approved_path(code)); m = cv2.imread(mp, cv2.IMREAD_GRAYSCALE)
    assert m.shape == H.shape[:2], code
    U = np.clip(h.up(A.astype(np.float32), (H.shape[1], H.shape[0])) + 0.5, 0, 255).astype(np.uint8)
    ins = (m >= 128).astype(np.uint8)
    d_in = cv2.distanceTransform(ins, cv2.DIST_L2, 5); d_out = cv2.distanceTransform(1 - ins, cv2.DIST_L2, 5)
    near3 = (d_in <= 3.5) & (d_out <= 3.5)      # centre to centre: 3.0 px of the line = 3.5 from the nearest pixel on the other side
    E = (H.max(axis=2) == 0) & (U.max(axis=2) > 8) & near3
    Hi = H.astype(np.int16)
    over = np.minimum((Hi - U.astype(np.int16)).max(axis=2), (Hi - G).max(axis=2))
    Pm = (ins == 0) & (d_out <= 6.5) & (over > 30)
    both = E | Pm
    places = []
    if both.any():
        n, lab = cv2.connectedComponents(cv2.dilate(both.astype(np.uint8), np.ones((41, 41), np.uint8)))
        ys, xs = np.nonzero(both); ls = lab[ys, xs]; e = E[ys, xs]; q = Pm[ys, xs]
        for i in np.unique(ls):
            s = ls == i
            places.append(dict(box=[int(xs[s].min()), int(ys[s].min()), int(xs[s].max()) + 1, int(ys[s].max()) + 1], black=int(e[s].sum()), pale=int(q[s].sum())))
    places.sort(key=lambda c: -(min(c['black'], c['pale']) * 1000 + c['black'] + c['pale']))
    kind = [c for c in places if c['black'] >= 5 and c['pale'] >= 5]
    res[code] = dict(black_px=int(E.sum()), pale_px=int(Pm.sum()), places=len(places), places_of_the_kind=kind, largest_places=places[:8])
    print(code, 'black', int(E.sum()), 'pale', int(Pm.sum()), 'places', len(places), '| OF THE KIND:', kind, '| next:', '; '.join('%s b%d p%d' % (c['box'], c['black'], c['pale']) for c in places[:5] if c not in kind), flush=True)
    json.dump(res, open(HR + '/lead_try/pair_count.json', 'w'), indent=1)
