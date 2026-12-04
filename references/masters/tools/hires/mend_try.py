"""Tries of a mend at the named places, on the picture as it was before the mend. Read only; prints, writes ../mend_try.json.
  python3 mend_try.py CODE...
a = as built (band along the hard cut-out edge given the plain enlargement, both sides of the edge)
b = ground-side rule only, inside the named boxes (mask 0 or 1, beyond the approved's local range and the span ground..plain by more than 10)
c = every pixel under half cover inside the named boxes brought into the span ground..plain enlargement (no threshold)"""
import sys, os, json, glob
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hires as h, noblend as nb, ground_rule as gr
res = {}
for code in sys.argv[1:]:
    jobs = [j for j in json.load(open(h.MEND_P))[code] if not j.get("masks_only")]
    pat = "*front view at rendered resolution*x*.png"
    old = h.rd(glob.glob(os.path.join(h.OUT, code, "work", "before_mend", pat))[0])
    built = h.rd(glob.glob(os.path.join(h.OUT, code, "out", pat))[0])
    m8 = cv2.imread(glob.glob(os.path.join(h.OUT, code, "work", "before_mend", "*outline mask - *x*.png"))[0], cv2.IMREAD_GRAYSCALE)
    A8 = h.rd(h.approved_path(code)); _, alpha8, tall = h.load_weapon(code)
    if not tall: alpha8 = np.ascontiguousarray(alpha8.T)
    FH, FW = A8.shape[:2]; HH, HW = old.shape[:2]
    U8 = np.clip(h.up(A8.astype(np.float32), (HW, HH)) + 0.5, 0, 255).astype(np.uint8)
    lo, hi = nb.local_range(A8, (HW, HH)); A = A8.astype(np.float32); wpn = alpha8 > 0
    inbox = np.zeros((HH, HW), bool)
    for j in jobs:
        x0, y0, x1, y1 = j["box"]; inbox[y0:y1, x0:x1] = True
    g8 = h.G.astype(np.uint8); slo = np.minimum(U8, g8); shi = np.maximum(U8, g8)
    nb_, take, _ = gr.apply(old, U8, m8, lo, hi)
    vb = old.copy(); s = take & inbox; vb[s] = nb_[s]
    vc = old.copy(); s = (m8 < 128) & inbox; vc[s] = np.clip(old[s], slo[s], shi[s])
    out = {}; tries = [("before", old), ("a_band_as_built", built), ("b_ground_side_rule_in_boxes", vb), ("c_all_under_half_cover_in_boxes", vc)]
    Uf = h.up(A8.astype(np.float32), (HW, HH)); gnd = (old == g8).all(axis=2) & (m8 == 0)
    for mode in ("channel", "line", "none"):
        h.MEND_CLAMP = mode; P = old.copy()
        h.edge_mend(code, P, Uf, m8, A8, alpha8, True, gnd)               # pictures here are already upright as in the file
        tries.append(("band_clamp_" + mode, P))
    del Uf
    for name, P in tries:
        L, _ = gr.lock_numbers(P, A, wpn, (FW, FH))
        ex1, _ = nb.excess(P, m8); over, under = nb.beyond(P, lo, hi)
        e = np.minimum(np.maximum(over, under).astype(np.float32), ex1) * (m8 <= 1) * inbox
        dark = ((lo - P.astype(np.int16)).max(axis=2) > 10) & inbox
        d_ = U8.astype(np.int16) - P.astype(np.int16); chg = (P != old).any(axis=2)
        L["changed_px_hue_shifted_against_plain"] = int((chg & (d_.max(axis=2) > 8) & (d_.min(axis=2) < d_.max(axis=2) - 8)).sum())
        L.update(changed_px=int((P != old).any(axis=2).sum()), ground_side_new_over_10=int((e > 10).sum()), ground_side_new_over_30=int((e > 30).sum()),
                 px_darker_than_approved_local_lowest_by_over_10=int(dark.sum()), px_at_0_in_boxes=int(((P == 0).all(axis=2) & inbox).sum()))
        out[name] = L; print(code, name, L, flush=True)
    res[code] = out
p = os.path.join(h.OUT, "mend_try.json"); old_ = json.load(open(p)) if os.path.exists(p) else {}
old_.update(res); json.dump(old_, open(p, "w"), indent=1)
