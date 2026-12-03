"""Cut a close-up from its ground and set it on Pack 1's flat grey.

No picture model is used here. The close-up's own pixels are kept; only the
ground (its gradient, floor shadow and the haze of light around glowing parts)
is replaced by the flat grey RGB 110, 110, 112.
"""
import os
import cv2
import numpy as np

T_GREY = np.array([110.0, 110.0, 112.0], np.float32)   # Pack 1 ground, MEASURED
ISNET = os.environ.get("ISNET_ONNX", "/home/user/workspace/models/isnet-general-use.onnx")
_sess = None


def saliency(rgb):
    """Coarse object mask from a local ISNet model (no outside service)."""
    global _sess
    import onnxruntime as ort
    if _sess is None:
        so = ort.SessionOptions(); so.intra_op_num_threads = 2
        _sess = ort.InferenceSession(ISNET, so, providers=["CPUExecutionProvider"])
    h, w = rgb.shape[:2]
    x = cv2.resize(rgb, (1024, 1024), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0 - 0.5
    out = _sess.run(None, {_sess.get_inputs()[0].name: x.transpose(2, 0, 1)[None]})[0][0, 0]
    out = (out - out.min()) / (out.max() - out.min() + 1e-8)
    return cv2.resize(out.astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR)


def _poly_terms(h, w, deg):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    xx = xx / (w - 1) * 2 - 1; yy = yy / (h - 1) * 2 - 1
    return [xx ** i * yy ** j for i in range(deg + 1) for j in range(deg + 1 - i)]


def fit_ground(img, mask, deg=3, step=4):
    """Smooth ground field: a low-order surface fitted to the sure ground pixels."""
    h, w = img.shape[:2]
    terms = _poly_terms(h, w, deg)
    A_full = np.stack([t.reshape(-1) for t in terms], 1)
    sel = np.zeros((h, w), bool); sel[::step, ::step] = True
    sel &= mask
    idx = np.flatnonzero(sel.reshape(-1))
    A = A_full[idx]
    out = np.zeros_like(img)
    for c in range(3):
        y = img[..., c].reshape(-1)[idx]
        wts = np.ones(len(idx), np.float32)
        for _ in range(4):                                   # robust refit
            coef, *_ = np.linalg.lstsq(A * wts[:, None], y * wts, rcond=None)
            r = np.abs(A @ coef - y)
            s = max(1.5, 1.4826 * np.median(r))
            wts = (1.0 / (1.0 + (r / (2.5 * s)) ** 2)).astype(np.float32)
        out[..., c] = (A_full @ coef).reshape(h, w)
    return out


def grad_mag(img):
    b = cv2.GaussianBlur(img, (0, 0), 0.8)
    gx = cv2.Sobel(b, cv2.CV_32F, 1, 0, ksize=3) / 8.0
    gy = cv2.Sobel(b, cv2.CV_32F, 0, 1, ksize=3) / 8.0
    return np.sqrt(gx ** 2 + gy ** 2).max(axis=2)


def _border_connected(mask):
    n, lab = cv2.connectedComponents(mask.astype(np.uint8), connectivity=4)
    edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    edge = edge[edge != 0]
    return np.isin(lab, edge), lab, n


def _eaten_parts(air, K, k_part=30.0, k_mean=50.0, min_area=250, min_closed=0.7):
    """Areas inside the removed ground that are far from the ground colour and closed in by a rim that stayed.

    A pale smooth part the object mask missed (a pearl, an enamel plate) floods through a soft spot in its edge;
    its crisp rim stays behind and still surrounds it. Haze and shadow are open towards the ground instead.
    """
    h, w = air.shape
    cand = (air & (K > k_part)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(cand, connectivity=8)
    out = np.zeros((h, w), bool)
    report = []
    k3 = np.ones((3, 3), np.uint8)
    for i in range(1, n):
        area = int(st[i, cv2.CC_STAT_AREA])
        if area < min_area:
            continue
        x, y, bw, bh = (int(v) for v in st[i, :4])
        x0, y0, x1, y1 = max(0, x - 3), max(0, y - 3), min(w, x + bw + 3), min(h, y + bh + 3)
        c = (lab[y0:y1, x0:x1] == i).astype(np.uint8)
        ring = (cv2.dilate(c, k3) > 0) & (c == 0)              # pixels just outside the area
        closed = float((ring & ~air[y0:y1, x0:x1]).sum()) / max(1, int(ring.sum()))
        kmean = float(K[y0:y1, x0:x1][c > 0].mean())
        back = closed >= min_closed and kmean >= k_mean
        if back:
            out[y0:y1, x0:x1] |= c > 0
        report.append(dict(box=[x, y, x + bw, y + bh], area=area, closed=round(closed, 2), k=round(kmean, 1),
                           given_back=bool(back)))
    return out, report


def _poly_mask(h, w, polys):
    m = np.zeros((h, w), np.uint8)
    for p in polys or ():
        cv2.fillPoly(m, [np.asarray(p, np.int32).reshape(-1, 1, 2)], 1)
    return m > 0


def cut_out(rgb, g_air=5.0, k_cap=400.0, k_hole=40.0, band=4, keep_boxes=(), air_boxes=(), sal=None,
            allow_holes=True, ground=None, verbose=True, restore=True, debug=None,
            k_doubt=8.0, holes_doubt=True, keep_polys=(), air_polys=(), air_seeds=(), keep_mask=None, solid_polys=()):
    """Return (rgb_on_flat_grey uint8, alpha float 0..1, info dict).

    air   = ground, floor shadow and the haze round glowing parts: smooth, and
            joined to the picture's edge without crossing a sharp edge.
    holes = smooth ground-coloured pockets enclosed by the weapon (inside rings,
            chain links, between strings).
    keep_boxes / air_boxes: hand overrides (x0, y0, x1, y1) in close-up pixels.
    keep_polys / air_polys: the same as outlines, lists of (x, y) points. A kept
            outline is drawn just inside a part the object mask missed (a steel
            bevel the colour of the ground); nothing inside it is removed.
    air_seeds: points (x, y) or (x, y, k) set by hand in ground or haze that is
            seen through the weapon but closed in by it (a window in a blade, a
            gap between strings). The smooth area round each point is removed up
            to the nearest crisp edge, as far as it stays within k of the ground
            colour (60 if not given). The object mask does not hold this back, so
            what each point removed is looked at before it is kept (a point in a
            glare beside a pale rim took strips of the rim on the great axe).
    solid_polys: outlines drawn ON the true edge of a part whose own colour is close to the ground's (the shaded
            side of a pearl). Nothing inside is removed and nothing inside is blended towards the new ground.
    keep_mask: pixels that are the weapon for certain (true/false picture); never removed.
    k_doubt: how close to the ground colour a pixel must be to be removed where
            the object mask is doubtful (0.5 to 0.9); 0 switches that off.
    holes_doubt: allow enclosed pockets where the object mask is doubtful.
    """
    img = rgb.astype(np.float32)
    h, w = img.shape[:2]
    S = saliency(rgb) if sal is None else sal
    G = grad_mag(img)
    # ground field, refined on sure ground
    frame = np.zeros((h, w), bool); f = max(8, int(0.03 * min(h, w)))
    frame[:f] = frame[-f:] = True; frame[:, :f] = frame[:, -f:] = True
    if ground is not None:                      # the ground is already one known flat colour
        B = np.empty_like(img); B[:] = np.asarray(ground, np.float32)
    else:
        B = fit_ground(img, frame, deg=2)
    for _ in range(0 if ground is not None else 3):
        K = np.linalg.norm(img - B, axis=2)
        cand = (K < 14) & (G < 3.5)
        sure, _, _ = _border_connected(cand)
        sure = cv2.erode(sure.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        if sure.sum() < 0.02 * h * w:
            break
        B = fit_ground(img, sure, deg=3)
    K = np.linalg.norm(img - B, axis=2)
    core = S > 0.9
    smooth = G < g_air
    # outside the object mask: any smooth area is ground, shadow or haze;
    # inside a doubtful mask (0.5 to 0.9): only what is exactly ground-coloured
    passable = smooth & (((S < 0.5) & (K < k_cap)) | ((S < 0.9) & (K < k_doubt)))
    keepm = _poly_mask(h, w, keep_polys)
    for (x0, y0, x1, y1) in keep_boxes:
        keepm[y0:y1, x0:x1] = True
    if keep_mask is not None:
        keepm |= keep_mask
    solidm = _poly_mask(h, w, solid_polys)
    keepm |= solidm
    airm = _poly_mask(h, w, air_polys)
    for (x0, y0, x1, y1) in air_boxes:
        airm[y0:y1, x0:x1] = True
    passable &= ~keepm
    air, lab, n = _border_connected(passable)
    # enclosed pockets
    pockets = (smooth & (K < k_hole)) & ~air
    npk, plab, stats, _ = cv2.connectedComponentsWithStats(pockets.astype(np.uint8), connectivity=4)
    holes = np.zeros((h, w), bool)
    if npk > 1 and allow_holes:
        ids = np.arange(npk)
        area = stats[:, cv2.CC_STAT_AREA]
        ksum = np.bincount(plab.reshape(-1), weights=K.reshape(-1), minlength=npk)
        ssum = np.bincount(plab.reshape(-1), weights=S.reshape(-1), minlength=npk)
        kmax = np.zeros(npk); np.maximum.at(kmax, plab.reshape(-1), K.reshape(-1))
        kmean = ksum / np.maximum(area, 1); smean = ssum / np.maximum(area, 1)
        ok = (smean < 0.5) & (kmean < 0.6 * k_hole)
        if holes_doubt:
            ok |= (smean < 0.9) & (kmean < 6.0) & (kmax < 14.0)
        ok &= area >= 12
        ok[0] = False
        holes = ok[plab]
    holes &= ~keepm
    air = air | holes
    # floor-contact shadow: thin dark slivers of ground colour under the lowest part
    ys = np.flatnonzero((~air).any(axis=1))
    if len(ys):
        y_lo = int(ys.max() - 0.04 * (ys.max() - ys.min()))
        lum = img.mean(axis=2); lumB = B.mean(axis=2)
        ratio = lum / np.maximum(lumB, 1.0)
        tint = np.linalg.norm(img - B * ratio[..., None], axis=2)      # colour apart from darkening
        shadowy = (~air) & (S < 0.5) & (ratio < 1.02) & (tint < 12.0)
        shadowy[:y_lo] = False
        grow = air.copy()
        for _ in range(40):
            nxt = grow | (cv2.dilate(grow.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0) & shadowy
            if (nxt == grow).all():
                break
            grow = nxt
        grow[keepm] = air[keepm]
        air = grow
    air = air | airm
    # eaten parts: a pale smooth part the object mask missed (a pearl, an enamel plate) is flooded like haze.
    # Unlike haze or shadow it has a crisp rim where it meets the ground. Such parts are given back.
    restored = np.zeros((h, w), bool)
    if restore and ground is None:
        restored, removed_report = _eaten_parts(air, K)
        restored &= ~airm
        air = air & ~restored
    else:
        removed_report = []
    seeded = np.zeros((h, w), bool)
    for sd in air_seeds:
        x, y = int(sd[0]), int(sd[1]); kmax = float(sd[2]) if len(sd) > 2 else 60.0
        ok = (smooth & (K < kmax) & ~keepm).astype(np.uint8)
        if ok[y, x]:
            _, lab_s = cv2.connectedComponents(ok, connectivity=4)
            seeded |= lab_s == lab_s[y, x]
        elif verbose:
            print(f"  seed ({x}, {y}) is not on smooth ground-like pixels; skipped")
    seeded &= ~air                               # what the hand-set points removed beyond the rest
    air = air | seeded
    if debug is not None:
        debug.update(K=K, G=G, S=S, air=air, restored=restored, removed=removed_report, seeded=seeded)
    # edge band: local two-colour estimate
    air_u8 = air.astype(np.uint8)
    near = cv2.dilate(air_u8, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * band + 1, 2 * band + 1))) > 0
    bandm = near & ~air
    wair = cv2.erode(air_u8, np.ones((3, 3), np.uint8)).astype(np.float32)
    num = cv2.GaussianBlur(img * wair[..., None], (0, 0), 3.0)
    den = cv2.GaussianBlur(wair, (0, 0), 3.0)
    Bl = np.where(den[..., None] > 1e-3, num / np.maximum(den[..., None], 1e-3), B)
    Kl = np.linalg.norm(img - Bl, axis=2)
    Kl_obj = np.where(air, 0, Kl).astype(np.float32)
    kmaxn = cv2.dilate(Kl_obj, np.ones((2 * band + 1, 2 * band + 1), np.uint8))
    a_band = np.clip(Kl / np.maximum(kmaxn, 12.0), 0, 1)
    alpha = np.where(air, 0.0, 1.0).astype(np.float32)
    alpha[bandm] = a_band[bandm]
    if ground is not None:
        Bl = B
        Kl = K
        Kl_obj = np.where(air, 0, Kl).astype(np.float32)
        kmaxn = cv2.dilate(Kl_obj, np.ones((2 * band + 1, 2 * band + 1), np.uint8))
        a_band = np.clip(Kl / np.maximum(kmaxn, 12.0), 0, 1)
        alpha = np.where(air, 0.0, 1.0).astype(np.float32)
        alpha[bandm] = a_band[bandm]
        out = img.copy()                        # edges are already blended against this ground
    else:
        alpha[solidm & ~air] = 1.0
        out = img + (1.0 - alpha[..., None]) * (T_GREY - Bl)
    out[air] = T_GREY
    out = np.clip(out + 0.5, 0, 255).astype(np.uint8)
    leak = float((air & core).sum()) / max(1, int(core.sum()))
    info = dict(air_frac=float(air.mean()), holes=int(holes.sum()), leak_into_core=leak,
                given_back_px=int(restored.sum()), seeded_px=int(seeded.sum()),
                removed_far_from_ground=[r for r in removed_report if r["k"] >= 60 and not r["given_back"]],
                ground_mean=[float(x) for x in B.reshape(-1, 3).mean(0, dtype=np.float64)])
    if verbose:
        print("  matte:", info)
    return out, alpha, info
