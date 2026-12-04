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
GREEN = (60, 255, 0); ORANGE = (0, 140, 255)   # BGR


def args():
    a = sys.argv[1:]; o = dict(front_masks=None, out=HERE + 'out/', tol=0.25, min_area=12.0, fill='none'); codes = []
    i = 0
    while i < len(a):
        if a[i] in ('--front-masks', '--out', '--tol', '--min-area', '--fill'):
            k = a[i][2:].replace('-', '_'); o[k] = a[i + 1] if k in ('front_masks', 'out', 'fill') else float(a[i + 1]); i += 2
        elif a[i].startswith('--'): raise SystemExit('unknown option ' + a[i])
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


def do_view(code, name, key, word, d, frame, lying, o, axis):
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
    stub = o['out'] + code + '/Fantasy RPG Weapon Pack 2 - %s %s %s ' % (code, name, word)
    fmt = lambda P: ' '.join(('M' if j == 0 else 'L') + ' %.3f %.3f' % (x, y) for j, (x, y) in enumerate(P)) + ' Z'
    fill = 'none' if o['fill'] == 'none' else '#808080'
    with open(stub + 'outline for Blender.svg', 'w') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" version="1.1" width="%d" height="%d" viewBox="0 0 %d %d">\n' % (Wf, Hf, Wf, Hf))
        f.write('<!-- %s %s, %s: outline at half cover of the cut-out mask, frame pixels, x = 0 at the left edge of the first pixel -->\n' % (code, name.replace('--', '-'), word))
        for p in pieces:
            f.write('<path id="piece_%03d" fill="%s" fill-rule="evenodd" stroke="#00a000" stroke-width="1" d="%s"/>\n' % (p['piece'], fill, '\n'.join([fmt(p['outer'])] + [fmt(h) for h in p['holes']])))
        f.write('</svg>\n')
    L = lambda P: [[round(float(x), 3), round(float(y), 3)] for x, y in P]
    J = dict(code=code, name=name, view=word, frame=[Wf, Hf], units='frame pixels', rule=RULE,
             what='Outline of the weapon at half cover of the cut-out mask. Every piece: one outer ring and its holes (negative spaces). Rings are closed; the first point is not repeated at the end.',
             picture=d['picture'], check=check)
    if axis is not None: J['axis'] = axis
    J['pieces'] = [dict(piece=p['piece'], area_px=p['area_px'], bounding_box=p['bounding_box'], nodes=p['nodes'], outer=L(p['outer']), holes=[L(h) for h in p['holes']]) for p in pieces]
    json.dump(J, open(stub + 'outline polygons.json', 'w'), separators=(',', ':'))
    check['seconds'] = round(time.time() - t0, 1)
    return pieces, check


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
            for hh in p['holes']: cv2.polylines(t, [q(hh)], True, ORANGE, 1, cv2.LINE_AA, 4)
        bar = np.full((head, w, 3), 24, np.uint8)
        cv2.putText(bar, '%s %s: %d pieces (green), %d holes (orange)' % (code, word, len(pieces), sum(len(p['holes']) for p in pieces)), (8, 23), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (235, 235, 235), 1, cv2.LINE_AA)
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
        try:
            for key, d in P['files'].items():
                word = VIEWWORD['strict' if (three and key == 'front') else key]
                pieces, check = do_view(code, name, key, word, d, frame, lying, o, axis_of(code, key, three, lying, frame))
                views.append((key, word, d, pieces)); rec['views'][word] = check
                c1, ck = check['filled_back_at_mask_size'], check['filled_back_enlarged']
                print('   %-17s mask %dx%d | pieces %d (under 200 px: %d), holes %d | dropped %d pieces %.0f px, %d holes %.0f px | nodes %d -> %d | largest distance %.3f px | traced line filled back: %d px differ | at mask size: %d px differ (%d of them dropped specks; %.4f %% of the mask), IoU %.5f | %s | %.0f s'
                      % (word, check['mask_size'][0], check['mask_size'][1], check['pieces'], check['pieces_under_200_px'], check['holes'], check['dropped_under_min_area']['pieces'], check['dropped_under_min_area']['pieces_area_px'],
                         check['dropped_under_min_area']['holes'], check['dropped_under_min_area']['holes_area_px'], check['nodes_traced'], check['nodes_after_simplifying'], check['largest_distance_curve_to_traced_line_px'], check['traced_line_filled_back_pixels_that_differ'],
                         c1['pixels_that_differ'], check['pixels_changed_by_dropping_specks'], c1['share_of_mask_pixels_pct'], c1['intersection_over_union'],
                         ('at %dx: %.4f %% differ, IoU %.5f' % (ck['times'], ck['share_of_mask_pixels_pct'], ck['intersection_over_union'])) if ck else 'no enlarged check (mask too large)', check['seconds']))
            p, s = check_picture(code, name, views, frame, lying, o); rec['check_picture'] = os.path.basename(p); rec['check_picture_scale'] = round(s, 4)
            print('   wrote %d SVG, %d JSON, %s' % (len(views), len(views), os.path.basename(p)))
            numbers[code] = rec
        except Exception as e:
            print('   STOPPED: %s' % e); numbers[code] = dict(stopped=str(e))
        json.dump(numbers, open(npath, 'w'), indent=1); del views
    rows = ['| weapon | view | pieces | of them under 200 px | holes | dropped: pieces (px) | dropped: holes (px) | nodes traced | nodes kept | largest distance, px | differ at mask size, px | of them specks | % of mask | IoU | differ enlarged, % of mask | IoU enlarged |', '|' + '---|' * 16]
    for code in sorted(numbers):
        r = numbers[code]
        if 'views' not in r: rows.append('| %s | %s |' % (code, 'WAITING' if r.get('waiting') else 'STOPPED: ' + r.get('stopped', '')) + ' |' * 14); continue
        for word, c in r['views'].items():
            d = c['dropped_under_min_area']; c1 = c['filled_back_at_mask_size']; ck = c['filled_back_enlarged']
            rows.append('| %s | %s | %d | %d | %d | %d (%.0f) | %d (%.0f) | %d | %d | %.3f | %d | %d | %.4f | %.5f | %s | %s |' % (code, word, c['pieces'], c['pieces_under_200_px'], c['holes'], d['pieces'], d['pieces_area_px'], d['holes'], d['holes_area_px'],
                        c['nodes_traced'], c['nodes_after_simplifying'], c['largest_distance_curve_to_traced_line_px'], c1['pixels_that_differ'], c['pixels_changed_by_dropping_specks'], c1['share_of_mask_pixels_pct'], c1['intersection_over_union'],
                        ('%.4f (%dx)' % (ck['share_of_mask_pixels_pct'], ck['times'])) if ck else '-', ('%.5f' % ck['intersection_over_union']) if ck else '-'))
    open(o['out'] + 'table.md', 'w').write('\n'.join(rows) + '\n')


if __name__ == '__main__':
    main()
