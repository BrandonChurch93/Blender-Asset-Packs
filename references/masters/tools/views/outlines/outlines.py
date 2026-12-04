"""The outline of every weapon as curves: one SVG and one JSON per view, and a check picture per weapon.

    python3 /home/user/workspace/mw/views/outlines/outlines.py                 every weapon in profiles/out/
    python3 /home/user/workspace/mw/views/outlines/outlines.py SW216 TR94      only the named ones
    options:  --front-masks PATTERN   take the mask of the approved picture from here instead; PATTERN holds {code},
                                      for example /some/where/{code}/final_alpha_hires.png. Any size with the frame's
                                      shape (3600x6400 ...). Coordinates still come out in frame pixels, only finer.
              --out DIR               write here instead of outlines/out/
              --tol 0.25              simplifying tolerance in frame pixels
              --min-area 12           pieces and holes under this area (frame pixels) are dropped and counted
              --fill none|grey        fill of the SVG paths (default none)
              --no-slivers            leave the slivers out of the SVG (the JSON keeps them, flagged "sliver": true)
              --keep-slits            write the thin slit holes into the SVG too. By default the SVG is the half-cover line WITHOUT
                                      its thin slit holes (1 to 2 px lines of empty mask just inside the edge); the JSON always keeps
                                      every hole in place and flags the slits in "holes_slit" and check.thin_slit_holes_list

A weapon whose front is NOT APPROVED (profiles.py says so in its landmarks.json, key "front_not_approved", from
mw/views/fronts_not_approved.json): the front's files are named "front view (not approved)" instead of "front view", its JSON holds
"front_not_approved": true with the why, the SVG's comment line and the check picture say FRONT NOT APPROVED.

Reads (never writes): profiles/out/<CODE>/"... landmarks.json" (which picture and which mask each view was read from),
those pictures and masks, and mw/views/<CODE>/work/landmarks_out.json (the axis column).
Writes only outlines/out/<CODE>/ (or --out) and outlines/out/numbers.json, table.md.  See README.md beside this file.
No Blender here; the import is not tested.
"""
import sys, os, glob, json, time
import numpy as np, cv2
from contourpy import contour_generator, LineType

WS = '/home/user/workspace/'; V = WS + 'mw/views/'; PROF = V + 'profiles/out/'; HERE = V + 'outlines/'
RULE = ('Coordinates are pixels of the frame, origin at the top left corner of the picture, x to the right, y down. '
        'x = 0.0 is the LEFT EDGE of the first pixel, not its centre: the pixel in column c covers x from c to c + 1 and its centre is at c + 0.5. The same for y and rows.')
VIEWWORD = {'front': 'front view', 'side': 'side view', 'topview': 'top view', 'approved': 'approved picture', 'strict': 'strict front view'}
GREEN = (60, 255, 0); ORANGE = (0, 140, 255); MAGENTA = (255, 0, 255)   # BGR


def args():
    a = sys.argv[1:]; o = dict(front_masks=None, out=HERE + 'out/', tol=0.25, min_area=12.0, fill='none', slivers=True, slits=False); codes = []
    i = 0
    while i < len(a):
        if a[i] in ('--front-masks', '--out', '--tol', '--min-area', '--fill'):
            k = a[i][2:].replace('-', '_'); o[k] = a[i + 1] if k in ('front_masks', 'out', 'fill') else float(a[i + 1]); i += 2
        elif a[i] == '--no-slivers': o['slivers'] = False; i += 1
        elif a[i] == '--keep-slits': o['slits'] = True; i += 1
        elif a[i] in ('-h', '--help'): print(__doc__); raise SystemExit(0)
        elif a[i].startswith('-'): raise SystemExit('unknown option ' + a[i])
        else: codes.append(a[i]); i += 1
    if not o['out'].endswith('/'): o['out'] += '/'
    if o['fill'] not in ('none', 'grey'): raise SystemExit('--fill none or grey')
    return codes, o


def read_mask(path):
    m = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    if m is None: raise RuntimeError('cannot read ' + path)
    if m.ndim == 3: m = m[:, :, 3] if m.shape[2] == 4 else cv2.cvtColor(m, cv2.COLOR_BGR2GRAY)
    return m, (65535.0 if m.dtype == np.uint16 else 255.0)


