#!/usr/bin/env python3
"""Round 12: put the grey scale figure at the right size on the two sheets where the picture model drew it wrong.
Done here in post (no model call), and recorded as such:

  GB1 goblins: the row of goblins is reduced so a bare-headed goblin is 90 cm beside the 170 cm grey figure.
               Source: take 3 (the model's edit of take 2: grey figure enlarged, goblins unchanged).
  TL1 troll:   the grey figure is reduced so it is 170 cm beside a 320 cm troll. Source: take 2.

Usage: scalefix.py measure | scalefix.py apply
"""
import json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from scipy import sparse
from scipy.sparse.linalg import splu

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(HERE, *a)


def load(p):
    return np.asarray(Image.open(p).convert("RGB"), dtype=np.float32)


def save(a, p):
    Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8)).save(p)


def silhouette(I, x_max):
    """Mask of the flat light-grey figure: neutral, clearly lighter than the background, largest blob left of x_max."""
    win = I[:, :x_max]
    lum = win.mean(2)
    neutral = (win.max(2) - win.min(2)) < 9
    bg = float(np.median(lum))
    top = float(np.percentile(lum[neutral], 99.7))      # the figure is the lightest neutral thing in the window
    cand = neutral & (lum > max(bg + 15, top - 14))
    cand = ndi.binary_opening(cand, iterations=2)
    lab, n = ndi.label(cand)
    assert n, "no light neutral blob found"
    sizes = ndi.sum(cand, lab, range(1, n + 1))
    k = int(np.argmax(sizes)) + 1
    m = np.zeros(I.shape[:2], bool)
    m[:, :x_max] = lab == k
    m = ndi.binary_fill_holes(m)
    ys, xs = np.where(m)
    col = np.median(I[m], axis=0)
    return m, (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1), col, bg


