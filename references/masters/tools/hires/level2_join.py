"""Level 2 pilot: join a zone at twice the approved size from plates rendered three times closer than the frame.

Base = the approved picture enlarged 2x. Where a plate, reduced, agrees with the approved picture, the plate's fine
detail goes in; elsewhere level 1's detail, resampled, stays. Then the same lock as level 1, measured on the zone.
Called from level2.py. Writes only in ../level2-pilot/CODE/."""
import os, sys, json, glob, time
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hires as h
import level2 as L2

G = np.array([110, 110, 112], np.float32)
PAD = 12                    # frame pixels of margin round the zone, cut off again (so the zone's rim is not an image border)


def gray8(im):
    return cv2.cvtColor(np.clip(im, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)


def fit_plate(A_roi, Tf, amask):
    """One affine fit of the reduced plate to the approved picture, coarse to fine (as masters.align_tile, then full size)."""
    warp = np.eye(2, 3, dtype=np.float32)
    cc = -1.0
    for s in (0.25, 0.5, 1.0):
        rs = cv2.resize(gray8(A_roi), None, fx=s, fy=s, interpolation=cv2.INTER_AREA) if s < 1 else gray8(A_roi)
        ts = cv2.resize(gray8(Tf), None, fx=s, fy=s, interpolation=cv2.INTER_AREA) if s < 1 else gray8(Tf)
        ws = warp.copy(); ws[:, 2] *= s
        try:
            crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-7)
            cc, ws = cv2.findTransformECC(rs, ts, ws, cv2.MOTION_AFFINE, crit, None, 5)
            warp = ws.copy(); warp[:, 2] /= s
        except cv2.error:
            pass
    return warp, float(cc)


def lap_var(x8, mm):
    return float(cv2.Laplacian(cv2.cvtColor(x8, cv2.COLOR_RGB2GRAY).astype(np.float32), cv2.CV_32F)[mm].var())


def grad_en(x8, mm):
    g = cv2.cvtColor(x8, cv2.COLOR_RGB2GRAY).astype(np.float32)
    gx = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3)
    return float((gx * gx + gy * gy)[mm].mean())


def beyond(x8, size_small, mm):
    """RMS of what is lost when the picture goes down to size_small (area) and back (Lanczos)."""
    x = x8.astype(np.float32)
    d = x - h.up(h.down(x, size_small), (x.shape[1], x.shape[0]))
    return float(np.sqrt((d[mm] ** 2).mean()))


def back_project(H, A, ground, wpn):
    FH, FW = A.shape[:2]; HH, HW = H.shape[:2]
    for it in range(h.IBP_ITERS):
        np.clip(H, 0, 255, out=H); H[ground] = G
        H += h.up(A - h.down(H, (FW, FH)), (HW, HH))
    passes = 0
    for it in range(max(h.SHARP_ITERS, h.SHARP_MAX)):
        np.clip(H, 0, 255, out=H); H[ground] = G
        d = A - h.down(H, (FW, FH))
        if it >= h.SHARP_ITERS:
            dw = np.abs(d)[wpn]
            if float(np.percentile(dw, 99.9, axis=0).max()) <= 0.9 * h.LOCK["p999"] and float(dw.max()) <= 0.9 * h.LOCK["max"]:
                break
        d -= np.clip(d, -h.SHARP_T, h.SHARP_T)
        H += cv2.resize(d, (HW, HH), interpolation=cv2.INTER_LINEAR)
        passes += 1
    np.clip(H, 0, 255, out=H)
    H8 = (H + 0.5).astype(np.uint8); H8[ground] = G.astype(np.uint8)
    return H8, passes


def one_step(T, warp, w, h_):
    from PIL import Image
    sx, sy = T.shape[1] / w, T.shape[0] / h_
    a, tx, d, ty = float(warp[0, 0]), float(warp[0, 2]), float(warp[1, 1]), float(warp[1, 2])
    pad = 16
    Tp = cv2.copyMakeBorder(T, pad, pad, pad, pad, cv2.BORDER_REPLICATE)
    box = (sx * (a * -0.5 + tx + 0.5) + pad, sy * (d * -0.5 + ty + 0.5) + pad,
           sx * (a * (w - 0.5) + tx + 0.5) + pad, sy * (d * (h_ - 0.5) + ty + 0.5) + pad)
    out = np.empty((2 * h_, 2 * w, 3), np.float32)
    for c in range(3):
        out[..., c] = np.asarray(Image.fromarray(Tp[..., c], mode="F").resize((2 * w, 2 * h_), Image.LANCZOS, box=box))
    return out