def area_of(P):
    x, y = P[:, 0], P[:, 1]
    return 0.5 * float(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


# ---- slivers: small, thin pieces lying along the edge of a larger piece (not parts of the weapon) ----
SMALL_PX = 200.0      # a piece under this area (frame pixels) is "small" ...
THIN_PX = 3.0         # ... and so is a piece under this many pixels ACROSS (short side of the smallest turned rectangle around it), however long.
                      # thin: area divided by the long side of that rectangle (the mean width) is under this too
NEAR_PX = 3.5         # near: the piece's nearer side lies within this distance of a ring of a larger piece ...
NEAR_SHARE = 0.5      # ... along more than this share of its length


def small_piece_measures(outer, area, big_rings):
    """MEASURED, for one small piece: outer = its ring (n,2), area = its area_px, big_rings = every ring (outer lines and holes)
    of the larger pieces in the same view (the pieces that are not small: SMALL_PX of area or more and THIN_PX or more across).
    length_px, across_px: the sides of the smallest turned rectangle around the ring; width_px = area / length_px (the mean width).
    The ring is walked in steps of 0.25 px and cut into slices 1 px long along the rectangle's long side; in every slice the
    smallest distance to a larger piece's ring is the gap on the piece's nearer side.
    near_share = share of the slices with a gap of NEAR_PX or less; gap_median_px, gap_largest_px over the slices."""
    P = np.asarray(outer, np.float64)
    (cx, cy), (w, h), _ = rect = cv2.minAreaRect(P.astype(np.float32)); B = cv2.boxPoints(rect).astype(np.float64)
    e0, e1 = B[1] - B[0], B[2] - B[1]; u = e0 if np.hypot(*e0) >= np.hypot(*e1) else e1; long_ = float(max(w, h)); u = u / max(np.hypot(*u), 1e-9)
    Q = np.vstack([P, P[:1]]); D = []
    for a, b in zip(Q[:-1], Q[1:]):
        n = max(1, int(np.ceil(np.hypot(*(b - a)) / 0.25))); D.append(a + (b - a) * (np.arange(n) / float(n))[:, None])
    D = np.vstack(D); best = np.full(len(D), 1e9); x0, y0, x1, y1 = P[:, 0].min() - 40, P[:, 1].min() - 40, P[:, 0].max() + 40, P[:, 1].max() + 40
    for R in big_rings:
        if R[:, 0].max() < x0 or R[:, 0].min() > x1 or R[:, 1].max() < y0 or R[:, 1].min() > y1: continue
        C = R.astype(np.float32).reshape(-1, 1, 2)
        best = np.minimum(best, np.array([abs(cv2.pointPolygonTest(C, (float(x), float(y)), True)) for x, y in D]))
    t = D @ u; b = np.floor(t - t.min()).astype(np.int64); gap = np.full(int(b.max()) + 1, 1e9); np.minimum.at(gap, b, best)
    alone = bool(gap.min() > 1e8)                                        # no larger piece within 40 px
    return dict(area_px=round(float(area), 1), length_px=round(long_, 1), across_px=round(float(min(w, h)), 2), width_px=round(float(area) / max(long_, 1e-9), 2),
                near_share=0.0 if alone else round(float((gap <= NEAR_PX).mean()), 3), gap_median_px=None if alone else round(float(np.median(gap)), 2),
                gap_largest_px=None if alone else round(float(gap.max()), 2))


def is_sliver(m):
    """the rule: small (by area, or under THIN_PX across over its whole length) AND thin AND along a larger piece for most of its length"""
    return bool((m['area_px'] < SMALL_PX or m['across_px'] < THIN_PX) and m['width_px'] < THIN_PX and m['near_share'] > NEAR_SHARE)


def measured_for_slivers(p):
    """which pieces the rule looks at: under SMALL_PX of area, or under THIN_PX across (a strip, however long)"""
    return bool(p['area_px'] < SMALL_PX or min(cv2.minAreaRect(np.asarray(p['outer'], np.float32))[1]) < THIN_PX)


def trace(mask, level, fx, fy):
    """marching squares at the half-cover level, linear between pixel centres; the mask is padded with one ring of
    empty pixels so that every line closes. Returns rings (n,2) in frame coordinates, edge rule, without the closing point."""
    z = np.zeros((mask.shape[0] + 2, mask.shape[1] + 2), np.float64); z[1:-1, 1:-1] = mask
    lines = contour_generator(z=z, line_type=LineType.Separate).lines(level)
    del z
    rings = []; open_lines = 0
    for L in lines:
        if len(L) < 4 or not np.array_equal(L[0], L[-1]): open_lines += 1; continue
        P = L[:-1].astype(np.float64)
        P[:, 0] = (P[:, 0] - 1.0 + 0.5) * fx; P[:, 1] = (P[:, 1] - 1.0 + 0.5) * fy   # padded centre index -> pixel edge rule -> frame pixels
        rings.append(P)
    return rings, open_lines


def segdist(Q, a, b):
    ab = b - a; L2 = float(ab @ ab)
    if L2 == 0.0: return np.hypot(Q[:, 0] - a[0], Q[:, 1] - a[1])
    t = np.clip(((Q - a) @ ab) / L2, 0.0, 1.0)
    return np.hypot(Q[:, 0] - (a[0] + t * ab[0]), Q[:, 1] - (a[1] + t * ab[1]))


def simplify(P, eps):
    """Douglas-Peucker on a closed ring, distance to the SEGMENT. Returns the kept indices (sorted) into P."""
    n = len(P)
    i0 = int(np.lexsort((P[:, 1], P[:, 0]))[0]); P2 = np.roll(P, -i0, axis=0)
    i1 = int(np.hypot(P2[:, 0] - P2[0, 0], P2[:, 1] - P2[0, 1]).argmax())
    C = np.vstack([P2, P2[:1]]); keep = np.zeros(n + 1, bool); keep[[0, i1, n]] = True
    stack = [(0, i1), (i1, n)]
    while stack:
        i, j = stack.pop()
        if j <= i + 1: continue
        d = segdist(C[i + 1:j], C[i], C[j]); k = int(d.argmax())
        if d[k] > eps:
            k += i + 1; keep[k] = True; stack.append((i, k)); stack.append((k, j))
    if keep[:n].sum() < 3:                       # a sliver thinner than the tolerance: keep it a shape, not a line
        for (i, j) in ((0, i1), (i1, n)):
            if j > i + 1: keep[i + 1 + int(segdist(C[i + 1:j], C[i], C[j]).argmax())] = True
    idx = np.where(keep[:n])[0]
    return np.sort((idx + i0) % n)


def deviation(P, idx):
    """largest distance of a traced node from the piece of curve (the chord) that replaced it"""
    n = len(P); k = len(idx)
    if k == n: return 0.0
    pos = np.searchsorted(idx, np.arange(n), side='right') - 1          # chord start for every node (wraps)
    a = P[idx[pos % k]]; b = P[idx[(pos + 1) % k]]
    ab = b - a; L2 = (ab * ab).sum(1); L2[L2 == 0] = 1.0
    t = np.clip(((P - a) * ab).sum(1) / L2, 0, 1)
    return float(np.hypot(P[:, 0] - (a[:, 0] + t * ab[:, 0]), P[:, 1] - (a[:, 1] + t * ab[:, 1])).max())


def crossings(rings, sx, sy):
    """where the rings cross the centre line of every raster row; rings in frame coordinates, raster = frame * (sx, sy)"""
    X0 = np.concatenate([r[:, 0] for r in rings]) * sx; Y0 = np.concatenate([r[:, 1] for r in rings]) * sy
    X1 = np.concatenate([np.roll(r[:, 0], -1) for r in rings]) * sx; Y1 = np.concatenate([np.roll(r[:, 1], -1) for r in rings]) * sy
    r0 = np.ceil(np.minimum(Y0, Y1) - 0.5).astype(np.int64); r1 = np.ceil(np.maximum(Y0, Y1) - 0.5).astype(np.int64)
    cnt = np.maximum(r1 - r0, 0); e = np.repeat(np.arange(len(cnt)), cnt); start = np.cumsum(cnt) - cnt
    r = r0[e] + (np.arange(int(cnt.sum())) - start[e])
    x = X0[e] + (r + 0.5 - Y0[e]) * (X1[e] - X0[e]) / (Y1[e] - Y0[e])
    c = np.ceil(x - 0.5).astype(np.int64)                                 # the first pixel whose centre is not left of the crossing
    o = np.argsort(r, kind='stable'); return r[o], c[o]


def fill_band(R, C, ra, rb, W):
    """even-odd fill of raster rows ra..rb-1: a pixel is inside if its centre is"""
    a, b = np.searchsorted(R, ra), np.searchsorted(R, rb)
    d = np.zeros((rb - ra, W + 1), np.uint8); np.add.at(d, (R[a:b] - ra, np.clip(C[a:b], 0, W)), 1)
    return (np.cumsum(d, axis=1, dtype=np.uint8)[:, :W] & 1).astype(bool)


def compare(rings, mask, level, Wf, Hf, k):
    """fill the rings at k times the mask's size and compare with the mask (enlarged k times, linear) at half cover"""
    Hm, Wm = mask.shape; R, C = crossings(rings, Wm * k / float(Wf), Hm * k / float(Hf))
    diff = inter = union = npoly = nmask = 0; band = max(16, 2000000 // (Wm * k * k))     # rows of the mask per band, keeps memory low
    for a in range(0, Hm, band):
        b = min(a + band, Hm)
        if k == 1: mk = mask[a:b] > level
        else:
            a0, b0 = max(a - 1, 0), min(b + 1, Hm)
            up = cv2.resize(mask[a0:b0].astype(np.float32), None, fx=k, fy=k, interpolation=cv2.INTER_LINEAR)
            mk = up[(a - a0) * k:(a - a0) * k + (b - a) * k] > level; del up
        f = fill_band(R, C, a * k, b * k, Wm * k)
        diff += int((f != mk).sum()); inter += int((f & mk).sum()); union += int((f | mk).sum()); npoly += int(f.sum()); nmask += int(mk.sum())
    return dict(times=k, raster=[Wm * k, Hm * k], pixels_that_differ=diff, share_of_mask_pixels_pct=round(100.0 * diff / max(nmask, 1), 4),
                share_of_all_pixels_pct=round(100.0 * diff / float(Wm * k * Hm * k), 5), intersection_over_union=round(inter / float(max(union, 1)), 6),
                mask_pixels=nmask, filled_pixels=npoly)


def do_view(code, name, key, word, d, frame, lying, o, axis, na=None):
    Wf, Hf = frame; t0 = time.time()
    mpath = d['mask']; replaced = False
    if o['front_masks'] and mpath.endswith('/mw/%s/final_alpha.png' % code):
        mpath = o['front_masks'].format(code=code); replaced = True
    mask, top = read_mask(mpath)
    if lying and mask.shape[0] > mask.shape[1]: mask = np.ascontiguousarray(np.rot90(mask, 1))    # work files of a lying weapon are turned; turn back (as profiles.py does)
    Hm, Wm = mask.shape
    if abs(Wm / float(Hm) - Wf / float(Hf)) > 0.002: raise RuntimeError('%s: mask %dx%d has not the frame\'s shape %dx%d' % (key, Wm, Hm, Wf, Hf))
    level = top / 2.0; fx, fy = Wf / float(Wm), Hf / float(Hm)
    rings, open_lines = trace(mask, level, fx, fy)
    trace_check = compare(rings, mask, level, Wf, Hf, 1)['pixels_that_differ']      # every traced ring filled back: must be 0
    A = np.array([area_of(P) for P in rings]); sign = np.sign(A[np.abs(A).argmax()])
    outer = [i for i in range(len(rings)) if np.sign(A[i]) == sign]; hole = [i for i in range(len(rings)) if np.sign(A[i]) != sign]
    dp = [i for i in outer if abs(A[i]) < o['min_area']]; dh = [i for i in hole if abs(A[i]) < o['min_area']]
    dropped = dict(pieces=len(dp), pieces_area_px=round(float(sum(abs(A[i]) for i in dp)), 1), holes=len(dh), holes_area_px=round(float(sum(abs(A[i]) for i in dh)), 1),
                   largest_px=round(float(max([abs(A[i]) for i in dp + dh] or [0])), 2))
    outer = sorted([i for i in outer if abs(A[i]) >= o['min_area']], key=lambda i: -abs(A[i])); hole = [i for i in hole if abs(A[i]) >= o['min_area']]
    box = {i: (rings[i][:, 0].min(), rings[i][:, 1].min(), rings[i][:, 0].max(), rings[i][:, 1].max()) for i in outer + hole}
    f32 = {i: rings[i].astype(np.float32).reshape(-1, 1, 2) for i in outer}
    owner = {i: [] for i in outer}; lost = 0
    for h in hole:                                                        # a hole belongs to the smallest piece that holds it
        bh = box[h]; pt = (float(rings[h][0, 0]), float(rings[h][0, 1])); found = None
        for i in reversed(outer):
            bi = box[i]
            if bi[0] <= bh[0] and bi[1] <= bh[1] and bi[2] >= bh[2] and bi[3] >= bh[3] and cv2.pointPolygonTest(f32[i], pt, False) > 0: found = i; break
        if found is None: lost += 1
        else: owner[found].append(h)
    del f32
    speck_px = compare([rings[i] for i in outer + hole], mask, level, Wf, Hf, 1)['pixels_that_differ']   # what dropping the specks alone changes
    before = after = 0; maxdev = 0.0; simp = {}
    for i in outer + hole:
        idx = simplify(rings[i], o['tol']); maxdev = max(maxdev, deviation(rings[i], idx)); simp[i] = rings[i][idx]; before += len(rings[i]); after += len(idx)
    pieces = []
    for n, i in enumerate(outer):
        hs = sorted(owner[i], key=lambda h: -abs(A[h])); ar = abs(area_of(simp[i])) - sum(abs(area_of(simp[h])) for h in hs)
        pieces.append(dict(piece=n + 1, area_px=round(ar, 1), bounding_box=[round(float(v), 3) for v in box[i]], nodes=int(len(simp[i]) + sum(len(simp[h]) for h in hs)),
                           outer=simp[i], holes=[simp[h] for h in hs]))
    allr = [p['outer'] for p in pieces] + [h for p in pieces for h in p['holes']]
    c1 = compare(allr, mask, level, Wf, Hf, 1)
    k = int(max(1, min(4, 16000 // Wm))); ck = compare(allr, mask, level, Wf, Hf, k) if k > 1 else None
    nh = sum(len(p['holes']) for p in pieces)
    small = sum(1 for p in pieces if p['area_px'] < 200)
    check = dict(mask_file=mpath, mask_size=[Wm, Hm], mask_replaced_by_option=replaced, traced='marching squares at half cover (level %.1f of %d), linear between pixel centres' % (level, int(top)),
                 rings_traced=len(rings), lines_not_closed=open_lines, traced_line_filled_back_pixels_that_differ=trace_check, pixels_changed_by_dropping_specks=speck_px, holes_without_a_piece=lost, dropped_under_min_area=dropped, min_area_px=o['min_area'],
                 pieces=len(pieces), pieces_under_200_px=small, holes=nh, nodes_traced=before, nodes_after_simplifying=after, tolerance_px=o['tol'],
                 largest_distance_curve_to_traced_line_px=round(maxdev, 4), filled_back_at_mask_size=c1, filled_back_enlarged=ck,
                 polygon_area_px=round(sum(p['area_px'] for p in pieces), 1))
    # ---- slivers: measured on the rings as they go into the files; nothing above this line is changed by it ----
    cand = [measured_for_slivers(p) for p in pieces]                        # the "larger pieces" are all the others
    big = [r for p, c in zip(pieces, cand) if not c for r in [p['outer']] + p['holes']]; hole_rings = [h.astype(np.float32).reshape(-1, 1, 2) for p, c in zip(pieces, cand) if not c for h in p['holes']]
    small_list = []; in_hole = 0
    for p, c in zip(pieces, cand):
        p['sliver'] = False
        if c:
            m = small_piece_measures(p['outer'], p['area_px'], big); p['sliver'] = is_sliver(m); p['measures'] = m
            pt = (float(p['outer'][0, 0]), float(p['outer'][0, 1])); m['inside_a_hole_of_a_larger_piece'] = bool(any(cv2.pointPolygonTest(C, pt, False) > 0 for C in hole_rings))
            in_hole += int(p['sliver'] and m['inside_a_hole_of_a_larger_piece'])
    real = [p for p in pieces if not p['sliver']]; slv = [p for p in pieces if p['sliver']]          # each still largest first
    for n, p in enumerate(real): p['id'] = 'piece_%03d' % (n + 1)
    for n, p in enumerate(slv): p['id'] = 'sliver_%03d' % (n + 1)
    ordered = real + slv
    for n, p in enumerate(ordered):
        p['piece'] = n + 1
        if 'measures' in p: small_list.append(dict(id=p['id'], sliver=p['sliver'], **p['measures']))
    # thin slits of empty mask that are closed all round and so count as holes: flagged, kept in place in the JSON, left out of the SVG unless --keep-slits
    slits = []
    for p in pieces: p['holes_slit'] = [False] * len(p['holes'])
    for p in pieces:
        if p['area_px'] < SMALL_PX: continue
        for j, h in enumerate(p['holes']):
            ah = abs(area_of(h))
            if ah >= SMALL_PX: continue
            others = [p['outer']] + [g for k, g in enumerate(p['holes']) if k != j]
            m = small_piece_measures(h, ah, others)
            if is_sliver(m): p['holes_slit'][j] = True; slits.append(dict(of=p['id'], hole=j + 1, slit=True, bounding_box=[round(float(v), 1) for v in (h[:, 0].min(), h[:, 1].min(), h[:, 0].max(), h[:, 1].max())], **m))
    check.update(slivers=len(slv), slivers_of_200_px_or_more=sum(1 for p in slv if p['area_px'] >= SMALL_PX), small_pieces_not_slivers=sum(1 for p in real if p['area_px'] < SMALL_PX), slivers_written_to_svg=bool(o['slivers']), slivers_inside_a_hole_of_a_larger_piece=in_hole,
                 sliver_rule=dict(small_under_area_px=SMALL_PX, or_small_under_px_across=THIN_PX, thin_width_under_px=THIN_PX, near_within_px=NEAR_PX, near_along_more_than_share_of_length=NEAR_SHARE,
                                  words='a piece is a sliver when it is small (its area is under small_under_area_px, or the smallest turned rectangle around it is under or_small_under_px_across on its short side) AND its width (area divided by the long side of that rectangle) is under thin_width_under_px AND its nearer side lies within near_within_px of a ring of a larger piece (one that is not small in that sense) along more than that share of its length'),
                 small_pieces=small_list, thin_slit_holes=len(slits), thin_slit_holes_list=slits)
    # ---- what the SVG holds: the pieces written, without the slit holes unless --keep-slits ----
    written = ordered if o['slivers'] else real
    kept_holes = lambda p: [h for h, sl in zip(p['holes'], p['holes_slit']) if o['slits'] or not sl]
    out_n = 0 if o['slits'] else sum(1 for p in written for sl in p['holes_slit'] if sl)
    out_area = 0.0 if o['slits'] else sum(abs(area_of(h)) for p in written for h, sl in zip(p['holes'], p['holes_slit']) if sl)
    cs = c1 if (o['slivers'] and not out_n) else compare([r for p in written for r in [p['outer']] + kept_holes(p)], mask, level, Wf, Hf, 1)
    check.update(slit_rule=dict(hole_area_under_px=SMALL_PX, thin_width_under_px=THIN_PX, near_within_px=NEAR_PX, near_along_more_than_share_of_length=NEAR_SHARE,
                                words='a hole is a thin slit when its area is under hole_area_under_px AND its width (area divided by the long side of the smallest turned rectangle around it) is under thin_width_under_px AND it lies within near_within_px of another ring of its own piece (the outer line or a larger hole) along more than near_along_more_than_share_of_length of its length. Only holes of pieces of hole_area_under_px or more are measured. A gap with thick weapon on both sides is never a slit by this rule.'),
                 thin_slit_holes_area_px=round(float(sum(q['area_px'] for q in slits)), 1), slit_holes_written_to_svg=bool(o['slits']),
                 svg_as_written=dict(pieces=len(written), holes=sum(len(kept_holes(p)) for p in written), slit_holes_left_out=out_n, slit_holes_left_out_area_px=round(float(out_area), 1),
                                     polygon_area_px=round(float(sum(p['area_px'] for p in written) + out_area), 1), filled_back_at_mask_size=cs,
                                     words='filled_back_at_mask_size above compares ALL rings of the JSON (slit holes and slivers in) with the mask; this one compares the rings the SVG holds. The pixels that differ more are the pixels of the slit holes left out (and of slivers, if they were left out).'))
    stub = o['out'] + code + '/Fantasy RPG Weapon Pack 2 - %s %s %s ' % (code, name, word)
    fmt = lambda P: ' '.join(('M' if j == 0 else 'L') + ' %.3f %.3f' % (x, y) for j, (x, y) in enumerate(P)) + ' Z'
    fill = 'none' if o['fill'] == 'none' else '#808080'
    with open(stub + 'outline for Blender.svg', 'w') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" version="1.1" width="%d" height="%d" viewBox="0 0 %d %d">\n' % (Wf, Hf, Wf, Hf))
        f.write('<!-- %s %s, %s: outline at half cover of the cut-out mask %s, frame pixels, x = 0 at the left edge of the first pixel%s -->\n' % (code, name.replace('--', '-'), word,
                ('WITH its %d thin slit holes (option keep-slits)' % len(slits)) if o['slits'] else ('WITHOUT its %d thin slit holes (1 to 2 px lines of empty mask just inside the edge; they stay in the polygons JSON, flagged in holes_slit; to write them here run outlines.py with the option keep-slits, two dashes before it)' % out_n) if out_n else '(this view has no thin slit holes)',
                ('. ' + na['label'].replace('--', '-')) if na else ''))
        for p in written:                                                 # real pieces first (largest first), then the slivers
            f.write('<path id="%s" fill="%s" fill-rule="evenodd" stroke="#00a000" stroke-width="1" d="%s"/>\n' % (p['id'], fill, '\n'.join([fmt(p['outer'])] + [fmt(h) for h in kept_holes(p)])))
        f.write('</svg>\n')
    L = lambda P: [[round(float(x), 3), round(float(y), 3)] for x, y in P]
    J = dict(code=code, name=name, view=word, frame=[Wf, Hf], units='frame pixels', rule=RULE,
             what='Outline of the weapon at half cover of the cut-out mask. Every piece: one outer ring and its holes (negative spaces). Rings are closed; the first point is not repeated at the end. '
                  'Pieces with "sliver": true are thin strips along the edge of a larger piece, not parts of the weapon (rule and numbers in check.sliver_rule and check.small_pieces); they come last. "id" is the name of the path in the SVG. '
                  '"holes_slit" has one true or false per hole, in the order of "holes": true = a thin slit hole (rule in check.slit_rule, numbers in check.thin_slit_holes_list). No hole is removed from this file; '
                  'the SVG leaves the slit holes out unless outlines.py ran with --keep-slits (check.slit_holes_written_to_svg, check.svg_as_written).',
             picture=d['picture'], check=check)
    if axis is not None: J['axis'] = axis
    if na: J['front_not_approved'] = True; J['front_not_approved_label'] = na['label']; J['front_not_approved_why'] = na['why']
    J['pieces'] = [dict(piece=p['piece'], id=p['id'], sliver=p['sliver'], area_px=p['area_px'], bounding_box=p['bounding_box'], nodes=p['nodes'], outer=L(p['outer']), holes=[L(h) for h in p['holes']], holes_slit=p['holes_slit']) for p in ordered]
    json.dump(J, open(stub + 'outline polygons.json', 'w'), separators=(',', ':'))
    check['seconds'] = round(time.time() - t0, 1)
    return ordered, check


def check_picture(code, name, views, frame, lying, o):
    Wf, Hf = frame; tiles = []; head = 34
    n = len(views); s = (2000 - head) / float(Hf) if not lying else (2000 - n * head) / float(n * Hf)
    for (key, word, d, pieces) in views:
        im = cv2.imread(d['picture'])
        if im.shape[1] != Wf: im = cv2.resize(im, (Wf, Hf), interpolation=cv2.INTER_AREA)
        w, h = int(round(Wf * s)), int(round(Hf * s)); t = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA); del im
        q = lambda P: np.round(P * s * 16).astype(np.int32).reshape(-1, 1, 2)
        for p in pieces:
            cv2.polylines(t, [q(p['outer'])], True, GREEN, 1, cv2.LINE_AA, 4)
            for hh, sl in zip(p['holes'], p['holes_slit']): cv2.polylines(t, [q(hh)], True, MAGENTA if sl else ORANGE, 1, cv2.LINE_AA, 4)
        bar = np.full((head, w, 3), 24, np.uint8)
        cv2.putText(bar, '%s %s: %d pieces (green), %d holes (orange)%s' % (code, word, len(pieces), sum(len(p['holes']) for p in pieces), (lambda n: (', %d of them thin slits (magenta), %s' % (n, 'in the SVG' if o['slits'] else 'not in the SVG')) if n else '')(sum(sum(p['holes_slit']) for p in pieces))), (8, 23), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (235, 235, 235), 1, cv2.LINE_AA)
        if '(not approved)' in word and o.get('na'):
            cv2.putText(t, o['na']['label'], (8, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (40, 150, 255), 2, cv2.LINE_AA)
        tiles.append(np.vstack([bar, t]))
    sheet = np.vstack(tiles) if lying else np.hstack(tiles)
    for old in glob.glob(o['out'] + code + '/* outline curves drawn on the pictures - *.jpg'): os.remove(old)
    p = o['out'] + code + '/Fantasy RPG Weapon Pack 2 - %s %s outline curves drawn on the pictures - %dx%d.jpg' % (code, name, sheet.shape[1], sheet.shape[0])
    cv2.imwrite(p, sheet, [cv2.IMWRITE_JPEG_QUALITY, 90]); return p, s


def axis_of(code, key, three, lying, frame):
    """STATED: copied from tools/landmarks.py's own output in the weapon's views folder"""
    try:
        if three and key == 'approved': f = V + code + '/work/landmarks_strict_out.json'; k = 'front'
        else: f = V + code + '/work/landmarks_out.json'; k = 'side' if key in ('side', 'topview') else 'front'
        n = int(json.load(open(f))['axis'][k])
    except Exception: return None
    src = 'STATED, copied from ' + f.replace(WS, '') + ' (the column tools/landmarks.py measures across)'
    if lying:   # the tools work on the lying weapon turned a quarter turn clockwise: work column j is row (frame height - 1 - j) of the lying frame
        r = frame[1] - 1 - n; return dict(runs='left to right', axis_row=r, axis_y=r + 0.5, source=src + '; turned back from work column %d' % n)
    return dict(runs='top to bottom', axis_column=n, axis_x=n + 0.5, source=src)


def main():
    codes, o = args()
    if not codes: codes = sorted(os.path.basename(p.rstrip('/')) for p in glob.glob(PROF + '*/'))
    npath = o['out'] + 'numbers.json'; os.makedirs(o['out'], exist_ok=True)
    numbers = json.load(open(npath)) if os.path.exists(npath) else {}
    for code in codes:
        lm = glob.glob(PROF + code + '/* landmarks.json')
        if os.path.exists(PROF + code + '/STOPPED.txt') or len(lm) != 1:
            print('== %s WAITING: %s' % (code, 'STOPPED.txt in profiles/out/' + code if lm else 'no landmarks.json in profiles/out/' + code))
            numbers[code] = dict(waiting=True); json.dump(numbers, open(npath, 'w'), indent=1); continue
        P = json.load(open(lm[0])); name = P['name']; frame = P['frame']; lying = frame[0] > frame[1]; three = 'approved' in P['files']
        os.makedirs(o['out'] + code, exist_ok=True); print('== %s %s' % (code, name)); views = []; rec = dict(name=name, frame=frame, views={})
        na = dict(label=P.get('front_not_approved_label') or 'FRONT NOT APPROVED', why=P.get('front_not_approved_why', '')) if P.get('front_not_approved') else None
        o['na'] = na; first = next(iter(P['files']))                   # the first view is the one read from the front picture
        if na: rec['front_not_approved'] = na['label']; print('   ' + na['label'])
        try:
            for key, d in P['files'].items():
                word = VIEWWORD['strict' if (three and key == 'front') else key]
                if na and key == first: word = 'front view (not approved)' if key == 'front' else 'front picture (not approved)'
                pieces, check = do_view(code, name, key, word, d, frame, lying, o, axis_of(code, key, three, lying, frame), na if key == first else None)
                views.append((key, word, d, pieces)); rec['views'][word] = check
                c1, ck = check['filled_back_at_mask_size'], check['filled_back_enlarged']
                print('   %-17s mask %dx%d | pieces %d (under 200 px: %d, slivers: %d), holes %d (thin slits: %d, %s the SVG) | dropped %d pieces %.0f px, %d holes %.0f px | nodes %d -> %d | largest distance %.3f px | traced line filled back: %d px differ | at mask size: %d px differ (%d of them dropped specks; %.4f %% of the mask), IoU %.5f | the SVG as written: %d px differ | %s | %.0f s'
                      % (word, check['mask_size'][0], check['mask_size'][1], check['pieces'], check['pieces_under_200_px'], check['slivers'], check['holes'], check['thin_slit_holes'], 'in' if o['slits'] else 'not in', check['dropped_under_min_area']['pieces'], check['dropped_under_min_area']['pieces_area_px'],
                         check['dropped_under_min_area']['holes'], check['dropped_under_min_area']['holes_area_px'], check['nodes_traced'], check['nodes_after_simplifying'], check['largest_distance_curve_to_traced_line_px'], check['traced_line_filled_back_pixels_that_differ'],
                         c1['pixels_that_differ'], check['pixels_changed_by_dropping_specks'], c1['share_of_mask_pixels_pct'], c1['intersection_over_union'], check['svg_as_written']['filled_back_at_mask_size']['pixels_that_differ'],
                         ('at %dx: %.4f %% differ, IoU %.5f' % (ck['times'], ck['share_of_mask_pixels_pct'], ck['intersection_over_union'])) if ck else 'no enlarged check (mask too large)', check['seconds']))
            p, s = check_picture(code, name, views, frame, lying, o); rec['check_picture'] = os.path.basename(p); rec['check_picture_scale'] = round(s, 4)
            print('   wrote %d SVG, %d JSON, %s' % (len(views), len(views), os.path.basename(p)))
            keep = set('Fantasy RPG Weapon Pack 2 - %s %s %s outline %s' % (code, name, w, e) for _, w, _, _ in views for e in ('for Blender.svg', 'polygons.json'))
            for old in glob.glob(o['out'] + code + '/* outline for Blender.svg') + glob.glob(o['out'] + code + '/* outline polygons.json'):
                if os.path.basename(old) not in keep: os.remove(old); print('   removed a file of an earlier naming: ' + os.path.basename(old))
            numbers[code] = rec
        except Exception as e:
            print('   STOPPED: %s' % e); numbers[code] = dict(stopped=str(e))
        json.dump(numbers, open(npath, 'w'), indent=1); del views
    rows = ['| weapon | view | pieces | of them under 200 px | of them slivers | holes | of them thin slits | slits left out of the SVG (px) | dropped: pieces (px) | dropped: holes (px) | nodes traced | nodes kept | largest distance, px | differ at mask size, px | of them specks | % of mask | IoU | the SVG as written differs, px | differ enlarged, % of mask | IoU enlarged |', '|' + '---|' * 20]
    for code in sorted(numbers):
        r = numbers[code]
        if 'views' not in r: rows.append('| %s | %s |' % (code, 'WAITING' if r.get('waiting') else 'STOPPED: ' + r.get('stopped', '')) + ' |' * 18); continue
        for word, c in r['views'].items():
            d = c['dropped_under_min_area']; c1 = c['filled_back_at_mask_size']; ck = c['filled_back_enlarged']
            sw = c.get('svg_as_written') or dict(slit_holes_left_out=0, slit_holes_left_out_area_px=0.0, filled_back_at_mask_size=c1)
            rows.append('| %s | %s | %d | %d | %d | %d | %d | %d (%.0f) | %d (%.0f) | %d (%.0f) | %d | %d | %.3f | %d | %d | %.4f | %.5f | %d | %s | %s |' % (code, word, c['pieces'], c['pieces_under_200_px'], c['slivers'], c['holes'], c.get('thin_slit_holes', 0), sw['slit_holes_left_out'], sw['slit_holes_left_out_area_px'], d['pieces'], d['pieces_area_px'], d['holes'], d['holes_area_px'],
                        c['nodes_traced'], c['nodes_after_simplifying'], c['largest_distance_curve_to_traced_line_px'], c1['pixels_that_differ'], c['pixels_changed_by_dropping_specks'], c1['share_of_mask_pixels_pct'], c1['intersection_over_union'], sw['filled_back_at_mask_size']['pixels_that_differ'],
                        ('%.4f (%dx)' % (ck['share_of_mask_pixels_pct'], ck['times'])) if ck else '-', ('%.5f' % ck['intersection_over_union']) if ck else '-'))
    open(o['out'] + 'table.md', 'w').write('\n'.join(rows) + '\n')


if __name__ == '__main__':
    main()
