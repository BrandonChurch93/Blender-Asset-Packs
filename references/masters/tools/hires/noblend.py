"""Count the pixels of a hi-res front that cannot be a blend of weapon and ground. Reads only.

  python3 noblend.py CODE...        -> ../noblend.json and a table on the screen

The rule. The outline mask says how much of a pixel is weapon (m = mask / 255). A pixel that is m weapon and
1 - m ground differs from the ground colour (110,110,112) by at most m x (255 - ground) on the bright side and
m x ground on the dark side, whatever the weapon's colour. A pixel is counted when, in any channel, it is further
from the ground than that by more than ALLOW levels (ALLOW covers rounding of picture and mask to 8 bits).
The same count is made for the approved picture at its own size with its own alpha, and for the plain enlargement
with the hi-res mask, so one sees what is the picture's own and what the hi-res step made.

Rule 2 (added after rule 1 was run on BD77: rule 1 counts 29,163 pixels in the approved BD77 picture itself, because
the approved cut-outs carry lit pixels where their alpha is low, so rule 1 cannot tell the picture's own from what
the hi-res step made). Rule 2 asks only for the kind found at BD77's lower tip: a pixel on the ground side of the
outline (mask 0 or 1 of 255, under half a percent of cover) that is not ground. Counted three ways:
  off     off the ground colour by more than ALLOW in any channel (this includes the soft outer end of an edge)
  new     of those, beyond the approved picture's local range too: above the highest or below the lowest value the
          approved has in the 3 x 3 frame pixels round the frame pixel it falls in, by more than ALLOW (px), by more
          than PLAIN (px_plain), by more than 30 (px_30). The approved at its own size has 0 "new" by the rule's making.
  The same for the plain enlargement shows what any enlargement does (ringing) and what only the lock step does.
Also counted: the hard cut-out edge of the approved (frame pixels of alpha 200 or more that touch alpha 0, and of
those the dark ones), and in a band of 3 hi-res pixels inside the outline the pixels darker than the approved's local
lowest by more than PLAIN (the black saw-tooth).
Boxes are in the pixels of the file as it lies on disk (x0, y0, x1, y1)."""
import sys, os, json, glob
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hires as h

ALLOW = 2.0          # levels
PLAIN = 10.0         # an excess above this is easy to see
G = h.G


def excess(P8, m8):
    """Per pixel: how far beyond what a blend allows (levels, worst channel); and whether that is on the bright side."""
    m = m8.astype(np.float32) / 255.0
    ex = np.full(m.shape, -1e3, np.float32); bright = np.zeros(m.shape, bool)
    for c in range(3):
        d = P8[..., c].astype(np.float32) - G[c]
        eb = d - m * (255.0 - G[c]); ed = -d - m * G[c]
        bright |= eb > np.maximum(ex, ed)
        ex = np.maximum(ex, np.maximum(eb, ed))
    return ex, bright


def tally(P8, m8, boxes=True):
    ex, bright = excess(P8, m8)
    bad = ex > ALLOW
    out = dict(px=int(bad.sum()), px_plain=int((ex > PLAIN).sum()), largest_excess=round(float(ex.max()), 1) if bad.any() else 0.0,
               brighter_px=int((bad & bright).sum()), darker_px=int((bad & ~bright).sum()),
               outside_half_cover_px=int((bad & (m8 < 128)).sum()))
    n, lab, st, _ = cv2.connectedComponentsWithStats(bad.astype(np.uint8), connectivity=8)
    out["specks"] = n - 1
    if boxes and n > 1:
        # boxes: specks nearer than 40 px to each other go into one box
        big = cv2.dilate(bad.astype(np.uint8), np.ones((41, 41), np.uint8))
        n2, lab2, st2, _ = cv2.connectedComponentsWithStats(big, connectivity=8)
        bx = []
        for i in range(1, n2):
            sel = (lab2 == i) & bad
            ys, xs = np.nonzero(sel)
            bx.append(dict(box=[int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1], px=int(sel.sum()),
                           px_plain=int((sel & (ex > PLAIN)).sum()), largest_excess=round(float(ex[sel].max()), 1)))
        bx.sort(key=lambda b: -b["px_plain"] * 1000 - b["px"])
        out["boxes"] = bx
    return out, ex


