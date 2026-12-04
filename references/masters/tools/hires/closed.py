"""The outline mask "closed for tracing", made from the plain hi-res outline mask and from nothing else.

    closed, facts = closed_from_plain(plain_u8)            # gap=2, value=255, guard='cuts'
    closed, facts = closed_from_plain(plain_u8, ground=g)  # g: bool, True where the picture is exactly the ground colour

THE RULE (lead, Dec 4 2026), which closed_from_plain() keeps and asserts and count() tests from the two arrays alone:
 1. closed = the plain mask, byte for byte, except at the pixels the closing adds; those are raised to 255. Nothing is lowered, so
    closed >= plain at every pixel.
    The closing works on the plain mask at half cover (128 or more): a pixel under half cover is added when no square of 3 x 3 pixels
    that are all under half cover covers it (gap 2: it lies in a gap, pinhole or nick at most 2 px wide). Outside the frame counts as
    under half cover.
 2. Holes are counted BY SIDES: a hole is a group of pixels under half cover, joined by their sides (4-connected), that does not touch
    the frame's border. Pieces of the mask are counted BY SIDES OR CORNERS (8-connected).
    The depth of a pixel under half cover is the exact distance from its centre to the centre of the nearest pixel at half cover (a
    pixel touching the mask by a side has 1.0). A hole of the plain mask whose deepest pixel is deeper than 2.0 is a REAL OPENING;
    every other hole is a SLIT, whatever its area.
 3. Every real opening is still ONE hole in the closed mask, and that hole holds every pixel of the opening that was not raised.
    Where the closing would part a piece from a real opening, the BRIDGE that does the parting is put back to its plain values:
    a bridge is a group of added pixels, joined by their sides (4-connected), that touches by a side two or more of the groups of
    pixels (by sides) into which the closing leaves that real opening. The whole such group is put back, nothing else; this is done
    again until every real opening is one hole (a put-back bridge can show that a neighbouring group is a bridge too). The rest of a
    real opening's rim is raised as everywhere else.
 4. No pixel deeper than 2.0 inside a real opening is raised (none can be with gap 2: no added pixel is farther than one diagonal
    step, 1.42 px, from the plain mask's half-cover region; it is counted and asserted all the same).
 5. Slits may close, shrink or break up. Open ground may become a new hole where the mouth of a bay, up to 2 px wide, is shut.

What the facts SAY and do not hide: the slits over 200 px that were shut or fell to 200 px or under; the thin real openings (deepest
pixel over 2.0 but not over 3.0) that the rule keeps open - whether the weapon is solid there is for the eye, the function cannot know;
the new holes, each one deeper than 2.0 with its box; the pieces left and how many are 6 px or under and under 200 px; the raised
pixels in clumps wider than 2 px; the raised pixels on exact ground.

All counts in `facts` are made by count(plain, closed), which reads the two arrays only and does not know how `closed` was made; the
command line runs it a second time on the PNG it wrote, read back from disk.

Command line (writes ONLY into mw/hires/second/closedcheck/<CODE>/):
    python3 closed.py CODE [CODE ...] [--gap 2] [--value 255] [--guard cuts|whole|none]
    python3 closed.py all
numpy and cv2 only. No file is read inside closed_from_plain() or count().   trickster_b_worker, Dec 4 2026."""
import numpy as np, cv2

LEVEL = 128        # half cover
DEEP = 2.0         # a hole whose deepest pixel lies more than this from the mask is a REAL OPENING; otherwise it is a slit, whatever its area
BIG = 200          # slits over this many pixels are listed one by one; pieces under this many pixels are counted
THIN = 3.0         # a real opening whose deepest pixel is not deeper than this is listed as a thin hole kept by the rule


def closing_adds(half, gap=2):
    """bool array: the pixels a closing of `half` (bool, True = at half cover or more) adds when gaps up to `gap` px wide are shut.
    A ground pixel is added when no (gap+1) x (gap+1) square of ground covers it. Outside the frame counts as ground."""
    k = int(gap) + 1
    g = np.pad((~half).astype(np.uint8), k, constant_values=1)
    ker = np.ones((k, k), np.uint8)
    fits = cv2.erode(g, ker, anchor=(0, 0), borderType=cv2.BORDER_CONSTANT, borderValue=1)              # 1 where the square with this top-left corner is all ground
    cov = cv2.dilate(fits, ker, anchor=(k - 1, k - 1), borderType=cv2.BORDER_CONSTANT, borderValue=0)   # 1 where some such square covers the pixel
    return ((g == 1) & (cov == 0))[k:-k, k:-k]


