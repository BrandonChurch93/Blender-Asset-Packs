#!/usr/bin/env python3
"""The frame px over 12 after the mend: is the reduced picture paler or darker than the approved there? Reads only. -> results/paler12.json"""
import sys, json, numpy as np
codes = sys.argv[1:]; sys.argv = sys.argv[:1]
import mendcheck as mc
from exact12 import red1
res = {}
for code in codes:
    al = mc.grey(mc.alpha_file(code)); wpn = al > 0; Ap = mc.rgb(mc.approved_file(code)).astype(np.int64)
    P = mc.rgb(mc.three(mc.HIRES + code + "/out/")[0]).astype(np.int64); D = red1(red1(P, 0), 1) - 25 * Ap
    o = (np.abs(D).max(axis=2) * wpn) > 300; s = D.sum(axis=2)[o]; a = Ap.sum(axis=2)[o] / 3.0
    res[code] = dict(over_12=int(o.sum()), reduced_paler_than_approved=int((s > 0).sum()), darker=int((s < 0).sum()), approved_brightness_there_median=round(float(np.median(a)), 1),
                     approved_under_60=int((a < 60).sum()), approved_over_150=int((a > 150).sum()), mean_difference_of_the_three_channels=round(float(s.mean()) / 75.0, 2))
    print(code, json.dumps(res[code]), flush=True)
json.dump(res, open(mc.HERE + "results/paler12.json", "w"), indent=1)
