import sys, numpy as np, cv2
code = sys.argv[1]; x0, y0, x1, y1 = [int(v) for v in sys.argv[2:6]]; Z = int(sys.argv[6]) if len(sys.argv) > 6 else 5
names = sys.argv[7].split(',') if len(sys.argv) > 7 else ['before', 'v2', 'v3', 'v4', 'plain']
d = np.load('%s_d.npz' % code); ox, oy = d['off']
tiles = []
for n in names:
    P = d[n][y0 - oy:y1 - oy, x0 - ox:x1 - ox]
    t = cv2.resize(P, None, fx=Z, fy=Z, interpolation=cv2.INTER_NEAREST)
    bar = np.full((22, t.shape[1], 3), 20, np.uint8); cv2.putText(bar, n, (6, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (240, 240, 240), 1, cv2.LINE_AA)
    tiles.append(np.vstack([bar, t]))
cols = 3 if len(tiles) > 4 else 2
rows = []
for i in range(0, len(tiles), cols):
    r = tiles[i:i + cols]
    while len(r) < cols: r.append(np.full_like(tiles[0], 20))
    rows.append(np.hstack([np.hstack([t, np.full((t.shape[0], 6, 3), 20, np.uint8)]) for t in r]))
S = np.vstack(rows); cv2.imwrite(sys.argv[8] if len(sys.argv) > 8 else '%s_look.png' % code, cv2.cvtColor(S, cv2.COLOR_RGB2BGR)); print(S.shape)
