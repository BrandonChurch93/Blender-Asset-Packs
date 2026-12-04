"""bardic_worker, Dec 4 2026. Test of mw/hires/tools/closed.py  closed_from_plain(plain_u8) -> (closed_u8, facts)
on the plain hi-res outline mask of each weapon. Reads only; writes only into mw/build_aids/check/.
Everything counted here is counted by this file (PIL to read, scipy.ndimage to label and to measure distance);
the function's own facts are only compared at the end.

    python3 closedtest.py [CODE ...]        (no code = all 19)

Rules tested (lead, 2:50 and 2:52 AM):
 (1) closed >= plain at every pixel
 (2) every pixel that differs is 255 in closed and was under 128 in plain
 (3) a hole at half cover whose deepest point is more than 2.0 px from the mask is a REAL OPENING: still one hole after,
     keeps every pixel that lay more than 2.0 px from the mask
 (3b) slits (deepest point 2.0 px or less) over 200 px that were shut or fell to 200 px or under
 (4) px raised, regions, largest region, any region wider than 2 px
 (5) pieces at half cover before and after, which join
"""
import sys, os, glob, json, time, hashlib
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS = None
HI = '/home/user/workspace/mw/hires/'; ME = '/home/user/workspace/mw/build_aids/check/'
TMP = ME + 'closedtest_tmp/'; os.makedirs(TMP, exist_ok=True)
sys.path.insert(0, HI + 'tools')
SRC = HI + 'tools/closed.py'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
SHA0 = sha(SRC); MT0 = os.path.getmtime(SRC)
import closed as C
G = np.array([110, 110, 112], np.uint8)
S4 = ndi.generate_binary_structure(2, 1); S8 = np.ones((3, 3), bool)
CODES = 'BD140 BD191 BD195A BD195B BD197 BD201 BD77 SW127 SW184 SW187 SW190 SW216 SW218 TR157 TR251 TR284 TR287 TR54 TR94'.split()


def box(sl): return [int(sl[1].start), int(sl[0].start), int(sl[1].stop), int(sl[0].stop)]      # x0, y0, x1, y1 (x1, y1 one past)


def pad(sl, shape, p=1):
    return (slice(max(0, sl[0].start - p), min(shape[0], sl[0].stop + p)), slice(max(0, sl[1].start - p), min(shape[1], sl[1].stop + p)))


def border_labels(lab):
    return np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))


