#!/usr/bin/env python3
"""Front views at the resolution the sections were rendered in (5/3 of the approved pictures).

  hires.py build CODE [CODE ...]     build, measure, write the outputs to mw/hires/<CODE>/out/
  hires.py probe CODE                print the fit residual per section, with and without an ECC refit

No picture model is called. Everything is computed from the approved picture and the takes on disk.
See README.md beside this file.
"""
import glob
import json
import os
import sys
import time

import cv2
import numpy as np

WS = "/home/user/workspace"
APPROVED = os.path.join(WS, "wap2/references/approved")
MW = os.path.join(WS, "mw")
OUT = os.path.join(MW, "hires")
CFG = json.load(open(os.path.join(WS, "wap2/references/masters/tools/weapons.json")))
G = np.array([110, 110, 112], np.float32)
K = 5.0 / 3.0                      # hi-res pixels per frame pixel
SIG_E = 3.0                        # frame px: the band in which a take must agree with the approved picture
TAU_LO, TAU_HI = 6.0, 12.0         # agreement tolerance (levels, summed over the 3 channels): full weight below LO, none above HI
BORDER = 10                        # frame px at a section's border that are not used
IBP_ITERS = 4                      # back-projection passes for the picture
SHARP_ITERS, SHARP_T = 4, 1.5      # narrow-kernel passes for what is left above SHARP_T levels
SHARP_MAX = int(os.environ.get("HIRES_SHARP_MAX", "24"))  # more of them, only while the 99.9th percentile or the largest difference is not yet 10 % inside its limit
MASK_ITERS = 8                     # and for the outline mask
LOCK = dict(mean=0.30, p999=2.5, max=12.0, iou=0.999, outside=1.0)   # limits set from the pilot, see README

cv2.setNumThreads(2)


MEND_CLAMP = os.environ.get("HIRES_MEND_CLAMP", "none")   # "none": the band is the plain enlargement as it is; "line" / "channel": also held under a blend by the mask (tried, see README)
MEND_P = os.path.join(OUT, "mend.json")    # places mended after a look: {CODE: [{box (hi-res px of the file), what, found_by}]}
MEND_FULL, MEND_FADE = 2.0, 1.5            # hi-res px from a hard cut-out edge: enlarged only within FULL, fading out over FADE more


def rd(p):
    im = cv2.imread(p, cv2.IMREAD_COLOR)
    if im is None:
        raise SystemExit("cannot read " + p)
    return cv2.cvtColor(im, cv2.COLOR_BGR2RGB)


def wr(p, rgb, q=None):
    bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR) if rgb.ndim == 3 else rgb
    ok = cv2.imwrite(p, bgr, [cv2.IMWRITE_JPEG_QUALITY, q] if q else [cv2.IMWRITE_PNG_COMPRESSION, 6])
    if not ok:
        raise IOError("could not write " + p)


def by_path(code):
    """Pictures given by path, not from references/approved (BD195A, BD195B: made ahead of Brandon's pick, not approved)."""
    import bd195
    return bd195 if code in bd195.CODES else None


def cfg_code(code):
    return by_path(code).BASE if by_path(code) else code


def shown(code):
    """(code as written in file names and titles, tag put after the file's name, word for the source picture)."""
    b = by_path(code)
    return (b.BASE, f" ({b.CODES[code]['tag']})", "final") if b else (code, "", "approved")


def approved_path(code):
    if by_path(code):
        return by_path(code).picture_path(code)
    hits = glob.glob(os.path.join(APPROVED, f"Fantasy RPG Weapon Pack 2 - {code} *.png"))
    if len(hits) != 1:
        raise SystemExit(f"{code}: {len(hits)} approved pictures")
    return hits[0]


def weapon_name(code):
    if by_path(code):
        return by_path(code).NAME
    b = os.path.basename(approved_path(code))
    return b.split(" - ")[1][len(code) + 1:].split(" final picture")[0]


def down(x, size):
    """Area filter to the approved size (exact 5 -> 3 pixel blocks)."""
    return cv2.resize(x, size, interpolation=cv2.INTER_AREA)


def up(x, size):
    return cv2.resize(x, size, interpolation=cv2.INTER_LANCZOS4)


def sources(code):
    """The takes that the join used: list of dicts (dir, code, tile, join entry). SW127 has its own, see sw127()."""
    d = os.path.join(MW, code)
    sec = json.load(open(os.path.join(d, "sections.json")))
    jn = json.load(open(os.path.join(d, "join.json")))
    out = []
    for r in jn["sections"]:
        t = [t for t in sec["tiles"] if t["n"] == r["section"]][0]
        if r.get("used") is False:
            continue
        out.append(dict(path=t["out"] if t.get("out") else os.path.join(d, "sections", r["file"]), x=t["x"], y=t["y"], w=t["w"], h=t["h"],
                        affine=r["affine"], n=r["section"], label=f"s{r['section']} {r['file']}",
                        fails=bool(r.get("fails")), ecc=r.get("ecc")))
    return out


def take_to_hires(src, tall, roi_h, refine=None):
    """Warp a take into the hi-res frame over roi_h = (X0, Y0, X1, Y1), by the join's own fit.

    masters.py: the take is reduced to the section's size (cv2.resize, pixel centres), then
    al(x, y) = reduced(aff @ [x, y, 1]) with x, y in section pixels. Composed here in one step:
      frame f = (h + 0.5) * 0.6 - 0.5 ; section s = f - (x, y) ; reduced r = aff s ; take p = (r + 0.5) * k - 0.5
    For the lying frame (BD201) the join works transposed; so do we.
    `refine` is an optional 2x3 affine in frame pixels (take_frame = refine @ approved_frame), from an ECC refit.
    """
    take = rd(src["path"]).astype(np.float32)
    if not tall:
        take = np.ascontiguousarray(take.transpose(1, 0, 2))
    x, y, tw, th = (src["x"], src["y"], src["w"], src["h"]) if tall else (src["y"], src["x"], src["h"], src["w"])
    Ht, Wt = take.shape[:2]
    # a section rendered closer than the hi-res frame (SW127's recut blade, a closer section of one part) is first
    # reduced by the area filter to the hi-res scale, so that the warp never has to shrink and cannot alias
    if Wt / tw * 0.6 > 1.05 or Ht / th * 0.6 > 1.05:
        take = cv2.resize(take, (int(round(tw / 0.6)), int(round(th / 0.6))), interpolation=cv2.INTER_AREA)
        Ht, Wt = take.shape[:2]
    to3 = lambda m: np.vstack([np.array(m, np.float64), [0, 0, 1]])
    h2f = to3([[0.6, 0, -0.2], [0, 0.6, -0.2]])
    f2f = to3(refine) if refine is not None else np.eye(3)
    f2s = to3([[1, 0, -x], [0, 1, -y]])
    aff = to3(src["affine"])
    kx, ky = Wt / tw, Ht / th
    r2p = to3([[kx, 0, 0.5 * kx - 0.5], [0, ky, 0.5 * ky - 0.5]])
    X0, Y0, X1, Y1 = roi_h
    off = to3([[1, 0, X0], [0, 1, Y0]])
    M = (r2p @ aff @ f2s @ f2f @ h2f @ off)[:2].astype(np.float64)
    out = cv2.warpAffine(take, M, (X1 - X0, Y1 - Y0), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP,
                         borderMode=cv2.BORDER_REPLICATE)
    return out, (kx * 0.6, ky * 0.6)


