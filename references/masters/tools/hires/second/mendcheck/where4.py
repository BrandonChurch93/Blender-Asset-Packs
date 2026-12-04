#!/usr/bin/env python3
"""The pixels behind a firing cell of fourth.py: python3 where4.py CODE x0,y0,x1,y1  -> box of the specks, of the black px, counts; reads only."""
import sys, numpy as np, cv2
code = sys.argv[1]; bx = [int(v) for v in sys.argv[2].split(",")]; sys.argv = sys.argv[:1]
import mendcheck as mc
pb, mb, cb = mc.three(mc.HIRES + code + "/out/"); P = mc.rgb(pb); M = mc.grey(mb); Ap = mc.rgb(mc.approved_file(code))
lo, hi = mc.local_range(Ap); x0, y0, x1, y1 = bx
bey = mc.beyond_range(P, lo, hi)[y0:y1, x0:x1]; Pc = P[y0:y1, x0:x1].astype(np.int16); Mc = M[y0:y1, x0:x1]; m = Mc.astype(np.float32) / 255
G = mc.G8.astype(np.int16); ex = np.full(Mc.shape, -1e9, np.float32); pal = np.zeros(Mc.shape, np.float32)
for c in range(3):
    d = (Pc[..., c] - G[c]).astype(np.float32); np.maximum(ex, d - m * (255.0 - G[c]), out=ex); np.maximum(ex, -d - m * G[c], out=ex); pal += d
S = (Mc < 128) & (bey > 30) & (ex > 30)
U = np.clip(cv2.resize(Ap.astype(np.float32), (P.shape[1], P.shape[0]), interpolation=cv2.INTER_LANCZOS4) + 0.5, 0, 255).astype(np.uint8)[y0:y1, x0:x1]
near = (cv2.dilate((M < 128).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0)[y0:y1, x0:x1] & (cv2.dilate((M >= 128).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0)[y0:y1, x0:x1]
K = (Pc == 0).all(axis=2) & (U.max(axis=2) > 8) & near
for nm, X in (("specks over 30", S), ("black px the plain has not", K)):
    ys, xs = np.nonzero(X)
    if not len(xs): print(code, nm, 0); continue
    print(code, nm, len(xs), "box", [int(xs.min()) + x0, int(ys.min()) + y0, int(xs.max()) + x0 + 1, int(ys.max()) + y0 + 1], "paler" if nm[0] == "s" else "", int((pal[ys, xs] > 0).sum()) if nm[0] == "s" else "",
          "mask 0 or 1:", int((Mc[ys, xs] <= 1).sum()), "on the weapon side:", int((Mc[ys, xs] >= 128).sum()),
          "first:", [[int(x) + x0, int(y) + y0, P[y + y0, x + x0].tolist(), U[y, x].tolist(), int(Mc[y, x])] for y, x in list(zip(ys, xs))[:6]])