def one(code):
    t0 = time.time(); od = HI + code + '/out/'
    pm = [p for p in glob.glob(od + '* front view outline mask* - *.png') if 'closed for tracing' not in p]
    pp = glob.glob(od + '* front view at rendered resolution* - *.png')
    assert len(pm) == 1 and len(pp) == 1, (code, pm, pp)
    im = Image.open(pm[0]); assert im.mode == 'L', im.mode
    plain = np.array(im); pic = np.array(Image.open(pp[0]).convert('RGB')); assert pic.shape[:2] == plain.shape
    ground = (pic == G).all(axis=2); del pic
    keep = plain.copy()
    closed, facts = C.closed_from_plain(plain, ground=ground)
    R = dict(code=code, plain_mask=os.path.basename(pm[0]), plain_mask_sha256=sha(pm[0]), size=[int(plain.shape[1]), int(plain.shape[0])],
             input_left_untouched=bool((plain == keep).all()), same_shape_and_type=bool(closed.shape == plain.shape and closed.dtype == np.uint8))
    del keep
    H, W = plain.shape
    # (1)
    R['t1_px_closed_lower_than_plain'] = int((closed < plain).sum())
    # (2)
    diff = closed != plain; raised = closed > plain
    pv = plain[diff]; cv = closed[diff]
    R['t2'] = dict(px_that_differ=int(diff.sum()), closed_values_there=[int(v) for v in np.unique(cv)], px_not_255_in_closed=int((cv != 255).sum()),
                   px_that_were_128_or_more_in_plain=int((pv >= 128).sum()), plain_highest_there=int(pv.max()) if pv.size else None,
                   plain_was_0=int((pv == 0).sum()), plain_1_to_63=int(((pv >= 1) & (pv <= 63)).sum()), plain_64_to_127=int(((pv >= 64) & (pv <= 127)).sum()),
                   on_exact_ground_colour_in_picture=int((diff & ground).sum()), on_other_colour_in_picture=int((diff & ~ground).sum()))
    del pv, cv
    b0 = plain >= 128; b1 = closed >= 128
    R['t2']['half_cover_px_added'] = int((b1 & ~b0).sum()); R['t2']['half_cover_px_removed'] = int((b0 & ~b1).sum())
    n8 = ndi.binary_dilation(b0, structure=S8); n4 = ndi.binary_dilation(b0, structure=S4)
    R['t4'] = dict(px_raised=int(raised.sum()), raised_px_with_no_mask_px_among_its_8_neighbours=int((raised & ~n8).sum()),
                   raised_px_touching_the_mask_only_by_a_corner=int((raised & n8 & ~n4).sum()))
    del n8, n4
    # (4) regions of raised pixels (8-connected)
    rl, nr = ndi.label(raised, structure=S8)
    rsz = np.bincount(rl.ravel(), minlength=nr + 1); rsz[0] = 0
    robj = ndi.find_objects(rl)
    order = np.argsort(-rsz, kind='stable')[:5]
    R['t4'].update(regions=int(nr), largest=[dict(px=int(rsz[i]), box=box(robj[i - 1])) for i in order if rsz[i] > 0],
                   squares_3x3_all_raised=int(ndi.binary_erosion(raised, structure=S8).sum()),
                   px_with_all_4_neighbours_raised=int(ndi.binary_erosion(raised, structure=S4).sum()),
                   squares_2x2_all_raised=int((raised[:-1, :-1] & raised[1:, :-1] & raised[:-1, 1:] & raised[1:, 1:]).sum()))
    # longest straight run of raised px across a region in rows and in columns is not a width; the width test is the 3x3 square
    # (3) holes at half cover in the plain mask (4-connected ground groups that do not touch the frame)
    gl, ng = ndi.label(~b0, structure=S4)
    garea = np.bincount(gl.ravel(), minlength=ng + 1)
    open0 = np.zeros(ng + 1, bool); open0[border_labels(gl)] = True; open0[0] = False
    ishole = ~open0; ishole[0] = False
    shutpix = b1 & ~b0
    left = garea - np.bincount(gl[shutpix], minlength=ng + 1)
    # rule B: my own 3x3 closing (outside the frame counts as ground); what it would raise, what was put back, and where
    gp = np.pad(~b0, 3, constant_values=True)
    mine = (~ndi.binary_opening(gp, structure=S8))[3:-3, 3:-3] & ~b0
    back = mine & ~b1                                   # the closing would raise it, the function did not
    bl, nbk = ndi.label(back, structure=S8); bsz = np.bincount(bl.ravel(), minlength=nbk + 1); bsz[0] = 0
    inhole = np.bincount(gl[back], minlength=ng + 1)    # put-back px per old ground group
    R['t6'] = dict(my_closing_would_raise=int(mine.sum()), raised_but_not_in_my_closing=int((shutpix & ~mine).sum()), px_put_back=int(back.sum()),
                   put_back_clumps=int(nbk), largest_put_back_clump=int(bsz.max()) if nbk else 0,
                   put_back_in_open_ground=int(inhole[open0].sum()), put_back_in_holes=int(inhole[ishole].sum()), holes_with_put_back=int((inhole[ishole] > 0).sum()))
    back_per_hole = inhole
    bl4, nb4 = ndi.label(back, structure=S4); b4sz = np.bincount(bl4.ravel(), minlength=nb4 + 1); b4sz[0] = 0   # put-back groups joined by sides
    R['t6'].update(put_back_groups_by_sides=int(nb4), largest_put_back_group_by_sides=int(b4sz.max()) if nb4 else 0)
    b4obj = ndi.find_objects(bl4); needless = []
    gobj = ndi.find_objects(gl)
    real, slits_big, n_slit, n_slit_shut, n_real_small = [], [], 0, 0, 0
    for lab in np.nonzero(ishole)[0]:
        a = int(garea[lab]); l = int(left[lab])
        if a < 13:                                    # 13 px is the least a hole needs to hold a point more than 2.0 px from the mask
            n_slit += 1; n_slit_shut += (l == 0); continue
        sl = pad(gobj[lab - 1], plain.shape, 1)
        sub = gl[sl] == lab
        d = ndi.distance_transform_edt(~b0[sl])       # per ground pixel: px (centre to centre) to the nearest pixel at half cover
        deepest = float(d[sub].max())
        nafter, largest_after = 1, l
        if l < a:
            rem = sub & ~b1[sl]
            ll, nafter = ndi.label(rem, structure=S4)
            largest_after = int(np.bincount(ll.ravel())[1:].max()) if nafter else 0
        e = dict(box=box(gobj[lab - 1]), px_before=a, px_after=l, deepest_px_from_mask=round(deepest, 2), holes_after=int(nafter), largest_after=int(largest_after), px_put_back=int(back_per_hole[lab]))
        if back_per_hole[lab]:                        # how many holes it would be had the put-back pixels been raised too
            e['holes_if_not_put_back'] = int(ndi.label(sub & ~b1[sl] & ~back[sl], structure=S4)[1])
            # every put-back group by itself: were it raised (the others left put back), would the opening be in more than one piece
            rem = sub & ~b1[sl]; ids = np.unique(bl4[sl][sub & back[sl]]); e['put_back_groups'] = int(len(ids)); e['put_back_groups_that_part_nothing'] = 0
            for g_ in ids:
                if ndi.label(rem & (bl4[sl] != g_), structure=S4)[1] < 2:
                    e['put_back_groups_that_part_nothing'] += 1; needless.append(dict(opening_box=e['box'], group_box=box(b4obj[g_ - 1]), px=int(b4sz[g_])))
        if deepest > 2.0:
            deep = sub & (d > 2.0)
            e['px_deeper_than_2'] = int(deep.sum()); e['px_deeper_than_2_raised'] = int((deep & b1[sl]).sum())
            real.append(e)
        else:
            n_slit += 1; n_slit_shut += (l == 0)
            if a > 200: slits_big.append(e)
    R['t3'] = dict(holes_before=int(ishole.sum()), real_openings=len(real), real_openings_over_200=sum(1 for e in real if e['px_before'] > 200),
                   real_not_one_hole_after=[e for e in real if e['holes_after'] != 1],
                   real_that_lost_a_deep_px=[e for e in real if e['px_deeper_than_2_raised']],
                   real_that_lost_rim=sorted([e for e in real if e['px_after'] < e['px_before']], key=lambda e: e['px_after'] - e['px_before']),
                   real_with_px_put_back=[e for e in real if e['px_put_back']], slits_px_put_back=int(sum(back_per_hole[l_] for l_ in np.nonzero(ishole)[0])) - sum(e['px_put_back'] for e in real),
                   real_px_before=sum(e['px_before'] for e in real), real_px_after=sum(e['px_after'] for e in real),
                   put_back_groups_that_part_nothing=needless, thin_real=[e for e in real if e['deepest_px_from_mask'] <= 3.0],
                   real_fell_from_over_200_to_200_or_under=[e for e in real if e['px_before'] > 200 and e['px_after'] <= 200],
                   real_smallest=min(real, key=lambda e: e['px_before']) if real else None,
                   real_all=real if len(real) <= 60 else None,
                   slits=int(n_slit), slits_shut=int(n_slit_shut),
                   slits_over_200=slits_big,
                   slits_over_200_shut_or_200_or_under=[e for e in slits_big if e['px_after'] <= 200],
                   slits_over_200_cut_in_pieces_none_over_200=[e for e in slits_big if e['px_after'] > 200 and e['largest_after'] <= 200])
    # holes after, and new holes made of ground that was open before (a bay whose mouth was shut)
    hl, nh = ndi.label(~b1, structure=S4)
    harea = np.bincount(hl.ravel(), minlength=nh + 1)
    openA = np.zeros(nh + 1, bool); openA[border_labels(hl)] = True
    isholeA = ~openA; isholeA[0] = False
    parent = np.zeros(nh + 1, np.int64); parent[hl.ravel()] = gl.ravel()
    newbay = isholeA & open0[parent]
    hobj = ndi.find_objects(hl); nb = np.nonzero(newbay)[0]; nb = nb[np.argsort(-harea[nb], kind='stable')]
    bays = []
    for lab in nb:
        sl = pad(hobj[lab - 1], plain.shape, 1); d = ndi.distance_transform_edt(~b1[sl])
        bays.append(dict(box=box(hobj[lab - 1]), px=int(harea[lab]), deepest_px_from_closed_mask=round(float(d[hl[sl] == lab].max()), 2)))
    R['t3'].update(holes_after=int(isholeA.sum()), holes_over_200_before=int((ishole & (garea > 200)).sum()), holes_over_200_after=int((isholeA & (harea > 200)).sum()),
                   new_holes_from_open_ground=int(newbay.sum()), new_holes_px=int(harea[nb].sum()), new_holes_over_200=int((harea[nb] > 200).sum()), new_holes_deeper_than_2=sum(1 for e in bays if e['deepest_px_from_closed_mask'] > 2.0), new_holes_largest=bays[:8],
                   new_holes_deeper_than_2_list=[e for e in bays if e['deepest_px_from_closed_mask'] > 2.0])
    del hl, parent
    # (5) pieces at half cover (8-connected), before and after
    p0, n0 = ndi.label(b0, structure=S8); p1, n1 = ndi.label(b1, structure=S8)
    s0 = np.bincount(p0.ravel(), minlength=n0 + 1); o0 = ndi.find_objects(p0)
    key = np.unique(p1[b0].astype(np.int64) * (n0 + 1) + p0[b0]); k1 = key // (n0 + 1); k0 = key % (n0 + 1)
    groups = {}
    for a, b in zip(k1, k0): groups.setdefault(int(a), []).append(int(b))
    joins = [sorted(v, key=lambda i: -s0[i]) for v in groups.values() if len(v) > 1]
    # which raised regions make the bridge: a region that touches two or more plain pieces
    ys, xs = np.nonzero(raised); rr = rl[ys, xs]; pairs = set()
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dy == 0 and dx == 0: continue
            yy = np.clip(ys + dy, 0, H - 1); xx = np.clip(xs + dx, 0, W - 1); t = p0[yy, xx]; m = t > 0
            for u in np.unique(rr[m].astype(np.int64) * (n0 + 1) + t[m]): pairs.add(int(u))
    touch = {}
    for u in pairs: touch.setdefault(u // (n0 + 1), set()).add(u % (n0 + 1))
    gr_per_region = np.bincount(rl[raised & ground], minlength=nr + 1)
    bridges = []
    for r, ps in touch.items():
        if len(ps) < 2: continue
        ps = sorted(ps, key=lambda i: -s0[i])
        bridges.append(dict(region_px=int(rsz[r]), region_box=box(robj[r - 1]), on_exact_ground_px=int(gr_per_region[r]),
                            pieces_px=[int(s0[i]) for i in ps], second_piece_px=int(s0[ps[1]]), second_piece_box=box(o0[ps[1] - 1])))
    bridges.sort(key=lambda e: (-e['second_piece_px'], -e['region_px']))
    jl = [dict(pieces_px=[int(s0[i]) for i in v[:6]], n=len(v), second_px=int(s0[v[1]]), second_box=box(o0[v[1] - 1])) for v in joins]
    jl.sort(key=lambda e: -e['second_px'])
    lost_px = [int(s0[i]) for v in joins for i in v[1:]]
    R['t5'] = dict(pieces_before=int(n0), pieces_after=int(n1), joined=int(n0 - n1), groups_that_join=len(joins),
                   joined_pieces_6_px_or_under=sum(1 for v in lost_px if v <= 6), joined_pieces_7_to_200=sum(1 for v in lost_px if 6 < v <= 200),
                   joined_pieces_over_200=sum(1 for v in lost_px if v > 200), largest_joined_piece_px=max(lost_px) if lost_px else 0,
                   pieces_over_200_before=int((s0[1:] > 200).sum()), joins=jl[:12], bridges=bridges[:12], bridges_n=len(bridges),
                   bridge_px_on_exact_ground=sum(e['on_exact_ground_px'] for e in bridges))
    # the function's own facts, beside mine
    f = facts; fh = f.get('holes', {}); fp = f.get('pieces', {})
    cmp_ = [('px lower', f.get('px_lower_than_plain'), R['t1_px_closed_lower_than_plain']), ('px raised', f.get('px_raised'), R['t4']['px_raised']),
            ('raised regions', f.get('places_raised'), R['t4']['regions']),
            ('largest region px', (f.get('largest_places') or [{}])[0].get('px'), R['t4']['largest'][0]['px'] if R['t4']['largest'] else None),
            ('raised on exact ground', f.get('raised_px_on_exact_ground'), R['t2']['on_exact_ground_colour_in_picture']),
            ('holes before', fh.get('before'), R['t3']['holes_before']), ('holes after', fh.get('after'), R['t3']['holes_after']),
            ('new holes from open ground', fh.get('new_from_bays_whose_mouth_was_shut'), R['t3']['new_holes_from_open_ground']),
            ('real openings before', fh.get('real_openings_before'), R['t3']['real_openings']),
            ('real openings px before', fh.get('real_openings_px_before'), R['t3']['real_px_before']), ('real openings px after', fh.get('real_openings_px_after'), R['t3']['real_px_after']),
            ('slits before', fh.get('slits_before'), R['t3']['slits']), ('slits shut', fh.get('slits_shut'), R['t3']['slits_shut']),
            ('slits over 200 before', fh.get('slits_over_200_before'), len(slits_big)),
            ('slits over 200 shut or 200 or under', fh.get('slits_over_200_shut_or_now_200_or_under'), len(R['t3']['slits_over_200_shut_or_200_or_under'])),
            ('new holes deeper than 2', fh.get('new_deeper_than_2'), R['t3']['new_holes_deeper_than_2']),
            ('px the plain closing would raise', f.get('px_the_plain_closing_would_raise'), R['t6']['my_closing_would_raise']),
            ('px put back', (f.get('real_openings_guarded_px_put_back', f.get('real_openings_left_alone_px_put_back')) or 0) + (f.get('deep_px_put_back') or 0), R['t6']['px_put_back']),
            ('bridges put back (groups by sides)', f.get('bridges_put_back'), R['t6']['put_back_groups_by_sides']), ('bridges put back px', f.get('bridges_put_back_px'), R['t6']['px_put_back']),
            ('largest bridge put back', f.get('largest_bridge_put_back_px'), R['t6']['largest_put_back_group_by_sides']),
            ('new holes px in sum', fh.get('new_px_in_sum'), R['t3']['new_holes_px']),
            ('new holes deeper than 2, the list', sorted((tuple(e['box']), e['px'], e['deepest_px']) for e in fh.get('new_deeper_than_2_list', [])) if 'new_deeper_than_2_list' in fh else None,
             sorted((tuple(e['box']), e['px'], e['deepest_px_from_closed_mask']) for e in R['t3']['new_holes_deeper_than_2_list'])),
            ('thin holes kept, the list', sorted((tuple(e['box']), e['px_before'], e['px_after'], e['deepest_px'], e['holes_after']) for e in fh.get('thin_holes_kept_by_the_rule', [])) if 'thin_holes_kept_by_the_rule' in fh else None,
             sorted((tuple(e['box']), e['px_before'], e['px_after'], e['deepest_px_from_mask'], e['holes_after']) for e in R['t3']['thin_real'])),
            ('deep px of real openings raised', fh.get('real_openings_deep_px_raised'), sum(e['px_deeper_than_2_raised'] for e in real)),
            ('pieces before', fp.get('before'), R['t5']['pieces_before']), ('pieces after', fp.get('after'), R['t5']['pieces_after'])]
    R['facts_beside_mine'] = [dict(what=w, its=str(a) if isinstance(a, list) else a, mine=str(b) if isinstance(b, list) else b, same=(a == b)) for w, a, b in cmp_]
    mine_list = sorted([(tuple(e['box']), e['px_before'], e['px_after'], e['deepest_px_from_mask']) for e in slits_big])
    its_list = sorted([(tuple(e['box']), e['px_before'], e['px_left'], e['deepest_px']) for e in fh.get('slits_over_200_list', [])])
    R['slits_over_200_list_same_as_its'] = mine_list == its_list
    R['its_slits_over_200_list'] = fh.get('slits_over_200_list')
    R['its_left_alone_list'] = facts.get('real_openings_guarded_list', facts.get('real_openings_left_alone_list'))
    mine_g = sorted([(tuple(e['box']), e['px_put_back']) for e in real if e['px_put_back']])
    its_g = sorted([(tuple(e['box']), e['px_put_back']) for e in (R['its_left_alone_list'] or []) if e['px_put_back']])
    R['put_back_list_same_as_its'] = mine_g == its_g
    R['facts_keys'] = sorted(facts.keys()); R['facts_holes_keys'] = sorted(fh.keys())
    R['its_facts'] = facts
    R['seconds'] = round(time.time() - t0, 1)
    np.savez_compressed(TMP + code + '.npz', raised=np.packbits(raised), shape=np.array(raised.shape))
    return R


if __name__ == '__main__':
    codes = sys.argv[1:] or CODES
    out = ME + 'res_closedtest.json'
    res = json.load(open(out)) if os.path.exists(out) else {}
    for c in codes:
        r = one(c); r['closed_py_sha256'] = SHA0; r['closed_py_same_at_end'] = (sha(SRC) == SHA0)
        res[c] = r; json.dump(res, open(out, 'w'), indent=1)
        t = r['t3']; q = r['t5']; u = r['t4']
        print(c, 't6', r['t6'], 'real with put back', [(e['box'], e['px_put_back'], e.get('holes_if_not_put_back')) for e in r['t3']['real_with_px_put_back']][:4])
        print('%s %.0fs | lower %d | differ %d, not255 %d, were>=128 %d, plain max %s | raised %d in %d regions, largest %s, 3x3 %d, no-8nb %d | real %d not-one %d lost-deep %d lost-rim %d | slits>200 %d shut/<=200 %d | new holes %d (>200: %d) | pieces %d>%d, joined >200: %d, largest joined %d | list same %s | facts differ: %s'
              % (c, r['seconds'], r['t1_px_closed_lower_than_plain'], r['t2']['px_that_differ'], r['t2']['px_not_255_in_closed'], r['t2']['px_that_were_128_or_more_in_plain'], r['t2']['plain_highest_there'],
                 u['px_raised'], u['regions'], u['largest'][:1], u['squares_3x3_all_raised'], u['raised_px_with_no_mask_px_among_its_8_neighbours'],
                 t['real_openings'], len(t['real_not_one_hole_after']), len(t['real_that_lost_a_deep_px']), len(t['real_that_lost_rim']),
                 len(t['slits_over_200']), len(t['slits_over_200_shut_or_200_or_under']), t['new_holes_from_open_ground'], t['new_holes_over_200'],
                 q['pieces_before'], q['pieces_after'], q['joined_pieces_over_200'], q['largest_joined_piece_px'], r['slits_over_200_list_same_as_its'],
                 [e['what'] for e in r['facts_beside_mine'] if not e['same']]), flush=True)
    print('closed.py sha256 at start', SHA0, 'same at end', sha(SRC) == SHA0, flush=True)
