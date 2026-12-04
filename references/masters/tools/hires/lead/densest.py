#!/usr/bin/env python3
"""Lead: for the places of pair_count.json of one weapon, find the 80 x 60 window with most black + pale pixels and write look2 list lines."""
import sys, os, glob, json, numpy as np, cv2
W = '/home/user/workspace'; HR = W + '/mw/hires'
sys.path.insert(0, HR + '/tools')
import hires as h
G = np.array([110, 110, 112], np.int16)
code = sys.argv[1]; Z = int(sys.argv[2]); n = int(sys.argv[3])
pc = json.load(open(HR + '/lead_try/pair_count.json'))[code]
p = glob.glob(f'{HR}/{code}/out/*front view at rendered resolution*x*.png')[0]
mp = [q for q in glob.glob(f'{HR}/{code}/out/*front view outline mask*x*.png') if 'closed' not in q][0]
H = h.rd(p); A = h.rd(h.approved_path(code)); m = cv2.imread(mp, cv2.IMREAD_GRAYSCALE)
U = np.clip(h.up(A.astype(np.float32), (H.shape[1], H.shape[0])) + 0.5, 0, 255).astype(np.uint8)
ins = (m >= 128).astype(np.uint8)
d_in = cv2.distanceTransform(ins, cv2.DIST_L2, 5); d_out = cv2.distanceTransform(1 - ins, cv2.DIST_L2, 5)
E = (H.max(axis=2) == 0) & (U.max(axis=2) > 8) & (d_in <= 3.5) & (d_out <= 3.5)
Hi = H.astype(np.int16)
Pm = (ins == 0) & (d_out <= 6.5) & (np.minimum((Hi - U.astype(np.int16)).max(axis=2), (Hi - G).max(axis=2)) > 30)
both = (E | Pm).astype(np.float32)
dens = cv2.boxFilter(both, -1, (80, 60), normalize=False, borderType=cv2.BORDER_CONSTANT)
for i, c in enumerate((pc['places_of_the_kind'] + pc['largest_places'])[:n]):
    x0, y0, x1, y1 = c['box']
    sub = dens[y0:y1, x0:x1]; yy, xx = np.unravel_index(int(sub.argmax()), sub.shape)
    cx, cy = x0 + xx, y0 + yy
    wx0 = max(0, min(H.shape[1] - 80, cx - 40)); wy0 = max(0, min(H.shape[0] - 60, cy - 30))
    print(code, wx0, wy0, wx0 + 80, wy0 + 60, Z, 'p%d_b%d_p%d' % (i, int(E[wy0:wy0 + 60, wx0:wx0 + 80].sum()), int(Pm[wy0:wy0 + 60, wx0:wx0 + 80].sum())))