def local_range(A8, size):
    k = np.ones((3, 3), np.uint8)
    hi = cv2.resize(cv2.dilate(A8, k), size, interpolation=cv2.INTER_NEAREST)
    lo = cv2.resize(cv2.erode(A8, k), size, interpolation=cv2.INTER_NEAREST)
    return lo, hi


def beyond(P8, lo, hi):
    """Levels above the approved's local highest (over) and below its local lowest (under), worst channel."""
    P = P8.astype(np.int16)
    return (P - hi).max(axis=2), (lo - P).max(axis=2)


def tally2(P8, m8, lo, hi, boxes=True):
    ex1, _ = excess(P8, m8)
    over, under = beyond(P8, lo, hi)
    out_ = m8 <= 1
    e = np.minimum(np.maximum(over, under).astype(np.float32), ex1)      # beyond the local range AND beyond a blend
    bad = out_ & (e > ALLOW)
    r = dict(off_ground_px=int((out_ & (ex1 > ALLOW)).sum()), off_ground_plain_px=int((out_ & (ex1 > PLAIN)).sum()),
             px=int(bad.sum()), px_plain=int((bad & (e > PLAIN)).sum()), px_30=int((bad & (e > 30)).sum()),
             largest_excess=round(float(e[bad].max()), 1) if bad.any() else 0.0,
             brighter_px=int((bad & (over >= under)).sum()), darker_px=int((bad & (under > over)).sum()),
             brighter_plain_px=int((bad & (over >= under) & (e > PLAIN)).sum()))
    bad = bad & (e > PLAIN)                                              # specks and boxes: the plain ones
    n, lab, st, _ = cv2.connectedComponentsWithStats(bad.astype(np.uint8), connectivity=8)
    r["specks"] = n - 1
    if boxes and n > 1:
        big = cv2.dilate(bad.astype(np.uint8), np.ones((81, 81), np.uint8))
        n2, lab2, st2, _ = cv2.connectedComponentsWithStats(big, connectivity=8)
        bx = []
        for i in range(1, n2):
            sel = (lab2 == i) & bad
            ys, xs = np.nonzero(sel)
            bx.append(dict(box=[int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1], px=int(sel.sum()),
                           px_plain=int((sel & (e > PLAIN)).sum()), largest_excess=round(float(e[sel].max()), 1)))
        bx.sort(key=lambda b: -b["px_plain"] * 1000 - b["px"])
        r["boxes"] = bx
    # the saw-tooth: inside the outline, within 3 hi-res px of it, darker than the approved's local lowest by more than PLAIN
    inside = (m8 >= 128).astype(np.uint8)
    band = (inside > 0) & (cv2.erode(inside, np.ones((7, 7), np.uint8)) == 0)
    r["edge_band_inside_px"] = int(band.sum())
    r["edge_band_darker_than_local_lowest_px"] = int((band & (under > PLAIN)).sum())
    r["edge_band_brighter_than_local_highest_px"] = int((band & (over > PLAIN)).sum())
    return r


def files(code):
    od = os.path.join(h.OUT, code, "out")
    pic = glob.glob(os.path.join(od, "*front view at rendered resolution*x*.png"))
    msk = [p for p in glob.glob(os.path.join(od, "*front view outline mask*x*.png")) if "closed" not in p]
    cls = [p for p in glob.glob(os.path.join(od, "*front view outline mask closed*x*.png"))]
    assert len(pic) == 1 and len(msk) == 1 and len(cls) == 1, (code, pic, msk, cls)
    return pic[0], msk[0], cls[0]