def _groups(binary_u8, conn):
    n, lab, st, _ = cv2.connectedComponentsWithStats(binary_u8, connectivity=conn)
    return n, lab, st


def _box(st, i):
    return [int(st[i, 0]), int(st[i, 1]), int(st[i, 0] + st[i, 2]), int(st[i, 1] + st[i, 3])]


def _holes(half):
    """the holes of a mask at half cover. Ground groups are 4-connected (the mask's pieces 8-connected); a hole is a ground group that does
    not touch the frame's border. Depth of a ground pixel = exact distance from its centre to the centre of the nearest pixel at half cover
    (a ground pixel touching the mask has 1.0). Returns n, labels, stats, is_hole, area, deepest (per group), depth (per pixel)."""
    g = (~half).astype(np.uint8); H, W = g.shape
    n, lab, st = _groups(g, 4)
    x0, y0, w, h, area = (st[:, i] for i in (cv2.CC_STAT_LEFT, cv2.CC_STAT_TOP, cv2.CC_STAT_WIDTH, cv2.CC_STAT_HEIGHT, cv2.CC_STAT_AREA))
    hole = (x0 > 0) & (y0 > 0) & (x0 + w < W) & (y0 + h < H)
    hole[0] = False                                   # label 0 is the mask itself
    depth = cv2.distanceTransform(g, cv2.DIST_L2, cv2.DIST_MASK_PRECISE)
    deepest = np.zeros(n, np.float32); hm = hole[lab]
    np.maximum.at(deepest, lab[hm], depth[hm])
    return n, lab, st, hole, area, deepest, depth


def _wide(raised):
    """(pixels, widest): the raised pixels that lie in a clump wider than 2 px, and the widest clump width found.
    Measured at every raised pixel whose four side neighbours are raised too; the width there is the least of the unbroken runs of
    raised pixels through it along the row, along the column, and along each diagonal (a diagonal step counts 1.4142)."""
    r = np.pad(raised, 1); plus = r[1:-1, 1:-1] & r[:-2, 1:-1] & r[2:, 1:-1] & r[1:-1, :-2] & r[1:-1, 2:]
    n, widest = 0, 0.0
    for y, x in zip(*np.nonzero(plus)):
        w = 1e9
        for dy, dx, step in ((0, 1, 1.0), (1, 0, 1.0), (1, 1, 1.4142), (1, -1, 1.4142)):
            k = 1
            for sg in (1, -1):
                yy, xx = y + 1 + sg * dy, x + 1 + sg * dx
                while r[yy, xx]: k += 1; yy += sg * dy; xx += sg * dx
            w = min(w, k * step)
        n += w > 2.0; widest = max(widest, w)
    return int(n), round(float(widest), 2)


