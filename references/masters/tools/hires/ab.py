"""The two-part mend asked for by the lead on December 4, 2026, 2:37 AM Mountain Time. Tries and counts only:
reads ../CODE/out/ and the approved picture, writes ../ab_try.json, ../ab_count.json and crops in ../tries/.
No file in any out/ is written by this tool.

  python3 ab.py try CODE...     (a), (b) at T = 60, 40, 25, and both together, with the lock for the whole weapon,
                                outside and inside the named boxes of ../mend.json; crops at 500 %
  python3 ab.py count CODE...   (a) as a dry run and the count of class (b) for each weapon; nothing is mended

(a) GROUND SIDE. Only pixels under half cover of the outline mask. Here narrower: mask 0 or 1 of 255. A pixel is
    taken when it is beyond anything the approved picture has within one frame pixel (3 x 3) by more than 10 levels
    and more than 10 outside the span between exact ground and the plain enlargement (Lanczos) at that pixel. It is
    moved, channel by channel, to the nearest value inside that span. Masks, and every pixel at half cover or more,
    stay byte for byte.
    "held": the same, but a taken pixel is put back to what it was when taking it makes a frame pixel of the lock
    worse (by more than 0.25 of a level, to more than 1.0). Those pixels are counted as left.
(b) WEAPON SIDE, named boxes only. Pixels at half cover or more and within 2 hi-res pixels of the half-cover line.
    A pixel that differs from the plain enlargement by more than T (worst channel) is pulled back along the straight
    line toward the plain enlargement until its worst channel differs by T. A pixel within T is not touched. Nothing
    is pulled toward the ground."""
import sys, os, json, glob
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hires as h, noblend as nb

TA = 10
OUTSIDE_PX = 600                   # a ground region at half cover must have more hi-res pixels than this to count as outside
DEPTH = 2.0
g8 = h.G.astype(np.uint8)


def load(code):
    pic, msk, _ = nb.files(code)
    H8 = h.rd(pic); m8 = cv2.imread(msk, cv2.IMREAD_GRAYSCALE)
    A8 = h.rd(h.approved_path(code)); _, alpha8, tall = h.load_weapon(code)
    if not tall:
        alpha8 = np.ascontiguousarray(alpha8.T)
    FH, FW = A8.shape[:2]; HH, HW = H8.shape[:2]
    U8 = np.clip(h.up(A8.astype(np.float32), (HW, HH)) + 0.5, 0, 255).astype(np.uint8)
    lo, hi = nb.local_range(A8, (HW, HH))
    return dict(H8=H8, m8=m8, A=A8.astype(np.float32), wpn=alpha8 > 0, U8=U8, lo=lo, hi=hi, fsize=(FW, FH), alpha8=alpha8)


def enlarged_alpha(alpha8, size):
    """The approved cut-out's cover plainly enlarged (bicubic, the start of the hi-res mask before its lock step), 0..255."""
    return np.clip(cv2.resize(alpha8.astype(np.float32), size, interpolation=cv2.INTER_CUBIC) + 0.5, 0, 255).astype(np.uint8)


def mask_class(m8, E8):
    """Slits and ridges of the hi-res outline mask at half cover that the enlarged cover does not have.
    slit: mask under half cover in a gap of 1 or 2 pixels between parts at half cover or more, where the enlarged cover is at half or more.
    ridge: mask at half cover or more in a strip of 1 or 2 pixels, where the enlarged cover is under half."""
    k3 = np.ones((3, 3), np.uint8)
    S = (m8 >= 128).astype(np.uint8); E = E8 >= 128
    slit = (cv2.morphologyEx(S, cv2.MORPH_CLOSE, k3) > 0) & (S == 0) & E
    ridge = (S > 0) & (cv2.morphologyEx(S, cv2.MORPH_OPEN, k3) == 0) & ~E
    out = {}
    for name, sel in (("slit", slit), ("ridge", ridge)):
        k, lab, st, _ = cv2.connectedComponentsWithStats(sel.astype(np.uint8), connectivity=8)
        order = np.argsort(-st[1:, cv2.CC_STAT_AREA])[:5] + 1 if k > 1 else []
        out[name] = dict(px=int(sel.sum()), groups=int(k - 1), groups_of_10_px_or_more=int((st[1:, cv2.CC_STAT_AREA] >= 10).sum()),
                         largest=[dict(box=[int(st[i, 0]), int(st[i, 1]), int(st[i, 0] + st[i, 2]), int(st[i, 1] + st[i, 3])], px=int(st[i, 4])) for i in order])
    out["px_disagreeing_across_half_cover"] = int(((m8 >= 128) != E).sum())
    return out, slit, ridge


def dmap(P8, D):
    return np.abs(h.down(P8.astype(np.float32), D["fsize"]) - D["A"]) * D["wpn"][..., None]


def numbers(d, sel):
    dw = d[sel]
    if not len(dw):
        return dict(px=0)
    return dict(px=int(sel.sum()), mean=round(float(dw.mean(axis=0, dtype=np.float64).max()), 4), p999=round(float(np.percentile(dw, 99.9, axis=0).max()), 3),
                largest=round(float(dw.max()), 2), px_over_12=int((dw.max(axis=1) > h.LOCK["max"]).sum()))


def lock3(P8, D, fbox=None):
    d = dmap(P8, D); w = D["wpn"]
    r = dict(whole=numbers(d, w))
    if fbox is not None:
        r["outside_boxes"] = numbers(d, w & ~fbox); r["inside_boxes"] = numbers(d, w & fbox)
    r["whole"]["p999_ok"] = bool(r["whole"]["p999"] <= h.LOCK["p999"]); r["whole"]["mean_ok"] = bool(r["whole"]["mean"] <= h.LOCK["mean"])
    r["whole"]["largest_ok"] = bool(r["whole"]["largest"] <= h.LOCK["max"])
    return r, d.max(axis=2)


def frame_boxes(D, boxes):
    FW, FH = D["fsize"]; f = np.zeros((FH, FW), bool)
    for x0, y0, x1, y1 in boxes:
        f[max(0, int(y0 / h.K) - 1):int(y1 / h.K) + 2, max(0, int(x0 / h.K) - 1):int(x1 / h.K) + 2] = True
    return f


def hires_boxes(D, boxes):
    b = np.zeros(D["m8"].shape, bool)
    for x0, y0, x1, y1 in boxes:
        b[y0:y1, x0:x1] = True
    return b


