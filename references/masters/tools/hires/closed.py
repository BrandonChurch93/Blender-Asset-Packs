"""The outline mask "closed for tracing", made from the plain hi-res outline mask and from nothing else.

    closed, facts = closed_from_plain(plain_u8)            # gap=2, value=255
    closed, facts = closed_from_plain(plain_u8, ground=g)  # g: bool, True where the picture is exactly the ground colour

What it is: the plain mask, byte for byte, except at the pixels the closing adds; those are raised to 255. Nothing is lowered, so
closed >= plain at every pixel. The closing works on the plain mask at half cover (128 or more): a pixel under half cover is added
when no square of (gap+1) x (gap+1) pixels that are all under half cover covers it, i.e. it lies in a gap, pinhole or nick at most `gap`
pixels wide. With gap=2 that is a 3x3 closing, and no added pixel is farther than 1.42 px (one diagonal step) from the plain mask's
half-cover region. An opening wider than `gap` stays open; only its corners narrower than that are filled.

All counts in `facts` are made by count(plain, closed), which reads the two arrays only and does not know how `closed` was made; the
command line runs it a second time on the PNG it wrote, read back from disk.

Command line (writes ONLY into mw/hires/second/closedcheck/<CODE>/):
    python3 closed.py CODE [CODE ...] [--gap 2] [--value 255]
    python3 closed.py all
numpy and cv2 only. No file is read inside closed_from_plain() or count().   trickster_b_worker, Dec 4 2026."""
import numpy as np, cv2

LEVEL = 128        # half cover
DEEP = 2.0         # a hole whose deepest pixel lies more than this from the mask is a REAL OPENING; otherwise it is a slit, whatever its area
BIG = 200          # slits over this many pixels are listed one by one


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
    h.update(new_from_bays_whose_mouth_was_shut=int(newh.sum()), new_deeper_than_2=int((newh & (deepA > DEEP + 1e-4)).sum()), new_largest_px=int(areaA[newi[0]]) if newi.size else 0,
             new_five_largest=[dict(box=_box(stA, i), px=int(areaA[i]), deepest_px=round(float(deepA[i]), 2)) for i in newi[:5]])
    bad = np.nonzero(lost | split | crumbs)[0]
    h['real_openings_breaking_the_rule'] = [dict(box=_box(stB, i), px_before=int(areaB[i]), px_left=int(left[i]), deepest_px=round(float(deepB[i]), 2), holes_after=int(kids[i]), holes_after_with_deep_px=int(deep_kids[i])) for i in bad]
    f['holes'] = h
    del labB, labA, depth, deepm
    # pieces at half cover (8-connected), before and after
    p0, l0, s0 = _groups(b0.astype(np.uint8), 8); p1, l1, s1 = _groups(b1.astype(np.uint8), 8)
    f['pieces'] = dict(before=p0 - 1, after=p1 - 1, joined=p0 - p1,
                       specks_6_or_under_before=int((s0[1:, 4] <= 6).sum()), specks_6_or_under_after=int((s1[1:, 4] <= 6).sum()))
    # the picture's rule "mask 0 means exact ground" is a rule of the plain mask; for the closed one, count
    if ground is not None:
        assert ground.shape == plain_u8.shape
        f['raised_px_on_exact_ground'] = int((raised & ground).sum())
        f['closed_0_but_not_ground_px'] = int(((closed_u8 == 0) & ~ground).sum())
        f['plain_0_but_not_ground_px'] = int(((plain_u8 == 0) & ~ground).sum())
    else:
        f['raised_px_on_exact_ground'] = None
    return f