def count(plain_u8, closed_u8, ground=None):
    """every count of the closed mask against the plain one, from the two arrays alone (uint8, same shape).
    ground: optional bool array, True where the picture is exactly the ground colour."""
    assert plain_u8.dtype == np.uint8 and closed_u8.dtype == np.uint8 and plain_u8.shape == closed_u8.shape and plain_u8.ndim == 2
    H, W = plain_u8.shape
    raised = closed_u8 > plain_u8
    b0, b1 = plain_u8 >= LEVEL, closed_u8 >= LEVEL
    f = dict(size=[W, H], level=LEVEL, deep_px=DEEP,
             px_lower_than_plain=int((closed_u8 < plain_u8).sum()),
             px_raised=int(raised.sum()),
             raised_values=sorted(int(v) for v in np.unique(closed_u8[raised])) if raised.any() else [],
             raised_px_that_were_at_half_cover_already=int((raised & b0).sum()),
             raised_px_where_plain_was_0=int((raised & (plain_u8 == 0)).sum()),
             px_added_at_half_cover=int((b1 & ~b0).sum()), px_removed_at_half_cover=int((b0 & ~b1).sum()))
    f['nothing_removed'] = f['px_lower_than_plain'] == 0 and f['px_removed_at_half_cover'] == 0
    # places: connected groups of raised pixels (8-connected), the five largest
    n, lab, st = _groups(raised.astype(np.uint8), 8)
    order = np.argsort(-st[1:, cv2.CC_STAT_AREA], kind='stable')[:5] + 1 if n > 1 else []
    f['places_raised'] = n - 1
    f['largest_places'] = [dict(box=_box(st, i), px=int(st[i, 4])) for i in order]
    f['raised_px_in_clumps_wider_than_2'], f['raised_clump_widest_px'] = _wide(raised)
    del lab
    # holes at half cover, before and after, in two classes: real openings (deepest pixel more than DEEP from the mask) and slits
    nB, labB, stB, holeB, areaB, deepB, depth = _holes(b0)
    nA, labA, stA, holeA, areaA, deepA, _ = _holes(b1)
    f['farthest_raised_from_plain_half_cover_px'] = round(float(depth[raised].max()), 2) if raised.any() else 0.0
    realB = holeB & (deepB > DEEP + 1e-4); slitB = holeB & ~realB
    left = np.bincount(labB[~b1], minlength=nB)                                # per old ground group: pixels still ground after
    parent = np.zeros(nA, np.int64); parent[labA.ravel()] = labB.ravel()       # the old ground group each new ground group lies in
    kids = np.bincount(parent[1:], minlength=nB)                               # per old ground group: how many groups it is after (label 0 = mask left out)
    deepm = (depth > DEEP + 1e-4) & realB[labB]                                # the deep pixels of the real openings
    has_deep = np.zeros(nA, bool); has_deep[labA[deepm & ~b1]] = True; has_deep[0] = False
    deep_kids = np.bincount(parent[has_deep], minlength=nB)                    # per old group: how many of its groups after hold deep pixels
    lost = realB & (deep_kids == 0); split = realB & (deep_kids > 1); crumbs = realB & (kids > deep_kids) & (deep_kids >= 1)
    share = left[realB] / np.maximum(1, areaB[realB])
    h = dict(before=int(holeB.sum()), after=int(holeA.sum()),
             real_openings_before=int(realB.sum()), real_openings_after=int((holeA & has_deep).sum()),
             real_openings_lost=int(lost.sum()), real_openings_split=int(split.sum()), real_openings_with_a_piece_cut_off_the_rim=int(crumbs.sum()),
             real_openings_deep_px_raised=int((deepm & raised).sum()),
             real_openings_px_before=int(areaB[realB].sum()), real_openings_px_after=int(left[realB].sum()),
             real_openings_not_touched=int((realB & (left == areaB)).sum()), real_openings_smallest_share_kept=round(float(share.min()), 4) if share.size else None)
    thin = np.nonzero(realB & (deepB <= THIN + 1e-4))[0]
    h['thin_holes_kept_by_the_rule'] = [dict(box=_box(stB, i), px_before=int(areaB[i]), px_after=int(left[i]), deepest_px=round(float(deepB[i]), 2), holes_after=int(kids[i])) for i in thin]
    f['real_openings_rule_holds'] = h['real_openings_lost'] == 0 and h['real_openings_split'] == 0 and h['real_openings_with_a_piece_cut_off_the_rim'] == 0 and h['real_openings_deep_px_raised'] == 0 and h['real_openings_after'] == h['real_openings_before']
    shut = slitB & (left == 0); part = slitB & (left > 0) & (left < areaB); small = slitB & (areaB <= BIG); bigs = slitB & (areaB > BIG)
    h.update(slits_before=int(slitB.sum()), slits_after=int((holeA & slitB[parent]).sum()),
             slits_shut=int(shut.sum()), slits_shut_in_part=int(part.sum()), slits_not_touched=int((slitB & (left == areaB)).sum()),
             slits_over_200_before=int(bigs.sum()), slits_over_200_shut_or_now_200_or_under=int((bigs & (left <= BIG)).sum()),
             slits_over_200_list=[dict(box=_box(stB, i), px_before=int(areaB[i]), px_left=int(left[i]), deepest_px=round(float(deepB[i]), 2),
                                       state='shut' if left[i] == 0 else ('now 200 px or under' if left[i] <= BIG else ('shut in part, still over 200 px' if left[i] < areaB[i] else 'not touched')))
                                  for i in np.nonzero(bigs)[0]],
             small_slits_before=int(small.sum()), small_slits_shut=int((small & shut).sum()), small_slits_shut_px=int(areaB[small & shut].sum()),
             small_slits_shut_in_part=int((small & part).sum()), small_slits_shut_in_part_px_raised=int((areaB - left)[small & part].sum()),
             small_slits_not_touched=int((small & (left == areaB)).sum()),
             pinholes_6_or_under_before=int((holeB & (areaB <= 6)).sum()), pinholes_6_or_under_after=int((holeA & (areaA <= 6)).sum()))
    newh = holeA & ~holeB[parent]                                              # new holes that were open ground before: a bay whose mouth was shut
    newi = np.nonzero(newh)[0]; newi = newi[np.argsort(-areaA[newi], kind='stable')]
    h.update(new_from_bays_whose_mouth_was_shut=int(newh.sum()), new_px_in_sum=int(areaA[newh].sum()), new_largest_px=int(areaA[newi[0]]) if newi.size else 0, new_deeper_than_2=int((newh & (deepA > DEEP + 1e-4)).sum()),
             new_deeper_than_2_list=[dict(box=_box(stA, i), px=int(areaA[i]), deepest_px=round(float(deepA[i]), 2)) for i in newi if deepA[i] > DEEP + 1e-4],
             new_five_largest=[dict(box=_box(stA, i), px=int(areaA[i]), deepest_px=round(float(deepA[i]), 2)) for i in newi[:5]])
    bad = np.nonzero(lost | split | crumbs)[0]
    h['real_openings_breaking_the_rule'] = [dict(box=_box(stB, i), px_before=int(areaB[i]), px_left=int(left[i]), deepest_px=round(float(deepB[i]), 2), holes_after=int(kids[i]), holes_after_with_deep_px=int(deep_kids[i])) for i in bad]
    f['holes'] = h
    del labB, labA, depth, deepm
    # pieces at half cover (8-connected), before and after
    p0, l0, s0 = _groups(b0.astype(np.uint8), 8); p1, l1, s1 = _groups(b1.astype(np.uint8), 8)
    f['pieces'] = dict(before=p0 - 1, after=p1 - 1, joined=p0 - p1,
                       specks_6_or_under_before=int((s0[1:, 4] <= 6).sum()), specks_6_or_under_after=int((s1[1:, 4] <= 6).sum()),
                       under_200_px_before=int((s0[1:, 4] < BIG).sum()), under_200_px_after=int((s1[1:, 4] < BIG).sum()),
                       largest_px_before=int(s0[1:, 4].max()) if p0 > 1 else 0, largest_px_after=int(s1[1:, 4].max()) if p1 > 1 else 0)
    # the picture's rule "mask 0 means exact ground" is a rule of the plain mask; for the closed one, count
    if ground is not None:
        assert ground.shape == plain_u8.shape
        f['raised_px_on_exact_ground'] = int((raised & ground).sum())
        f['closed_0_but_not_ground_px'] = int(((closed_u8 == 0) & ~ground).sum())
        f['plain_0_but_not_ground_px'] = int(((plain_u8 == 0) & ~ground).sum())
    else:
        f['raised_px_on_exact_ground'] = None
    return f


