#!/usr/bin/env python3
"""Frame pixels over 12, counted in whole numbers (no rounding): the reduction 5 -> 3 by area averaging has weights
3,2 | 1,3,1 | 2,3 (fifths), so 25 x the reduced value is a whole number.  python3 exact12.py CODE...   Reads only."""
import sys, numpy as np
codes = sys.argv[1:]; sys.argv = sys.argv[:1]
import mendcheck as mc
from PIL import Image
def red1(a, axis):
    a = np.moveaxis(a, axis, 0); n = a.shape[0] // 5; b = a.reshape((n, 5) + a.shape[1:])
    o = np.stack([3 * b[:, 0] + 2 * b[:, 1], b[:, 1] + 3 * b[:, 2] + b[:, 3], 2 * b[:, 3] + 3 * b[:, 4]], axis=1).reshape((n * 3,) + a.shape[1:])
    return np.moveaxis(o, 0, axis)
for code in codes:
    alpha = np.asarray(Image.open(mc.alpha_file(code)).convert("L")); wpn = alpha > 0; Ap = mc.rgb(mc.approved_file(code)).astype(np.int64)
    for nm, d in (("before", mc.HERE + "before/" + code + "/"), ("now", mc.HIRES + code + "/out/")):
        P = mc.rgb(mc.three(d)[0]).astype(np.int64); R25 = red1(red1(P, 0), 1); d25 = np.abs(R25 - 25 * Ap).max(axis=2) * wpn
        f = np.abs(mc.reduce_area(P.astype(np.uint8)) - Ap.astype(np.float32)).max(axis=2) * wpn
        print("%-6s %-6s over 12 exactly: %d   at exactly 12: %d   largest %.2f   (in single precision, as I and the maker's file count: over 12: %d)" % (
            code, nm, int((d25 > 300).sum()), int((d25 == 300).sum()), d25.max() / 25.0, int((f > 12).sum())))