def true_outside(m8, least=OUTSIDE_PX):
    """Pixels under half cover that belong to a ground region of more than `least` hi-res pixels (the outer ground and
    the real openings; regions joined edge to edge, not corner to corner). Pinholes and slits in the weapon are not in it."""
    k, lab, st, _ = cv2.connectedComponentsWithStats((m8 < 128).astype(np.uint8), connectivity=4)
    big = st[:, cv2.CC_STAT_AREA] > least; big[0] = False
    return big[lab], int(((m8 < 128) & ~big[lab]).sum()), int(big.sum()), int((~big[1:]).sum())


def ground_side(D, P8=None, mode="span", t=TA):
    """(a). mode "span": the lead's rule as given: every pixel of the true outside, each channel limited to the span
    ground .. plain enlargement; a pixel inside the span is not touched. mode "narrow": only mask 0 or 1 and only
    pixels more than t outside the span and more than t beyond the approved picture's values within one frame pixel.
    Returns (new picture, taken pixels)."""
    P8 = D["H8"] if P8 is None else P8
    if "outside" not in D:
        D["outside"], D["small_ground_px"], D["outside_regions"], D["small_regions"] = true_outside(D["m8"])
    slo = np.minimum(D["U8"], g8); shi = np.maximum(D["U8"], g8)
    Hi = P8.astype(np.int16)
    outspan = np.maximum((Hi - shi).max(axis=2), (slo.astype(np.int16) - Hi).max(axis=2))
    if mode == "span":
        take = D["outside"] & (outspan > 0)
    else:
        beyond = np.maximum((Hi - D["hi"]).max(axis=2), (D["lo"] - Hi).max(axis=2))
        take = D["outside"] & (beyond > t) & (outspan > t)
        if mode == "narrow":
            take &= D["m8"] <= 1
    new = P8.copy(); new[take] = np.clip(P8[take], slo[take], shi[take])
    return new, take