def closed_from_plain(plain_u8, gap=2, value=255, ground=None, guard='cuts'):
    """(closed_u8, facts): the plain mask with the pixels a `gap`-px closing at half cover adds raised to `value`; nothing else changed.
    The rule is in the module's docstring. Guards for the real openings:
      1. a raised pixel deeper than DEEP inside a real opening is put back (none can be with gap 2; counted in deep_px_put_back);
      2. guard='cuts'  : (the rule) a bridge - a group of added pixels joined by sides that touches by a side two or more of the groups
                         into which the closing leaves a real opening - is put back whole, again and again until every real opening is
                         one hole; the rest of the opening's rim is closed as everywhere else;
         guard='whole' : a real opening the closing would leave as more than one hole is left exactly as in the plain mask;
         guard='none'  : no second guard (the facts then say which real openings break the rule; nothing is asserted).
    The guarded openings are listed in facts['real_openings_guarded_list'], the bridges counted in facts['bridges_put_back'].
    plain_u8: the hi-res outline mask as it is written to the file (uint8, 2-D). ground: see count()."""
    assert plain_u8.dtype == np.uint8 and plain_u8.ndim == 2 and LEVEL <= value <= 255 and guard in ('cuts', 'whole', 'none')
    b0 = plain_u8 >= LEVEL
    adds = closing_adds(b0, gap); first = int(adds.sum())
    nB, labB, stB, holeB, areaB, deepB, depth = _holes(b0)
    realB = holeB & (deepB > DEEP + 1e-4)
    deep_raised = adds & (depth > DEEP + 1e-4) & realB[labB]; n_deep = int(deep_raised.sum()); adds &= ~deep_raised      # guard 1
    adds1 = adds.copy()
    del depth, deep_raised
    def pieces_after():
        nA, labA, _ = _groups((~(b0 | adds)).astype(np.uint8), 4)
        parent = np.zeros(nA, np.int64); parent[labA.ravel()] = labB.ravel()
        return labA, np.bincount(parent[1:], minlength=nB)                      # per old ground group: how many groups it is now
    labA, kids = pieces_after(); kids0 = kids.copy(); would = np.bincount(labB[adds], minlength=nB)
    cut = np.nonzero(realB & (kids != 1))[0]; rounds = 0                          # guard 2
    if cut.size and guard == 'whole':
        keep = np.zeros(nB, bool); keep[cut] = True; adds &= ~keep[labB]
    elif cut.size and guard == 'cuts':
        while True:
            fix = np.zeros(nB, bool); fix[np.nonzero(realB & (kids != 1))[0]] = True
            if not fix.any(): break
            rounds += 1; assert rounds <= 20
            nR, labR, _ = _groups(adds.astype(np.uint8), 4)                      # places of raised pixels, 4-connected
            ys, xs = np.nonzero(adds & fix[labB]); r = labR[ys, xs]; pa = np.pad(labA, 1)
            pairs = np.concatenate([np.stack([r, pa[ys + 1 + dy, xs + 1 + dx]], 1) for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1))])
            pairs = np.unique(pairs[pairs[:, 1] > 0], axis=0)                    # (place, a ground piece it touches)
            cutting = np.nonzero(np.bincount(pairs[:, 0], minlength=nR) > 1)[0]  # places that touch two or more pieces of one opening
            assert cutting.size, 'a real opening is in pieces but no place of raised pixels lies between them'
            bad = np.zeros(nR, bool); bad[cutting] = True; adds &= ~(bad[labR] & fix[labB])
            labA, kids = pieces_after()
    back = would - np.bincount(labB[adds], minlength=nB)
    guarded = [dict(box=_box(stB, i), px=int(areaB[i]), deepest_px=round(float(deepB[i]), 2), holes_it_would_have_become=int(kids0[i]), px_put_back=int(back[i])) for i in cut] if guard != 'none' else []
    nP, _, stP = _groups((adds1 & ~adds).astype(np.uint8), 4)                    # what guard 2 put back, as groups joined by sides
    del labA, labB, adds1
    closed = plain_u8.copy(); closed[adds] = value
    facts = dict(made_by='closed_from_plain', gap_px=int(gap), raised_to=int(value), guard=guard); facts.update(count(plain_u8, closed, ground))
    facts.update(px_the_plain_closing_would_raise=first, deep_px_put_back=n_deep,
                 real_openings_guarded=len(guarded), real_openings_guarded_px_put_back=int(sum(o['px_put_back'] for o in guarded)), real_openings_guarded_list=guarded,
                 bridges_put_back=nP - 1 if guard == 'cuts' else None, bridges_put_back_px=int(stP[1:, 4].sum()), largest_bridge_put_back_px=int(stP[1:, 4].max()) if nP > 1 else 0, guard_rounds=rounds)
    assert facts['px_lower_than_plain'] == 0 and facts['px_raised'] == int(adds.sum()) and bool((closed[~adds] == plain_u8[~adds]).all())
    assert guard == 'none' or facts['real_openings_rule_holds'], 'a real opening is lost, split or lost a deep pixel: ' + str(facts['holes']['real_openings_breaking_the_rule'])
    return closed, facts


