"""Lead's scratch try (read only on everything but this folder): a range-held back-projection in the edge band.
  python3 d.py CODE x0 y0 x1 y1   (hi-res box)
Variants: v1 = band of the plain enlargement on the broken stretches; v2 = v1 then back-projection passes held inside the
approved picture's local range; v3 = the same on the whole edge inside the box."""
import sys, os, glob, json
import numpy as np, cv2
sys.path.insert(0, '/home/user/workspace/mw/hires/tools')
import hires as h, noblend as nb
code = sys.argv[1]; bx = [int(v) for v in sys.argv[2:6]]
B = '/home/user/workspace/mw/hires/second/mendcheck/before/%s/' % code
pic = [f for f in glob.glob(B + '*front view at rendered resolution*x*.png')][0]
msk = [f for f in glob.glob(B + '*outline mask - *x*.png') if 'closed' not in f][0]
P0f = h.rd(pic); m8f = cv2.imread(msk, cv2.IMREAD_GRAYSCALE)
A8f = h.rd(h.approved_path(code)); _, alpha8f, tall = h.load_weapon(code)
assert tall
FH, FW = A8f.shape[:2]; HH, HW = P0f.shape[:2]
g8 = h.G.astype(np.uint8)
# crop on the 3:5 grid, 40 frame px of margin
fx0 = max(0, (int(bx[0] / h.K) - 40) // 3 * 3); fy0 = max(0, (int(bx[1] / h.K) - 40) // 3 * 3)
fx1 = min(FW, -(-(int(bx[2] / h.K) + 40) // 3) * 3); fy1 = min(FH, -(-(int(bx[3] / h.K) + 40) // 3) * 3)
hx0, hy0, hx1, hy1 = fx0 * 5 // 3, fy0 * 5 // 3, fx1 * 5 // 3, fy1 * 5 // 3
A8 = A8f[fy0:fy1, fx0:fx1]; A = A8.astype(np.float32); wpn = alpha8f[fy0:fy1, fx0:fx1] > 0
P0 = P0f[hy0:hy1, hx0:hx1].copy(); m8 = m8f[hy0:hy1, hx0:hx1]
fs = (A.shape[1], A.shape[0]); hs = (P0.shape[1], P0.shape[0])
Ufull = np.clip(h.up(A8f.astype(np.float32), (HW, HH)) + 0.5, 0, 255).astype(np.uint8)
U = Ufull[hy0:hy1, hx0:hx1].astype(np.float32); U8 = Ufull[hy0:hy1, hx0:hx1]
lo, hi = nb.local_range(A8, hs); lo = lo.astype(np.float32); hi = hi.astype(np.float32)
inbox = np.zeros(m8.shape, bool); inbox[bx[1] - hy0:bx[3] - hy0, bx[0] - hx0:bx[2] - hx0] = True
ins = (m8 >= 128)
d_in = cv2.distanceTransform(ins.astype(np.uint8), cv2.DIST_L2, 5) - 0.5       # inside: distance to the line
d_out = cv2.distanceTransform((~ins).astype(np.uint8), cv2.DIST_L2, 5) - 0.5   # outside
dist = np.where(ins, d_in, d_out)
w_across = np.clip((3.5 - dist) / 1.5, 0, 1).astype(np.float32)
diffU = np.abs(P0.astype(np.int16) - U8.astype(np.int16)).max(axis=2)
S0 = ins & (d_in <= 2.0) & (diffU > 40) & inbox
dS = cv2.distanceTransform((~S0).astype(np.uint8), cv2.DIST_L2, 5)
w_along = np.clip((9.0 - dS) / 3.0, 0, 1).astype(np.float32)
ground = (P0 == g8).all(axis=2) & (m8 == 0)
def lockd(P8):
    return (np.abs(h.down(P8.astype(np.float32), fs) - A) * wpn[..., None])
def ibp(w, n=10, m=0.0, start=None):
    P = P0.astype(np.float32) * (1 - w[..., None]) + (U if start is None else start) * w[..., None]
    for it in range(n):
        r = A - h.down(P, fs)
        P += w[..., None] * cv2.resize(r, hs, interpolation=cv2.INTER_LINEAR)
        Pc = np.clip(P, lo - m, hi + m); sel = w > 0
        P[sel] = Pc[sel]
        np.clip(P, 0, 255, out=P); P[ground] = h.G
    P8 = np.clip(P + 0.5, 0, 255).astype(np.uint8); P8[ground] = g8
    return P8
w1 = (w_across * w_along) * inbox; w3 = w_across * inbox
V = {'before': P0}
def wband(full, fade):
    return (np.clip((full + fade - dist) / fade, 0, 1).astype(np.float32)) * inbox
P0c = np.clip(P0.astype(np.float32), lo, hi)
V['v3'] = ibp(w3)
V['v3n30'] = ibp(w3, n=30)
V['v5wide'] = ibp(wband(3.5, 1.5), n=20)
V['v6clipstart'] = ibp(w3, n=10, start=P0c)
V['v7narrow'] = ibp(wband(1.0, 1.5), n=20)
V['v8clipwide'] = ibp(wband(3.5, 1.5), n=20, start=P0c)
V['plain enlargement'] = U8
fb = np.zeros(wpn.shape, bool); fb[max(0, int((bx[1] - hy0) / h.K) - 1):int((bx[3] - hy0) / h.K) + 2, max(0, int((bx[0] - hx0) / h.K) - 1):int((bx[2] - hx0) / h.K) + 2] = True
res = {}
d0full = np.abs(h.down(P0f.astype(np.float32), (FW, FH)) - A8f.astype(np.float32)) * (alpha8f > 0)[..., None]
for name, P8 in V.items():
    d = lockd(P8); dm = d.max(axis=2)
    over = (P8.astype(np.int16) - hi).max(axis=2); under = (lo - P8.astype(np.int16)).max(axis=2); ex = np.maximum(over, under)
    gs = (~ins) & inbox; ws = ins & (d_in <= 2.0) & inbox
    du = np.abs(P8.astype(np.int16) - U8.astype(np.int16)).max(axis=2)
    r = dict(changed=int((P8 != P0).any(axis=2).sum()), crop_largest=round(float(dm.max()), 2), crop_over_12=int((dm > 12).sum()), crop_mean_in_box=round(float(d[fb & wpn].mean()), 4),
             ground_side_beyond_range_over_10=int((gs & (ex > 10)).sum()), over_30=int((gs & (ex > 30)).sum()),
             weapon_side_from_plain_over_40=int((ws & (du > 40)).sum()), over_25=int((ws & (du > 25)).sum()), at_0=int(((P8 == 0).all(axis=2) & inbox).sum()))
    if name != 'plain enlargement':
        dfull = d0full.copy(); dfull[fy0:fy1, fx0:fx1] = d
        dw = dfull[alpha8f > 0]
        r.update(whole_mean=round(float(dw.mean(axis=0).max()), 4), whole_p999=round(float(np.percentile(dw, 99.9, axis=0).max()), 3), whole_largest=round(float(dw.max()), 2), whole_over_12=int((dfull.max(axis=2) > 12).sum()))
    res[name] = r; print(name, r, flush=True)
json.dump(res, open('%s_e.json' % code, 'w'), indent=1)
np.savez_compressed('%s_e.npz' % code, **{k.split(' ')[0]: v for k, v in V.items()}, off=np.array([hx0, hy0]), w1=w1, w3=w3)
print('stretch seed px', int(S0.sum()), 'band px v1', int((w1 > 0).sum()), 'v3', int((w3 > 0).sum()), 'crop hi-res', hx0, hy0, hx1, hy1)