def join(code):
    t0 = time.time()
    plan = json.load(open(os.path.join(L2.P2, "plates.json")))[code]
    od = os.path.join(L2.P2, code); os.makedirs(od, exist_ok=True); os.makedirs(os.path.join(od, "look"), exist_ok=True)
    A8, alpha8, tall = h.load_weapon(code); assert tall
    FHf, FWf = alpha8.shape
    ps = plan["plates"]
    zx0, zy0 = min(p["x"] for p in ps), min(p["y"] for p in ps)
    zx1, zy1 = max(p["x"] + p["w"] for p in ps), max(p["y"] + p["h"] for p in ps)
    # padded working box (multiples of 3, inside the frame)
    wx0, wy0 = max(0, zx0 - PAD), max(0, zy0 - PAD); wx1, wy1 = min(FWf, zx1 + PAD), min(FHf, zy1 + PAD)
    assert all(v % 3 == 0 for v in (wx0, wy0, wx1, wy1)), (wx0, wy0, wx1, wy1)
    FW, FH = wx1 - wx0, wy1 - wy0
    HW, HH = 2 * FW, 2 * FH
    A = A8[wy0:wy1, wx0:wx1].astype(np.float32); al8 = alpha8[wy0:wy1, wx0:wx1]; alpha = al8.astype(np.float32) / 255.0
    del A8, alpha8
    # level 1 picture over the same box, resampled from 5/3 to 2 times the frame
    L1full = h.rd(plan["level1_picture"])
    L1c = L1full[wy0 * 5 // 3:wy1 * 5 // 3, wx0 * 5 // 3:wx1 * 5 // 3].astype(np.float32); del L1full
    L1x2 = h.up(L1c, (HW, HH))
    S53 = (L1c.shape[1], L1c.shape[0])
    U = h.up(A, (HW, HH))                                   # the approved picture enlarged 2x
    DL1 = L1x2 - h.up(h.down(L1x2, (FW, FH)), (HW, HH))     # level 1's detail above the approved size
    # ---- plates
    n = len(ps)
    Efull = np.full((n, FH, FW), 1e6, np.float32)
    Ds, Es, rois, log = [], [], [], []
    for i, p in enumerate(ps):
        T = h.rd(p["out"] + ".png").astype(np.float32)
        x0, y0 = p["x"] - wx0, p["y"] - wy0; x1, y1 = x0 + p["w"], y0 + p["h"]
        Ar = A[y0:y1, x0:x1]; am = (al8[y0:y1, x0:x1] > 127).astype(np.uint8)
        # how sharp is the plate at its own pixels: what is lost going from 3x to 2x and back
        g = cv2.cvtColor(np.clip(T, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
        wm3 = cv2.resize(cv2.erode(am, np.ones((5, 5), np.uint8)), (T.shape[1], T.shape[0]), interpolation=cv2.INTER_NEAREST) > 0
        lost32 = g - cv2.resize(cv2.resize(g, (2 * p["w"], 2 * p["h"]), interpolation=cv2.INTER_AREA), (T.shape[1], T.shape[0]), interpolation=cv2.INTER_LANCZOS4)
        lost31 = g - cv2.resize(cv2.resize(g, (p["w"], p["h"]), interpolation=cv2.INTER_AREA), (T.shape[1], T.shape[0]), interpolation=cv2.INTER_LANCZOS4)
        T2raw = cv2.resize(T, (2 * p["w"], 2 * p["h"]), interpolation=cv2.INTER_AREA)       # 3x -> 2x, area filter
        Tf = h.down(T2raw, (p["w"], p["h"]))
        warp, cc = fit_plate(Ar, Tf, am)
        e0 = h.disagreement(Ar, Tf)
        # the plate brought from its own size (3x) to the 2x grid in ONE resampling (Pillow Lanczos, antialiased),
        # with the fitted scale and shift folded in (the fit's shear is under a tenth of a pixel over the plate and is left out)
        T2 = one_step(T, warp, p["w"], p["h"])
        dT = h.down(T2, (p["w"], p["h"]))
        e = h.disagreement(Ar, dT)
        amb = am > 0
        tone = np.abs(cv2.GaussianBlur(dT - Ar, (0, 0), 8.0)).mean(axis=2)                  # slow colour drift, levels
        rec = dict(plate=p["n"], box_frame=[p["x"], p["y"], p["x"] + p["w"], p["y"] + p["h"]], size=[int(T.shape[1]), int(T.shape[0])],
                   scale=[round(T.shape[1] / p["w"], 4), round(T.shape[0] / p["h"], 4)], ecc=round(cc, 4),
                   affine=[[round(float(v), 5) for v in r] for r in warp],
                   e_median_before_fit=round(float(np.median(e0[amb])), 2), e_median=round(float(np.median(e[amb])), 2),
                   agree_share=round(float((e[amb] < h.TAU_LO).mean()), 4), disagree_share=round(float((e[amb] > h.TAU_HI).mean()), 4),
                   colour_drift_mean=round(float(tone[amb].mean()), 2),
                   plate_rms_lost_3x_to_2x=round(float(np.sqrt((lost32[wm3] ** 2).mean())), 3),
                   plate_rms_lost_3x_to_1x=round(float(np.sqrt((lost31[wm3] ** 2).mean())), 3))
        print(" ", rec, flush=True)
        log.append(rec)
        Ds.append((T2 - h.up(dT, (2 * p["w"], 2 * p["h"]))).astype(np.float16)); Es.append(e); rois.append((x0, y0, x1, y1))
        b = h.BORDER
        Efull[i, y0 + b:y1 - b, x0 + b:x1 - b] = e[b:-b, b:-b]
        del T, T2, T2raw, g, lost32, lost31
    best = Efull.argmin(axis=0); del Efull
    Wsum = np.zeros((FH, FW), np.float32); Wi = []
    for i, (x0, y0, x1, y1) in enumerate(rois):
        sel = cv2.GaussianBlur((best[y0:y1, x0:x1] == i).astype(np.float32), (0, 0), 2.0)
        tt = np.clip((Es[i] - h.TAU_LO) / (h.TAU_HI - h.TAU_LO), 0, 1)
        q = 1.0 - tt * tt * (3 - 2 * tt)
        inb = np.zeros_like(q); inb[h.BORDER:-h.BORDER, h.BORDER:-h.BORDER] = 1.0
        q = np.minimum(q, cv2.GaussianBlur(inb, (0, 0), 2.0) * inb)
        wi = (sel * q).astype(np.float32); Wi.append(wi); Wsum[y0:y1, x0:x1] += wi
    np.clip(Wsum, 0, 1, out=Wsum)
    Wh = cv2.resize(Wsum, (HW, HH), interpolation=cv2.INTER_LINEAR)
    H = U + DL1 * (1.0 - Wh)[..., None]
    for i, (x0, y0, x1, y1) in enumerate(rois):
        wh = cv2.resize(Wi[i], (2 * (x1 - x0), 2 * (y1 - y0)), interpolation=cv2.INTER_LINEAR)
        H[2 * y0:2 * y1, 2 * x0:2 * x1] += Ds[i].astype(np.float32) * wh[..., None]
    del Ds
    H0 = U + DL1                                            # control: level 1's detail only, no plate
    del DL1
    # ---- outline and ground, as level 1
    support = cv2.resize((al8 > 0).astype(np.float32), (HW, HH), interpolation=cv2.INTER_LINEAR) > 0
    ground = ~support
    ah = np.clip(cv2.resize(alpha, (HW, HH), interpolation=cv2.INTER_CUBIC), 0, 1)
    for it in range(h.MASK_ITERS):
        ah[ground] = 0
        ah += cv2.resize(alpha - h.down(ah, (FW, FH)), (HW, HH), interpolation=cv2.INTER_CUBIC)
        np.clip(ah, 0, 1, out=ah)
    ah[ground] = 0
    mask8 = np.clip(ah * 255 + 0.5, 0, 255).astype(np.uint8); del ah
    wpn = al8 > 0
    H8, passes = back_project(H, A, ground, wpn); del H
    H08, _ = back_project(H0, A, ground, wpn); del H0
    C = U.copy()
    for it in range(h.IBP_ITERS):                           # control: the enlargement only made exact
        np.clip(C, 0, 255, out=C); C[ground] = G
        C += h.up(A - h.down(C, (FW, FH)), (HW, HH))
    C8 = np.clip(C + 0.5, 0, 255).astype(np.uint8); C8[ground] = G.astype(np.uint8); del C
    U8 = np.clip(U + 0.5, 0, 255).astype(np.uint8); del U
    L18 = np.clip(L1x2 + 0.5, 0, 255).astype(np.uint8); del L1x2
    offg = (H8 != G.astype(np.uint8)).any(axis=2)
    mask8[(mask8 == 0) & offg] = 1
    # ---- cut the margin off: everything below is the zone itself
    cx0, cy0 = zx0 - wx0, zy0 - wy0; cx1, cy1 = zx1 - wx0, zy1 - wy0
    cut = lambda x, k=1: x[k * cy0:k * cy1, k * cx0:k * cx1]
    A, al8, Wsum, wpn = cut(A), cut(al8), cut(Wsum), cut(wpn)
    H8, H08, C8, U8, L18, mask8, ground, Wh, offg = [np.ascontiguousarray(cut(x, 2)) for x in (H8, H08, C8, U8, L18, mask8, ground, Wh, offg)]
    FW, FH = zx1 - zx0, zy1 - zy0; HW, HH = 2 * FW, 2 * FH
    covered = np.zeros((FH, FW), bool)                      # inside any plate
    for p in ps:
        covered[p["y"] - zy0:p["y"] - zy0 + p["h"], p["x"] - zx0:p["x"] - zx0 + p["w"]] = True
    # ---- the lock, on the zone
    R = h.down(H8.astype(np.float32), (FW, FH))
    dif = np.abs(R - A); dw = dif[wpn]
    mean_c = dw.mean(axis=0); p999_c = np.percentile(dw, 99.9, axis=0); max_c = dw.max(axis=0)
    rm = h.down(mask8.astype(np.float32), (FW, FH)) / 255.0
    a_, b_ = rm > 0.5, al8 > 127
    iou = float((a_ & b_).sum() / max(1, (a_ | b_).sum()))
    sup = cv2.resize((al8 > 0).astype(np.uint8), (HW, HH), interpolation=cv2.INTER_NEAREST)
    dist = cv2.distanceTransform(1 - sup, cv2.DIST_L2, 5)
    outside = float(dist[offg].max() / 2.0) if offg.any() else 0.0
    bitten = int((b_ & (rm < 0.4)).sum())
    lost = int((b_ & (np.abs(R - G).max(axis=2) < 0.5) & (np.abs(A - G).max(axis=2) >= 2)).sum())
    LK = h.LOCK
    lock = dict(limits=LK, size_ok=True, ground_ok=bool((H8[ground] == G.astype(np.uint8)).all()),
                mean_ok=float(mean_c.max()) <= LK["mean"], p999_ok=float(p999_c.max()) <= LK["p999"], max_ok=float(max_c.max()) <= LK["max"],
                iou_ok=iou >= LK["iou"], outside_ok=outside <= LK["outside"], not_bitten_ok=bitten == 0 and lost == 0,
                mask_0_but_not_ground_px=int(((mask8 == 0) & offg).sum()))
    lock["pass"] = all(v for k, v in lock.items() if k.endswith("_ok"))
    # ---- the gain
    inner = cv2.erode((mask8 > 127).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    took = inner & (Wh > 0.5)
    pics = dict(enlarged=U8, exact_only=C8, level1_resampled=L18, level1_detail_made_exact=H08, level2=H8)
    S53z = (FW * 5 // 3, FH * 5 // 3)
    gain = {}
    for where, mm in (("zone_weapon", inner), ("where_plate_detail_went_in", took)):
        if mm.sum() < 100:
            continue
        o = {}
        for k, x in pics.items():
            o[k] = dict(laplacian=round(lap_var(x, mm), 2), gradient=round(grad_en(x, mm), 1),
                        rms_beyond_approved_size=round(beyond(x, (FW, FH), mm), 3), rms_beyond_level1_size=round(beyond(x, S53z, mm), 3))
        o["ratios_level2_over"] = {k: dict(laplacian=round(o["level2"]["laplacian"] / max(1e-6, o[k]["laplacian"]), 3),
                                           gradient=round(o["level2"]["gradient"] / max(1e-6, o[k]["gradient"]), 3)) for k in pics if k != "level2"}
        gain[where] = o
    m = dict(code=code, name=h.weapon_name(code), zone=plan["what"], zone_box_frame=[zx0, zy0, zx1, zy1], size_2x=[HW, HH],
             whole_picture_at_2x=[2 * FWf, 2 * FHf], narrow_passes=passes,
             reduced_vs_approved=dict(mean_worst=round(float(mean_c.max()), 4), p999_worst=round(float(p999_c.max()), 3), max_worst=round(float(max_c.max()), 2),
                                      weapon_px=int(wpn.sum())),
             outline=dict(iou=round(iou, 6), farthest_outside_frame_px=round(outside, 3), bitten_px=bitten, lost_to_ground_px=lost),
             lock=lock, gain=gain,
             plate_share=dict(zone_weapon_px=int(b_.sum()), share_of_zone_weapon_inside_a_plate=round(float(covered[b_].mean()), 4),
                              share_of_zone_weapon_that_took_plate_detail=round(float((Wsum[b_] > 0.5).mean()), 4),
                              share_of_plate_covered_weapon_that_took_plate_detail=round(float((Wsum[b_ & covered] > 0.5).mean()), 4),
                              mean_weight=round(float(Wsum[b_].mean()), 4)),
             plates=log, other_filters=h.other_filters(np.clip(A + 0.5, 0, 255).astype(np.uint8), al8, H8, U8),
             overshoot=h.overshoot(np.clip(A + 0.5, 0, 255).astype(np.uint8), al8, H8, mask8), seconds=round(time.time() - t0, 1))
    # places inside a plate where it did not agree (40x40 frame pixels or more)
    low = ((Wsum < 0.5) & b_ & covered).astype(np.uint8)
    low = cv2.morphologyEx(low, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    nl, lab, st, _ = cv2.connectedComponentsWithStats(low, connectivity=8)
    areas = []
    for i in range(1, nl):
        if st[i, cv2.CC_STAT_AREA] >= 1600:
            x, y, ww, hh_ = [int(st[i, k]) for k in (0, 1, 2, 3)]
            areas.append(dict(box=[zx0 + x, zy0 + y, zx0 + x + ww, zy0 + y + hh_], area_px=int(st[i, cv2.CC_STAT_AREA])))
    areas.sort(key=lambda a: -a["area_px"])
    m["plate_did_not_agree_areas"] = areas
    stem = f"Fantasy RPG Weapon Pack 2 - {code} {m['name']} level 2 pilot, {plan['what']}"
    h.wr(os.path.join(od, f"{stem}, twice the approved size - {HW}x{HH}.png"), H8)
    h.wr(os.path.join(od, f"{stem}, outline mask - {HW}x{HH}.png"), mask8)
    np.savez_compressed(os.path.join(od, "work_pics.npz"), U8=U8, L18=L18, H8=H8, C8=C8, H08=H08, Wh=(Wh * 255).astype(np.uint8), mask8=mask8)
    json.dump(m, open(os.path.join(od, "measures.json"), "w"), indent=1)
    r = m["reduced_vs_approved"]; ps_ = m["plate_share"]; gz = gain["zone_weapon"]["ratios_level2_over"]
    print(f"{code} zone {m['zone_box_frame']} at 2x {HW}x{HH}: {'PASS' if lock['pass'] else 'FAIL'}; reduced vs approved mean {r['mean_worst']:.3f}, 99.9th {r['p999_worst']:.2f}, "
          f"max {r['max_worst']:.1f}; IoU {iou:.4f}, outside {outside:.2f} px, bitten {bitten}; plate detail on {ps_['share_of_zone_weapon_that_took_plate_detail']*100:.1f}% of the zone's weapon; "
          f"Laplacian x{gz['enlarged']['laplacian']:.2f} vs enlarged, x{gz['exact_only']['laplacian']:.2f} vs exact-only, x{gz['level1_resampled']['laplacian']:.2f} vs level 1 resampled, "
          f"x{gz['level1_detail_made_exact']['laplacian']:.2f} vs level 1 detail made exact; {m['seconds']} s")
    return m


def sheet(code, centers=None, n_auto=6, cs=330):
    """Three columns per crop at 100 % of the 2x picture: approved enlarged 2x, level 1 resampled to 2x, level 2.
    centers: list of (frame x, frame y, label). Without them: the places where most plate detail went in."""
    from PIL import Image, ImageDraw
    od = os.path.join(L2.P2, code)
    m = json.load(open(os.path.join(od, "measures.json")))
    z = np.load(os.path.join(od, "work_pics.npz"))
    U8, L18, H8, Wh = z["U8"], z["L18"], z["H8"], z["Wh"].astype(np.float32) / 255.0
    HH, HW = H8.shape[:2]; zx0, zy0 = m["zone_box_frame"][:2]
    picks = []
    if centers:
        for (fx, fy, lab) in centers:
            x = int(min(max(0, 2 * (fx - zx0) - cs // 2), HW - cs)); y = int(min(max(0, 2 * (fy - zy0) - cs // 2), HH - cs))
            picks.append((x, y, lab))
    else:
        s = 6
        d = np.abs(H8.astype(np.int16) - U8.astype(np.int16)).sum(axis=2).astype(np.float32) * Wh
        sc = cv2.boxFilter(cv2.resize(d, (HW // s, HH // s), interpolation=cv2.INTER_AREA), -1, (cs // s, cs // s), normalize=True)
        k = cs // s
        sc[:k // 2] = -1; sc[-k // 2 - 1:] = -1; sc[:, :k // 2] = -1; sc[:, -k // 2 - 1:] = -1
        for _ in range(n_auto):
            cy, cx = np.unravel_index(int(sc.argmax()), sc.shape)
            if sc[cy, cx] <= 0:
                break
            picks.append((int(min(max(0, cx * s - cs // 2), HW - cs)), int(min(max(0, cy * s - cs // 2), HH - cs)), "most plate detail"))
            sc[max(0, cy - k):cy + k, max(0, cx - k):cx + k] = -1
    gap, lab_h, head = 16, 30, 74
    tw = 3 * cs + 12
    cols = 2; rows = (len(picks) + 1) // 2
    SW, SH = cols * tw + (cols + 1) * gap, head + rows * (cs + lab_h + gap)
    im = Image.new("RGB", (SW, SH), (34, 34, 34)); dr = ImageDraw.Draw(im)
    dr.text((gap, 8), f"{code} {m['name']}: level 2 pilot, {m['zone']}, at 100 % of twice the approved size", font=h._font(28), fill=(235, 235, 235))
    dr.text((gap, 44), "In each group of three: left the approved picture enlarged 2x, middle level 1 resampled to 2x, right level 2 (plates rendered three times closer)", font=h._font(18), fill=(170, 170, 170))
    crops = []
    for i, (x, y, lab) in enumerate(picks):
        c, rr = i % cols, i // cols
        ox, oy = gap + c * (tw + gap), head + rr * (cs + lab_h + gap)
        tri = np.full((cs, tw, 3), 34, np.uint8)
        tri[:, :cs] = U8[y:y + cs, x:x + cs]; tri[:, cs + 6:2 * cs + 6] = L18[y:y + cs, x:x + cs]; tri[:, 2 * cs + 12:] = H8[y:y + cs, x:x + cs]
        share = float((Wh[y:y + cs, x:x + cs] > 0.5).mean())
        fb = [zx0 + x // 2, zy0 + y // 2, zx0 + (x + cs) // 2, zy0 + (y + cs) // 2]
        dr.text((ox, oy + 4), f"{i+1}. {lab}; frame x {fb[0]} to {fb[2]}, y {fb[1]} to {fb[3]}; plate detail on {share*100:.0f} % of it", font=h._font(17), fill=(220, 220, 220))
        im.paste(Image.fromarray(tri), (ox, oy + lab_h))
        crops.append(dict(n=i + 1, what=lab, frame_box=fb, plate_detail_share=round(share, 3)))
        # for looking at true size: one group per file (1002 px wide)
        one = Image.new("RGB", (tw, cs + lab_h), (34, 34, 34)); d1 = ImageDraw.Draw(one)
        d1.text((2, 4), f"{i+1}. {lab}; frame x {fb[0]} to {fb[2]}, y {fb[1]} to {fb[3]}; plate detail on {share*100:.0f} %", font=h._font(17), fill=(220, 220, 220))
        one.paste(Image.fromarray(tri), (0, lab_h))
        one.save(os.path.join(od, "look", f"{code}_l2_look_{i+1}.png"))
    for old in glob.glob(os.path.join(od, "*three columns*.jpg")):
        os.remove(old)
    p = os.path.join(od, f"Fantasy RPG Weapon Pack 2 - {code} {m['name']} level 2 pilot, approved enlarged, level 1 and level 2 in three columns, full-size details - {SW}x{SH}.jpg")
    q = 92
    while True:
        im.save(p, quality=q, subsampling=0)
        if os.path.getsize(p) < 2.9e6 or q <= 70:
            break
        q -= 4
    m["sheet"] = dict(file=os.path.basename(p), crops=crops)
    json.dump(m, open(os.path.join(od, "measures.json"), "w"), indent=1)
    print(p)
