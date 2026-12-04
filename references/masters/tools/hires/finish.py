"""The rules that finish a built front after the lock step, as ruled by the lead on December 4, 2026 (about 2:55 AM
Mountain Time). Three rules, kept apart. hires.py build does NOT call them: `dry` runs them on the files in ../CODE/out/ without
writing there, `write` puts rule 1 into the picture in out/ (a build of that weapon must be followed by `write`).
RULING OF THE LEAD AFTER THE DRY RUN: only rule 1 writes a final picture (`write`). Rule 2 is kept here as a recorded
trial and is in no path that writes a file in out/: in its one named box (SW127, the rose-gold tip) it took 3 pixels
and the put-back gave all 3 back, so that place is "named, not mended".

1. HELD SOLVE (named boxes of ../mend.json with "mend": "held solve" only).
   Inside the box, the band along the cut-out line is solved again from the plain enlargement by back-projection,
   held inside the approved picture's own values within one frame pixel:
   - dist = distance from the half-cover line of the outline mask, either side (cv2.distanceTransform, DIST_L2, 5,
     minus 0.5). w_across = clip((3.5 - dist) / 1.5, 0, 1): 1 up to 2.0 px from the line, 0 at 3.5.
     w_box = clip((pixels inside the box border + 1) / 6, 0, 1). w = w_across * w_box; 0 outside the box.
   - P = old * (1 - w) + U * w, U = the plain enlargement (rounded to 8 bits).
   - Ten passes: r = approved - reduce(P); P += w * r enlarged (bilinear); where w > 0, P is held between the
     approved's lowest and highest value within one frame pixel (3 x 3), per channel, no margin; 0..255; a pixel that
     was exact ground under mask 0 is put back to exact ground.
   - Rounded to 8 bits. The masks are not touched.
2. GROUND-SIDE RULE (a recorded trial, not in use; `dry` still runs it on boxes with "mend": "ground-side rule", of
   which mend.json now has none; a rule over every whole picture was tried and not taken).
   Taken: a pixel of the true outside (a ground region at half cover of more than 600 hi-res pixels, joined edge to
   edge) with mask 0 or 1 of 255, that is more than 10 levels outside the span between exact ground and the plain
   enlargement at that pixel AND more than 10 beyond the approved picture's own values within one frame pixel.
   A taken pixel is limited, channel by channel, to that span. Then the put-back: reduce; every frame pixel now over
   max(12, its old difference) gets the old values of the hi-res pixels under it back; repeat until none is left.
   Pixels put back are counted as "left". Masks, everything at half cover or more, and pinholes and slits inside
   the weapon stay byte for byte.
3. MASK STRIP (named boxes with "mend": "masks only"): see mask_mend.py.

"plain enlargement" everywhere = OpenCV INTER_LANCZOS4 (8 x 8 taps, 4 lobes) of the 8-bit approved picture, rounded to 8 bits.

  python3 finish.py write CODE...  the held solve of the last dry run into ../CODE/out/ (picture only), numbers into ../finish_written.json
  python3 finish.py dry CODE...   numbers into ../finish_dry.json, pictures into ../CODE/work/dry/, crops at 500 % into ../tries/
"""
import sys, os, json, glob
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hires as h, noblend as nb, ab

g8 = h.G.astype(np.uint8)
PASSES = 10
MARGIN_F = 40            # frame pixels of margin round the box for the crop that is solved


def named(code, kind):
    if not os.path.exists(h.MEND_P):
        return []
    return [j for j in json.load(open(h.MEND_P)).get(code, []) if j.get("mend") == kind]