def closed_from_plain(plain_u8, gap=2, value=255, ground=None):
    """(closed_u8, facts): the plain mask with the pixels a `gap`-px closing at half cover adds raised to `value`; nothing else changed.
    Real openings (holes whose deepest pixel lies more than DEEP px from the mask) are guarded: a raised pixel deeper than DEEP inside one is
    put back (none can be with gap 2; counted), and a real opening that the closing would cut into more than one hole is left exactly as it
    is in the plain mask (all its pixels put back; listed in facts['real_openings_left_alone']).
    plain_u8: the hi-res outline mask as it is written to the file (uint8, 2-D). ground: see count()."""
    assert plain_u8.dtype == np.uint8 and plain_u8.ndim == 2 and LEVEL <= value <= 255
    b0 = plain_u8 >= LEVEL
    adds = closing_adds(b0, gap); first = int(adds.sum())
    nB, labB, stB, holeB, areaB, deepB, depth = _holes(b0)
    realB = holeB & (deepB > DEEP + 1e-4)
    deep_raised = adds & (depth > DEEP + 1e-4) & realB[labB]; n_deep = int(deep_raised.sum()); adds &= ~deep_raised      # guard 1
    nA, labA, stA = _groups((~(b0 | adds)).astype(np.uint8), 4)
    parent = np.zeros(nA, np.int64); parent[labA.ravel()] = labB.ravel()
    kids = np.bincount(parent[1:], minlength=nB); would = np.bincount(labB[adds], minlength=nB)
    alone = np.nonzero(realB & (kids != 1))[0]                                                                         # guard 2
    left_alone = [dict(box=_box(stB, i), px=int(areaB[i]), deepest_px=round(float(deepB[i]), 2), holes_it_would_have_become=int(kids[i]), px_put_back=int(would[i])) for i in alone]
    if alone.size:
        keep = np.zeros(nB, bool); keep[alone] = True; adds &= ~keep[labB]
    del labA, labB, depth
    closed = plain_u8.copy(); closed[adds] = value
    facts = dict(made_by='closed_from_plain', gap_px=int(gap), raised_to=int(value)); facts.update(count(plain_u8, closed, ground))
    facts.update(px_the_plain_closing_would_raise=first, deep_px_put_back=n_deep,
                 real_openings_left_alone=len(left_alone), real_openings_left_alone_px_put_back=int(sum(o['px_put_back'] for o in left_alone)), real_openings_left_alone_list=left_alone)
    assert facts['px_lower_than_plain'] == 0 and facts['px_raised'] == int(adds.sum()) and bool((closed[~adds] == plain_u8[~adds]).all())
    assert facts['real_openings_rule_holds'], 'a real opening is lost, split or lost a deep pixel: ' + str(facts['holes']['real_openings_breaking_the_rule'])
    return closed, facts


if __name__ == '__main__':
    import sys, os, glob, json, time
    HI = '/home/user/workspace/mw/hires/'; OUT = HI + 'second/closedcheck/'; G = np.array([110, 110, 112], np.uint8)
    a = sys.argv[1:]; gap, value, codes = 2, 255, []
    while a:
        if a[0] == '--gap': gap = int(a[1]); a = a[2:]
        elif a[0] == '--value': value = int(a[1]); a = a[2:]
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
        closed, facts = closed_from_plain(plain, gap, value, ground)
        d = OUT + code + '/' + ('' if (gap, value) == (2, 255) else 'gap%d_value%d/' % (gap, value)); os.makedirs(d, exist_ok=True)
        name = os.path.basename(pm[0]).replace(' front view outline mask', ' front view outline mask closed for tracing')
        cv2.imwrite(d + name, closed, [cv2.IMWRITE_PNG_COMPRESSION, 6])
        back = cv2.imread(d + name, cv2.IMREAD_UNCHANGED); on_file = count(plain, back, ground)      # counted ON THE FILE, read back
        same = bool((back == closed).all()) and all(on_file[k] == facts[k] for k in on_file)
        stamp = lambda p: time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime(os.path.getmtime(p)))
        facts.update(file=name, counted_on_the_file_read_back=same, plain_mask=os.path.basename(pm[0]), plain_mask_file_time=stamp(pm[0]), picture_file_time=stamp(pp[0]))
        json.dump(facts, open(d + 'facts.json', 'w'), indent=1)
        h = facts['holes']; q = facts['pieces']
        print('%s gap %d: raised %d px in %d places (plain closing %d; real openings left alone %d, %d px put back; deep px put back %d), farthest %.2f, lower %d | real openings %d>%d rule holds %s | slits %d>%d, over 200: %d, shut or <=200: %d | new %d | pieces %d>%d | on exact ground %s | file read back same: %s'
              % (code, gap, facts['px_raised'], facts['places_raised'], facts['px_the_plain_closing_would_raise'], facts['real_openings_left_alone'], facts['real_openings_left_alone_px_put_back'], facts['deep_px_put_back'],
                 facts['farthest_raised_from_plain_half_cover_px'], facts['px_lower_than_plain'], h['real_openings_before'], h['real_openings_after'], facts['real_openings_rule_holds'],
                 h['slits_before'], h['slits_after'], h['slits_over_200_before'], h['slits_over_200_shut_or_now_200_or_under'], h['new_from_bays_whose_mouth_was_shut'], q['before'], q['after'], facts['raised_px_on_exact_ground'], same))
