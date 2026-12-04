#!/usr/bin/env python3
"""Lead's test after the package checker's second pass (finding D1): do the means the nine second looks give come out
when the same differences are summed in single precision down one column (numpy mean over axis 0 of an N x 3 float32
array), and the table's means when summed in double? Reads only. Writes lead_try/looks_means.json."""
import sys, os, json, numpy as np, cv2
sys.path.insert(0, '/home/user/workspace/mw/hires/second/mendcheck'); os.chdir('/home/user/workspace/mw/hires/second/mendcheck')
sys.argv = sys.argv[:1]
import mendcheck as mc
LOOK = dict(SW190='0.132', SW127='0.1248', BD191='0.1225', BD197='0.1295', BD77='0.1222', BD140='0.1463', TR287='0.128', BD195A='0.1421', BD195B='0.1429')
out = {}
for code, look in LOOK.items():
    try:
        pb, mb, cb = mc.three(mc.HIRES + code + '/out/')
        P = mc.rgb(pb); Ap = mc.rgb(mc.approved_file(code)); wpn = mc.grey(mc.alpha_file(code)) > 0
        d = np.abs(mc.reduce_area(P) - Ap.astype(np.float32))[wpn]            # N x 3, float32
        single_col = float(d.mean(axis=0).max()); single_pair = float(max(d[:, c].mean() for c in range(3)))
        double = float(d.astype(np.float64).mean(axis=0).max())
        out[code] = dict(look_gives=look, weapon_px=int(wpn.sum()), single_precision_column_sum=round(single_col, 5), single_precision_pairwise=round(single_pair, 5), double=round(double, 5))
    except Exception as ex:
        out[code] = dict(look_gives=look, error=repr(ex)[:200])
    print(code, out[code], flush=True)
json.dump(out, open('/home/user/workspace/mw/hires/lead_try/looks_means.json', 'w'), indent=1)
