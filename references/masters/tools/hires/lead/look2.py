#!/usr/bin/env python3
"""Lead's eye: one sheet for a window of a high-resolution front: now | plain enlargement (| before the mend, if a copy exists), nearest-neighbour zoom.
  python3 look2.py CODE x0 y0 x1 y1 Z [name]      -> looks/<CODE>_<name>.png        Reads only."""
import sys, os, glob, numpy as np, cv2
W = '/home/user/workspace'; HR = W + '/mw/hires'
sys.path.insert(0, HR + '/tools')
import hires as h
_c = {}
def arrays(code):
    if code not in _c:
        _c.clear()
        p = glob.glob(f'{HR}/{code}/out/*front view at rendered resolution*x*.png')[0]
        H = h.rd(p); A = h.rd(h.approved_path(code))
        U = np.clip(h.up(A.astype(np.float32), (H.shape[1], H.shape[0])) + 0.5, 0, 255).astype(np.uint8)
        b = glob.glob(f'{HR}/second/mendcheck/before/{code}/*front view at rendered resolution*x*.png')
        B = h.rd(b[0]) if b else None
        if B is not None and (B == H).all(): B = None
        _c[code] = (H, U, B)
    return _c[code]
def sheet(code, x0, y0, x1, y1, Z, name):
    H, U, B = arrays(code)
    panes = [('now', H), ('plain enlargement', U)] + ([('before the mend', B)] if B is not None else [])
    out = []
    for t, P in panes:
        c = cv2.resize(P[y0:y1, x0:x1], None, fx=Z, fy=Z, interpolation=cv2.INTER_NEAREST)
        bar = np.full((26, c.shape[1], 3), 255, np.uint8)
        cv2.putText(bar, f'{code} {t} [{x0},{y0},{x1},{y1}] x{Z}', (6, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
        out.append(np.vstack([bar, c])); out.append(np.full((c.shape[0] + 26, 8, 3), 255, np.uint8))
    img = np.hstack(out[:-1])
    os.makedirs(HR + '/lead_try/looks', exist_ok=True)
    p = f'{HR}/lead_try/looks/{code}_{name}.png'
    cv2.imwrite(p, cv2.cvtColor(img, cv2.COLOR_RGB2BGR)); print(p, img.shape[1], 'x', img.shape[0])
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == '--list':      # lines: CODE x0 y0 x1 y1 Z name
        for line in open(a[1]):
            if line.strip() and not line.startswith('#'):
                q = line.split(); sheet(q[0], *[int(v) for v in q[1:5]], int(q[5]), q[6])
    else:
        sheet(a[0], *[int(v) for v in a[1:5]], int(a[5]), a[6] if len(a) > 6 else 'w')