def held_solve(P8, U8, m8, A8, bx, passes=PASSES):
    """Rule 1 for one box (hi-res px of the arrays given). Returns (new picture, weight map of the crop, crop origin). P8 is not changed."""
    FH, FW = A8.shape[:2]
    fx0 = max(0, (int(bx[0] / h.K) - MARGIN_F) // 3 * 3); fy0 = max(0, (int(bx[1] / h.K) - MARGIN_F) // 3 * 3)
    fx1 = min(FW, -(-(int(bx[2] / h.K) + MARGIN_F) // 3) * 3); fy1 = min(FH, -(-(int(bx[3] / h.K) + MARGIN_F) // 3) * 3)
    hx0, hy0, hx1, hy1 = fx0 * 5 // 3, fy0 * 5 // 3, fx1 * 5 // 3, fy1 * 5 // 3
    a8 = A8[fy0:fy1, fx0:fx1]; A = a8.astype(np.float32)
    P0 = P8[hy0:hy1, hx0:hx1]; m = m8[hy0:hy1, hx0:hx1]; U = U8[hy0:hy1, hx0:hx1].astype(np.float32)
    fs = (A.shape[1], A.shape[0]); hs = (P0.shape[1], P0.shape[0])
    lo, hi = nb.local_range(a8, hs); lo = lo.astype(np.float32); hi = hi.astype(np.float32)
    ins = m >= 128
    dist = np.where(ins, cv2.distanceTransform(ins.astype(np.uint8), cv2.DIST_L2, 5), cv2.distanceTransform((~ins).astype(np.uint8), cv2.DIST_L2, 5)) - 0.5
    w_across = np.clip((3.5 - dist) / 1.5, 0, 1).astype(np.float32)
    yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]]
    edge_in = np.minimum.reduce([xx - (bx[0] - hx0), (bx[2] - hx0 - 1) - xx, yy - (bx[1] - hy0), (bx[3] - hy0 - 1) - yy]).astype(np.float32)
    w = (w_across * np.clip((edge_in + 1) / 6.0, 0, 1)).astype(np.float32)
    ground = (P0 == g8).all(axis=2) & (m == 0)
    P = P0.astype(np.float32) * (1 - w[..., None]) + U * w[..., None]
    sel = w > 0
    for _ in range(passes):
        r = A - h.down(P, fs)
        P += w[..., None] * cv2.resize(r, hs, interpolation=cv2.INTER_LINEAR)
        Pc = np.clip(P, lo, hi)
        P[sel] = Pc[sel]
        np.clip(P, 0, 255, out=P); P[ground] = h.G
    new8 = np.clip(P + 0.5, 0, 255).astype(np.uint8); new8[ground] = g8
    new8[~sel] = P0[~sel]                                                  # byte for byte where the weight is 0
    out = P8.copy(); out[hy0:hy1, hx0:hx1] = new8
    return out, w, (hx0, hy0)


def box_facts(P8, U8, m8, lo, hi, bx):
    """What the lead counts inside a named box."""
    x0, y0, x1, y1 = bx; s = np.s_[y0:y1, x0:x1]
    q = P8[s].astype(np.int16); m = m8[s]; ins = m >= 128
    ex = np.maximum((q - hi[s]).max(axis=2), (lo[s] - q).max(axis=2))
    full_ins = (m8 >= 128).astype(np.uint8)
    d_in = (cv2.distanceTransform(full_ins[max(0, y0 - 8):y1 + 8, max(0, x0 - 8):x1 + 8], cv2.DIST_L2, 5) - 0.5)[y0 - max(0, y0 - 8):, x0 - max(0, x0 - 8):][:y1 - y0, :x1 - x0]
    du = np.abs(q - U8[s].astype(np.int16)).max(axis=2); ws = ins & (d_in <= 2.0)
    off = np.abs(q - g8.astype(np.int16)).max(axis=2)
    return dict(ground_side_beyond_approved_local_range_over_10=int((~ins & (ex > 10)).sum()), ground_side_beyond_approved_local_range_over_30=int((~ins & (ex > 30)).sum()),
                mask_0_or_1_beyond_range_and_off_ground_over_10=int(((m <= 1) & (ex > 10) & (off > 10)).sum()), mask_0_or_1_beyond_range_and_off_ground_over_30=int(((m <= 1) & (ex > 30) & (off > 30)).sum()),
                weapon_side_within_2_px_from_plain_over_40=int((ws & (du > 40)).sum()), weapon_side_within_2_px_from_plain_over_25=int((ws & (du > 25)).sum()),
                px_at_0_0_0=int((q.max(axis=2) == 0).sum()))


def ground_rule(D, P8, d0=None, boxes=None):
    """Rule 2 on picture P8 (D from ab.load, or the same keys), inside the given boxes only. Returns (new picture, facts)."""
    D2 = dict(D); D2["H8"] = P8
    if d0 is None:
        d0 = ab.dmap(P8, D).max(axis=2)
    full, take = ab.ground_side(D2, mode="narrow")
    D["outside"] = D2["outside"]
    if boxes is not None:
        take &= ab.hires_boxes(D, boxes)
        full[~take] = P8[~take]
    held, back, rounds = ab.hold_limit(D2, P8, full, d0)
    ch = (held != P8).any(axis=2); m8 = D["m8"]
    bx, nbx = ab.clusters(ch, n=8, reach=81)
    facts = dict(taken_px=int(take.sum()), changed_px=int(ch.sum()), left_px=int(back.sum()), rounds=rounds,
                 largest_change=int(np.abs(held.astype(np.int16) - P8.astype(np.int16)).max()) if ch.any() else 0,
                 set_to_exact_ground_px=int((ch & (held == g8).all(axis=2)).sum()),
                 changed_at_half_cover_or_more_px=int((ch & (m8 >= 128)).sum()), changed_in_pinholes_and_slits_px=int((ch & (m8 < 128) & ~D2["outside"]).sum()),
                 changed_where_mask_0_px=int((ch & (m8 == 0)).sum()), mask_0_but_not_ground_px=int(((m8 == 0) & (held != g8).any(axis=2)).sum()),
                 outside_regions=D2["outside_regions"], small_regions_not_outside=D2["small_regions"], px_under_half_cover_not_outside=D2["small_ground_px"],
                 places=nbx, largest_places=bx)
    slo = np.minimum(D["U8"], g8).astype(np.int16); shi = np.maximum(D["U8"], g8).astype(np.int16); n = held.astype(np.int16); o = P8.astype(np.int16)
    okspan = ((n >= np.minimum(slo, o)) & (n <= np.maximum(shi, o))).all(axis=2)
    facts["changed_px_ending_outside_the_span"] = int((ch & ~((n >= slo) & (n <= shi)).all(axis=2)).sum())
    return held, facts


def cmd_dry(code):
    D = ab.load(code); old = D["H8"]
    jobs = named(code, "held solve"); boxes = [j["box"] for j in jobs]
    fbox = ab.frame_boxes(D, boxes) if boxes else None; inbox = ab.hires_boxes(D, boxes)
    L0, d0 = ab.lock3(old, D, fbox)
    A8 = np.clip(D["A"], 0, 255).astype(np.uint8)
    res = dict(boxes=boxes, lock_before=L0, specks_before=ab.class_a(D, old), places=[])
    P = old
    for j in jobs:
        b0 = box_facts(P, D["U8"], D["m8"], D["lo"], D["hi"], j["box"])
        new, w, off = held_solve(P, D["U8"], D["m8"], A8, j["box"])
        ch = (new != P).any(axis=2); x0, y0, x1, y1 = j["box"]
        fb = ab.frame_boxes(D, [j["box"]])
        res["places"].append(dict(box=j["box"], band_px=int((w > 0).sum()), changed_px=int(ch.sum()), changed_outside_box_px=int(ch.sum() - ch[y0:y1, x0:x1].sum()),
                                  changed_weapon_side_px=int((ch & (D["m8"] >= 128)).sum()), changed_ground_side_px=int((ch & (D["m8"] < 128)).sum()),
                                  largest_change=int(np.abs(new.astype(np.int16) - P.astype(np.int16)).max()),
                                  before=b0, after=box_facts(new, D["U8"], D["m8"], D["lo"], D["hi"], j["box"]),
                                  lock_inside_before=ab.numbers(ab.dmap(P, D), D["wpn"] & fb), lock_inside_after=ab.numbers(ab.dmap(new, D), D["wpn"] & fb)))
        P = new
    solved = P
    L1, d1 = ab.lock3(solved, D, fbox)
    res.update(lock_after_held_solve=L1, held_solve_changed_px=int((solved != old).any(axis=2).sum()), held_solve_changed_outside_boxes_px=int(((solved != old).any(axis=2) & ~inbox).sum()),
               mask_0_but_not_ground_after_held_solve_px=int(((D["m8"] == 0) & (solved != g8).any(axis=2)).sum()))
    gboxes = [j["box"] for j in named(code, "ground-side rule")]
    final, gf = ground_rule(D, solved, d1, gboxes) if gboxes else (solved, dict(taken_px=0, changed_px=0, left_px=0, rounds=0, changed_at_half_cover_or_more_px=0, changed_in_pinholes_and_slits_px=0,
                                                                                 changed_where_mask_0_px=0, changed_px_ending_outside_the_span=0, mask_0_but_not_ground_px=int(((D["m8"] == 0) & (solved != g8).any(axis=2)).sum())))
    allb = ab.hires_boxes(D, boxes + gboxes)
    res["changed_outside_all_named_boxes_px"] = int(((final != old).any(axis=2) & ~allb).sum())
    L2, d2 = ab.lock3(final, D, fbox)
    gch = (final != solved).any(axis=2)
    gf["changed_inside_named_boxes_px"] = int((gch & inbox).sum())
    res.update(ground_rule=gf, lock_after_both=L2, specks_after_held_solve=ab.class_a(D, solved), specks_after_both=ab.class_a(D, final),
               changed_px_total=int((final != old).any(axis=2).sum()))
    for j in named(code, "ground-side rule"):
        x0, y0, x1, y1 = j["box"]
        res.setdefault("ground_rule_places", []).append(dict(box=j["box"], changed_by_ground_rule_px=int(gch[y0:y1, x0:x1].sum()),
                                                            before=box_facts(old, D["U8"], D["m8"], D["lo"], D["hi"], j["box"]), after=box_facts(final, D["U8"], D["m8"], D["lo"], D["hi"], j["box"])))
    for nm, L in (("before", L0), ("after the held solve", L1), ("after the held solve and the ground-side rule", L2)):
        t = f"{code} {nm}: whole mean {L['whole']['mean']:.4f}, 99.9th {L['whole']['p999']:.3f}, largest {L['whole']['largest']:.2f}, over 12: {L['whole']['px_over_12']} px"
        if boxes:
            t += f" | outside the boxes largest {L['outside_boxes']['largest']:.2f}, over 12: {L['outside_boxes']['px_over_12']} | inside mean {L['inside_boxes']['mean']:.4f}, largest {L['inside_boxes']['largest']:.2f}, over 12: {L['inside_boxes']['px_over_12']}"
        print(t, flush=True)
    for p_ in res["places"]:
        b, a = p_["before"], p_["after"]
        print(f"{code} held solve {p_['box']}: band {p_['band_px']} px, changed {p_['changed_px']} ({p_['changed_weapon_side_px']} weapon side, {p_['changed_ground_side_px']} ground side; outside the box {p_['changed_outside_box_px']}), largest change {p_['largest_change']}; "
              f"ground side beyond range over 10/30: {b['ground_side_beyond_approved_local_range_over_10']}/{b['ground_side_beyond_approved_local_range_over_30']} -> {a['ground_side_beyond_approved_local_range_over_10']}/{a['ground_side_beyond_approved_local_range_over_30']}; "
              f"weapon side over 40: {b['weapon_side_within_2_px_from_plain_over_40']} -> {a['weapon_side_within_2_px_from_plain_over_40']}; at 0: {b['px_at_0_0_0']} -> {a['px_at_0_0_0']}", flush=True)
    print(f"{code} ground-side rule: taken {gf['taken_px']}, changed {gf['changed_px']} ({gf['changed_inside_named_boxes_px']} inside the named boxes), left {gf['left_px']}, {gf['rounds']} rounds; half cover or more {gf['changed_at_half_cover_or_more_px']}, pinholes and slits {gf['changed_in_pinholes_and_slits_px']}, "
          f"mask 0 {gf['changed_where_mask_0_px']}, ending outside the span {gf['changed_px_ending_outside_the_span']}; mask 0 but not ground {gf['mask_0_but_not_ground_px']}; specks over 10/30: {res['specks_before']} -> {res['specks_after_held_solve']} -> {res['specks_after_both']}", flush=True)
    print(f"{code}: pixels differing from the picture before, outside all named boxes: {res['changed_outside_all_named_boxes_px']}", flush=True)
    for n_ in res.get("ground_rule_places", []):
        print(f"{code} ground-side rule box {n_['box']}: ground rule changed {n_['changed_by_ground_rule_px']} px; mask 0 or 1 beyond range over 10/30: {n_['before']['mask_0_or_1_beyond_range_and_off_ground_over_10']}/{n_['before']['mask_0_or_1_beyond_range_and_off_ground_over_30']} -> {n_['after']['mask_0_or_1_beyond_range_and_off_ground_over_10']}/{n_['after']['mask_0_or_1_beyond_range_and_off_ground_over_30']}", flush=True)
    stage = os.path.join(h.OUT, code, "work", "dry"); os.makedirs(stage, exist_ok=True)
    pic = nb.files(code)[0]
    h.wr(os.path.join(stage, os.path.basename(pic)), final)
    h.wr(os.path.join(stage, "after the held solve only - " + os.path.basename(pic)), solved)
    res["staged"] = stage
    pics = {"before": old, "held": solved, "held_then_ground": final, "plain": D["U8"]}
    mark = np.full_like(old, 255); mark[D["m8"] >= 128] = 205; c1 = (solved != old).any(axis=2); mark[c1] = (200, 30, 30); mark[c1 & (D["m8"] >= 128)] = (120, 20, 20); mark[gch] = (30, 60, 220)
    pics["changed"] = mark
    names = dict(before="before", held="after the held solve", held_then_ground="after the held solve and the ground-side rule", plain="approved enlarged plainly",
                 changed="changed: held solve red (dark red inside the line), ground rule blue")
    for n, (what, win) in enumerate(ab.WINDOWS.get(code, []), 1):
        for k, P_ in pics.items():
            cv2.imwrite(os.path.join(h.OUT, "tries", f"{code}_dry_{n}_{k}_500.png"), cv2.cvtColor(ab.label(ab.zoom(P_, win), f"{code} {names[k]}  box {win} at 500 %"), cv2.COLOR_RGB2BGR))
        print(f"{code} crops {n} ({what}) box {win}: tries/{code}_dry_{n}_*_500.png", flush=True)
    if code == "SW127":
        rf = [1765, 6040, 1840, 6140]; res["right_flank_changed_px"] = int((final != old).any(axis=2)[rf[1]:rf[3], rf[0]:rf[2]].sum())
    p = os.path.join(h.OUT, "finish_dry.json"); o = json.load(open(p)) if os.path.exists(p) else {}
    o[code] = res; json.dump(o, open(p, "w"), indent=1)


def sha(p):
    import hashlib
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def cmd_write(code):
    """Puts the held solve of the last dry run into ../CODE/out/: the picture only. The ground-side rule is not in this
    path. Checked before the write: the picture in out/ is the one the dry run started from; the staged picture differs
    from it only inside the held-solve boxes, by the pixel count the dry run printed. Masks and all other files stay."""
    jobs = named(code, "held solve")
    if not jobs:
        raise SystemExit(code + ": no held-solve box in mend.json; nothing is written")
    pic, msk, cls = nb.files(code)
    staged = os.path.join(h.OUT, code, "work", "dry", "after the held solve only - " + os.path.basename(pic))
    dry = json.load(open(os.path.join(h.OUT, "finish_dry.json")))[code]
    keep = os.path.join(h.OUT, code, "work", "before_mend"); os.makedirs(keep, exist_ok=True)
    kp = os.path.join(keep, os.path.basename(pic))
    if not os.path.exists(kp):
        import shutil; shutil.copy2(pic, kp)
    old = h.rd(pic); new = h.rd(staged); m8 = cv2.imread(msk, cv2.IMREAD_GRAYSCALE)
    if sha(pic) != sha(kp):
        raise SystemExit(code + ": the picture in out/ is not the picture kept in work/before_mend/; nothing is written")
    ch = (new != old).any(axis=2); inb = ab.hires_boxes(dict(m8=m8), [j["box"] for j in jobs])
    out_px = int((ch & ~inb).sum()); n = int(ch.sum()); m0 = int(((m8 == 0) & (new != g8).any(axis=2)).sum())
    if out_px or n != dry["held_solve_changed_px"] or m0:
        raise SystemExit(f"{code}: staged picture is not the dry run's ({n} px changed, {out_px} outside the boxes, {m0} at mask 0 not ground); nothing is written")
    sm, sc = sha(msk), sha(cls)
    import shutil; shutil.copyfile(staged, pic)
    back = h.rd(pic)
    assert (back == new).all() and sha(msk) == sm and sha(cls) == sc
    r = dict(picture=pic, sha256=sha(pic), sha256_before=sha(kp), changed_px=n, changed_outside_boxes_px=out_px, mask_0_but_not_ground_px=m0,
             outline_mask_sha256=sm, closed_mask_sha256=sc, boxes=[j["box"] for j in jobs])
    print(code, json.dumps(r), flush=True)
    p = os.path.join(h.OUT, "finish_written.json"); o = json.load(open(p)) if os.path.exists(p) else {}
    o[code] = r; json.dump(o, open(p, "w"), indent=1)


if __name__ == "__main__":
    for code in sys.argv[2:]:
        {"dry": cmd_dry, "write": cmd_write}[sys.argv[1]](code)