def hold_limit(D, old, new, d0, limit=None):
    """(a'), the lead's rule of 2:44 AM: the clamp stays wherever every frame pixel stays inside the limit of 12 levels or
    no worse than it was; where not, the hi-res pixels under that frame pixel get their old values back. Repeated until
    no such frame pixel is left. Returns (picture, pixels put back, rounds)."""
    HH, HW = old.shape[:2]
    xs = np.arange(HW); ys = np.arange(HH)
    fx = [(3 * xs) // 5, np.minimum((3 * xs + 2) // 5, D["fsize"][0] - 1)]; fy = [(3 * ys) // 5, np.minimum((3 * ys + 2) // 5, D["fsize"][1] - 1)]
    new = new.copy(); back = np.zeros((HH, HW), bool); n = 0
    for n in range(1, 30):
        d1 = dmap(new, D).max(axis=2)
        worse = d1 > np.maximum(h.LOCK["max"] if limit is None else limit, d0) + 0.005
        if not worse.any():
            break
        W = np.zeros((HH, HW), bool)
        for a in fy:
            for b in fx:
                W |= worse[a][:, b]
        W &= (new != old).any(axis=2)
        if not W.any():
            break
        new[W] = old[W]; back |= W
    return new, back, n


def hold_lock(D, old, new, d0, rise=0.25, floor=1.0):
    """An earlier, stricter try (not the rule in use): put taken pixels back where taking them makes any frame pixel worse. Returns (picture, pixels put back)."""
    HH, HW = old.shape[:2]
    xs = np.arange(HW); ys = np.arange(HH)
    fx = [(3 * xs) // 5, np.minimum((3 * xs + 2) // 5, D["fsize"][0] - 1)]; fy = [(3 * ys) // 5, np.minimum((3 * ys + 2) // 5, D["fsize"][1] - 1)]
    new = new.copy(); back = np.zeros((HH, HW), bool)
    for _ in range(8):
        d1 = dmap(new, D).max(axis=2)
        worse = (d1 > d0 + rise) & (d1 > floor)
        if not worse.any():
            break
        W = np.zeros((HH, HW), bool)
        for a in fy:
            for b in fx:
                W |= worse[a][:, b]
        W &= (new != old).any(axis=2)
        new[W] = old[W]; back |= W
    return new, back


def band_inside(m8):
    ins = (m8 >= 128).astype(np.uint8)
    dist = cv2.distanceTransform(ins, cv2.DIST_L2, 5)
    return (ins > 0) & (dist <= DEPTH + 0.01)


def weapon_side(D, T, inbox, P8=None, band=None):
    """(b). Returns (new picture, changed pixels)."""
    P8 = D["H8"] if P8 is None else P8
    band = band_inside(D["m8"]) if band is None else band
    diff = P8.astype(np.float32) - D["U8"].astype(np.float32)
    worst = np.abs(diff).max(axis=2)
    sel = band & inbox & (worst > T)
    new = P8.copy()
    v = D["U8"][sel].astype(np.float32) + diff[sel] * (T / worst[sel])[:, None]
    new[sel] = np.clip(np.rint(v), 0, 255).astype(np.uint8)
    return new, (new != P8).any(axis=2)


def clusters(sel, n=5, reach=41):
    k, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(sel.astype(np.uint8), np.ones((reach, reach), np.uint8)), connectivity=8)
    out = []
    cnt = np.bincount(lab[sel], minlength=k)
    for i in np.argsort(-cnt)[:n + 1]:
        if i == 0 or cnt[i] == 0:
            continue
        ys, xs = np.nonzero((lab == i) & sel)
        out.append(dict(box=[int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1], px=int(cnt[i])))
    return out[:n], int((cnt[1:] > 0).sum())


def class_b(D, P8, band, inbox=None):
    diff = np.abs(P8.astype(np.int16) - D["U8"].astype(np.int16)).max(axis=2)
    s = band if inbox is None else band & inbox
    return dict(band_px=int(s.sum()), over_60=int((s & (diff > 60)).sum()), over_40=int((s & (diff > 40)).sum()), over_25=int((s & (diff > 25)).sum()),
                at_0=int((s & (P8.max(axis=2) == 0)).sum())), diff


def class_a(D, P8, inbox=None):
    ex1, _ = nb.excess(P8, D["m8"]); over, under = nb.beyond(P8, D["lo"], D["hi"])
    e = np.minimum(np.maximum(over, under).astype(np.float32), ex1) * (D["m8"] <= 1)
    if inbox is not None:
        e = e * inbox
    return dict(over_10=int((e > 10).sum()), over_30=int((e > 30).sum()))


def zoom(P, win, Z=5):
    x0, y0, x1, y1 = win
    return cv2.resize(P[y0:y1, x0:x1], None, fx=Z, fy=Z, interpolation=cv2.INTER_NEAREST)


def label(img, text):
    head = np.full((20, img.shape[1], 3), 20, np.uint8)
    cv2.putText(head, text, (4, 15), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (235, 235, 235), 1, cv2.LINE_AA)
    return np.vstack([head, img])


WINDOWS = dict(SW127=[("left flank of the V", [1690, 6040, 1840, 6140]), ("lower left of the crystal", [1530, 6040, 1680, 6140]), ("rose-gold tip", [2255, 1100, 2305, 1150])],
               BD77=[("lower tip, right run", [2440, 6050, 2590, 6150]), ("lower tip, left run", [2290, 6050, 2440, 6150])],
               TR94=[("lower end, left flank", [1562, 6003, 1682, 6103]), ("lower end, right flank", [2006, 5960, 2126, 6060]), ("bottom edge", [1760, 6060, 1900, 6160]),
                     ("left rim of the box", [1480, 5870, 1600, 5970]), ("right rim of the box", [2060, 5870, 2180, 5970])])


def cmd_try(code):
    D = load(code)
    boxes = [j["box"] for j in json.load(open(h.MEND_P)).get(code, []) if j.get("mend") == "held solve"]
    fbox = frame_boxes(D, boxes); inbox = hires_boxes(D, boxes); band = band_inside(D["m8"])
    old = D["H8"]
    L0, d0 = lock3(old, D, fbox)
    cb0, _ = class_b(D, old, band, inbox)
    res = dict(boxes=boxes, before=dict(lock=L0, weapon_side_in_boxes=cb0, ground_side_new_in_boxes=class_a(D, old, inbox), ground_side_new_whole=class_a(D, old)))
    pics = {"before": old}
    def tell(name, P, extra=None):
        L, _ = lock3(P, D, fbox); ch = (P != old).any(axis=2)
        r = dict(changed_px=int(ch.sum()), changed_outside_boxes_px=int((ch & ~inbox).sum()), changed_at_half_cover_or_more_px=int((ch & (D["m8"] >= 128)).sum()),
                 changed_under_half_cover_px=int((ch & (D["m8"] < 128)).sum()), largest_change=int(np.abs(P.astype(np.int16) - old.astype(np.int16)).max()),
                 lock=L, weapon_side_in_boxes=class_b(D, P, band, inbox)[0], ground_side_new_in_boxes=class_a(D, P, inbox), ground_side_new_whole=class_a(D, P))
        if extra:
            r.update(extra)
        res[name] = r; w = L["whole"]
        print(f"{code} {name}: changed {r['changed_px']} px ({r['changed_at_half_cover_or_more_px']} weapon side, {r['changed_under_half_cover_px']} ground side; outside boxes {r['changed_outside_boxes_px']}); "
              f"whole mean {w['mean']:.4f}, 99.9th {w['p999']:.3f}, largest {w['largest']:.2f}, over 12: {w['px_over_12']} px; outside boxes largest {L['outside_boxes'].get('largest')}, over 12: {L['outside_boxes'].get('px_over_12')}; "
              f"inside boxes mean {L['inside_boxes'].get('mean')}, largest {L['inside_boxes'].get('largest')}, over 12: {L['inside_boxes'].get('px_over_12')}; "
              f"weapon side in boxes over 60/40/25 from plain: {r['weapon_side_in_boxes']['over_60']}/{r['weapon_side_in_boxes']['over_40']}/{r['weapon_side_in_boxes']['over_25']}, at 0: {r['weapon_side_in_boxes']['at_0']}; "
              f"ground side new in boxes over 10/30: {r['ground_side_new_in_boxes']['over_10']}/{r['ground_side_new_in_boxes']['over_30']}", flush=True)
    w = L0["whole"]
    print(f"{code} before: whole mean {w['mean']:.4f}, 99.9th {w['p999']:.3f}, largest {w['largest']:.2f}, over 12: {w['px_over_12']} px; outside boxes largest {L0['outside_boxes'].get('largest')}, over 12: {L0['outside_boxes'].get('px_over_12')}; "
          f"inside boxes mean {L0['inside_boxes'].get('mean')}, largest {L0['inside_boxes'].get('largest')}, over 12: {L0['inside_boxes'].get('px_over_12')}; weapon side in boxes over 60/40/25: {cb0['over_60']}/{cb0['over_40']}/{cb0['over_25']}, at 0: {cb0['at_0']} of {cb0['band_px']} band px; "
          f"ground side new in boxes over 10/30: {res['before']['ground_side_new_in_boxes']['over_10']}/{res['before']['ground_side_new_in_boxes']['over_30']}", flush=True)
    a_new, take = ground_side(D)
    res["true_outside"] = dict(regions=D["outside_regions"], small_regions_not_outside=D["small_regions"], px_under_half_cover_not_outside=D["small_ground_px"])
    pits = lambda P: int(((P != old).any(axis=2) & (D["m8"] < 128) & ~D["outside"]).sum())
    tell("a_span_whole_picture", a_new, dict(taken_px=int(take.sum()), changed_in_pinholes_and_slits_px=pits(a_new))); pics["(a)"] = a_new
    a_held, back = hold_lock(D, old, a_new, d0)
    tell("a_span_held_to_the_lock", a_held, dict(taken_px=int(take.sum()), put_back_px=int(back.sum())))
    n_new, ntake = ground_side(D, mode="narrow")
    tell("a_narrow_whole_picture", n_new, dict(taken_px=int(ntake.sum())))
    n_held, nback = hold_lock(D, old, n_new, d0)
    tell("a_narrow_held_to_the_lock", n_held, dict(taken_px=int(ntake.sum()), put_back_px=int(nback.sum())))
    del n_new, n_held
    for T in (60, 40, 25):
        b_new, _ = weapon_side(D, T, inbox, band=band)
        tell(f"b_weapon_side_T{T}", b_new)
        a_in = old.copy(); a_in[inbox] = a_new[inbox]                       # for the crops and the in-box numbers: (a) inside the boxes only, then (b)
        ab_in, _ = weapon_side(D, T, inbox, P8=a_in, band=band)
        tell(f"a_span_in_boxes_only_plus_b_T{T}", ab_in)
        ab, _ = weapon_side(D, T, inbox, P8=a_new, band=band)
        tell(f"a_span_whole_picture_plus_b_T{T}", ab); pics[f"(a) + (b) T = {T}"] = ab
        del b_new, a_in, ab_in
    pics["approved enlarged plainly"] = D["U8"]
    for n, (what, win) in enumerate(WINDOWS.get(code, []), 1):
        tiles = [label(zoom(P, win), f"{code} {name}") for name, P in pics.items()]
        wsz = tiles[0].shape
        while len(tiles) % 2:
            tiles.append(np.full(wsz, 255, np.uint8))
        rows = [np.hstack([tiles[i], np.full((wsz[0], 6, 3), 255, np.uint8), tiles[i + 1]]) for i in range(0, len(tiles), 2)]
        sheet = np.vstack([np.vstack([r, np.full((6, r.shape[1], 3), 255, np.uint8)]) for r in rows])
        p = os.path.join(h.OUT, "tries", f"{code}_ab_{n}_500.png")
        cv2.imwrite(p, cv2.cvtColor(sheet, cv2.COLOR_RGB2BGR))
        for name, P in pics.items():                                       # single tiles too, for a viewer that shows at most about 1,000 px at true size
            q = os.path.join(h.OUT, "tries", f"{code}_ab_{n}_{name.replace(' ', '_').replace('(', '').replace(')', '').replace('=', '').replace('+', 'and').replace('__', '_')}_500.png")
            cv2.imwrite(q, cv2.cvtColor(label(zoom(P, win), f"{code} {name}  box {win} at 500 %"), cv2.COLOR_RGB2BGR))
        print(f"{code} crop {n} ({what}) hi-res box {win}: {p}", flush=True)
    p = os.path.join(h.OUT, "ab_try.json"); o = json.load(open(p)) if os.path.exists(p) else {}
    o[code] = res; json.dump(o, open(p, "w"), indent=1)


def cmd_count(code):
    D = load(code); old = D["H8"]; band = band_inside(D["m8"])
    L0, d0 = lock3(old, D)
    cb, diff = class_b(D, old, band)
    c60, n60 = clusters(band & (diff > 60)); c40, n40 = clusters(band & (diff > 40))
    a_new, take = ground_side(D); La, _ = lock3(a_new, D); left = 0
    a_held, back = hold_lock(D, old, a_new, d0); Lh, _ = lock3(a_held, D)
    ch = (a_held != old).any(axis=2); bx, nbx = clusters(ch, n=8, reach=81)
    r = dict(weapon_side=dict(cb, clusters_over_60=n60, largest_clusters_over_60=c60, clusters_over_40=n40, largest_clusters_over_40=c40),
             ground_side=dict(taken_px=int(take.sum()), same_sort_under_half_cover_left_alone_px=left,
                              not_held=dict(changed_px=int((a_new != old).any(axis=2).sum()), lock=La["whole"], left=class_a(D, a_new)),
                              held=dict(changed_px=int(ch.sum()), put_back_px=int(back.sum()), lock=Lh["whole"], left=class_a(D, a_held), boxes=nbx, largest_boxes=bx,
                                        changed_at_half_cover_or_more_px=int((ch & (D["m8"] >= 128)).sum()), mask_0_but_not_ground_px=int(((D["m8"] == 0) & (a_held != g8).any(axis=2)).sum())),
                              before=dict(lock=L0["whole"], new=class_a(D, old))))
    mc, _, _ = mask_class(D["m8"], enlarged_alpha(D["alpha8"], (D["m8"].shape[1], D["m8"].shape[0]))); r["mask_class"] = mc
    print(f"{code}: mask at half cover against the cover enlarged: {mc['px_disagreeing_across_half_cover']} px differ; slits {mc['slit']['px']} px in {mc['slit']['groups']} groups ({mc['slit']['groups_of_10_px_or_more']} of 10 px or more), "
          f"ridges {mc['ridge']['px']} px in {mc['ridge']['groups']} groups ({mc['ridge']['groups_of_10_px_or_more']} of 10 px or more); longest slits: " + "; ".join(f"{c['box']} {c['px']}" for c in mc['slit']['largest'][:3]), flush=True)
    w0, wa, wh = L0["whole"], La["whole"], Lh["whole"]
    print(f"{code}: (c) weapon side within 2 px of the line: {cb['band_px']} px; from plain by over 60: {cb['over_60']} px in {n60} clusters, over 40: {cb['over_40']} px in {n40} clusters; largest over 40: "
          + "; ".join(f"{c['box']} {c['px']}" for c in c40) + f" | (a) taken {int(take.sum())}; lock before {w0['mean']:.4f}/{w0['p999']:.3f}/{w0['largest']:.2f}/{w0['px_over_12']}; "
          f"not held {wa['mean']:.4f}/{wa['p999']:.3f}/{wa['largest']:.2f}/{wa['px_over_12']}; held {wh['mean']:.4f}/{wh['p999']:.3f}/{wh['largest']:.2f}/{wh['px_over_12']} with {int(back.sum())} put back, "
          f"left over 10/30: {r['ground_side']['held']['left']['over_10']}/{r['ground_side']['held']['left']['over_30']} (before {r['ground_side']['before']['new']['over_10']}/{r['ground_side']['before']['new']['over_30']})", flush=True)
    p = os.path.join(h.OUT, "ab_count.json"); o = json.load(open(p)) if os.path.exists(p) else {}
    o[code] = r; json.dump(o, open(p, "w"), indent=1)


def sort_under_half(D, P8, t=TA):
    """The same sort of pixel anywhere on the true outside (mask under half cover): over t beyond the approved's values within one frame pixel and over t outside the span."""
    Hi = P8.astype(np.int16)
    beyond = np.maximum((Hi - D["hi"]).max(axis=2), (D["lo"] - Hi).max(axis=2))
    slo = np.minimum(D["U8"], g8); shi = np.maximum(D["U8"], g8)
    outspan = np.maximum((Hi - shi).max(axis=2), (slo.astype(np.int16) - Hi).max(axis=2))
    e = np.minimum(beyond, outspan) * D["outside"]
    return dict(over_10=int((e > 10).sum()), over_30=int((e > 30).sum())), e


def cmd_table(code):
    D = load(code); old = D["H8"]; band = band_inside(D["m8"])
    L0, d0 = lock3(old, D)
    r = dict(before=dict(lock=L0["whole"], specks=class_a(D, old)))
    r["plain_enlargement_specks"] = class_a(D, D["U8"])
    new, take = ground_side(D, mode="span")
    r["true_outside"] = dict(regions=D["outside_regions"], small_regions_not_outside=D["small_regions"], px_under_half_cover_not_outside=D["small_ground_px"])
    r["before"]["same_sort_all_under_half_cover"], _ = sort_under_half(D, old)
    r["span_no_threshold"] = dict(changed_px=int(take.sum()), lock=lock3(new, D)[0]["whole"]); del new
    for mode in os.environ.get("AB_MODES", "narrow").split(","):          # "half" was tried on the first weapons and ruled out by the lead
        new, take = ground_side(D, mode=mode)
        ch = (new != old).any(axis=2)
        full = dict(changed_px=int(ch.sum()), lock=lock3(new, D)[0]["whole"], specks=class_a(D, new), same_sort_all_under_half_cover=sort_under_half(D, new)[0])
        held, back, rounds = hold_limit(D, old, new, d0)
        ch = (held != old).any(axis=2); Lh, d1 = lock3(held, D)
        bx, nbx = clusters(ch, n=6, reach=81)
        su, e = sort_under_half(D, held)
        hd = dict(changed_px=int(ch.sum()), left_px=int(back.sum()), rounds=rounds, lock=Lh["whole"], specks=class_a(D, held), same_sort_all_under_half_cover=su,
                  boxes=nbx, largest_boxes=bx, largest_change=int(np.abs(held.astype(np.int16) - old.astype(np.int16)).max()),
                  changed_at_half_cover_or_more_px=int((ch & (D["m8"] >= 128)).sum()), changed_in_pinholes_and_slits_px=int((ch & (D["m8"] < 128) & ~D["outside"]).sum()),
                  changed_where_mask_0_px=int((ch & (D["m8"] == 0)).sum()), mask_0_but_not_ground_px=int(((D["m8"] == 0) & (held != g8).any(axis=2)).sum()),
                  frame_px_worse_by_over_1=int(((d1 - d0) > 1).sum()), frame_px_better_by_over_1=int(((d0 - d1) > 1).sum()), largest_rise_at_a_frame_px=round(float((d1 - d0).max()), 2))
        b30 = r["before"]["specks"]["over_30"]
        if b30 and hd["specks"]["over_30"] * 3 > b30:                      # more than a third of the over-30 specks left: show the worst place
            ex1, _ = nb.excess(held, D["m8"]); ov, un = nb.beyond(held, D["lo"], D["hi"])
            e30 = (np.minimum(np.maximum(ov, un).astype(np.float32), ex1) * (D["m8"] <= 1)) > 30
            dens = cv2.boxFilter(e30.astype(np.float32), -1, (101, 101), normalize=False)
            cy, cx = np.unravel_index(int(dens.argmax()), dens.shape)
            x0 = int(min(max(0, cx - 60), old.shape[1] - 120)); y0 = int(min(max(0, cy - 50), old.shape[0] - 100)); win = [x0, y0, x0 + 120, y0 + 100]
            hd["worst_place_left"] = dict(box=win, over_30_px_in_it=int(e30[y0:y0 + 100, x0:x0 + 120].sum()))
            for nm, P in (("before", old), ("after", held), ("plain", D["U8"])):
                cv2.imwrite(os.path.join(h.OUT, "tries", f"{code}_a_{mode}_left_{nm}_500.png"), cv2.cvtColor(label(zoom(P, win), f"{code} (a') {mode}: {nm}  box {win} at 500 %"), cv2.COLOR_RGB2BGR))
            del ex1, ov, un, e30, dens
        r[mode] = dict(full=full, held=hd)
        w = Lh["whole"]; f = full["lock"]
        print(f"{code} {mode}: specks over 10/30 before {r['before']['specks']['over_10']}/{b30}, full clamp {full['specks']['over_10']}/{full['specks']['over_30']} (changed {full['changed_px']}; lock {f['mean']:.4f}/{f['p999']:.3f}/{f['largest']:.2f}/{f['px_over_12']}), "
              f"(a') {hd['specks']['over_10']}/{hd['specks']['over_30']} (changed {hd['changed_px']}, left {hd['left_px']}, {rounds} rounds); lock before {L0['whole']['mean']:.4f}/{L0['whole']['p999']:.3f}/{L0['whole']['largest']:.2f}/{L0['whole']['px_over_12']} "
              f"after {w['mean']:.4f}/{w['p999']:.3f}/{w['largest']:.2f}/{w['px_over_12']}; same sort all under half cover before {r['before']['same_sort_all_under_half_cover']['over_10']}/{r['before']['same_sort_all_under_half_cover']['over_30']} after {su['over_10']}/{su['over_30']}; pits {hd['changed_in_pinholes_and_slits_px']}", flush=True)
        del new, held, back, ch
    cb, diff = class_b(D, old, band)
    c60, n60 = clusters(band & (diff > 60)); c40, n40 = clusters(band & (diff > 40))
    r["weapon_side"] = dict(cb, clusters_over_60=n60, largest_clusters_over_60=c60, clusters_over_40=n40, largest_clusters_over_40=c40)
    mc, _, _ = mask_class(D["m8"], enlarged_alpha(D["alpha8"], (D["m8"].shape[1], D["m8"].shape[0]))); r["mask_class"] = mc
    s0 = r["span_no_threshold"]["lock"]
    print(f"{code} (c): weapon side within 2 px of the line {cb['band_px']} px; from plain over 60: {cb['over_60']} px in {n60} clusters; over 40: {cb['over_40']} px in {n40} clusters; largest over 40: " + "; ".join(f"{c['box']} {c['px']}" for c in c40)
          + f" | span with no threshold: {r['span_no_threshold']['changed_px']} px, lock {s0['mean']:.4f}/{s0['p999']:.3f}/{s0['largest']:.2f}/{s0['px_over_12']}"
          + f" | mask: slits {mc['slit']['px']} px in {mc['slit']['groups']} ({mc['slit']['groups_of_10_px_or_more']} of 10+), ridges {mc['ridge']['px']} px in {mc['ridge']['groups']} ({mc['ridge']['groups_of_10_px_or_more']} of 10+); longest slits " + "; ".join(f"{c['box']} {c['px']}" for c in mc['slit']['largest'][:2]), flush=True)
    p = os.path.join(h.OUT, "ab_table.json"); o = json.load(open(p)) if os.path.exists(p) else {}
    o[code] = r; json.dump(o, open(p, "w"), indent=1)


SEED_T = 40          # (b'): a weapon-side pixel within 2 px of the line that differs from the plain enlargement by more than this starts a stretch
GROW = 6.0           # the stretch reaches this far from such a pixel
GROW_FADE = 2.0      # and fades out over this much more, so that it has no hard end
BAND_FULL = 2.0      # the band: plain enlargement within this many hi-res pixels of the half-cover line, either side
BAND_FADE = 1.5      # fading out over this much more


def stretches(D, inbox, band=None):
    """(b'): weight 0..1 of the plain enlargement, laid only on the stretches of edge where the broken line is. Returns (weight, seed pixels)."""
    m8 = D["m8"]
    band = band_inside(m8) if band is None else band
    diff = np.abs(D["H8"].astype(np.int16) - D["U8"].astype(np.int16)).max(axis=2)
    seed = band & inbox & (diff > SEED_T)
    if not seed.any():
        return np.zeros(m8.shape, np.float32), seed
    ins = (m8 >= 128).astype(np.uint8)
    d = np.where(ins > 0, cv2.distanceTransform(ins, cv2.DIST_L2, 5), cv2.distanceTransform(1 - ins, cv2.DIST_L2, 5))    # 1 = the pixel at the line, either side
    w_line = np.clip((BAND_FULL + BAND_FADE - d) / BAND_FADE, 0, 1)
    ds = cv2.distanceTransform(1 - seed.astype(np.uint8), cv2.DIST_L2, 5)
    w_seed = np.clip((GROW + GROW_FADE - ds) / GROW_FADE, 0, 1)
    return (np.minimum(w_line, w_seed) * inbox).astype(np.float32), seed


def band_on_stretches(D, inbox, band=None):
    """(b'). Returns (new picture, weight, seeds). Nothing is pulled toward the ground by the mask's value. A pixel that was
    exact ground under a mask of 0 stays exact ground (that is not a pull: it is not changed), so the masks stay as they are."""
    w, seed = stretches(D, inbox, band)
    old = D["H8"]; new = old.copy()
    sel = w > 0
    v = w[sel][:, None] * D["U8"][sel].astype(np.float32) + (1 - w[sel][:, None]) * old[sel].astype(np.float32)
    new[sel] = np.clip(np.rint(v), 0, 255).astype(np.uint8)
    keep = (D["m8"] == 0) & (old == g8).all(axis=2)
    new[keep] = g8
    return new, w, seed


def cmd_bprime(code):
    D = load(code)
    jobs = [j for j in json.load(open(h.MEND_P)).get(code, []) if j.get("mend") == "held solve"]
    boxes = [j["box"] for j in jobs]
    fbox = frame_boxes(D, boxes); inbox = hires_boxes(D, boxes); band = band_inside(D["m8"])
    old = D["H8"]
    L0, d0 = lock3(old, D, fbox)
    new, w, seed = band_on_stretches(D, inbox, band)
    ch = (new != old).any(axis=2)
    n_st, lab = cv2.connectedComponents((w > 0).astype(np.uint8), connectivity=8)
    L1, d1 = lock3(new, D, fbox)
    res = dict(boxes=boxes, seed_t=SEED_T, grow=GROW, grow_fade=GROW_FADE, band_full=BAND_FULL, band_fade=BAND_FADE, lock_before=L0, lock_after=L1, places=[])
    for j in jobs:
        x0, y0, x1, y1 = j["box"]; b = np.zeros(ch.shape, bool); b[y0:y1, x0:x1] = True
        fb = frame_boxes(D, [j["box"]])
        res["places"].append(dict(box=j["box"], seed_px=int((seed & b).sum()), stretches=int(len(np.unique(lab[b & (w > 0)]))), band_px=int((b & (w > 0)).sum()), band_full_px=int((b & (w >= 1)).sum()),
                                  changed_px=int((ch & b).sum()), changed_weapon_side_px=int((ch & b & (D["m8"] >= 128)).sum()), changed_ground_side_px=int((ch & b & (D["m8"] < 128)).sum()),
                                  largest_change=int(np.abs(new.astype(np.int16) - old.astype(np.int16))[b].max()),
                                  lock_inside_before=numbers(dmap(old, D), D["wpn"] & fb), lock_inside_after=numbers(dmap(new, D), D["wpn"] & fb),
                                  weapon_side_before=class_b(D, old, band, b)[0], weapon_side_after=class_b(D, new, band, b)[0],
                                  ground_side_new_before=class_a(D, old, b), ground_side_new_after=class_a(D, new, b)))
    res.update(changed_px=int(ch.sum()), changed_outside_boxes_px=int((ch & ~inbox).sum()), changed_outside_band_px=int((ch & ~(w > 0)).sum()),
               mask_0_but_not_ground_px=int(((D["m8"] == 0) & (new != g8).any(axis=2)).sum()),
               px_ending_outside_the_span_old_to_plain=int((ch & ((new.astype(np.int16) - np.minimum(old, D["U8"])).min(axis=2) < 0) | ch & ((np.maximum(old, D["U8"]).astype(np.int16) - new).min(axis=2) < 0)).sum()))
    # (a') on top of it, to see the two together
    D2 = dict(D); D2["H8"] = new
    a_full, take = ground_side(D2, mode=os.environ.get("AB_MODE", "half"))
    a_held, back, rounds = hold_limit(D2, new, a_full, d1)
    L2, _ = lock3(a_held, D, fbox)
    res["with_a_prime"] = dict(mode=os.environ.get("AB_MODE", "half"), changed_px=int((a_held != new).any(axis=2).sum()), left_px=int(back.sum()), lock=L2,
                               ground_side_new_in_boxes=class_a(D, a_held, inbox), weapon_side_in_boxes=class_b(D, a_held, band, inbox)[0])
    for nm, L in (("before", L0), ("(b')", L1), ("(b') then (a')", L2)):
        w_, o_, i_ = L["whole"], L["outside_boxes"], L["inside_boxes"]
        print(f"{code} {nm}: whole mean {w_['mean']:.4f}, 99.9th {w_['p999']:.3f}, largest {w_['largest']:.2f}, over 12: {w_['px_over_12']} | outside boxes mean {o_['mean']:.4f}, 99.9th {o_['p999']:.3f}, largest {o_['largest']:.2f}, over 12: {o_['px_over_12']} | "
              f"inside boxes mean {i_['mean']:.4f}, 99.9th {i_['p999']:.3f}, largest {i_['largest']:.2f}, over 12: {i_['px_over_12']}", flush=True)
    for p_ in res["places"]:
        print(f"{code} place {p_['box']}: seeds {p_['seed_px']}, stretches {p_['stretches']}, band {p_['band_px']} px ({p_['band_full_px']} full), changed {p_['changed_px']} ({p_['changed_weapon_side_px']} weapon side, {p_['changed_ground_side_px']} ground side), largest change {p_['largest_change']}; "
              f"inside: largest {p_['lock_inside_before'].get('largest')} -> {p_['lock_inside_after'].get('largest')}, over 12: {p_['lock_inside_before'].get('px_over_12')} -> {p_['lock_inside_after'].get('px_over_12')}; "
              f"weapon side over 60/40/25 {p_['weapon_side_before']['over_60']}/{p_['weapon_side_before']['over_40']}/{p_['weapon_side_before']['over_25']} -> {p_['weapon_side_after']['over_60']}/{p_['weapon_side_after']['over_40']}/{p_['weapon_side_after']['over_25']}, at 0: {p_['weapon_side_before']['at_0']} -> {p_['weapon_side_after']['at_0']}; "
              f"ground side new over 10/30: {p_['ground_side_new_before']['over_10']}/{p_['ground_side_new_before']['over_30']} -> {p_['ground_side_new_after']['over_10']}/{p_['ground_side_new_after']['over_30']}", flush=True)
    print(f"{code}: changed {res['changed_px']} px, outside boxes {res['changed_outside_boxes_px']}, outside the band {res['changed_outside_band_px']}; mask 0 but not ground {res['mask_0_but_not_ground_px']}; ending outside the span old..plain {res['px_ending_outside_the_span_old_to_plain']}; "
          f"with (a') {res['with_a_prime']['mode']}: {res['with_a_prime']['changed_px']} more px, {res['with_a_prime']['left_px']} left, ground side new in boxes {res['with_a_prime']['ground_side_new_in_boxes']}", flush=True)
    pics = {"before": old, "(b')": new, "(b') then (a')": a_held, "approved enlarged plainly": D["U8"]}
    mark = np.full_like(old, 255); mark[D["m8"] >= 128] = 205; mark[ch] = (200, 30, 30); mark[ch & (D["m8"] >= 128)] = (120, 20, 20); mark[seed] = (0, 0, 0)
    pics["changed by (b') red, seeds black, grey = inside the line"] = mark
    for n, (what, win) in enumerate(WINDOWS.get(code, []), 1):
        res.setdefault("windows", []).append(dict(what=what, box=win, changed_px=int(ch[win[1]:win[3], win[0]:win[2]].sum())))
        for name, P in pics.items():
            short = {"before": "before", "(b')": "bprime", "(b') then (a')": "bprime_then_aprime", "approved enlarged plainly": "plain"}.get(name, "changed")
            cv2.imwrite(os.path.join(h.OUT, "tries", f"{code}_bprime_{n}_{short}_500.png"), cv2.cvtColor(label(zoom(P, win), f"{code} {name}  box {win} at 500 %"), cv2.COLOR_RGB2BGR))
        print(f"{code} crop {n} ({what}) box {win}: changed px in it {res['windows'][-1]['changed_px']}", flush=True)
    if code == "SW127":
        rf = [1765, 6040, 1840, 6140]
        res["right_flank"] = dict(box=rf, changed_px=int(ch[rf[1]:rf[3], rf[0]:rf[2]].sum())); print("SW127 right flank of the V", rf, "changed px:", res["right_flank"]["changed_px"], flush=True)
    p = os.path.join(h.OUT, "ab_bprime.json"); o = json.load(open(p)) if os.path.exists(p) else {}
    o[code] = res; json.dump(o, open(p, "w"), indent=1)




def cmd_levels(code):
    """For a weapon whose 99.9th percentile rises under the put-back at 12: the same rule with the put-back at lower levels
    (a frame pixel may not go over max(level, its old difference)). Dry; writes ../ab_levels.json."""
    D = load(code); old = D["H8"]
    L0, d0 = lock3(old, D)
    full, take = ground_side(D, mode="narrow")
    r = dict(before=dict(lock=L0["whole"], specks=class_a(D, old)), taken_px=int(take.sum()))
    for lim in (12, 6, 4, 3, 2):
        held, back, rounds = hold_limit(D, old, full, d0, limit=lim)
        L, _ = lock3(held, D); sp = class_a(D, held)
        r[str(lim)] = dict(changed_px=int((held != old).any(axis=2).sum()), left_px=int(back.sum()), lock=L["whole"], specks=sp)
        w = L["whole"]
        print(f"{code} put-back at {lim}: changed {r[str(lim)]['changed_px']}, left {r[str(lim)]['left_px']}; specks over 10/30 {r['before']['specks']['over_10']}/{r['before']['specks']['over_30']} -> {sp['over_10']}/{sp['over_30']}; "
              f"lock {L0['whole']['mean']:.4f}/{L0['whole']['p999']:.3f}/{L0['whole']['largest']:.2f}/{L0['whole']['px_over_12']} -> {w['mean']:.4f}/{w['p999']:.3f}/{w['largest']:.2f}/{w['px_over_12']}", flush=True)
        del held, back
    p = os.path.join(h.OUT, "ab_levels.json"); o = json.load(open(p)) if os.path.exists(p) else {}
    o[code] = r; json.dump(o, open(p, "w"), indent=1)


def window_max(sel, size=41):
    """The most pixels of `sel` inside any one window of size x size, and that window."""
    if not sel.any():
        return 0, None
    c = cv2.boxFilter(sel.astype(np.float32), -1, (size, size), normalize=False, borderType=cv2.BORDER_CONSTANT)
    cy, cx = np.unravel_index(int(c.argmax()), c.shape); r = size // 2
    return int(round(float(c[cy, cx]))), [int(cx - r), int(cy - r), int(cx + r + 1), int(cy + r + 1)]


def cmd_counts(code):
    """Edge specks, counted, not mended. Reads only; writes ../ab_counts.json.
    GROUND-SIDE SPECK ("narrow sort"): a pixel of the true outside (ground region at half cover of more than 600 px) with
    mask 0 or 1 of 255 that is more than N levels outside the span exact ground..plain enlargement at that pixel AND more
    than N beyond the approved picture's lowest/highest value within one frame pixel (3 x 3), in any channel. N = 10, 30.
    "any mask value" = the same test on every true-outside pixel under half cover, to give the share by mask value.
    WEAPON SIDE: a pixel at half cover or more within 2.0 px of the half-cover line whose largest channel difference from
    the plain enlargement is over 40 (over 60).
    CLUSTER: counted pixels joined when a 41 x 41 px square around one touches the square around another.
    "plain enlargement" = INTER_LANCZOS4 of the 8-bit approved picture, rounded to 8 bits."""
    D = load(code); old = D["H8"]; m8 = D["m8"]
    D["outside"], D["small_ground_px"], D["outside_regions"], D["small_regions"] = true_outside(m8)
    Hi = old.astype(np.int16)
    beyond = np.maximum((Hi - D["hi"]).max(axis=2), (D["lo"] - Hi).max(axis=2))
    slo = np.minimum(D["U8"], g8); shi = np.maximum(D["U8"], g8)
    outspan = np.maximum((Hi - shi).max(axis=2), (slo.astype(np.int16) - Hi).max(axis=2))
    ew = np.minimum(beyond, outspan) * (D["outside"] & (m8 < 128)); del beyond, outspan
    e = ew * (m8 <= 1)
    s10, s30 = e > 10, e > 30
    paler = Hi.sum(axis=2) > D["U8"].astype(np.int16).sum(axis=2)
    black = (old == 0).all(axis=2) & ~(D["U8"] == 0).all(axis=2)
    c30, n30 = clusters(s30); w30, wb30 = window_max(s30)
    c10, n10 = clusters(s10, n=1)
    for c in c30 + c10:
        x0, y0, x1, y1 = c["box"]
        c["paler_than_plain"] = int((s30 if c in c30 else s10)[y0:y1, x0:x1][paler[y0:y1, x0:x1]].sum())
        c["px_at_0_0_0_that_plain_has_not_within_20_px"] = int(black[max(0, y0 - 20):y1 + 20, max(0, x0 - 20):x1 + 20].sum())
    wide = dict(over_10=int((ew > 10).sum()), over_30=int((ew > 30).sum()))
    for T in (10, 30):
        n = max(1, int((ew > T).sum()))
        wide[f"over_{T}_share_at_mask_0"] = round(float(((ew > T) & (m8 == 0)).sum()) / n, 4)
        wide[f"over_{T}_share_at_mask_1_or_less"] = round(float(((ew > T) & (m8 <= 1)).sum()) / n, 4)
        wide[f"over_{T}_share_at_mask_8_or_less"] = round(float(((ew > T) & (m8 <= 8)).sum()) / n, 4)
    ins = (m8 >= 128).astype(np.uint8)
    band = (ins > 0) & (cv2.distanceTransform(ins, cv2.DIST_L2, 5) - 0.5 <= 2.0)
    diff = np.abs(Hi - D["U8"].astype(np.int16)).max(axis=2)
    b60, b40 = band & (diff > 60), band & (diff > 40)
    c40, n40 = clusters(b40); c60, n60 = clusters(b60); w40, wb40 = window_max(b40)
    mc, _, _ = mask_class(m8, enlarged_alpha(D["alpha8"], (m8.shape[1], m8.shape[0])))
    L0, _ = lock3(old, D)
    r = dict(ground_side_specks=dict(over_10=int(s10.sum()), over_30=int(s30.sum()), over_10_at_mask_0=int((s10 & (m8 == 0)).sum()), over_10_at_mask_1=int((s10 & (m8 == 1)).sum()),
                                     over_10_paler_than_plain=int((s10 & paler).sum()), over_30_paler_than_plain=int((s30 & paler).sum()), largest=int(e.max()),
                                     clusters_over_10=n10, largest_cluster_over_10=c10[0] if c10 else None, clusters_over_30=n30, largest_clusters_over_30=c30,
                                     most_over_30_in_one_41_px_window=w30, that_window=wb30, same_test_at_any_mask_value_under_half_cover=wide),
             weapon_side=dict(band_px=int(band.sum()), over_60=int(b60.sum()), over_40=int(b40.sum()), clusters_over_40=n40, largest_clusters_over_40=c40, clusters_over_60=n60, largest_clusters_over_60=c60,
                              most_over_40_in_one_41_px_window=w40, that_window=wb40),
             px_at_0_0_0_that_plain_has_not=int(black.sum()),
             mask=mc, lock=L0["whole"], true_outside=dict(regions=D["outside_regions"], small_regions_not_outside=D["small_regions"], px_under_half_cover_not_outside=D["small_ground_px"]))
    g = r["ground_side_specks"]
    print(f"{code}: specks over 10/30: {g['over_10']}/{g['over_30']} (largest {g['largest']}; over 10 at mask 0: {g['over_10_at_mask_0']}, at mask 1: {g['over_10_at_mask_1']}; any mask value under half: {wide['over_10']}/{wide['over_30']}, share at mask 8 or less {wide['over_10_share_at_mask_8_or_less']}/{wide['over_30_share_at_mask_8_or_less']}), "
          f"{n30} clusters over 30, most in one 41 px window {w30} at {wb30}; largest clusters: "
          + "; ".join(f"{c['box']} {c['px']}" for c in c30) + f" | weapon side within 2 px: over 60/40: {r['weapon_side']['over_60']}/{r['weapon_side']['over_40']}, {n40} clusters over 40, most in one 41 px window {w40} at {wb40}; largest: "
          + "; ".join(f"{c['box']} {c['px']}" for c in c40) + f" | at 0,0,0 where plain is not: {r['px_at_0_0_0_that_plain_has_not']} | mask slits {mc['slit']['px']} px in {mc['slit']['groups']} groups ({mc['slit']['groups_of_10_px_or_more']} of 10+), ridges {mc['ridge']['px']} px in {mc['ridge']['groups']} ({mc['ridge']['groups_of_10_px_or_more']} of 10+); longest slits: "
          + "; ".join(f"{c['box']} {c['px']}" for c in mc['slit']['largest'][:3]) + "; longest ridges: " + "; ".join(f"{c['box']} {c['px']}" for c in mc['ridge']['largest'][:3]), flush=True)
    p = os.path.join(h.OUT, "ab_counts.json"); o = json.load(open(p)) if os.path.exists(p) else {}
    o[code] = r; json.dump(o, open(p, "w"), indent=1)


if __name__ == "__main__":
    for code in sys.argv[2:]:
        {"try": cmd_try, "count": cmd_count, "table": cmd_table, "bprime": cmd_bprime, "levels": cmd_levels, "counts": cmd_counts}[sys.argv[1]](code)
