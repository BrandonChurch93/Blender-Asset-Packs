#!/usr/bin/env python3
"""Why a front view fails the "largest" number of the lock. Reads the built pictures; changes nothing.

  why_largest.py CODE ...   -> mw/hires/why_largest.json (one entry per code), a table on screen

Reduction by area from 5 to 3 pixels does not mix across blocks: frame pixels 3k..3k+2 are made of hi-res pixels
5k..5k+4 and of no others. So each 3x3 block of frame pixels has its own 25 hi-res pixels, and "can any picture give
this block back" is a small exact question (a linear program), asked here per failing block and channel:
  best_as_built : the smallest largest-difference over the block's 9 frame pixels that 25 values can reach when they
                  must lie in 0..255 and the ground pixels (mask rule) must stay exactly 110,110,112
  no_range      : the same with any value allowed (ground still fixed)      -> is the value range the cause?
  no_ground     : the same with values in 0..255 but ground pixels free     -> is the mask rule the cause?
  weapon_px_only: as best_as_built, but counting only the block's weapon pixels (as the lock's "largest" does), so the
                  frame pixels just outside the outline may go off the ground colour -> a fringe outside the outline
  needs         : the least a value must go below 0 or above 255 to give the block back exactly (ground fixed)
And, as asked, the tool's own narrow passes run on the place in floating point with no clipping and no rounding
(`passes_unclipped`), from the delivered picture, 24 and 400 passes.
"""
import sys, os, json, glob
sys.dont_write_bytecode = True
import numpy as np, cv2
from scipy.optimize import linprog
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hires as h

LIM = h.LOCK["max"]
G = np.array([110, 110, 112], np.float64)
d1 = np.array([[1, 2 / 3, 0, 0, 0], [0, 1 / 3, 1, 1 / 3, 0], [0, 0, 0, 2 / 3, 1]]) * 0.6
D = np.kron(d1, d1)                                   # 9 frame pixels from 25 hi-res pixels, row-major
_t = np.random.default_rng(0).uniform(0, 255, (5, 5)).astype(np.float32)
assert np.abs(cv2.resize(_t, (3, 3), interpolation=cv2.INTER_AREA).ravel() - D @ _t.ravel().astype(np.float64)).max() < 1e-3


def cheb(a, fixed, fixval, lo, hi, rows=None):
    """min t with |D h - a| <= t (over `rows` of the 9 frame pixels, all by default), lo <= h <= hi, h[fixed] = fixval."""
    n = 25
    c = np.zeros(n + 1); c[-1] = 1
    Dr = D if rows is None else D[rows]; a = a if rows is None else a[rows]; k = len(a)
    Aub = np.vstack([np.hstack([Dr, -np.ones((k, 1))]), np.hstack([-Dr, -np.ones((k, 1))])]); bub = np.concatenate([a, -a])
    bounds = [(fixval, fixval) if fixed[i] else (lo, hi) for i in range(n)] + [(0, None)]
    r = linprog(c, A_ub=Aub, b_ub=bub, bounds=bounds, method="highs")
    return float(r.x[-1]) if r.status == 0 else None


def excursion(a, fixed, fixval):
    """Least s with D h = a exactly, -s <= h <= 255 + s, ground fixed. None if the block cannot be met at all."""
    n = 25
    c = np.zeros(n + 1); c[-1] = 1
    Aub = np.vstack([np.hstack([-np.eye(n), -np.ones((n, 1))]), np.hstack([np.eye(n), -np.ones((n, 1))])])
    bub = np.concatenate([np.zeros(n), np.full(n, 255.0)])
    keep = ~fixed
    Aub = Aub[np.concatenate([keep, keep])]; bub = bub[np.concatenate([keep, keep])]
    bounds = [(fixval, fixval) if fixed[i] else (None, None) for i in range(n)] + [(0, None)]
    r = linprog(c, A_ub=Aub, b_ub=bub, A_eq=np.hstack([D, np.zeros((9, 1))]), b_eq=a, bounds=bounds, method="highs")
    if r.status != 0:
        return None
    hh = r.x[:n][keep]
    return dict(s=float(r.x[-1]), lowest=float(hh.min()), highest=float(hh.max()))