if __name__ == '__main__':
    import sys, os, glob, json, time
    HI = '/home/user/workspace/mw/hires/'; OUT = HI + 'second/closedcheck/'; G = np.array([110, 110, 112], np.uint8)
    a = sys.argv[1:]; gap, value, guard, codes = 2, 255, 'cuts', []
    while a:
        if a[0] == '--gap': gap = int(a[1]); a = a[2:]
        elif a[0] == '--value': value = int(a[1]); a = a[2:]
        elif a[0] == '--guard': guard = a[1]; a = a[2:]
        else: codes.append(a.pop(0))
    if codes == ['all']: codes = sorted(os.path.basename(os.path.dirname(os.path.dirname(p))) for p in glob.glob(HI + '*/out/measures.json'))
    for code in codes:
        od = HI + code + '/out/'
        pm = [p for p in glob.glob(od + '* front view outline mask* - *.png') if 'closed for tracing' not in p]
        pp = glob.glob(od + '* front view at rendered resolution* - *.png')
        if len(pm) != 1 or len(pp) != 1: print(code, 'SKIPPED: found %d plain masks and %d pictures in out/' % (len(pm), len(pp))); continue
        plain = cv2.imread(pm[0], cv2.IMREAD_UNCHANGED); pic = cv2.imread(pp[0], cv2.IMREAD_COLOR)[:, :, ::-1]
        if plain.ndim != 2 or plain.dtype != np.uint8 or pic.shape[:2] != plain.shape: print(code, 'SKIPPED: mask is not 8-bit grey or not the picture\'s size'); continue
        ground = (pic == G).all(axis=2)
        closed, facts = closed_from_plain(plain, gap, value, ground, guard)
        d = OUT + code + '/' + ('' if (gap, value, guard) == (2, 255, 'cuts') else 'gap%d_value%d_%s/' % (gap, value, guard)); os.makedirs(d, exist_ok=True)
        name = os.path.basename(pm[0]).replace(' front view outline mask', ' front view outline mask closed for tracing')
        cv2.imwrite(d + name, closed, [cv2.IMWRITE_PNG_COMPRESSION, 6])
        back = cv2.imread(d + name, cv2.IMREAD_UNCHANGED); on_file = count(plain, back, ground)      # counted ON THE FILE, read back
        same = bool((back == closed).all()) and all(on_file[k] == facts[k] for k in on_file)
        stamp = lambda p: time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime(os.path.getmtime(p)))
        facts.update(file=name, counted_on_the_file_read_back=same, plain_mask=os.path.basename(pm[0]), plain_mask_file_time=stamp(pm[0]), picture_file_time=stamp(pp[0]))
        json.dump(facts, open(d + 'facts.json', 'w'), indent=1)
        h = facts['holes']; q = facts['pieces']
        print('%s gap %d: raised %d px in %d places (plain closing %d; guard %s: real openings guarded %d, %d px put back in %s bridges, largest %d, rounds %d; deep px put back %d), farthest %.2f, lower %d | real openings %d>%d rule holds %s | slits %d>%d, over 200: %d, shut or <=200: %d | new %d | pieces %d>%d | on exact ground %s | file read back same: %s'
              % (code, gap, facts['px_raised'], facts['places_raised'], facts['px_the_plain_closing_would_raise'], guard, facts['real_openings_guarded'], facts['real_openings_guarded_px_put_back'], facts['bridges_put_back'], facts['largest_bridge_put_back_px'], facts['guard_rounds'], facts['deep_px_put_back'],
                 facts['farthest_raised_from_plain_half_cover_px'], facts['px_lower_than_plain'], h['real_openings_before'], h['real_openings_after'], facts['real_openings_rule_holds'],
                 h['slits_before'], h['slits_after'], h['slits_over_200_before'], h['slits_over_200_shut_or_now_200_or_under'], h['new_from_bays_whose_mouth_was_shut'], q['before'], q['after'], facts['raised_px_on_exact_ground'], same))