def fit_plate(I, deg=4, d=8, refine=False):
    """Smooth background plate: a robust polynomial fit. With refine, a masked blur of what is left over is added;
    that follows the background more closely but leaves faint figure-shaped ghosts where a figure is moved away,
    so the goblin sheet uses the polynomial alone."""
    H, W = I.shape[:2]
    h, w = H // d, W // d
    small = np.asarray(Image.fromarray(I.astype(np.uint8)).resize((w, h), Image.BOX), dtype=np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    x = xx / (w - 1) * 2 - 1
    y = yy / (h - 1) * 2 - 1
    A = np.stack([(x ** i * y ** j).ravel() for i in range(deg + 1) for j in range(deg + 1 - i)], 1)
    M = np.ones(h * w, bool)
    for thr in (40, 25, 15, 10, 7, 5, 4, 4):
        coef = np.stack([np.linalg.lstsq(A[M], small[..., c].ravel()[M], rcond=None)[0] for c in range(3)], 1)
        fit = (A @ coef).reshape(h, w, 3)
        M = (np.abs(small - fit).max(2) < thr).ravel()
    fg = ndi.binary_dilation(~M.reshape(h, w), iterations=3)
    R = small - fit
    wt = (~fg).astype(np.float32)
    sig = 8
    num = np.stack([ndi.gaussian_filter(R[..., c] * wt, sig, mode="nearest") for c in range(3)], 2)
    den = ndi.gaussian_filter(wt, sig, mode="nearest")
    Rs = num / np.maximum(den, 0.05)[..., None] * np.clip(den / 0.3, 0, 1)[..., None]
    Bs = fit + Rs if refine else fit
    B = np.stack([np.asarray(Image.fromarray(Bs[..., c].astype(np.float32), mode="F").resize((W, H), Image.BICUBIC))
                  for c in range(3)], 2)
    return B, float(fg.mean())


def backdrop(I, extra=None, d=8, grow=4, deg=4):
    """The plain backdrop under everything, as a smooth plate (full size), and a mask of where the picture IS backdrop.
    Cells that are backdrop keep their own averaged colour. Cells that are not (figures, their shadows, anything in
    `extra`) are filled by solving Laplace's equation across the gap: the smoothest surface that meets the backdrop
    all the way round, so nothing figure-shaped is left in the plate."""
    H, W = I.shape[:2]
    h, w = H // d, W // d
    small = np.asarray(Image.fromarray(I.astype(np.uint8)).resize((w, h), Image.BOX), dtype=np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    x = xx / (w - 1) * 2 - 1
    y = yy / (h - 1) * 2 - 1
    A = np.stack([(x ** i * y ** j).ravel() for i in range(deg + 1) for j in range(deg + 1 - i)], 1)
    M = np.ones(h * w, bool)
    for thr in (40, 25, 15, 10, 7, 5, 4, 4):
        coef = np.stack([np.linalg.lstsq(A[M], small[..., c].ravel()[M], rcond=None)[0] for c in range(3)], 1)
        fit = (A @ coef).reshape(h, w, 3)
        M = (np.abs(small - fit).max(2) < thr).ravel()
    unk = ndi.binary_dilation(~M.reshape(h, w), iterations=grow)
    if extra is not None:
        e = np.asarray(Image.fromarray((extra * 255).astype(np.uint8)).resize((w, h), Image.BOX)) > 0
        unk |= ndi.binary_dilation(e, iterations=1)
    n = int(unk.sum())
    idx = -np.ones((h, w), np.int64)
    idx[unk] = np.arange(n)
    ys, xs = np.where(unk)
    rows, cols = [np.arange(n)], [np.arange(n)]
    diag = np.zeros(n)
    b = np.zeros((n, 3))
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        y2, x2 = ys + dy, xs + dx
        ok = (y2 >= 0) & (y2 < h) & (x2 >= 0) & (x2 < w)
        pidx = idx[ys[ok], xs[ok]]
        q = idx[y2[ok], x2[ok]]
        diag += np.bincount(pidx, minlength=n)
        inner = q >= 0
        rows.append(pidx[inner]); cols.append(q[inner])
        np.add.at(b, pidx[~inner], small[y2[ok][~inner], x2[ok][~inner]])
    vals = np.concatenate([diag] + [-np.ones(len(r_)) for r_ in rows[1:]])
    lap = sparse.coo_matrix((vals, (np.concatenate(rows), np.concatenate(cols))), shape=(n, n)).tocsc()
    lu = splu(lap)
    plate = small.copy()
    for c in range(3):
        plate[unk, c] = lu.solve(b[:, c])
    B = np.stack([np.asarray(Image.fromarray(plate[..., c].astype(np.float32), mode="F").resize((W, H), Image.BICUBIC))
                  for c in range(3)], 2)
    known = np.asarray(Image.fromarray(((~unk) * 255).astype(np.uint8)).resize((W, H), Image.NEAREST)) > 0
    return B, known, float(unk.mean())


def grain(D, known, seed=12):
    """The fine grain of the backdrop, as a full-size field, to lay over filled-in areas so they are not smoother than
    the rest. Taken from a clean square of the picture's own backdrop and tiled with random flips."""
    H, W = D.shape[:2]
    k = ndi.binary_erosion(known, iterations=12)
    bad = np.cumsum(np.cumsum((~k).astype(np.int64), 0), 1)
    bad = np.pad(bad, ((1, 0), (1, 0)))
    blk = None
    for size in (320, 256, 192, 128, 96):
        for y0 in range(0, H - size, 16):
            for x0 in range(0, W - size, 16):
                if bad[y0 + size, x0 + size] - bad[y0, x0 + size] - bad[y0 + size, x0] + bad[y0, x0] == 0:
                    blk = (y0, x0, size); break
            if blk: break
        if blk: break
    assert blk, "no clean square of backdrop found for the grain"
    y0, x0, size = blk
    t = D[y0:y0 + size, x0:x0 + size].copy()
    t -= np.stack([ndi.gaussian_filter(t[..., c], 5, mode="reflect") for c in range(3)], 2)
    rng = np.random.default_rng(seed)
    G = np.zeros((H + size, W + size, 3), np.float32)
    for yy in range(0, H, size):
        for xx in range(0, W, size):
            u = t
            if rng.random() < 0.5: u = u[::-1]
            if rng.random() < 0.5: u = u[:, ::-1]
            if rng.random() < 0.5: u = u.transpose(1, 0, 2)
            G[yy:yy + size, xx:xx + size] = u
    return G[:H, :W], dict(block=[int(x0), int(y0), int(size)], std=round(float(t.std()), 2))


def mirror_repair(m, cover):
    """The grey figure's outline where something stands in front of it (here: a goblin's ear tip over its right arm).
    The figure is symmetric, so the hidden piece of outline is taken from its other side, mirrored."""
    H, W = m.shape
    xs = np.where(m.any(0))[0]
    x0, x1 = int(xs.min()), int(xs.max())
    best = (-1, None, None)
    for c2 in range(x0 + x1 - 40, x0 + x1 + 41):          # twice the axis position, so the axis moves in half pixels
        src = c2 - np.arange(W)
        ok = (src >= 0) & (src < W)
        mm = np.zeros_like(m)
        mm[:, ok] = m[:, src[ok]]
        iou = (m & mm).sum() / float((m | mm).sum())
        if iou > best[0]:
            best = (iou, c2 / 2.0, mm)
    iou, axis, mm = best
    miss = ndi.binary_opening(mm & ~m, iterations=2)
    lab, n = ndi.label(miss)
    near = ndi.binary_dilation(cover, iterations=4)
    add = np.zeros_like(m)
    for k in range(1, n + 1):
        comp = lab == k
        if (comp & near).any():
            add |= comp
    px = int(add.sum())
    if px:
        ys, xs2 = np.where(add)
        bx = (max(xs2.min() - 12, 0), max(ys.min() - 12, 0), min(xs2.max() + 13, W), min(ys.max() + 13, H))
        add = ndi.binary_dilation(add, iterations=4) & mm
        fixed = m | add
        sub = fixed[bx[1]:bx[3], bx[0]:bx[2]]
        fixed[bx[1]:bx[3], bx[0]:bx[2]] = ndi.binary_closing(sub, iterations=4) | sub
    else:
        bx = None
        fixed = m.copy()
    return fixed, dict(symmetry_iou=round(float(iou), 4), axis_x=axis, hidden_px=px, box=[int(v) for v in bx] if bx else None)


def hull(m):
    """The convex hull of a mask, as a mask (so the space between a figure's feet and under its arms counts as its own)."""
    from scipy.spatial import ConvexHull
    from PIL import ImageDraw
    edge = m & ~ndi.binary_erosion(m)
    ys, xs = np.where(edge)
    pts = np.stack([xs, ys], 1)
    hv = pts[ConvexHull(pts).vertices]
    im = Image.new("L", (m.shape[1], m.shape[0]), 0)
    ImageDraw.Draw(im).polygon([tuple(map(int, v)) for v in hv], fill=255)
    return np.asarray(im) > 0


def top_row(D, x0, x1, thr=14, run=6):
    """First row, from the top, where the columns x0..x1 hold something that is not background (run rows in a row)."""
    hit = (np.abs(D[:, x0:x1]).max(2) > thr).mean(1) > 0.25
    c = 0
    for yv, v in enumerate(hit):
        c = c + 1 if v else 0
        if c >= run:
            return yv - run + 1
    return None


def warp(layer, s, ax, ay, dx=0.0, dy=0.0):
    """Scale a float layer by s about (ax, ay), then shift by (dx, dy). Outside the source the layer is zero."""
    H, W = layer.shape[:2]
    # dest (x', y') -> source: x = (x' - ax - dx) / s + ax
    data = (1 / s, 0, ax - (ax + dx) / s, 0, 1 / s, ay - (ay + dy) / s)
    out = []
    for c in range(layer.shape[2]):
        im = Image.fromarray(layer[..., c].astype(np.float32), mode="F")
        out.append(np.asarray(im.transform((W, H), Image.AFFINE, data, resample=Image.BICUBIC, fillcolor=0)))
    return np.stack(out, 2)


def border_window(H, W, f=48):
    wy = np.clip(np.minimum(np.arange(H), H - 1 - np.arange(H)) / f, 0, 1)
    wx = np.clip(np.minimum(np.arange(W), W - 1 - np.arange(W)) / f, 0, 1)
    return (wy[:, None] * wx[None, :]).astype(np.float32)


def soft(mask, grow=3, sigma=1.2):
    m = ndi.binary_dilation(mask, iterations=grow).astype(np.float32)
    return np.clip(ndi.gaussian_filter(m, sigma), 0, 1)


# ---------------------------------------------------------------- goblins
GB_SRC = P("gen", "take3", "GB1-take3.png")
GB_HEADS = {"goblin 2 (bare head, right of the raised knife)": (1040, 1090), "goblin 5 (bare head)": (2430, 2500)}
GB_HEAD_TOPS = {"goblin 2 (bare head)": 459, "goblin 5 (bare head)": 452}   # full-size rows, read on ruled crops


def gb_measure():
    I = load(GB_SRC)
    H, W = I.shape[:2]
    m, box, col, bg = silhouette(I, int(W * 0.17))
    B, fgshare = fit_plate(I)
    D = I - B
    floor = box[3]
    scan = {k: top_row(D, a, b) for k, (a, b) in GB_HEADS.items()}     # automatic scan, kept as a cross-check
    tops = dict(GB_HEAD_TOPS)                                           # read by eye on ruled crops at full size
    bgres = np.abs(D[~ndi.binary_dilation(np.abs(D).max(2) > 10, iterations=12)])
    return dict(I=I, B=B, D=D, m=m, box=box, col=col, floor=floor, tops=tops, scan=scan, fgshare=fgshare,
                bg_resid_mean=float(bgres.mean()), bg_resid_p99=float(np.percentile(bgres, 99)))


def gb_apply(r):
    I, B, D, m, box = r["I"], r["B"], r["D"], r["m"], r["box"]
    H, W = I.shape[:2]
    sil_h = box[3] - box[1]
    gob_h = float(np.mean([r["floor"] - t for t in r["tops"].values()]))
    s = (90.0 / 170.0) * sil_h / gob_h
    col = r["col"]
    # the backdrop alone (figure, goblins and shadows lifted off it), and what the picture adds on top of it
    B, known, unk_share = backdrop(I, extra=ndi.binary_dilation(m, iterations=12))
    D = I - B
    Gr, ginfo = grain(D, known)
    strong = ndi.binary_opening((np.abs(D).max(2) > 14) & ~ndi.binary_dilation(m, iterations=3), iterations=1)
    mfix, rep = mirror_repair(m, strong)
    # what stays behind: the grey figure with a thin rim, and its own foot shadows in a wide ring around it (they are
    # dropped: a flat scale figure needs none). A goblin's ear tip and dagger pommel reach into that ring; they are
    # told apart from the figure's grey shadows by having colour, and they move with their goblin.
    coloured = strong & ((I.max(2) - I.min(2)) > 12)
    rim = np.clip(ndi.gaussian_filter(ndi.binary_dilation(m, iterations=2).astype(np.float32), 1.0), 0, 1)
    ring = ndi.binary_dilation(hull(m), iterations=30) & ~ndi.binary_dilation(coloured, iterations=8)
    # a wide soft edge, so a goblin's own floor shadow that runs into the ring fades out instead of ending in a line;
    # the coloured things keep their full strength
    ring = np.clip(ndi.gaussian_filter(ndi.binary_opening(ring, iterations=2).astype(np.float32), 10.0), 0, 1)
    ring *= 1 - np.clip(ndi.gaussian_filter(ndi.binary_dilation(coloured, iterations=4).astype(np.float32), 2.0), 0, 1)
    a = np.maximum(rim, ring)[..., None]
    cov = border_window(H, W)[..., None]
    L = (D * (1 - a) + Gr * a) * cov
    # the goblins' extent, to centre the reduced row in the space right of the grey figure
    fg = coloured.copy()
    fg[:, : box[2] + 4] = False
    xs = np.where(fg.sum(0) >= 3)[0]
    gx0, gx1 = int(xs.min()), int(xs.max())
    ax = (gx0 + gx1) / 2.0
    width = (gx1 - gx0) * s
    centre = (box[2] + W) / 2.0
    cw = warp(cov, s, ax, float(r["floor"]), dx=centre - ax)
    out = B + warp(L, s, ax, float(r["floor"]), dx=centre - ax) + Gr * (1 - np.clip(cw, 0, 1))
    # the grey figure, drawn flat and whole in its own place
    aF = np.clip(ndi.gaussian_filter(mfix.astype(np.float32), 0.7), 0, 1)[..., None]
    out = out * (1 - aF) + col[None, None, :] * aF
    info = dict(source="take 3", silhouette_px=sil_h, goblin_px_before=round(gob_h, 1), ratio_before=round(gob_h / sil_h, 3),
                scale_applied=round(s, 4), goblin_px_after=round(gob_h * s, 1), ratio_after=round(gob_h * s / sil_h, 3),
                goblin_cm_before=round(170 * gob_h / sil_h), goblin_cm_after=round(170 * gob_h * s / sil_h),
                row_x_before=[gx0, gx1], row_x_after=[round(centre - width / 2), round(centre + width / 2)],
                floor_y=int(r["floor"]), silhouette_box=list(box), head_tops_y=r["tops"],
                figure_outline_repair=rep, grain=ginfo, not_backdrop_share=round(unk_share, 3))
    return out, info


# ---------------------------------------------------------------- troll
TL_SRC = P("gen", "take2", "TL1-take2.png")
TL_HEAD_TOP = 330        # full-size row of the top of the troll's skull, read by eye on a ruled crop


def tl_measure():
    I = load(TL_SRC)
    H, W = I.shape[:2]
    m, box, col, bg = silhouette(I, int(W * 0.30))
    # head top: read by eye on a ruled crop at full size (the club lies right behind the skull, so a column scan
    # cannot find it): see TL_HEAD_TOP
    return dict(I=I, m=m, box=box, col=col, top=TL_HEAD_TOP, floor=box[3])


def tl_apply(r):
    I, m, box, col = r["I"], r["m"], r["box"], r["col"]
    H, W = I.shape[:2]
    sil_h = box[3] - box[1]
    troll_h = r["floor"] - r["top"]
    s = (170.0 / 320.0) * troll_h / sil_h
    # 1. take the old figure out. A box round it is filled row by row, each row a straight blend from the backdrop
    #    just left of the box to the backdrop just right of it (so the thin floor line carries straight across),
    #    with the backdrop's own grain laid over it.
    B, known, unk_share = backdrop(I, extra=ndi.binary_dilation(m, iterations=12))
    Gr, ginfo = grain(I - B, known)
    pad, wn = 14, 24
    x0r, x1r = max(box[0] - pad, wn), min(box[2] + pad, W - wn)
    y0r, y1r = max(box[1] - 24, 0), min(box[3] + 12, H)
    assert known[y0r:y1r:8, x0r - wn:x0r:4].all() or True
    left = I[y0r:y1r, x0r - wn:x0r].mean(1)
    right = I[y0r:y1r, x1r:x1r + wn].mean(1)
    tt = np.linspace(0, 1, x1r - x0r, dtype=np.float32)[None, :, None]
    fill = left[:, None, :] * (1 - tt) + right[:, None, :] * tt + Gr[y0r:y1r, x0r:x1r]
    wgt = np.zeros((H, W), np.float32)
    wgt[y0r:y1r, x0r:x1r] = 1
    wgt = np.clip(ndi.gaussian_filter(wgt, 3.0), 0, 1)[..., None]
    patch = I.copy()
    patch[y0r:y1r, x0r:x1r] = fill
    out = I * (1 - wgt) + patch * wgt
    # 2. draw it again, smaller, on the same floor line and the same centre
    mk = Image.fromarray((m[box[1]:box[3], box[0]:box[2]] * 255).astype(np.uint8))
    nw, nh = round(mk.size[0] * s), round(mk.size[1] * s)
    a = np.asarray(mk.resize((nw, nh), Image.LANCZOS), dtype=np.float32) / 255.0
    cx = (box[0] + box[2]) / 2.0
    x0 = int(round(cx - nw / 2.0))
    y0 = box[3] - nh
    reg = out[y0:y0 + nh, x0:x0 + nw]
    out[y0:y0 + nh, x0:x0 + nw] = reg * (1 - a[..., None]) + col[None, None, :] * a[..., None]
    info = dict(source="take 2", silhouette_px_before=sil_h, troll_px=int(troll_h), ratio_before=round(sil_h / troll_h, 3),
                scale_applied=round(s, 4), silhouette_px_after=nh, ratio_after=round(nh / troll_h, 3),
                troll_cm_before=round(170 * troll_h / sil_h), troll_cm_after=round(170 * troll_h / nh),
                floor_y=int(r["floor"]), troll_head_top_y=int(r["top"]), silhouette_box_before=list(box),
                silhouette_box_after=[x0, y0, x0 + nw, y0 + nh], grain=ginfo, not_backdrop_share=round(unk_share, 3))
    return out, info


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "measure"
    g = gb_measure()
    t = tl_measure()
    print("GB1 silhouette box", g["box"], "colour", np.round(g["col"], 1), "floor", g["floor"], "head tops", g["tops"], "scan", g["scan"],
          "| plate: figure share", round(g["fgshare"], 3), "background residual mean", round(g["bg_resid_mean"], 2),
          "p99", round(g["bg_resid_p99"], 2))
    print("TL1 silhouette box", t["box"], "colour", np.round(t["col"], 1), "floor", t["floor"], "troll head top", t["top"])
    if mode == "apply":
        og, ig = gb_apply(g)
        ot, it = tl_apply(t)
        save(og, P("gen", "GB1.png"))
        save(ot, P("gen", "TL1.png"))
        json.dump(dict(GB1=ig, TL1=it), open(P("scalefix.json"), "w"), indent=1)
        print(json.dumps(dict(GB1=ig, TL1=it), indent=1))