def passes_unclipped(A, H8, ground, fy, fx, n_list=(24, 400), pad=15, fix_ground=True, clip=False):
    """The tool's narrow passes on a window round frame pixel (fx, fy), floating point, no rounding."""
    FH, FW = A.shape[:2]
    y0, x0 = max(0, (fy // 3) * 3 - pad), max(0, (fx // 3) * 3 - pad); y1, x1 = min(FH, y0 + 2 * pad + 3), min(FW, x0 + 2 * pad + 3)
    Y0, X0, Y1, X1 = y0 * 5 // 3, x0 * 5 // 3, y1 * 5 // 3, x1 * 5 // 3
    Aw = A[y0:y1, x0:x1]; H = H8[Y0:Y1, X0:X1].astype(np.float32); gr = ground[Y0:Y1, X0:X1]
    out = {}
    for it in range(max(n_list) + 1):
        if clip:
            np.clip(H, 0, 255, out=H)
        if fix_ground:
            H[gr] = G.astype(np.float32)
        d = Aw - cv2.resize(H, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
        if it in n_list:
            inner = H[25:-25, 25:-25]
            out[it] = dict(largest_at_pixel=float(np.abs(d[fy - y0, fx - x0]).max()), lowest=float(inner.min()), highest=float(inner.max()))
        d -= np.clip(d, -h.SHARP_T, h.SHARP_T)
        H += cv2.resize(d, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_LINEAR)
    return out


def run(code):
    A8, alpha8, tall = h.load_weapon(code)
    H8 = h.rd(glob.glob(os.path.join(h.OUT, code, "out", "*front view at rendered resolution*x*.png"))[0])
    if not tall:
        H8 = np.ascontiguousarray(H8.transpose(1, 0, 2))
    FH, FW = A8.shape[:2]; HH, HW = H8.shape[:2]
    A = A8.astype(np.float32)
    ground = ~(cv2.resize((alpha8 > 0).astype(np.float32), (HW, HH), interpolation=cv2.INTER_LINEAR) > 0)
    assert (H8[ground] == G.astype(np.uint8)).all()
    dif = np.abs(cv2.resize(H8.astype(np.float32), (FW, FH), interpolation=cv2.INTER_AREA) - A)
    dmax = dif.max(axis=2) * (alpha8 > 0)
    ys, xs = np.nonzero(dmax > LIM)
    edge = cv2.erode(alpha8, np.ones((5, 5), np.uint8))
    px = []
    for y, x in zip(ys.tolist(), xs.tolist()):
        by, bx = y // 3 * 3, x // 3 * 3
        a9 = A[by:by + 3, bx:bx + 3].astype(np.float64); g25 = ground[by * 5 // 3:by * 5 // 3 + 5, bx * 5 // 3:bx * 5 // 3 + 5].ravel()
        al9 = alpha8[by:by + 3, bx:bx + 3]
        best = dict(as_built=0.0, no_range=0.0, no_ground=0.0, weapon_px_only=0.0); need = dict(lowest=0.0, highest=255.0); exact_possible = True
        for c in range(3):
            a = a9[..., c].ravel()
            t = dict(as_built=cheb(a, g25, G[c], 0, 255), no_range=cheb(a, g25, G[c], None, None), no_ground=cheb(a, np.zeros(25, bool), 0, 0, 255),
                     weapon_px_only=cheb(a, g25, G[c], 0, 255, rows=np.nonzero(al9.ravel() > 0)[0]))
            for k in best:
                best[k] = max(best[k], t[k])
            e = excursion(a, g25, G[c])
            if e is None:
                exact_possible = False
            else:
                need["lowest"] = min(need["lowest"], e["lowest"]); need["highest"] = max(need["highest"], e["highest"])
        rng_kind = best["no_ground"] > LIM            # 0..255 alone keeps it over the limit
        msk_kind = best["no_range"] > LIM             # the fixed ground alone keeps it over the limit
        kind = ("range and mask rule, each alone" if rng_kind and msk_kind else "range" if rng_kind else "mask rule" if msk_kind
                else "range and mask rule together" if best["as_built"] > LIM else "neither: the block can be met, the passes did not get there")
        fy, fx = y, x
        p24 = passes_unclipped(A, H8, ground, fy, fx)
        p_clip = passes_unclipped(A, H8, ground, fy, fx, clip=True)
        show = (lambda q: q) if tall else (lambda q: [q[1], q[0]])
        px.append(dict(frame_xy=show([x, y]), now=round(float(dmax[y, x]), 2), alpha=int(alpha8[y, x]), on_outline=bool(alpha8[y, x] < 255 or edge[y, x] < 255),
                       ground_px_in_block=int(g25.sum()), frame_px_of_block_outside_weapon=int((al9 == 0).sum()),
                       approved_value=[int(v) for v in A8[y, x]], approved_3x3_green=A8[max(0, y - 1):y + 2, max(0, x - 1):x + 2, 1].tolist(), alpha_3x3=alpha8[max(0, y - 1):y + 2, max(0, x - 1):x + 2].tolist(),
                       faint_edge_px_in_block=int(((al9 > 0) & (al9 < 26)).sum()),
                       best_possible={k: round(v, 2) for k, v in best.items()}, exact_needs=({k: round(v, 1) for k, v in need.items()} if exact_possible else None),
                       kind=kind,
                       passes_unclipped={str(k): {kk: round(vv, 2) for kk, vv in v.items()} for k, v in p24.items()},
                       passes_clipped_400=round(p_clip[400]["largest_at_pixel"], 2)))
    kinds = {}
    for p in px:
        kinds[p["kind"]] = kinds.get(p["kind"], 0) + 1
    res = dict(code=code, limit=LIM, failing_px=len(px), largest_now=round(float(dmax.max()), 2), kinds=kinds,
               largest_best_possible_as_built=round(max(p["best_possible"]["as_built"] for p in px), 2) if px else None,
               largest_best_possible_weapon_px_only=round(max(p["best_possible"]["weapon_px_only"] for p in px), 2) if px else None,
               on_outline_px=sum(p["on_outline"] for p in px),
               unclipped_passes_largest_after_24=round(max(p["passes_unclipped"]["24"]["largest_at_pixel"] for p in px), 2) if px else None,
               unclipped_passes_largest_after_400=round(max(p["passes_unclipped"]["400"]["largest_at_pixel"] for p in px), 2) if px else None,
               unclipped_passes_lowest_highest=[round(min(p["passes_unclipped"]["400"]["lowest"] for p in px), 1), round(max(p["passes_unclipped"]["400"]["highest"] for p in px), 1)] if px else None,
               pixels=px)
    return res


if __name__ == "__main__":
    out_p = os.path.join(h.OUT, "why_largest.json")
    allr = json.load(open(out_p)) if os.path.exists(out_p) else {}
    for code in sys.argv[1:]:
        r = run(code); allr[code] = r
        json.dump(allr, open(out_p, "w"), indent=1)
        print(f"{code}: {r['failing_px']} failing px, largest now {r['largest_now']}; kinds {r['kinds']}; best possible as built {r['largest_best_possible_as_built']}; "
              f"unclipped passes: after 24 {r['unclipped_passes_largest_after_24']}, after 400 {r['unclipped_passes_largest_after_400']}, values {r['unclipped_passes_lowest_highest']}", flush=True)
        for p in r["pixels"]:
            print("   ", p["frame_xy"], "now", p["now"], "alpha", p["alpha"], "ground px in block", p["ground_px_in_block"], "best", p["best_possible"], "needs", p["exact_needs"], "|", p["kind"],
                  "| clipped 400 passes:", p["passes_clipped_400"], "| alpha 3x3", p["alpha_3x3"], "| A green 3x3", p["approved_3x3_green"], flush=True)
