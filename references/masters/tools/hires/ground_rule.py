"""The ground-side rule, as a dry run: what it would change in a built front and what that does to the lock.
Reads the files in ../CODE/out/ and the approved picture. Writes ../ground_rule_dry.json only; no picture is written.

  python3 ground_rule.py CODE...

The rule (shaped to the lead's conditions of December 4, 2026, 2:23 AM Mountain Time):
- It looks only at pixels on the ground side of the outline: outline mask 0 or 1 of 255 (under half a percent of cover;
  the lead allows anything under half cover, this is narrower so that thin, half-clear parts keep their detail).
- A pixel is taken when it is beyond anything the approved picture has within one frame pixel (3 x 3) by more than T
  levels in a channel, and also more than T outside the span between the exact ground and the approved picture plainly
  enlarged (Lanczos) at that pixel.
- A taken pixel is moved, channel by channel, to the nearest value inside that span (ground .. plain enlargement).
  Nothing is invented; nothing ends brighter or darker than both.
- The masks are not touched. Pixels at half cover or more are not touched. A mask of 0 already means exact ground and
  still does (a taken pixel has mask 1).
Then the lock is measured again, the same way hires.py measures it."""
import sys, os, json, glob
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hires as h, noblend as nb

T = 10


def lock_numbers(P8, A, wpn, size):
    d = np.abs(h.down(P8.astype(np.float32), size) - A)
    dw = d[wpn]
    r = dict(mean=round(float(dw.mean(axis=0).max()), 4), p999=round(float(np.percentile(dw, 99.9, axis=0).max()), 3),
             largest=round(float(dw.max()), 2), px_over_largest_limit=int(((d.max(axis=2) * wpn) > h.LOCK["max"]).sum()))
    return r, d.max(axis=2) * wpn


def apply(H8, U8, m8, lo, hi, t=T):
    """Returns (new picture, taken mask). H8 is not changed."""
    g8 = h.G.astype(np.uint8)
    Hi = H8.astype(np.int16)
    beyond = np.maximum((Hi - hi).max(axis=2), (lo - Hi).max(axis=2))
    slo = np.minimum(U8, g8); shi = np.maximum(U8, g8)
    outspan = np.maximum((Hi - shi).max(axis=2), (slo.astype(np.int16) - Hi).max(axis=2))
    take = (m8 <= 1) & (beyond > t) & (outspan > t)
    new = H8.copy()
    new[take] = np.clip(H8[take], slo[take], shi[take])
    left = (m8 > 1) & (m8 < 128) & (beyond > t) & (outspan > t)          # the same sort under half cover, not touched
    return new, take, int(left.sum())


def one(code, before=False):
    pic, msk, cls = nb.files(code)
    if before:                                                             # the picture as it was before a named-place mend
        pic = glob.glob(os.path.join(h.OUT, code, "work", "before_mend", "*front view at rendered resolution*x*.png"))[0]
        msk = glob.glob(os.path.join(h.OUT, code, "work", "before_mend", "*outline mask - *x*.png"))[0]
    H8 = h.rd(pic); m8 = cv2.imread(msk, cv2.IMREAD_GRAYSCALE)
    A8 = h.rd(h.approved_path(code))
    _, alpha8, tall = h.load_weapon(code)
    if not tall:
        alpha8 = np.ascontiguousarray(alpha8.T)
    FH, FW = A8.shape[:2]; HH, HW = H8.shape[:2]
    U8 = np.clip(h.up(A8.astype(np.float32), (HW, HH)) + 0.5, 0, 255).astype(np.uint8)
    lo, hi = nb.local_range(A8, (HW, HH))
    A = A8.astype(np.float32); wpn = alpha8 > 0
    before, d0 = lock_numbers(H8, A, wpn, (FW, FH))
    new, take, left = apply(H8, U8, m8, lo, hi)
    after, d1 = lock_numbers(new, A, wpn, (FW, FH))
    ch = (new != H8).any(axis=2)
    diff = new.astype(np.int16) - H8.astype(np.int16)
    r = dict(code=code, t=T, taken_px=int(take.sum()), changed_px=int(ch.sum()),
             made_darker_px=int((ch & (diff.min(axis=2) < 0) & (diff.max(axis=2) <= 0)).sum()), made_brighter_px=int((ch & (diff.max(axis=2) > 0) & (diff.min(axis=2) >= 0)).sum()),
             largest_change=int(np.abs(diff).max()), set_to_exact_ground_px=int((ch & (new == h.G.astype(np.uint8)).all(axis=2)).sum()),
             changed_at_half_cover_or_more_px=int((ch & (m8 >= 128)).sum()), changed_where_mask_0_px=int((ch & (m8 == 0)).sum()),
             same_sort_under_half_cover_left_alone_px=left,
             mask_0_but_not_ground_px_after=int(((m8 == 0) & (new != h.G.astype(np.uint8)).any(axis=2)).sum()),
             lock_before=before, lock_after=after,
             frame_px_worse_by_over_1=int(((d1 - d0) > 1).sum()), frame_px_better_by_over_1=int(((d0 - d1) > 1).sum()),
             largest_worsening_at_a_frame_px=round(float((d1 - d0).max()), 2))
    # what is left of the count of noblend.py (rule 2) after it
    ex1, _ = nb.excess(new, m8); over, under = nb.beyond(new, lo, hi)
    e = np.minimum(np.maximum(over, under).astype(np.float32), ex1) * (m8 <= 1)
    r["ground_side_new_after"] = dict(over_10=int((e > 10).sum()), over_30=int((e > 30).sum()))
    n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(ch.astype(np.uint8), np.ones((81, 81), np.uint8)), connectivity=8)
    bx = []
    for i in range(1, n):
        sel = (lab == i) & ch
        ys, xs = np.nonzero(sel)
        bx.append(dict(box=[int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1], px=int(sel.sum())))
    bx.sort(key=lambda b: -b["px"])
    r["boxes"] = bx
    return r


if __name__ == "__main__":
    p = os.path.join(h.OUT, "ground_rule_dry.json")
    res = json.load(open(p)) if os.path.exists(p) else {}
    before = "--before" in sys.argv                                        # read ../CODE/work/before_mend/ and file under CODE_before
    for code in [a for a in sys.argv[1:] if not a.startswith("--")]:
        r = one(code, before)
        if before:
            code = code + "_before"
        res[code] = r
        b, a = r["lock_before"], r["lock_after"]
        print(f"{code}: would change {r['changed_px']} px (darker {r['made_darker_px']}, brighter {r['made_brighter_px']}, to exact ground {r['set_to_exact_ground_px']}), largest change {r['largest_change']}, {len(r['boxes'])} boxes; "
              f"lock mean {b['mean']:.4f} -> {a['mean']:.4f}, 99.9th {b['p999']:.3f} -> {a['p999']:.3f}, largest {b['largest']:.2f} -> {a['largest']:.2f}, px over 12: {b['px_over_largest_limit']} -> {a['px_over_largest_limit']}; "
              f"frame px worse by >1: {r['frame_px_worse_by_over_1']} (worst +{r['largest_worsening_at_a_frame_px']}), better by >1: {r['frame_px_better_by_over_1']}; "
              f"left after: over 10 {r['ground_side_new_after']['over_10']}, over 30 {r['ground_side_new_after']['over_30']}; same sort under half cover left alone {r['same_sort_under_half_cover_left_alone_px']}", flush=True)
        json.dump(res, open(p, "w"), indent=1)
