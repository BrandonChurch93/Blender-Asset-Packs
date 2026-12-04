#!/usr/bin/env python3
"""Where are the new grey pits? (a pixel under 12 levels off the ground whose 8 neighbours average over 40 off it)
  python3 pits.py CODE [AFTER_DIR]   lists the new ones with before, after, plain enlargement, masks; reads only."""
import sys, json, numpy as np, cv2
code = sys.argv[1]; adir = sys.argv[2] if len(sys.argv) > 2 else None; sys.argv = sys.argv[:1]
import mendcheck as mc
pb, mb, cb = mc.three(mc.HERE + "before/" + code + "/"); pa, _, _ = mc.three((adir.rstrip("/") + "/" + code + "/") if adir else mc.HIRES + code + "/out/")
B = mc.rgb(pb); A = mc.rgb(pa); M = mc.grey(mb); C = mc.grey(cb); Ap = mc.rgb(mc.approved_file(code))
U = np.clip(cv2.resize(Ap.astype(np.float32), (A.shape[1], A.shape[0]), interpolation=cv2.INTER_LANCZOS4) + 0.5, 0, 255).astype(np.uint8)
def pit(P):
    off = np.abs(P.astype(np.int16) - mc.G8.astype(np.int16)).max(axis=2).astype(np.float32)
    nb = (cv2.blur(off, (3, 3)) * 9 - off) / 8
    return (off < 12) & (nb > 40), off
pA, oA = pit(A); pB, oB = pit(B); pU, oU = pit(U)
ys, xs = np.nonzero(pA & ~pB)
rows = [dict(xy=[int(x), int(y)], mask=int(M[y, x]), closed_mask=int(C[y, x]), before=B[y, x].tolist(), after=A[y, x].tolist(), plain=U[y, x].tolist(),
             before_off_ground=int(oB[y, x]), plain_off_ground=int(oU[y, x]), plain_has_a_pit_here=bool(pU[y, x])) for y, x in zip(ys, xs)]
print(json.dumps(dict(new=len(rows), gone=int((pB & ~pA).sum()), plain_enlargement_pits_whole_picture=int(pU.sum()),
                      new_weapon_side=sum(r["mask"] >= 128 for r in rows), new_ground_side_mask_under_128=sum(r["mask"] < 128 for r in rows),
                      new_where_before_was_over_40_off_ground=sum(r["before_off_ground"] > 40 for r in rows),
                      new_where_before_was_12_to_40_off=sum(12 <= r["before_off_ground"] <= 40 for r in rows))))
for r in rows:
    print(r)
