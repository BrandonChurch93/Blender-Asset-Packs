"""Round 2 drift check: what changed in BDBG4A and BDBG4B outside the aurora, measured against BDBG4.

    python3 /home/user/workspace/mw/bdbg2/drift.py

The weapon mask comes from the starting picture of round 1 (mw/bdbg/base/lineup.png against its plain stage),
shrunk by 8 px so that rim light on the edges does not count. Writes drift.json.
"""
import json, sys
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, '/home/user/workspace/mw/bdbg')
import bases

L = json.load(open('/home/user/workspace/mw/bdbg/base/lineup.json'))
base = np.asarray(Image.open('/home/user/workspace/mw/bdbg/base/lineup.png').convert('RGB')).astype(int)
st = np.asarray(bases.stage().convert('RGB')).astype(int)
raw = (np.abs(base - st).sum(2) > 24)
P = {c: np.asarray(Image.open(p).convert('RGB')).astype(np.float32) for c, p in
     (('BDBG4', '/home/user/workspace/mw/bdbg/raw/BDBG4.png'), ('BDBG4A', 'raw/BDBG4A.png'), ('BDBG4B', 'raw/BDBG4B.png'))}
gray = {c: a.mean(2) for c, a in P.items()}

def shift(a, b):
    """whole-pixel shift of b against a by phase correlation of the edges"""
    def edges(g):
        gy, gx = np.gradient(g); e = np.hypot(gx, gy); return e - e.mean()
    A = np.fft.fft2(edges(a)); B = np.fft.fft2(edges(b))
    R = A * np.conj(B); R /= np.abs(R) + 1e-6
    r = np.fft.ifft2(R).real
    dy, dx = np.unravel_index(np.argmax(r), r.shape)
    if dy > a.shape[0] // 2: dy -= a.shape[0]
    if dx > a.shape[1] // 2: dx -= a.shape[1]
    return int(dx), int(dy), float(r.max())

out = {}
for v in ('BDBG4A', 'BDBG4B'):
    res = {}
    for c in L['order']:
        x0, y0, x1, y1 = L['boxes'][c]
        m = np.zeros(raw.shape, bool); m[y0:y1, x0:x1] = raw[y0:y1, x0:x1]
        mi = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(17))
        m8 = np.asarray(mi) > 128
        d = np.abs(P[v] - P['BDBG4']).mean(2)
        pad = 12
        sx, sy, pk = shift(gray['BDBG4'][y0 - pad:y1 + pad, x0 - pad:x1 + pad] * 1.0, gray[v][y0 - pad:y1 + pad, x0 - pad:x1 + pad] * 1.0)
        res[c] = dict(mask_px=int(m8.sum()), mean_diff=round(float(d[m8].mean()), 2), p95_diff=round(float(np.percentile(d[m8], 95)), 1),
                      share_over_25=round(float((d[m8] > 25).mean() * 100), 2), shift_px=[sx, sy], peak=round(pk, 3))
    allm = np.zeros(raw.shape, bool)
    for c in L['order']:
        x0, y0, x1, y1 = L['boxes'][c]; allm[y0:y1, x0:x1] |= raw[y0:y1, x0:x1]
    d = np.abs(P[v] - P['BDBG4']).mean(2)
    sky = np.zeros(raw.shape, bool); sky[:1230] = True; sky &= ~np.asarray(Image.fromarray((allm * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(25))) .astype(bool)
    floor = np.zeros(raw.shape, bool); floor[1310:] = True
    res['_sky_mean_diff'] = round(float(d[sky].mean()), 1)
    res['_floor_mean_diff'] = round(float(d[floor].mean()), 1)
    # brightness and colour of the floor: is the reflection still there, and stronger
    for nm, k in (('BDBG4', 'BDBG4'), (v, v)):
        f = P[k][1310:]
        res['_floor_mean_rgb_' + nm] = [round(float(f[..., i].mean()), 1) for i in range(3)]
    out[v] = res
json.dump(out, open('drift.json', 'w'), indent=1)
for v, res in out.items():
    print(v)
    for c in L['order']: print('  ', c, res[c])
    print('  ', {k: res[k] for k in res if k.startswith('_')})