def one(code):
    pic, msk, cls = files(code)
    H8 = h.rd(pic); m8 = cv2.imread(msk, cv2.IMREAD_GRAYSCALE)
    A8 = h.rd(h.approved_path(code))
    A8t, alpha8, tall = h.load_weapon(code)
    if not tall:
        alpha8 = np.ascontiguousarray(alpha8.T)
    del A8t
    r = dict(code=code, allow=ALLOW, plain=PLAIN)
    lo, hi = local_range(A8, (H8.shape[1], H8.shape[0]))
    hard = (alpha8 >= 200) & (cv2.erode(alpha8, np.ones((3, 3), np.uint8)) == 0)
    edge = (alpha8 > 0) & (cv2.erode(alpha8, np.ones((3, 3), np.uint8)) == 0)
    r["approved_edge"] = dict(edge_frame_px=int(edge.sum()), hard_edge_frame_px=int(hard.sum()),
                              hard_and_dark_frame_px=int((hard & (A8.max(axis=2) < 48)).sum()))
    r["rule2_hires"] = tally2(H8, m8, lo, hi)
    r["hires"], ex = tally(H8, m8)
    r["hires"]["mask_0_but_not_ground_px"] = int(((m8 == 0) & (H8 != G.astype(np.uint8)).any(axis=2)).sum())
    del ex
    c8 = cv2.imread(cls, cv2.IMREAD_GRAYSCALE)
    r["hires_closed_mask"], _ = tally(H8, c8, boxes=False)
    del c8
    r["approved_own_size"], _ = tally(A8, alpha8)
    da = np.abs(A8.astype(np.int16) - G.astype(np.int16)).max(axis=2)
    r["approved_own_size"]["alpha_0_or_1_off_ground_px"] = int(((alpha8 <= 1) & (da > ALLOW)).sum())
    r["approved_own_size"]["alpha_0_or_1_off_ground_plain_px"] = int(((alpha8 <= 1) & (da > PLAIN)).sum())
    U8 = np.clip(h.up(A8.astype(np.float32), (H8.shape[1], H8.shape[0])) + 0.5, 0, 255).astype(np.uint8)
    r["plain_enlargement_with_hires_mask"], _ = tally(U8, m8, boxes=False)
    r["rule2_plain_enlargement"] = tally2(U8, m8, lo, hi, boxes=False)
    return r


if __name__ == "__main__":
    res = {}
    p = os.path.join(h.OUT, "noblend.json")
    if os.path.exists(p):
        res = json.load(open(p))
    for code in sys.argv[1:]:
        r = one(code); res[code] = r
        a, b, u = r["hires"], r["approved_own_size"], r["plain_enlargement_with_hires_mask"]
        q, qu, e = r["rule2_hires"], r["rule2_plain_enlargement"], r["approved_edge"]
        print(f"{code} RULE 2 (ground side, mask 0 or 1, not ground): hi-res off {q['off_ground_px']} ({q['off_ground_plain_px']} over {PLAIN:.0f}); new {q['px']} px, over {PLAIN:.0f}: {q['px_plain']} "
              f"(brighter {q['brighter_plain_px']}) in {q['specks']} specks, over 30: {q['px_30']}, largest {q['largest_excess']}, {len(q.get('boxes', []))} boxes"
              f" | plain enlargement off {qu['off_ground_px']} ({qu['off_ground_plain_px']}); new {qu['px']}, over {PLAIN:.0f}: {qu['px_plain']}, over 30: {qu['px_30']}, largest {qu['largest_excess']}"
              f" | saw-tooth band: darker {q['edge_band_darker_than_local_lowest_px']} vs plain {qu['edge_band_darker_than_local_lowest_px']} of {q['edge_band_inside_px']}"
              f" | approved edge {e['edge_frame_px']} frame px, hard {e['hard_edge_frame_px']}, hard and dark {e['hard_and_dark_frame_px']}", flush=True)
        print(f"{code} RULE 1: hi-res {a['px']} px ({a['px_plain']} over {PLAIN:.0f}) in {a['specks']} specks, largest {a['largest_excess']}, "
              f"brighter {a['brighter_px']} darker {a['darker_px']}, outside half cover {a['outside_half_cover_px']}, {len(a.get('boxes', []))} boxes"
              f" | approved own size {b['px']} px ({b['px_plain']}) largest {b['largest_excess']}"
              f" | plain enlargement {u['px']} px ({u['px_plain']}) largest {u['largest_excess']}"
              f" | closed mask {r['hires_closed_mask']['px']} ({r['hires_closed_mask']['px_plain']})", flush=True)
        json.dump(res, open(p, "w"), indent=1)
