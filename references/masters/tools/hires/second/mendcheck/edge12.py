#!/usr/bin/env python3
"""Why does my count of frame pixels over 12 lie one off the maker's? Lists the weapon frame pixels whose difference lies within 0.05 of 12.
  python3 edge12.py CODE [REBUILD_DIR]   (with REBUILD_DIR also counts the pixels where my own rebuild differs from the picture in out/). Reads only."""
import sys, numpy as np
code = sys.argv[1]; rb = sys.argv[2] if len(sys.argv) > 2 else None; sys.argv = sys.argv[:1]
import mendcheck as mc
pa, ma, ca = mc.three(mc.HIRES + code + "/out/"); A = mc.rgb(pa); Ap = mc.rgb(mc.approved_file(code))
from PIL import Image
alpha = np.asarray(Image.open(mc.alpha_file(code)).convert("L")); wpn = alpha > 0
R = mc.reduce_area(A); d = np.abs(R - Ap.astype(np.float32)); dm = d.max(axis=2) * wpn
R64 = A.astype(np.float64).reshape(A.shape[0] // 5, 5, A.shape[1] // 5, 5, 3) if False else None
ys, xs = np.nonzero(wpn & (np.abs(dm - 12) < 0.05))
print(code, "over 12 by my measure:", int((dm > 12).sum()), " at 12 or more:", int((dm >= 12).sum()), " over 11.999:", int((dm > 11.999).sum()))
for y, x in zip(ys, xs):
    print("  frame px (%d,%d) difference %.6f  reduced %s approved %s" % (x, y, dm[y, x], np.round(R[y, x], 4).tolist(), Ap[y, x].tolist()))
if rb:
    pr, _, _ = mc.three(rb.rstrip("/") + "/" + code + "/"); Rb = mc.rgb(pr)
    df = (Rb != A).any(axis=2); print("  my rebuild against the picture in out/: %d pixels differ" % int(df.sum()), ("largest %d levels" % int(np.abs(Rb.astype(int) - A.astype(int)).max())) if df.any() else "")
    if df.any():
        yy, xx = np.nonzero(df); print("  at", [[int(x), int(y), Rb[y, x].tolist(), A[y, x].tolist()] for y, x in zip(yy, xx)][:20])
