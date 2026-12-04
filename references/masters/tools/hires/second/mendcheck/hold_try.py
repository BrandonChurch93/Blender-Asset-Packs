#!/usr/bin/env python3
"""Rule (a') of 2:50 AM in my own code on the 2:16 AM file of one weapon: what does it do to the lock? Reads only."""
import sys, json, numpy as np, cv2
code = sys.argv[1]; sys.argv = sys.argv[:1]
import mendcheck as mc
pb, mb, cb = mc.three(mc.HERE + "before/" + code + "/")
B = mc.rgb(pb); M = mc.grey(mb); Ap = mc.rgb(mc.approved_file(code)); al = mc.grey(mc.alpha_file(code)); wpn = al > 0
HH, HW = B.shape[:2]
U8 = np.clip(cv2.resize(Ap.astype(np.float32), (HW, HH), interpolation=cv2.INTER_LANCZOS4) + 0.5, 0, 255).astype(np.uint8)
slo = np.minimum(U8, mc.G8); shi = np.maximum(U8, mc.G8); outside = mc.true_outside(M)
dB = mc.frame_diff(B, Ap, wpn)
r = dict(code=code, before=mc.lock_regions(B, Ap, {"whole weapon": wpn})["whole weapon"])
full = B.copy(); take = outside & ((B < slo) | (B > shi)).any(axis=2); full[take] = np.clip(B[take], slo[take], shi[take])
r["full_clamp"] = dict(changed_px=int(take.sum()), **mc.lock_regions(full, Ap, {"w": wpn})["w"])
C, take, back, n = mc.my_hold(B, slo, shi, outside, Ap, wpn, dB)
dC = mc.frame_diff(C, Ap, wpn)
r["held_at_12"] = dict(rounds=n, put_back_px=int(back.sum()), changed_px=int((C != B).any(axis=2).sum()), frame_px_rose_over_0_5=int((dC > dB + 0.5).sum()), frame_px_rose_over_2=int((dC > dB + 2).sum()),
                       frame_px_rose_over_5=int((dC > dB + 5).sum()), frame_px_fell_over_0_5=int((dC < dB - 0.5).sum()), **mc.lock_regions(C, Ap, {"w": wpn})["w"])
r["run_at"] = mc.now()
print(json.dumps(r))
p = mc.HERE + "results/hold_try.json"; import os
o = json.load(open(p)) if os.path.exists(p) else {}; o[code] = r; json.dump(o, open(p, "w"), indent=1)