def roi_of(src, tall, FW, FH):
    """The section's box in frame pixels, shrunk to multiples of 3 so that it is whole 5-pixel blocks at hi-res."""
    x, y, tw, th = (src["x"], src["y"], src["w"], src["h"]) if tall else (src["y"], src["x"], src["h"], src["w"])
    x0, y0 = -(-max(0, x) // 3) * 3, -(-max(0, y) // 3) * 3
    x1, y1 = (min(FW, x + tw) // 3) * 3, (min(FH, y + th) // 3) * 3
    return (x0, y0, x1, y1), (x0 * 5 // 3, y0 * 5 // 3, x1 * 5 // 3, y1 * 5 // 3)


def disagreement(A_roi, dT):
    """How far the take, reduced, is from the approved picture in the fine band (levels, summed over channels)."""
    r = A_roi - dT
    e = np.abs(r - cv2.GaussianBlur(r, (0, 0), SIG_E)).sum(axis=2)
    return cv2.GaussianBlur(e, (0, 0), 2.0)


def ecc_refit(A_roi, dT, amask):
    """Affine refit of the reduced take against the approved picture (frame pixels, in the ROI's own coordinates)."""
    g = lambda im: cv2.cvtColor(np.clip(im, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)
    warp = np.eye(2, 3, dtype=np.float32)
    try:
        crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 100, 1e-7)
        cc, warp = cv2.findTransformECC(g(A_roi), g(dT), warp, cv2.MOTION_AFFINE, crit, amask, 3)
    except cv2.error:
        return None, -1.0
    return warp, float(cc)


def load_weapon(code):
    A = rd(approved_path(code))
    w = CFG["weapons"][cfg_code(code)]
    FW, FH = w["frame"]
    assert A.shape[1] == FW and A.shape[0] == FH, (A.shape, FW, FH)
    apath = os.path.join(MW, code, "final_alpha.png")
    if code == "SW127":
        import sw127
        apath = sw127.alpha_path()
    if by_path(code):
        apath = by_path(code).alpha_path()
    alpha = cv2.imread(apath, cv2.IMREAD_GRAYSCALE)
    assert alpha.shape == A.shape[:2]
    # the alpha must be the approved picture's own: flat ground wherever it is clear
    g = (A == G.astype(np.uint8)).all(axis=2)
    bad = int(((alpha == 0) & ~g).sum())
    if bad:
        raise SystemExit(f"{code}: {bad} pixels are not ground where the outline says ground; outline is not this picture's")
    tall = FH >= FW
    if not tall:
        A = np.ascontiguousarray(A.transpose(1, 0, 2)); alpha = np.ascontiguousarray(alpha.T)
    return A, alpha, tall


def get_sources(code):
    if code == "SW127":
        import sw127
        return sw127.sources()
    if by_path(code):
        return by_path(code).sources(code)
    return sources(code)


def cmd_probe(code):
    A8, alpha8, tall = load_weapon(code)
    A = A8.astype(np.float32); FH, FW = A.shape[:2]
    for s in get_sources(code):
        (x0, y0, x1, y1), rh = roi_of(s, tall, FW, FH)
        Tw, sc = take_to_hires(s, tall, rh)
        Ar = A[y0:y1, x0:x1]; am = alpha8[y0:y1, x0:x1] > 128
        dT = down(Tw, (x1 - x0, y1 - y0))
        e0 = disagreement(Ar, dT)
        warp, cc = ecc_refit(Ar, dT, (am * 255).astype(np.uint8))
        line = f"{code} {s['label']}: scale {sc[0]:.4f} {sc[1]:.4f}; e median {np.median(e0[am]):.2f} mean {e0[am].mean():.2f} p90 {np.percentile(e0[am], 90):.2f}"
        if warp is not None:
            # refit is in ROI coordinates: move to frame coordinates
            W3 = np.vstack([warp, [0, 0, 1]]).astype(np.float64)
            Tm = np.array([[1, 0, x0], [0, 1, y0], [0, 0, 1]], np.float64)
            ref = (Tm @ W3 @ np.linalg.inv(Tm))[:2]
            Tw2, _ = take_to_hires(s, tall, rh, refine=ref)
            e1 = disagreement(Ar, down(Tw2, (x1 - x0, y1 - y0)))
            line += f" | after ECC refit (cc {cc:.4f}, shift {warp[0,2]:+.3f} {warp[1,2]:+.3f}, a {warp[0,0]:.5f} {warp[1,1]:.5f}): median {np.median(e1[am]):.2f} mean {e1[am].mean():.2f} p90 {np.percentile(e1[am], 90):.2f}"
        print(line, flush=True)


def build(code, refit=True, verbose=True):
    t0 = time.time()
    A8, alpha8, tall = load_weapon(code)
    FH, FW = A8.shape[:2]
    HW, HH = FW * 5 // 3, FH * 5 // 3
    A = A8.astype(np.float32)
    alpha = alpha8.astype(np.float32) / 255.0
    srcs = get_sources(code)
    log = []
    # ---- pass 1: every used take into the hi-res frame; its fine detail D and its disagreement E
    Ds, Es, rois = [], [], []
    for s in srcs:
        (x0, y0, x1, y1), rh = roi_of(s, tall, FW, FH)
        Ar = A[y0:y1, x0:x1]; am = alpha8[y0:y1, x0:x1] > 128
        Tw, sc = take_to_hires(s, tall, rh)
        dT = down(Tw, (x1 - x0, y1 - y0))
        e = disagreement(Ar, dT)
        if s.get("only"):                       # a take that made one box of the picture only (BD195B's shaft strip): it counts there only
            bx0, by0, bx1, by1 = s["only"] if tall else (s["only"][1], s["only"][0], s["only"][3], s["only"][2])
            inbox = np.zeros(e.shape, bool); inbox[max(0, by0 - y0):max(0, by1 - y0), max(0, bx0 - x0):max(0, bx1 - x0)] = True
            e = np.where(inbox, e, 1e6).astype(np.float32); am = am & inbox
            refit_here = False                  # its fit is the one that laid it in; a refit over so small a box is not trusted
        else:
            refit_here = refit
        rec = dict(section=s["label"], box_frame=[x0, y0, x1, y1], scale=[round(sc[0], 5), round(sc[1], 5)],
                   e_median=float(np.median(e[am])) if am.any() else None, refit=False)
        if refit_here and am.sum() > 2000:
            warp, cc = ecc_refit(Ar, dT, (am * 255).astype(np.uint8))
            if warp is not None and abs(warp[0, 2]) < 2 and abs(warp[1, 2]) < 2:
                W3 = np.vstack([warp, [0, 0, 1]]).astype(np.float64)
                Tm = np.array([[1, 0, x0], [0, 1, y0], [0, 0, 1]], np.float64)
                ref = (Tm @ W3 @ np.linalg.inv(Tm))[:2]
                Tw2, _ = take_to_hires(s, tall, rh, refine=ref)
                dT2 = down(Tw2, (x1 - x0, y1 - y0))
                e2 = disagreement(Ar, dT2)
                # keep the refit only if it lowers the residual
                if np.median(e2[am]) < 0.98 * np.median(e[am]) and e2[am].mean() < e[am].mean():
                    Tw, dT, e = Tw2, dT2, e2
                    rec.update(refit=True, refit_shift=[float(warp[0, 2]), float(warp[1, 2])],
                               e_median_refit=float(np.median(e2[am])))
                del Tw2
        D = Tw - up(dT, (rh[2] - rh[0], rh[3] - rh[1]))
        Ds.append(D.astype(np.float16)); Es.append(e); rois.append(((x0, y0, x1, y1), rh))
        log.append(rec)
        if verbose:
            print(f"  {rec['section']}: e median {rec['e_median']:.2f}" + (f" -> {rec['e_median_refit']:.2f} after refit" if rec["refit"] else ""), flush=True)
        del Tw, dT, D
    # ---- weights at frame scale: the best-agreeing take wins, only where it agrees
    n = len(srcs)
    Efull = np.full((n, FH, FW), 1e6, np.float32)
    for i, ((x0, y0, x1, y1), _) in enumerate(rois):
        b = BORDER
        Efull[i, y0 + b:y1 - b, x0 + b:x1 - b] = Es[i][b:-b, b:-b]
    best = Efull.argmin(axis=0)
    Wsum = np.zeros((FH, FW), np.float32)
    Wi = []
    for i, ((x0, y0, x1, y1), _) in enumerate(rois):
        sel = cv2.GaussianBlur((best[y0:y1, x0:x1] == i).astype(np.float32), (0, 0), 2.0)
        tt = np.clip((Es[i] - TAU_LO) / (TAU_HI - TAU_LO), 0, 1)
        q = 1.0 - tt * tt * (3 - 2 * tt)
        inb = np.zeros_like(q); inb[BORDER:-BORDER, BORDER:-BORDER] = 1.0
        q = np.minimum(q, cv2.GaussianBlur(inb, (0, 0), 2.0) * inb)
        wi = (sel * q).astype(np.float32)
        Wi.append(wi)
        Wsum[y0:y1, x0:x1] += wi
    seam = np.zeros((FH, FW), np.uint8)       # where the take used changes inside the weapon (for the look)
    seam[:, 1:] |= (best[:, 1:] != best[:, :-1]); seam[1:] |= (best[1:] != best[:-1])
    del Efull
    # ---- the picture
    U = up(A, (HW, HH))
    H = U.copy()
    Dabs = np.zeros((HH, HW), np.float32)     # how much detail went in (for the look and the measures)
    for i, ((x0, y0, x1, y1), (X0, Y0, X1, Y1)) in enumerate(rois):
        wh = cv2.resize(Wi[i], (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_LINEAR)
        add = Ds[i].astype(np.float32) * wh[..., None]
        H[Y0:Y1, X0:X1] += add
        Dabs[Y0:Y1, X0:X1] += np.abs(add).sum(axis=2)
        Ds[i] = None
    del Ds
    # ---- outline: the approved one. Nothing beyond it by more than 1 frame pixel, ground exact outside
    support = cv2.resize((alpha8 > 0).astype(np.float32), (HW, HH), interpolation=cv2.INTER_LINEAR) > 0
    ground = ~support
    ah = np.clip(cv2.resize(alpha, (HW, HH), interpolation=cv2.INTER_CUBIC), 0, 1)
    for it in range(MASK_ITERS):               # reducing the mask gives the approved outline back
        ah[ground] = 0
        ah += cv2.resize(alpha - down(ah, (FW, FH)), (HW, HH), interpolation=cv2.INTER_CUBIC)
        np.clip(ah, 0, 1, out=ah)
    ah[ground] = 0
    mask8 = np.clip(ah * 255 + 0.5, 0, 255).astype(np.uint8)
    del ah, support
    # ---- reducing H must give the approved picture back: back-projection of what is left
    for it in range(IBP_ITERS):
        np.clip(H, 0, 255, out=H)
        H[ground] = G
        d = A - down(H, (FW, FH))
        H += up(d, (HW, HH))
    # what is still left after that sits at hard one-pixel steps of the approved picture (a white rim beside a dark
    # line), which the smooth kernel cannot follow: the part of it above SHARP_T levels goes back with a narrow kernel
    wpn_ = alpha8 > 0
    passes = 0
    for it in range(max(SHARP_ITERS, SHARP_MAX)):
        np.clip(H, 0, 255, out=H)
        H[ground] = G
        d = A - down(H, (FW, FH))
        if it >= SHARP_ITERS:
            dw_ = np.abs(d)[wpn_]
            if float(np.percentile(dw_, 99.9, axis=0).max()) <= 0.9 * LOCK["p999"] and float(dw_.max()) <= 0.9 * LOCK["max"]:
                break
            del dw_
        d -= np.clip(d, -SHARP_T, SHARP_T)
        H += cv2.resize(d, (HW, HH), interpolation=cv2.INTER_LINEAR)
        passes += 1
    np.clip(H, 0, 255, out=H)
    H8 = (H + 0.5).astype(np.uint8)
    H8[ground] = G.astype(np.uint8)
    del H
    offg0 = (H8 != G.astype(np.uint8)).any(axis=2)                       # off the ground colour, as built
    mend = edge_mend(code, H8, U, mask8, A8, alpha8, tall, ground)      # named places only (mw/hires/mend.json); mask8 here is still as computed
    # one rule for mask and ground: wherever the outline mask is 0 the picture is exactly the ground colour.
    # Held from the mask's side (the picture is not touched, so the lock is not touched): a pixel that is off the
    # ground colour and whose mask rounded to 0 gets mask 1 (of 255).
    offg = (H8 != G.astype(np.uint8)).any(axis=2)
    if mend:
        offg |= offg0                  # a mended pixel that is ground now keeps the mask value 1 it had: the masks do not change by a mend
    del offg0
    raised = int(((mask8 == 0) & offg).sum())
    mask8[(mask8 == 0) & offg] = 1
    U8 = np.clip(U + 0.5, 0, 255).astype(np.uint8)
    del U
    m = measure(code, A8, alpha8, H8, U8, mask8, Wsum, tall, ground)
    m["narrow_passes"] = passes
    if mend:
        # how many of the pixels over the limit for "largest" now lie in a mended box
        dmx = np.abs(down(H8.astype(np.float32), (FW, FH)) - A).max(axis=2) * (alpha8 > 0)
        inb = np.zeros((FH, FW), bool)
        for j in mend:
            b = j["frame_box"] if tall else [j["frame_box"][1], j["frame_box"][0], j["frame_box"][3], j["frame_box"][2]]
            inb[max(0, b[1] - 1):b[3] + 2, max(0, b[0] - 1):b[2] + 2] = True
        m["edge_mend"] = dict(places=mend, px_over_largest_limit_in_mended_boxes=int(((dmx > LOCK["max"]) & inb).sum()),
                              px_over_largest_limit_elsewhere=int(((dmx > LOCK["max"]) & ~inb).sum()),
                              largest_elsewhere=round(float(dmx[~inb].max()), 2), largest_in_mended_boxes=round(float(dmx[inb].max()), 2))
        del dmx, inb
    m["mask_rule"] = dict(rule="mask 0 means the picture is exactly 110,110,112", mask_px_raised_from_0_to_1=raised,
                          mask_0_but_not_ground_px=int(((mask8 == 0) & (H8 != G.astype(np.uint8)).any(axis=2)).sum()),
                          mask_over_0_and_exactly_ground_px=int(((mask8 > 0) & ~(H8 != G.astype(np.uint8)).any(axis=2)).sum()))
    m["other_filters"] = other_filters(A8, alpha8, H8, U8)
    m["overshoot"] = overshoot(A8, alpha8, H8, mask8)
    softness(m, H8, tall)
    # control: the approved picture enlarged and back-projected the same way, with no detail from the takes.
    # It shows how much of the gain is the takes' own detail and how much is only the enlargement made exact.
    C = U8.astype(np.float32)
    for it in range(IBP_ITERS):
        np.clip(C, 0, 255, out=C); C[ground] = G
        C += up(A - down(C, (FW, FH)), (HW, HH))
    C8 = np.clip(C + 0.5, 0, 255).astype(np.uint8); del C
    inner = cv2.erode((mask8 > 127).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    gray = lambda x: cv2.cvtColor(x, cv2.COLOR_RGB2GRAY).astype(np.float32)
    lap = lambda x: float(cv2.Laplacian(gray(x), cv2.CV_32F)[inner].var())
    def beyond(x):                     # what is lost when the picture goes through the approved size and back
        x = x.astype(np.float32)
        d = x - up(down(x, (FW, FH)), (HW, HH))
        return float(np.sqrt((d[inner] ** 2).mean()))
    lu, lc, lh = lap(U8), lap(C8), lap(H8)
    m["gain"].update(control_laplacian_ratio=round(lc / max(1e-6, lu), 3), laplacian_ratio_over_control=round(lh / max(1e-6, lc), 3),
                     beyond_approved_resolution_rms=dict(enlarged=round(beyond(U8), 3), control=round(beyond(C8), 3), rendered=round(beyond(H8), 3)))
    del C8
    m["sections"] = log
    wcfg = CFG["weapons"][cfg_code(code)]
    for a in m["enlarged_only_areas"]:
        bx = a["box"] if tall else [a["box"][1], a["box"][0], a["box"][3], a["box"][2]]
        hints = []
        cover = []
        for i, ((x0, y0, x1, y1), _) in enumerate(rois):
            ix0, iy0, ix1, iy1 = max(bx[0], x0), max(bx[1], y0), min(bx[2], x1), min(bx[3], y1)
            if ix1 > ix0 and iy1 > iy0:
                e = Es[i][iy0 - y0:iy1 - y0, ix0 - x0:ix1 - x0]
                e = e[e < 1e5]                  # a take that counts in one box only is not "over" the rest of its region
                if not e.size:
                    continue
                cover.append(f"{srcs[i]['label']} (disagreement median {float(np.median(e)):.1f}" + (", section failed its measure" if srcs[i].get("fails") else "") + ")")
        hints.append("takes over it: " + ("; ".join(cover) if cover else "none"))
        def overlaps(q):
            if isinstance(q[0], (list, tuple)):
                xs = [p[0] for p in q]; ys = [p[1] for p in q]; q = [min(xs), min(ys), max(xs), max(ys)]
            b = a["box"]
            return min(b[2], q[2]) > max(b[0], q[0]) and min(b[3], q[3]) > max(b[1], q[1])
        if any(overlaps(q) for q in wcfg.get("keep_base", [])):
            hints.append("in a keep_base place of the join (the close-up's own pixels stay)")
        kc = wcfg.get("keep_crisp")
        if isinstance(kc, dict) and any(overlaps(q) for q in kc.get("boxes", [])):
            hints.append("in a keep_crisp box of the join (the close-up's own pixels stay where they are crisper)")
        a["hints"] = hints
    m["seconds"] = round(time.time() - t0, 1)
    return dict(A8=A8, alpha8=alpha8, H8=H8, U8=U8, mask8=mask8, Wsum=Wsum, Dabs=Dabs, seam=seam, tall=tall, m=m,
                rois=rois, srcs=srcs, mend=mend, offg_raise=offg if mend else None)


def edge_mend(code, H8, U, mask8, A8, alpha8, tall, ground):
    """Mend named places where the lock step could not hold a hard cut-out edge of the approved picture (alpha 200 or
    more straight to 0 in one frame pixel, dark against the ground): there it made a black saw-tooth inside the edge
    and pale dots outside it (found at BD77's lower tip by the second look). In a band of MEND_FULL hi-res pixels
    each side of such an edge (fading out over MEND_FADE more), inside the named box only, the picture becomes the
    plain enlargement of the approved picture: no detail from the takes, no lock step. No pixel there may be brighter
    than a blend of weapon and ground allows by the mask, and the flat ground stays flat. H8 is changed in place;
    nothing outside the boxes is touched. Returns one record per box."""
    if not os.path.exists(MEND_P):
        return []
    jobs = [j for j in json.load(open(MEND_P)).get(code, []) if j.get("mend") == "band"]      # the first band mend: withdrawn, no place uses it
    FH, FW = alpha8.shape
    k = np.ones((3, 3), np.uint8)
    g8 = G.astype(np.uint8)
    recs = []
    for j in jobs:
        bx = list(j["box"]) if tall else [j["box"][1], j["box"][0], j["box"][3], j["box"][2]]
        # a frame window round the box on whole blocks of 3 x 3 frame pixels (5 x 5 hi-res), so reducing it is exact
        fx0 = max(0, (int(bx[0] / K) - 9) // 3 * 3); fy0 = max(0, (int(bx[1] / K) - 9) // 3 * 3)
        fx1 = min(FW, -(-(int(bx[2] / K) + 9) // 3) * 3); fy1 = min(FH, -(-(int(bx[3] / K) + 9) // 3) * 3)
        X0, Y0, X1, Y1 = fx0 * 5 // 3, fy0 * 5 // 3, fx1 * 5 // 3, fy1 * 5 // 3
        size = (X1 - X0, Y1 - Y0)
        al = alpha8[fy0:fy1, fx0:fx1]; A = A8[fy0:fy1, fx0:fx1].astype(np.float32)
        # a hard step of the cut-out: cover (alpha) changes by half or more of full within one frame pixel
        ai = al.astype(np.int16)
        hard = ((ai - cv2.erode(al, k)) >= 128).astype(np.uint8)           # the covered side of such a step
        zero = ((cv2.dilate(al, k) - ai) >= 128).astype(np.uint8)          # the bare side of it
        hh = cv2.resize(hard, size, interpolation=cv2.INTER_NEAREST); zh = cv2.resize(zero, size, interpolation=cv2.INTER_NEAREST)
        fb = [int(v / K) for v in bx]
        rec = dict(box=list(j["box"]), frame_box=[int(v / K) for v in j["box"]], what=j.get("what", ""), found_by=j.get("found_by", ""),
                   hard_edge_frame_px=int(hard[max(0, fb[1] - fy0):fb[3] - fy0 + 1, max(0, fb[0] - fx0):fb[2] - fx0 + 1].sum()), full_px=MEND_FULL, fade_px=MEND_FADE,
                   clamp=j.get("clamp", MEND_CLAMP), why_this_way=j.get("why_this_way", ""))
        if not hh.any() or not zh.any():
            rec.update(band_px=0, changed_px=0); recs.append(rec); continue
        t = np.maximum(cv2.distanceTransform(1 - hh, cv2.DIST_L2, 5), cv2.distanceTransform(1 - zh, cv2.DIST_L2, 5))
        w = np.clip((MEND_FULL + MEND_FADE - t) / MEND_FADE, 0, 1)
        inbox = np.zeros(w.shape, np.float32); inbox[max(0, bx[1] - Y0):max(0, bx[3] - Y0), max(0, bx[0] - X0):max(0, bx[2] - X0)] = 1
        w = (w * inbox)[..., None]
        old = H8[Y0:Y1, X0:X1].copy()
        m8 = mask8[Y0:Y1, X0:X1]; m = (m8.astype(np.float32) / 255.0)[..., None]
        gr = ground[Y0:Y1, X0:X1]
        P = w * np.clip(U[Y0:Y1, X0:X1], 0, 255) + (1 - w) * old
        clamp = j.get("clamp", MEND_CLAMP)
        if clamp == "channel":                                       # first version (cut each channel alone: it shifts the hue, kept only to show that)
            P = np.where(w > 0, np.minimum(P, G + m * (255.0 - G)), P)
        elif clamp == "line":                                        # no brighter than a blend of weapon and ground: the pixel is pulled
            over = np.maximum(P - G, 1e-6); s_ = np.minimum(1.0, (m * (255.0 - G) / over).min(axis=2, keepdims=True))   # toward the ground along the
            P = np.where(w > 0, G + s_ * (P - G), P)                      # straight line ground..pixel, all channels by one factor: the hue stays
        new = (P + 0.5).astype(np.uint8)
        new[gr] = g8                                                      # the flat ground stays flat
        new[(m8 == 0) & (old == g8).all(axis=2)] = g8                     # and so does every pixel that was ground under a mask of 0: the masks stay as they were
        H8[Y0:Y1, X0:X1] = new
        # ---- what it did, before -> after, inside this window
        lo = cv2.resize(cv2.erode(A8[fy0:fy1, fx0:fx1], k), size, interpolation=cv2.INTER_NEAREST).astype(np.int16)
        hi = cv2.resize(cv2.dilate(A8[fy0:fy1, fx0:fx1], k), size, interpolation=cv2.INTER_NEAREST).astype(np.int16)
        band = w[..., 0] > 0
        def tell(Pp):
            d = np.abs(down(Pp.astype(np.float32), (fx1 - fx0, fy1 - fy0)) - A).max(axis=2) * (al > 0)
            q = Pp.astype(np.int16)
            beyond = np.maximum((q - hi).max(axis=2), (lo - q).max(axis=2))
            off = np.abs(q - g8.astype(np.int16)).max(axis=2)
            gs = m8 <= 1                                                  # the ground side: under half a percent of cover
            return dict(reduced_vs_approved_largest=round(float(d.max()), 2), frame_px_over_largest_limit=int((d > LOCK["max"]).sum()),
                        ground_side_px_beyond_approved_local_range_by_over_10=int((gs & (beyond > 10) & (off > 10)).sum()),
                        ground_side_px_beyond_approved_local_range_by_over_30=int((gs & (beyond > 30) & (off > 30)).sum()),
                        outside_half_cover_px_brighter_than_ground_by_over_30=int(((m8 < 128) & ((q - g8.astype(np.int16)).max(axis=2) > 30)).sum()),
                        band_px_at_0=int((band & (Pp.min(axis=2) == 0)).sum()),
                        band_px_darker_than_approved_local_lowest_by_over_10=int((band & ((lo - q).max(axis=2) > 10)).sum()))
        ch = (new != old).any(axis=2)
        rec.update(band_px=int(band.sum()), band_full_px=int((w[..., 0] >= 1).sum()), changed_px=int(ch.sum()),
                   changed_outside_band_px=int((ch & ~band).sum()),
                   largest_change_levels=int(np.abs(new.astype(np.int16) - old.astype(np.int16)).max()),
                   before=tell(old), after=tell(new))
        recs.append(rec)
    return recs


def other_filters(A8, alpha8, H8, U8):
    """The lock holds for area averaging. Here: the same comparison after reducing with other common filters
    (Pillow, antialiased), for this picture and for the plain enlargement taken the same round trip."""
    from PIL import Image
    FH, FW = A8.shape[:2]
    wpn = alpha8 > 0
    A = A8.astype(np.int16)
    out = {}
    for name, f in (("bicubic", Image.BICUBIC), ("lanczos", Image.LANCZOS)):
        o = {}
        for who, X in (("this_picture", H8), ("plain_enlargement", U8)):
            R = np.asarray(Image.fromarray(X).resize((FW, FH), f)).astype(np.int16)
            d = np.abs(R - A).max(axis=2)[wpn]
            o[who] = dict(mean=round(float(d.mean()), 3), p999=round(float(np.percentile(d, 99.9)), 2), max=int(d.max()))
        out[name] = o
    return out


def overshoot(A8, alpha8, H8, mask8):
    """How far the picture goes beyond the approved picture's local range (3x3 frame pixels round the frame pixel a
    hi-res pixel falls in, per channel), over the weapon (mask above half)."""
    FH, FW = A8.shape[:2]; HH, HW = H8.shape[:2]
    k = np.ones((3, 3), np.uint8)
    hi = cv2.resize(cv2.dilate(A8, k), (HW, HH), interpolation=cv2.INTER_NEAREST).astype(np.int16)
    lo = cv2.resize(cv2.erode(A8, k), (HW, HH), interpolation=cv2.INTER_NEAREST).astype(np.int16)
    w = mask8 > 127
    Hh = H8.astype(np.int16)
    ov = (Hh - hi).max(axis=2)[w]; un = (lo - Hh).max(axis=2)[w]
    del hi, lo
    clip_h = float(((H8 == 0) | (H8 == 255)).any(axis=2)[w].mean())
    wa = alpha8 > 127
    clip_a = float(((A8 == 0) | (A8 == 255)).any(axis=2)[wa].mean())
    return dict(share_over_by_more_than_12=round(float((ov > 12).mean()), 5), share_under_by_more_than_12=round(float((un > 12).mean()), 5),
                share_over_by_more_than_24=round(float((ov > 24).mean()), 5), share_under_by_more_than_24=round(float((un > 24).mean()), 5),
                largest_over=int(ov.max()), largest_under=int(un.max()),
                clipped_share=round(clip_h, 5), clipped_share_approved=round(clip_a, 5))


def softness(m, H8, tall):
    """For each enlarged-only area: the detail above the approved size (RMS) inside it and in a ring round it."""
    HH, HW = H8.shape[:2]
    for a in m["enlarged_only_areas"]:
        b = a["box"] if tall else [a["box"][1], a["box"][0], a["box"][3], a["box"][2]]
        x0, y0, x1, y1 = [int(round(v * K)) for v in b]
        pad = max(40, int(0.6 * max(x1 - x0, y1 - y0)))
        X0, Y0, X1, Y1 = max(0, x0 - pad), max(0, y0 - pad), min(HW, x1 + pad), min(HH, y1 + pad)
        g = cv2.cvtColor(H8[Y0:Y1, X0:X1], cv2.COLOR_RGB2GRAY).astype(np.float32)
        isw = (np.abs(H8[Y0:Y1, X0:X1].astype(np.int16) - G.astype(np.int16)).max(axis=2) > 0)
        fh, fw = max(1, int(round(g.shape[0] / K))), max(1, int(round(g.shape[1] / K)))
        d = g - cv2.resize(cv2.resize(g, (fw, fh), interpolation=cv2.INTER_AREA), (g.shape[1], g.shape[0]), interpolation=cv2.INTER_CUBIC)
        inside = np.zeros(g.shape, bool); inside[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] = True
        rin = float(np.sqrt((d[inside & isw] ** 2).mean())) if (inside & isw).any() else 0.0
        rout = float(np.sqrt((d[~inside & isw] ** 2).mean())) if (~inside & isw).any() else 0.0
        a["fine_detail_rms_inside"] = round(rin, 2); a["fine_detail_rms_round_it"] = round(rout, 2)


def measure(code, A8, alpha8, H8, U8, mask8, Wsum, tall, ground):
    FH, FW = A8.shape[:2]; HH, HW = H8.shape[:2]
    A = A8.astype(np.float32)
    wpn = alpha8 > 0
    R = down(H8.astype(np.float32), (FW, FH))
    dif = np.abs(R - A)
    dw = dif[wpn]                                        # n x 3
    mean_c = dw.mean(axis=0); p999_c = np.percentile(dw, 99.9, axis=0); max_c = dw.max(axis=0)
    # the same after rounding the reduced picture to 8 bits (what a viewer would compare)
    # where the largest differences sit (hard one-pixel steps cannot be met exactly at a 5:3 size ratio)
    dmax = dif.max(axis=2) * wpn
    over = (dmax > LOCK["max"]).astype(np.uint8)
    nO, labO, stO, _ = cv2.connectedComponentsWithStats(cv2.dilate(over, np.ones((9, 9), np.uint8)), connectivity=8)
    over_places = []
    for i in range(1, nO):
        x, y, ww, hh = [int(stO[i, k]) for k in range(4)]
        sel = (labO == i) & (over > 0)
        bxo = [x, y, x + ww, y + hh] if tall else [y, x, y + hh, x + ww]
        over_places.append(dict(box=bxo, px=int(sel.sum()), largest=round(float(dmax[sel].max()), 1),
                                on_outline=bool((alpha8[sel] < 255).any() or (cv2.erode(alpha8, np.ones((5, 5), np.uint8))[sel] < 255).any())))
    over_places.sort(key=lambda a: -a["largest"])
    # outline
    rm = down(mask8.astype(np.float32), (FW, FH)) / 255.0
    a, b = rm > 0.5, alpha8 > 127
    iou = float((a & b).sum() / max(1, (a | b).sum()))
    notg = (H8 != G.astype(np.uint8)).any(axis=2)
    sup = cv2.resize((alpha8 > 0).astype(np.uint8), (HW, HH), interpolation=cv2.INTER_NEAREST)
    dist = cv2.distanceTransform(1 - sup, cv2.DIST_L2, 5)
    outside = float(dist[notg].max() / K) if notg.any() else 0.0
    flips = int((b & ~a).sum())                        # at the 50 % level; a pixel of alpha 128 that reads 127
    bitten = int((b & (rm < 0.4)).sum())               # lost by more than a tenth of full cover
    mask_dev = np.abs(rm - alpha8.astype(np.float32) / 255.0)
    lost = int((b & (np.abs(R - G).max(axis=2) < 0.5) & (np.abs(A - G).max(axis=2) >= 2)).sum())
    # gain
    gh = cv2.cvtColor(H8, cv2.COLOR_RGB2GRAY).astype(np.float32); gu = cv2.cvtColor(U8, cv2.COLOR_RGB2GRAY).astype(np.float32)
    inner = cv2.erode((mask8 > 127).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    Wh = cv2.resize(Wsum, (HW, HH), interpolation=cv2.INTER_LINEAR)
    lap = lambda g, mm: float(cv2.Laplacian(g, cv2.CV_32F)[mm].var())
    def grad(g, mm):
        gx = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3)
        return float((gx * gx + gy * gy)[mm].mean())
    det, plain = inner & (Wh > 0.5), inner & (Wh <= 0.5)
    res = dict(
        code=code, name=weapon_name(code), size=[int(H8.shape[1]), int(H8.shape[0])] if tall else [int(H8.shape[0]), int(H8.shape[1])],
        corner=[int(v) for v in H8[0, 0]], ground_exact=bool((H8[ground] == G.astype(np.uint8)).all()) and not bool(mask8[ground].any()),
        reduced_vs_approved=dict(mean_abs=[round(float(v), 4) for v in mean_c], p999=[round(float(v), 3) for v in p999_c],
                                 max=[round(float(v), 2) for v in max_c], mean_worst=round(float(mean_c.max()), 4),
                                 p999_worst=round(float(p999_c.max()), 3), max_worst=round(float(max_c.max()), 2),
                                 weapon_px=int(wpn.sum()), px_over_largest_limit=int(over.sum()), places_over_largest_limit=over_places[:12]),
        outline=dict(iou=round(iou, 6), farthest_outside_frame_px=round(outside, 3), bitten_px=bitten, lost_to_ground_px=lost,
                     half_level_flips_px=flips, added_at_half_level_px=int((a & ~b).sum()),
                     mask_vs_approved_alpha_max=round(float(mask_dev.max()), 4), mask_vs_approved_alpha_mean_on_edge=round(float(mask_dev[(alpha8 > 0) & (alpha8 < 255)].mean()), 5)),
        gain=dict(laplacian_ratio=round(lap(gh, inner) / max(1e-6, lap(gu, inner)), 3),
                  gradient_ratio=round(grad(gh, inner) / max(1e-6, grad(gu, inner)), 3),
                  laplacian_ratio_where_detail=round(lap(gh, det) / max(1e-6, lap(gu, det)), 3) if det.any() else None,
                  laplacian_ratio_where_enlarged_only=round(lap(gh, plain) / max(1e-6, lap(gu, plain)), 3) if plain.sum() > 100 else None,
                  gradient_ratio_where_detail=round(grad(gh, det) / max(1e-6, grad(gu, det)), 3) if det.any() else None),
        detail_share=dict(mean_weight=round(float(Wsum[b].mean()), 4), share_over_half=round(float((Wsum[b] > 0.5).mean()), 4)),
    )
    r = res["reduced_vs_approved"]; o = res["outline"]
    res["lock"] = dict(limits=LOCK,
                       size_ok=res["size"] == ([FW * 5 // 3, FH * 5 // 3] if tall else [FH * 5 // 3, FW * 5 // 3]),
                       corner_ok=res["corner"] == [110, 110, 112] and res["ground_exact"],
                       mean_ok=r["mean_worst"] <= LOCK["mean"], p999_ok=r["p999_worst"] <= LOCK["p999"], max_ok=r["max_worst"] <= LOCK["max"],
                       iou_ok=o["iou"] >= LOCK["iou"], outside_ok=o["farthest_outside_frame_px"] <= LOCK["outside"],
                       not_bitten_ok=o["bitten_px"] == 0 and o["lost_to_ground_px"] == 0)
    res["lock"]["pass"] = all(v for k, v in res["lock"].items() if k.endswith("_ok"))
    # areas that stayed enlarged-only
    low = ((Wsum < 0.5) & b).astype(np.uint8)
    low = cv2.morphologyEx(low, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    nlab, lab, st, _ = cv2.connectedComponentsWithStats(low, connectivity=8)
    areas = []
    for i in range(1, nlab):
        if st[i, cv2.CC_STAT_AREA] >= 1600:
            x, y, ww, hh = [int(st[i, k]) for k in (cv2.CC_STAT_LEFT, cv2.CC_STAT_TOP, cv2.CC_STAT_WIDTH, cv2.CC_STAT_HEIGHT)]
            box = [x, y, x + ww, y + hh] if tall else [y, x, y + hh, x + ww]
            areas.append(dict(box=box, area_px=int(st[i, cv2.CC_STAT_AREA])))
    areas.sort(key=lambda a: -a["area_px"])
    res["enlarged_only_areas"] = areas
    res["enlarged_only_share"] = round(float((Wsum[b] < 0.5).mean()), 4)
    return res


# ----------------------------------------------------------------------------- outputs
def _font(size):
    from PIL import ImageFont
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def pick_crops(r, cw=500, ch=480, n_detail=3, n_seam=3):
    """Six places at hi-res: where the detail put in is densest, and where the join changed from one take to another."""
    HH, HW = r["H8"].shape[:2]
    FH, FW = r["A8"].shape[:2]
    s = 8
    small = lambda x: cv2.resize(x, (HW // s, HH // s), interpolation=cv2.INTER_AREA)
    kw, kh = cw // s, ch // s
    det = cv2.boxFilter(small(r["Dabs"]), -1, (kw, kh), normalize=True)
    sm = (r["seam"] & (r["alpha8"] > 127)).astype(np.float32)
    # seams matter where the picture has something to show: weight by local detail
    sm = cv2.resize(sm, (HW // s, HH // s), interpolation=cv2.INTER_AREA) * (1.0 + small(r["Dabs"]))
    seam = cv2.boxFilter(sm, -1, (kw, kh), normalize=True)
    picks = []
    for j in r.get("mend", [])[:2]:                     # a mended place is shown first
        b = j["box"] if r["tall"] else [j["box"][1], j["box"][0], j["box"][3], j["box"][2]]
        cx, cy = (b[0] + b[2]) // 2, (b[1] + b[3]) // 2
        picks.append((int(min(max(0, cx - cw // 2), HW - cw)), int(min(max(0, cy - ch // 2), HH - ch)), "mended edge (enlarged only along the hard cut-out edge)"))
    n_m = len(picks)
    def take(score, kind, k):
        sc = score.copy()
        hy, hx = kh // 2, kw // 2
        sc[:hy] = -1; sc[-hy - 1:] = -1; sc[:, :hx] = -1; sc[:, -hx - 1:] = -1
        for (px, py, _) in picks:
            cx, cy = (px + cw // 2) // s, (py + ch // 2) // s
            sc[max(0, cy - kh):cy + kh, max(0, cx - kw):cx + kw] = -1
        for _ in range(k):
            cy, cx = np.unravel_index(int(sc.argmax()), sc.shape)
            if sc[cy, cx] <= 0:
                break
            x = int(min(max(0, cx * s - cw // 2), HW - cw)); y = int(min(max(0, cy * s - ch // 2), HH - ch))
            picks.append((x, y, kind))
            sc[max(0, cy - kh):cy + kh, max(0, cx - kw):cx + kw] = -1
    take(seam, "at a join between two sections", n_seam)
    take(det, "densest detail", n_detail + n_seam - len(picks))
    return picks


def write_outputs(code, r, look_dir=None):
    from PIL import Image, ImageDraw
    name = weapon_name(code)
    od = os.path.join(OUT, code, "out"); os.makedirs(od, exist_ok=True)
    tall = r["tall"]
    back = (lambda x: x) if tall else (lambda x: np.ascontiguousarray(x.transpose(1, 0, 2)) if x.ndim == 3 else np.ascontiguousarray(x.T))
    H8, U8, mask8 = back(r["H8"]), back(r["U8"]), back(r["mask8"])
    W_, H_ = H8.shape[1], H8.shape[0]
    scode, tag, word = shown(code)
    stem = f"Fantasy RPG Weapon Pack 2 - {scode} {name}"
    for old in glob.glob(os.path.join(od, "*")):
        os.remove(old)
    p_pic = os.path.join(od, f"{stem} front view at rendered resolution{tag} - {W_}x{H_}.png")
    p_mask = os.path.join(od, f"{stem} front view outline mask{tag} - {W_}x{H_}.png")
    wr(p_pic, H8); wr(p_mask, mask8)
    # sheet: six crops at 100 %, the approved picture enlarged left, the rendered resolution right
    picks = pick_crops(r)
    cw, ch, gap, lab, head = 500, 480, 16, 30, 70
    cols, rows = 2, (len(picks) + 1) // 2
    pw = 2 * cw + 6
    SW, SH = cols * pw + (cols + 1) * gap, head + rows * (ch + lab + gap)
    im = Image.new("RGB", (SW, SH), (34, 34, 34)); dr = ImageDraw.Draw(im)
    dr.text((gap, 8), f"{scode} {name}{tag}: details at full size (100 %)", font=_font(28), fill=(235, 235, 235))
    dr.text((gap, 42), f"In each pair: left the {word} picture enlarged by 5/3, right the front view at rendered resolution", font=_font(18), fill=(170, 170, 170))
    crops = []
    for i, (x, y, kind) in enumerate(picks):
        if not tall:                                    # picks were made in the working (turned) frame
            x, y = y, x
            cwi, chi = cw, ch
            x = min(x, W_ - cw); y = min(y, H_ - ch)
        c, rr = i % cols, i // cols
        ox, oy = gap + c * (pw + gap), head + rr * (ch + lab + gap)
        pair = np.full((ch, pw, 3), 34, np.uint8)
        pair[:, :cw] = U8[y:y + ch, x:x + cw]; pair[:, cw + 6:] = H8[y:y + ch, x:x + cw]
        im.paste(Image.fromarray(pair), (ox, oy + lab))
        fx0, fy0 = int(x / K), int(y / K)
        dr.text((ox, oy + 4), f"{i+1}. {kind}; frame x {fx0} to {int((x+cw)/K)}, y {fy0} to {int((y+ch)/K)}", font=_font(18), fill=(210, 210, 210))
        crops.append(dict(n=i + 1, kind=kind, hires_box=[int(x), int(y), int(x + cw), int(y + ch)], frame_box=[fx0, fy0, int((x + cw) / K), int((y + ch) / K)]))
        if look_dir:
            os.makedirs(look_dir, exist_ok=True)
    p_sheet = os.path.join(od, f"{stem} rendered resolution beside the {word} picture enlarged{tag}, full-size details - {SW}x{SH}.jpg")
    for q in (92, 88, 84, 80):
        im.save(p_sheet, quality=q)
        if os.path.getsize(p_sheet) < 2.9e6:
            break
    assert SH <= 2100 and os.path.getsize(p_sheet) < 3e6
    if look_dir:                                        # pairs at true size, two to a file, for the look
        for old in glob.glob(os.path.join(look_dir, f"{code}_look_*.jpg")):
            os.remove(old)
        arr = np.array(im)
        for k in range(0, len(picks), 2):
            parts = []
            for i in range(k, min(k + 2, len(picks))):
                c, rr = i % cols, i // cols
                ox, oy = gap + c * (pw + gap), head + rr * (ch + lab + gap)
                parts.append(arr[oy:oy + lab + ch, ox:ox + pw])
            Image.fromarray(np.vstack(parts)).save(os.path.join(look_dir, f"{code}_look_{k//2+1}.jpg"), quality=93)
    # extra: the outline closed for tracing (pinholes and 1-pixel gaps in the approved cut-out's edge filled; nothing removed)
    a8 = r["alpha8"]
    closed = cv2.morphologyEx(a8, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    FHh, FWw = a8.shape
    ac = closed.astype(np.float32) / 255.0
    sup = cv2.resize((closed > 0).astype(np.float32), (r["mask8"].shape[1], r["mask8"].shape[0]), interpolation=cv2.INTER_LINEAR) > 0
    ah = np.clip(cv2.resize(ac, (r["mask8"].shape[1], r["mask8"].shape[0]), interpolation=cv2.INTER_CUBIC), 0, 1)
    for it in range(MASK_ITERS):
        ah[~sup] = 0
        ah += cv2.resize(ac - down(ah, (FWw, FHh)), (ah.shape[1], ah.shape[0]), interpolation=cv2.INTER_CUBIC)
        np.clip(ah, 0, 1, out=ah)
    ah[~sup] = 0
    closed_h = back(np.clip(ah * 255 + 0.5, 0, 255).astype(np.uint8))
    offg_ = (H8 != G.astype(np.uint8)).any(axis=2)          # the same rule as for the first mask: mask 0 means exactly ground
    if r.get("offg_raise") is not None:
        offg_ |= back(r["offg_raise"])                      # as for the first mask: a mend does not change the masks
    raised_c = int(((closed_h == 0) & offg_).sum())
    closed_h[(closed_h == 0) & offg_] = 1
    r["m"]["mask_rule"].update(closed_mask_px_raised_from_0_to_1=raised_c, closed_mask_0_but_not_ground_px=int(((closed_h == 0) & (H8 != G.astype(np.uint8)).any(axis=2)).sum()))
    del offg_
    p_closed = os.path.join(od, f"{stem} front view outline mask closed for tracing{tag} - {W_}x{H_}.png")
    wr(p_closed, closed_h)
    def tiny(binary):
        n1, _, st1, _ = cv2.connectedComponentsWithStats(1 - binary, connectivity=4)
        n2, _, st2, _ = cv2.connectedComponentsWithStats(binary, connectivity=8)
        return int((st1[1:, cv2.CC_STAT_AREA] <= 6).sum()), int((st2[1:, cv2.CC_STAT_AREA] <= 6).sum())
    b0, b1 = (a8 > 127).astype(np.uint8), (closed > 127).astype(np.uint8)
    r["m"]["closed_mask"] = dict(file=os.path.basename(p_closed), pinholes_before_after=[tiny(b0)[0], tiny(b1)[0]],
                                 specks_before_after=[tiny(b0)[1], tiny(b1)[1]], frame_px_added_at_half_level=int((b1 & ~b0).sum()),
                                 frame_px_removed=int((b0 & ~b1).sum()),
                                 iou_with_approved_outline=round(float((b0 & b1).sum() / max(1, (b0 | b1).sum())), 6))
    del ah, sup
    m = r["m"]
    m["crops"] = crops
    m["files"] = dict(picture=os.path.basename(p_pic), mask=os.path.basename(p_mask), sheet=os.path.basename(p_sheet),
                      picture_bytes=os.path.getsize(p_pic), mask_bytes=os.path.getsize(p_mask), sheet_bytes=os.path.getsize(p_sheet))
    m["method"] = dict(scale="5/3", agree_band_sigma_frame_px=SIG_E, tolerance=[TAU_LO, TAU_HI], border_frame_px=BORDER, back_projection_iterations=IBP_ITERS, narrow_passes=SHARP_ITERS, narrow_threshold=SHARP_T)
    json.dump(m, open(os.path.join(od, "measures.json"), "w"), indent=1)
    return m


def line(m):
    r, o, g, d = m["reduced_vs_approved"], m["outline"], m["gain"], m["detail_share"]
    return (f"{m['code']} {m['name']}: {'PASS' if m['lock']['pass'] else 'FAIL'}; reduced vs approved mean {r['mean_worst']:.3f}, "
            f"99.9th {r['p999_worst']:.2f}, max {r['max_worst']:.1f}; outline IoU {o['iou']:.4f}, farthest outside {o['farthest_outside_frame_px']:.2f} px, "
            f"bitten {o['bitten_px']}; detail on {d['share_over_half']*100:.1f}% of the weapon; gain Laplacian x{g['laplacian_ratio']:.2f} (x{g.get('laplacian_ratio_over_control', 0):.2f} over the back-projected enlargement), gradient x{g['gradient_ratio']:.2f}; "
            f"{len(m['enlarged_only_areas'])} enlarged-only areas; {m['seconds']:.0f} s")


def why_largest_line(code):
    """One line for the notes: why this weapon fails "largest" (from mw/hires/why_largest.json, made by why_largest.py)."""
    p = os.path.join(OUT, "why_largest.json")
    if not os.path.exists(p):
        return []
    w = json.load(open(p)).get(code)
    if not w or not w["failing_px"]:
        return []
    px = w["pixels"]
    grp = lambda *names: [q for q in px if q["kind"] in names]
    rng = grp("range"); both = grp("range and mask rule together"); can = [q for q in px if q["kind"].startswith("neither")]
    other = [q for q in px if q not in rng and q not in both and q not in can]
    def best(qs):
        lo_, hi_ = min(q['best_possible']['as_built'] for q in qs), max(q['best_possible']['as_built'] for q in qs)
        return f"{lo_:.1f}" if round(lo_, 1) == round(hi_, 1) else f"{lo_:.1f} to {hi_:.1f}"
    parts = []
    if rng:
        parts.append(f"{len(rng)} of the range kind: a hard step of one pixel between near-white and dark with no ground in its block (a single bright speck between dark pixels, or a white rim beside a dark line) that no values from 0 to 255 can give back within {LOCK['max']:.0f} levels (the best any picture can do there: {best(rng)})")
    if both:
        parts.append(f"{len(both)} of the range-and-ground kind: a near-black weapon pixel straight against exact ground at the outline, where the value range and the flat ground together prevent it: the finer pixels shared with the ground side must stay at the ground colour, so the weapon side would need values below 0 (best possible {best(both)})")
    if can:
        parts.append(f"{len(can)} of the reachable kind: values from 0 to 255 exist that bring it within {LOCK['max']:.0f} if its 5x5 block is set on its own (best possible {best(can)}); the narrow passes stop short there")
    if other:
        parts.append(f"{len(other)} of another kind ({', '.join(sorted(set(q['kind'] for q in other)))})")
    lo, hi = w["unclipped_passes_lowest_highest"]
    return [f"- Why \"largest\" fails (MEASURED per failing pixel, `mw/hires/tools/why_largest.py`, numbers in `mw/hires/why_largest.json`): of the {w['failing_px']} failing pixels, " + "; ".join(parts) + ". "
            f"Run in floating point with no clipping to 0..255 and no rounding, the same narrow passes bring every one of them to {w['unclipped_passes_largest_after_400']:.1f} levels; the values they then need run from {lo:.0f} to {hi:.0f}, which no 8-bit picture holds. "
            f"The best any picture with values 0 to 255 and flat ground can reach for this weapon is {w['largest_best_possible_as_built']:.1f}: still over the limit. The limit is not changed and this stays a FAIL."]


def mend_lock_line(m):
    """One line for the lock section when a place was mended: where the pixels over the limit for "largest" lie now."""
    e = m.get("edge_mend")
    if not e:
        return []
    return [f"- After the mend (see \"Mended after the second look\" below): {e['px_over_largest_limit_in_mended_boxes']} of the pixels over the limit lie in the mended place, "
            f"largest {e['largest_in_mended_boxes']:.1f}; {e['px_over_largest_limit_elsewhere']} lie elsewhere" + (f", largest {e['largest_elsewhere']:.1f}" if e['px_over_largest_limit_elsewhere'] else f" (largest elsewhere {e['largest_elsewhere']:.1f}, inside the limit)") + ". "
            "In the mended band the picture is enlarged only, and a plain enlargement does not give a hard cut-out edge back within the limit; the lock step that came closer is what made the fault. "
            "The \"why\" line that follows was measured before the mend and is kept for the record."]


def mend_section(code, m):
    """Notes: the places mended after a look, with boxes and pixel counts, and the check that nothing else changed."""
    e = m.get("edge_mend")
    if not e:
        return []
    L = ["", "## Mended after the second look (MEASURED)", ""]
    for n, j in enumerate(e["places"], 1):
        b, a = j.get("before", {}), j.get("after", {})
        L.append(f"{n}. Box {j['box']} in the pixels of this picture (frame box {j['frame_box']}). {j['what']} Found by {j['found_by']}.")
        L.append(f"   - Cause: the approved cut-out is hard there: its cover steps by half or more of full within one frame pixel ({j['hard_edge_frame_px']} frame pixels on the covered side of such a step in the box), dark weapon pixels straight against the ground. "
                 "At 5 to 3 the finer pixels at such an edge are shared between a weapon pixel and a ground pixel of the approved picture. The step that makes the reduced picture equal the approved one "
                 "pushed the weapon side to 0 and, to make up for it, pushed light into the shared pixels on the ground side.")
        L.append(f"   - What was done: within {j['full_px']:.0f} pixels of such a step on either side, fading out over {j['fade_px']:.1f} more, this picture is now **enlarged only**: "
                 "the approved picture plainly enlarged (Lanczos), with no detail from the takes and no lock step. "
                 + ("No pixel there is brighter than a blend of weapon and ground allows by the outline mask (a pixel over that is pulled toward the ground colour along the straight line between the two, all three channels by one factor, so its hue stays); " if j.get("clamp") == "line"
                    else "No pixel there is brighter than a blend of weapon and ground allows by the outline mask, each channel cut alone; " if j.get("clamp") == "channel"
                    else "It is not also held under a blend by the outline mask: the pixels of the approved picture's own ragged edge, plainly enlarged, stay as they are. ")
                 + "Every pixel that was exact ground under a mask of 0 is still exact ground; both masks are byte for byte as they were."
                 + (" " + j["why_this_way"] if j.get("why_this_way") else ""))
        L.append(f"   - Band: {j['band_px']:,} pixels ({j.get('band_full_px', 0):,} fully enlarged-only). Changed: {j['changed_px']:,} pixels, by up to {j.get('largest_change_levels', 0)} levels; changed outside the band: {j.get('changed_outside_band_px', 0)}.")
        if b:
            L.append(f"   - Before, then after, in the box: pixels outside the outline (under half cover) brighter than the ground by more than 30 levels: {b['outside_half_cover_px_brighter_than_ground_by_over_30']}, then {a['outside_half_cover_px_brighter_than_ground_by_over_30']}; "
                     f"pixels on the ground side (mask 0 or 1) beyond anything the approved picture has within one frame pixel, by more than 10 levels: {b['ground_side_px_beyond_approved_local_range_by_over_10']}, then {a['ground_side_px_beyond_approved_local_range_by_over_10']}; "
                     f"by more than 30: {b['ground_side_px_beyond_approved_local_range_by_over_30']}, then {a['ground_side_px_beyond_approved_local_range_by_over_30']}; "
                     f"pixels at 0 in the band (the black saw-tooth): {b['band_px_at_0']}, then {a['band_px_at_0']}; "
                     f"band pixels darker than the approved's darkest nearby by more than 10: {b['band_px_darker_than_approved_local_lowest_by_over_10']}, then {a['band_px_darker_than_approved_local_lowest_by_over_10']}.")
            L.append(f"   - The price, in the box: reduced against the approved picture, largest difference {b['reduced_vs_approved_largest']:.1f}, then {a['reduced_vs_approved_largest']:.1f}; "
                     f"frame pixels over the limit of {LOCK['max']:.0f}: {b['frame_px_over_largest_limit']}, then {a['frame_px_over_largest_limit']}. The limit is not changed.")
    bm = glob.glob(os.path.join(OUT, code, "work", "before_mend", "measures.json"))
    if bm:
        r0, r1 = json.load(open(bm[0]))["reduced_vs_approved"], m["reduced_vs_approved"]
        worse = [n_ for n_, k_ in (("mean", "mean_worst"), ("99.9th percentile", "p999_worst"), ("largest", "max_worst")) if r1[k_] > r0[k_] + 0.005]
        L.append(f"- The lock over the whole weapon, before the mend then after (MEASURED; limits mean {LOCK['mean']}, 99.9th {LOCK['p999']}, largest {LOCK['max']:.0f}): mean {r0['mean_worst']:.4f}, then {r1['mean_worst']:.4f}; "
                 f"99.9th percentile {r0['p999_worst']:.2f}, then {r1['p999_worst']:.2f}; largest {r0['max_worst']:.1f}, then {r1['max_worst']:.1f}; "
                 f"frame pixels over the limit for the largest: {r0.get('px_over_largest_limit', 0)}, then {r1.get('px_over_largest_limit', 0)}. "
                 + (f"Worse after the mend: {', '.join(worse)}. " if worse else "No number is worse. ")
                 + "The mend trades the lock at this edge for an edge that looks like the approved one: the pale dots and the black saw-tooth were what held the lock there. The limits are not changed.")
    chk_p = os.path.join(OUT, code, "mend_check.json")
    if os.path.exists(chk_p):
        c = json.load(open(chk_p))
        L.append(f"- Nothing else changed (MEASURED against the files as they were before the mend, kept in `mw/hires/{code}/work/before_mend/`): picture pixels changed inside the boxes {c['picture_px_changed_in_boxes']:,}, outside the boxes {c['picture_px_changed_outside_boxes']}; "
                 f"outline mask pixels changed inside {c['mask_px_changed_in_boxes']:,}, outside {c['mask_px_changed_outside_boxes']}; closed mask inside {c['closed_mask_px_changed_in_boxes']:,}, outside {c['closed_mask_px_changed_outside_boxes']}. "
                 "Both masks obey the rule that a mask of 0 means exact ground.")
    else:
        L.append("- Whether anything else changed: UNKNOWN until `mend_check.py` has been run.")
    return L


def cmd_notes(code):
    """Write the notes from measures.json, plus seen.md (what was seen at full size) and reasons.json (why an area stayed enlarged-only)."""
    import datetime, zoneinfo
    od = os.path.join(OUT, code, "out")
    m = json.load(open(os.path.join(od, "measures.json")))
    name = m["name"]
    now = datetime.datetime.now(zoneinfo.ZoneInfo("America/Boise")).strftime("%B %-d, %Y, %-I:%M %p Mountain Time")
    r, o, g, d, lk = m["reduced_vs_approved"], m["outline"], m["gain"], m["detail_share"], m["lock"]
    seen_p = os.path.join(OUT, code, "seen.md")
    seen = open(seen_p).read().strip() if os.path.exists(seen_p) else "UNKNOWN: not looked at yet."
    reasons_p = os.path.join(OUT, code, "reasons.json")
    reasons = json.load(open(reasons_p)) if os.path.exists(reasons_p) else {}
    yn = lambda v: "pass" if v else "FAIL"
    W_, H_ = m["size"]
    area_seen_p = os.path.join(OUT, code, "area_seen.json")       # box "x0,y0,x1,y1" -> what was seen there
    area_seen = json.load(open(area_seen_p)) if os.path.exists(area_seen_p) else {}
    of, os_, mr = m["other_filters"], m["overshoot"], m["mask_rule"]
    names_ = dict(size_ok="size", corner_ok="ground", mean_ok="mean", p999_ok="99.9th percentile", max_ok="largest", iou_ok="outline match",
                  outside_ok="outside the outline", not_bitten_ok="bitten")
    failed = " and ".join(names_[k] for k in names_ if not lk[k])
    L = [f"# {code} {name}: front view at rendered resolution, {W_}x{H_}", "",
         f"Written {now} by `mw/hires/tools/hires.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.", "",
         "## What it is", "",
         f"- The approved picture ({W_*3//5}x{H_*3//5}) with its own rendered detail put back at the size it was rendered: {W_}x{H_}, 5/3 times the approved size.",
         "- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.",
         f"- Ground: flat RGB 110, 110, 112 outside the approved outline.", "",
         "## Files", "",
         f"- Picture: `{m['files']['picture']}` ({m['files']['picture_bytes']/1e6:.1f} MB)",
         f"- Outline mask, the approved outline at this size: `{m['files']['mask']}`",
         f"- Outline mask closed for tracing (extra, see below): `{m['closed_mask']['file']}`",
         f"- Details at full size beside the approved picture enlarged: `{m['files']['sheet']}`",
         "- Numbers: `measures.json`", "",
         f"## The lock (all MEASURED): {'PASS' if lk['pass'] else 'FAIL on ' + failed + ' only'}", "",
         "- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.",
         f"- Size {W_}x{H_}: {yn(lk['size_ok'])}. Ground corner pixel {m['corner']}, ground flat everywhere outside the outline: {yn(lk['corner_ok'])}.",
         f"- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the {r['weapon_px']:,} weapon pixels, worst channel: "
         f"mean difference {r['mean_worst']:.3f} levels (limit {LOCK['mean']}): {yn(lk['mean_ok'])}; 99.9th percentile {r['p999_worst']:.2f} (limit {LOCK['p999']}): {yn(lk['p999_ok'])}; "
         f"largest {r['max_worst']:.1f} (limit {LOCK['max']}): {yn(lk['max_ok'])}.",
         *([f"- The {r['px_over_largest_limit']} pixels over the limit for the largest difference sit in {len(r['places_over_largest_limit'])} place(s) (frame boxes): "
            + "; ".join(f"{p_['box']} ({p_['px']} px, up to {p_['largest']}" + (", on the outline" if p_['on_outline'] else ", inside the weapon") + ")" for p_ in r['places_over_largest_limit'])
            + ". Each is a hard step of one pixel in the approved picture (a near-white or near-black pixel beside its opposite or beside the ground). At a size ratio of 5 to 3 the finer pixels straddle the approved ones, so such a step cannot be met exactly without going below 0 or above 255. The limit is not loosened: this is a FAIL on that one number."] if r.get('px_over_largest_limit') else []),
         *mend_lock_line(m),
         *why_largest_line(code),
         f"- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean {of['bicubic']['this_picture']['mean']:.2f}, 99.9th {of['bicubic']['this_picture']['p999']:.0f}, largest {of['bicubic']['this_picture']['max']}; "
         f"Lanczos mean {of['lanczos']['this_picture']['mean']:.2f}, 99.9th {of['lanczos']['this_picture']['p999']:.0f}, largest {of['lanczos']['this_picture']['max']}. "
         f"The approved picture plainly enlarged and reduced the same way: bicubic mean {of['bicubic']['plain_enlargement']['mean']:.2f}, 99.9th {of['bicubic']['plain_enlargement']['p999']:.0f}, largest {of['bicubic']['plain_enlargement']['max']}; "
         f"Lanczos mean {of['lanczos']['plain_enlargement']['mean']:.2f}, 99.9th {of['lanczos']['plain_enlargement']['p999']:.0f}, largest {of['lanczos']['plain_enlargement']['max']}.",
         f"- Outline, reduced, against the approved outline at half cover: intersection over union {o['iou']:.4f} (limit {LOCK['iou']}): {yn(lk['iou_ok'])}. "
         f"Farthest any weapon pixel sits outside the approved outline: {o['farthest_outside_frame_px']:.2f} frame pixels (limit {LOCK['outside']}): {yn(lk['outside_ok'])}.",
         f"- Bitten off: {o['bitten_px']} pixels lost by more than a tenth of full cover, {o['lost_to_ground_px']} weapon pixels turned to ground: {yn(lk['not_bitten_ok'])}. "
         f"({o['half_level_flips_px']} pixels of the approved outline read just under half cover and {o['added_at_half_level_px']} just over; the mask is at most {o['mask_vs_approved_alpha_max']:.2f} of full cover away from the approved outline at any pixel.)", "",
         "## What was gained (MEASURED)", "",
         f"- Rendered detail went into {d['share_over_half']*100:.1f}% of the weapon's area (mean weight {d['mean_weight']:.3f}). {m['enlarged_only_share']*100:.1f}% stayed enlarged-only.",
         f"- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: {g['laplacian_ratio']:.2f} times. Gradient energy: {g['gradient_ratio']:.2f} times.",
         f"- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives {g['control_laplacian_ratio']:.2f} times. The takes' own detail adds {g['laplacian_ratio_over_control']:.2f} times on top of that.",
         f"- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged {g['beyond_approved_resolution_rms']['enlarged']:.2f}, "
         f"made exact only {g['beyond_approved_resolution_rms']['control']:.2f}, this picture {g['beyond_approved_resolution_rms']['rendered']:.2f}.", "",
         f"- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels {os_['share_over_by_more_than_12']*100:.2f}%, darker by more than 12 {os_['share_under_by_more_than_12']*100:.2f}%; "
         f"by more than 24: {os_['share_over_by_more_than_24']*100:.2f}% and {os_['share_under_by_more_than_24']*100:.2f}%; largest {max(os_['largest_over'], os_['largest_under'])} levels. "
         f"Pixels at 0 or 255 in a channel: {os_['clipped_share']*100:.2f}% (approved picture {os_['clipped_share_approved']*100:.2f}%).", "",
         "## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)", ""]
    if not m["enlarged_only_areas"]:
        L.append("None.")
    for k, a in enumerate(m["enlarged_only_areas"]):
        why = reasons.get(str(k + 1)) or reasons.get(",".join(str(v) for v in a["box"])) or reasons.get("all")
        L.append(f"{k+1}. Box {a['box']}, {a['area_px']:,} pixels. " + (f"Why: {why} " if why else "Why: UNKNOWN from the notes. ") + "MEASURED: " + "; ".join(a.get("hints", []))
                 + (f"; detail finer than the approved size (RMS) inside the box {a['fine_detail_rms_inside']:.2f}, round it {a['fine_detail_rms_round_it']:.2f}" if 'fine_detail_rms_inside' in a else "") + "."
                 + (" Seen (MEASURED by eye at 100 % and 300 %): " + area_seen[",".join(str(v) for v in a["box"])] if ",".join(str(v) for v in a["box"]) in area_seen else ""))
    L += mend_section(code, m)
    cm = m["closed_mask"]
    L += ["", "## The outline masks", "",
          f"- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: {mr['mask_0_but_not_ground_px']} pixels break it in the first mask, {mr.get('closed_mask_0_but_not_ground_px', 0)} in the second). It is held from the mask's side, so the picture and the lock are not touched: "
          f"{mr['mask_px_raised_from_0_to_1']:,} pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255 ({mr.get('closed_mask_px_raised_from_0_to_1', 0):,} in the second mask). The other way round is allowed: {mr['mask_over_0_and_exactly_ground_px']:,} pixels have a mask above 0 and are exactly ground.",
          "- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.",
          f"- The approved cut-out's edge is not clean at the pixel level: at half cover it has {cm['pinholes_before_after'][0]} pinholes and {cm['specks_before_after'][0]} loose specks of 6 pixels or fewer (MEASURED on the approved outline). They come from the cut-out, not from this step.",
          f"- Extra file, for tracing: the same outline with gaps of one pixel closed (nothing removed, {cm['frame_px_added_at_half_level']:,} frame pixels added at half cover, none more than 1 frame pixel outside; pinholes {cm['pinholes_before_after'][1]}, specks {cm['specks_before_after'][1]}; "
          f"intersection over union with the approved outline {cm['iou_with_approved_outline']:.4f}). The picture itself is not changed by it.", "",
          "## What I saw at full size", "", seen, "",
          "## The details sheet", ""]
    for c in m["crops"]:
        L.append(f"{c['n']}. {c['kind']}: frame box {c['frame_box']}.")
    L += ["", "## Sections used", ""]
    for s_ in m["sections"]:
        bf = s_['box_frame'] if m['size'][1] >= m['size'][0] else [s_['box_frame'][1], s_['box_frame'][0], s_['box_frame'][3], s_['box_frame'][2]]   # measures.json keeps the worked (turned) frame for a lying weapon
        L.append(f"- {s_['section']}: frame box {bf}, laid in at {s_['scale'][0]:.4f} x {s_['scale'][1]:.4f} of its own pixels; disagreement with the approved picture, median {s_['e_median']:.2f} levels (sum of three channels)"
                 + (f"; refitted, then {s_['e_median_refit']:.2f}" if s_.get("refit") else "; the join's recorded fit kept (a refit did not lower it)") + ".")
    L += ["", f"Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within {TAU_LO:.0f} levels of the approved picture in the fine band, not at all beyond {TAU_HI:.0f} (sum of three channels, over about 2 frame pixels).", ""]
    scode, tag, word = shown(code)
    p = os.path.join(od, f"Fantasy RPG Weapon Pack 2 - {scode} {name} front view at rendered resolution{tag} - notes.md")
    txt = "\n".join(L)
    if by_path(code):
        bp = by_path(code)
        # neither version is approved: the notes must not call the source picture approved
        for old_, new_ in (("The approved picture", "The final picture"), ("the approved picture", "the final picture"), ("approved picture", "final picture"),
                           ("the approved outline", "the final picture's outline"), ("approved outline", "final picture's outline"),
                           ("The approved cut-out", "The final picture's cut-out"), ("the approved cut-out", "the final picture's cut-out"),
                           ("the approved size", "the final picture's size"), ("approved size", "final picture's size")):
            txt = txt.replace(old_, new_)
        lines = txt.split("\n")
        lines[0] = f"# {scode} {name}{tag}: front view at rendered resolution, {W_}x{H_}"
        lines[1:1] = ["", "Made ahead of Brandon's pick. Not approved.", "",
                      f"- This is version {code[-1]} of two: {bp.CODES[code]['tag']}. The other is in `mw/hires/{'BD195B' if code.endswith('A') else 'BD195A'}/out/`.",
                      f"- Source picture, given to the tool by path and not moved or renamed: `mw/{bp.BASE}/{os.path.basename(bp.picture_path(code))}`.",
                      "- Neither source picture is in `references/approved`. Where these notes say \"final picture\" they mean that source picture."]
        extra_p = os.path.join(OUT, code, "extra.md")          # version-specific findings (join check, A against B)
        if os.path.exists(extra_p):
            lines += ["", open(extra_p).read().strip()]
        txt = "\n".join(lines)
    open(p, "w").write(txt)
    print(p)


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    cmd = sys.argv[1]
    if cmd == "notes":
        for c in sys.argv[2:]:
            cmd_notes(c)
    elif cmd == "probe":
        for c in sys.argv[2:]:
            cmd_probe(c)
    elif cmd == "build":
        for c in sys.argv[2:]:
            print(f"{c}: building", flush=True)
            r = build(c)
            m = write_outputs(c, r, look_dir=os.path.join(OUT, c, "look"))
            print(line(m), flush=True)
            del r
