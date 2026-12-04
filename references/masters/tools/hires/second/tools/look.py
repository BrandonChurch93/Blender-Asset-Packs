#!/usr/bin/env python3
# USAGE 1: python3 /home/user/workspace/mw/hires/second/tools/look.py CODE        -> all of LOOK.md steps 1, 3, 4 for one weapon: tile pairs, mask pictures, numbers (reads only; writes only in mw/hires/second/CODE/)
# USAGE 2: python3 .../look.py CODE zoom X Y [name]   -> pair at 300 % round hi-res point X,Y (left approved x5/3, right hi-res);  python3 .../look.py CODE mz X Y [name] -> hi-res at 300 %, plain and with both mask edges
# USAGE 3: python3 .../look.py CODE pair X0 Y0 [name] -> one more pair at 100 % with its top left at hi-res X0,Y0.  Read CODE/tiles.md first: it lists every picture to look at, in order, and what lies in it.
#
# Written by trickster_b_worker, December 4, 2026 (Mountain Time), for the second look at the level 1 front views. Shared by two workers; do not write a second tiler.
# What it writes in mw/hires/second/CODE/:
#   tiles/CODE_rR_cC.jpg  pairs at 100 %: left = approved picture enlarged 5/3 (Pillow, Lanczos), right = hi-res picture, the SAME hi-res box, box written in the header.
#                         A pane is 590 x 930 hi-res px, so a pair is 1186 x 952 px: the picture viewer shows up to about 1.15 megapixels at true size, a larger pair would be shrunk.
#                         Ticks in the header and the left gutter: yellow = a section's box border crosses the tile there (maker's measures.json). Cyan corner brackets, 4 px outside: an enlarged-only area.
#   mask/overview.jpg     whole weapon reduced; green = half-cover edge of the outline mask; magenta = the closed-for-tracing mask's edge where it differs.
#   mask/spot_N.jpg       100 %, two places per picture (holes, thin parts, flagged places first): left plain, right with the masks' edges drawn on the first pixel OUTSIDE the edge.
#   numbers.json, tiles.md  step 4 numbers, step 3 counts, list of tiles with what is in each. Everything printed is MEASURED by this script.
# Mapping used: frame f = (h + 0.5) * 0.6 - 0.5; hi-res h = (f + 0.5) / 0.6 - 0.5.
import sys, os, glob, json, math
import numpy as np, cv2
from PIL import Image, ImageDraw
Image.MAX_IMAGE_PIXELS = None

HI = '/home/user/workspace/mw/hires'
APP = '/home/user/workspace/wap2/references/approved'
OUT = HI + '/second'
G_RGB = np.array([110, 110, 112], np.uint8)
PW, PH, GAP, HEAD, GUT = 590, 930, 6, 22, 0   # pane size, gap between panes, header strip
OV = 24                                        # least overlap between tiles


def one(pattern, what):
    f = sorted(glob.glob(pattern))
    if len(f) != 1: raise SystemExit('expected one %s, found %d: %s' % (what, len(f), pattern))
    return f[0]


def load(code):
    d = '%s/%s/out/' % (HI, code)
    pic = one(d + '*front view at rendered resolution - *.png', 'picture')
    m1 = one(d + '*front view outline mask - *.png', 'outline mask')
    m2 = one(d + '*front view outline mask closed for tracing - *.png', 'closed mask')
    app = [f for f in sorted(glob.glob(APP + '/*%s *.png' % code))]
    if code == 'SW127': app = [f for f in app if 'recut blade A' in f]
    if len(app) != 1: raise SystemExit('approved picture: found %d for %s' % (len(app), code))
    H = np.asarray(Image.open(pic).convert('RGB'))
    A = Image.open(app[0]).convert('RGB')
    M1 = np.asarray(Image.open(m1).convert('L')); M2 = np.asarray(Image.open(m2).convert('L'))
    meas = {}
    try: meas = json.load(open(d + 'measures.json'))
    except Exception: pass
    return H, A, M1, M2, meas, dict(picture=pic, mask=m1, closed_mask=m2, approved=app[0])


def enlarge(A, size_wh):
    return np.asarray(A.resize(size_wh, Image.LANCZOS))


def f2h(f): return (f + 0.5) / 0.6 - 0.5
def h2f(h): return (h + 0.5) * 0.6 - 0.5


def save(img_rgb, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    Image.fromarray(img_rgb).save(path, quality=96, subsampling=0)


def header(w, text):
    im = Image.new('RGB', (w, HEAD), (0, 0, 0)); ImageDraw.Draw(im).text((4, 5), text, fill=(255, 255, 255))
    return np.asarray(im).copy()


def brackets(pane, x0, y0, boxes_h, col=(0, 255, 255)):
    # corner brackets 4 px outside each box (hi-res coords), clipped to the pane
    h, w = pane.shape[:2]
    for (bx0, by0, bx1, by1) in boxes_h:
        for (cx, cy, sx, sy) in ((bx0 - 4, by0 - 4, 1, 1), (bx1 + 4, by0 - 4, -1, 1), (bx0 - 4, by1 + 4, 1, -1), (bx1 + 4, by1 + 4, -1, -1)):
            px, py = int(round(cx - x0)), int(round(cy - y0))
            for k in range(16):
                for (qx, qy) in ((px + sx * k, py), (px, py + sy * k)):
                    if 0 <= qx < w and 0 <= qy < h: pane[qy, qx] = col


def pair(U, Himg, x0, y0, title, areas_h=(), sec_x=(), sec_y=(), k=1, pw=PW, ph=PH):
    Hh, Ww = Himg.shape[:2]
    sw, sh = pw // k, ph // k
    x0 = int(max(0, min(Ww - sw, x0))); y0 = int(max(0, min(Hh - sh, y0)))
    panes = []
    for src in (U, Himg):
        p = src[y0:y0 + sh, x0:x0 + sw]
        if k > 1: p = np.repeat(np.repeat(p, k, 0), k, 1)
        p = np.ascontiguousarray(p).copy()
        if k == 1: brackets(p, x0, y0, areas_h)
        panes.append(p)
    gap = np.zeros((panes[0].shape[0], GAP, 3), np.uint8)
    body = np.hstack([panes[0], gap, panes[1]])
    hd = header(body.shape[1], '%s  hi-res box [%d, %d, %d, %d]  %d %%   LEFT approved x 5/3 (Lanczos)   RIGHT hi-res' % (title, x0, y0, x0 + sw, y0 + sh, 100 * k))
    for sx in sec_x:                       # yellow ticks, bottom of header, both panes
        for off in (0, panes[0].shape[1] + GAP):
            q = int(round((sx - x0) * k)) + off
            if off <= q < off + panes[0].shape[1]: hd[HEAD - 5:HEAD, max(0, q - 1):q + 2] = (255, 255, 0)
    for sy in sec_y:                       # yellow ticks in the gap between the panes
        q = int(round((sy - y0) * k))
        if 0 <= q < body.shape[0]: body[max(0, q - 1):q + 2, panes[0].shape[1]:panes[0].shape[1] + GAP] = (255, 255, 0)
    return np.vstack([hd, body]), (x0, y0, x0 + sw, y0 + sh)


def grid(lo, hi, size, limit):
    # tile starts covering [lo, hi) with at least OV overlap, inside [0, limit)
    span = hi - lo
    if span <= size:
        s = int(max(0, min(limit - size, lo - (size - span) // 2))); return [s]
    n = int(math.ceil((span - OV) / float(size - OV)))
    return [int(round(lo + i * (span - size) / float(n - 1))) for i in range(n)]


def clusters(mask_u8, grow=9, top=8, least=1):
    k = cv2.dilate(mask_u8, np.ones((grow, grow), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(k, connectivity=8)
    out = []
    for i in range(1, n):
        x, y, w, h, _a = st[i]
        c = int(mask_u8[y:y + h, x:x + w][lab[y:y + h, x:x + w] == i].sum())
        if c >= least: out.append((c, [int(x), int(y), int(x + w), int(y + h)]))
    out.sort(reverse=True)
    return [dict(px=c, box=b) for c, b in out[:top]], len(out)


def closed_regions(ground_u8):
    # ground regions (4-connected) that do not touch the picture's border
    n, lab, st, cen = cv2.connectedComponentsWithStats(ground_u8, connectivity=4)
    Hh, Ww = ground_u8.shape
    border = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    keep = np.ones(n, bool); keep[border] = False; keep[0] = False
    return lab, st, cen, np.where(keep)[0]


def region_counts(st, ids):
    a = st[ids, 4] if len(ids) else np.zeros(0, int)
    return dict(all=int(len(a)), px25_or_more=int((a >= 25).sum()), px400_or_more=int((a >= 400).sum()), px_total=int(a.sum()))


def main_all(code):
    H, A, M1, M2, meas, files = load(code)
    Hh, Ww = H.shape[:2]
    aw, ah = A.size
    od = '%s/%s/' % (OUT, code)
    os.makedirs(od + 'tiles', exist_ok=True); os.makedirs(od + 'mask', exist_ok=True)
    num = dict(code=code, files=files, by='look.py (second look), all MEASURED')
    # ---- step 4: size, corners, rule
    num['size_wh'] = [Ww, Hh]; num['approved_size_wh'] = [aw, ah]; num['size_is_5_3'] = bool(Ww * 3 == aw * 5 and Hh * 3 == ah * 5)
    num['mask_sizes_wh'] = [[M1.shape[1], M1.shape[0]], [M2.shape[1], M2.shape[0]]]
    num['corners_rgb'] = [H[0, 0].tolist(), H[0, -1].tolist(), H[-1, 0].tolist(), H[-1, -1].tolist()]
    ground = (H == G_RGB).all(axis=2)
    num['mask_0_but_picture_not_ground_px'] = [int(((M1 == 0) & ~ground).sum()), int(((M2 == 0) & ~ground).sum())]
    num['mask_over_0_and_picture_exactly_ground_px'] = [int(((M1 > 0) & ground).sum()), int(((M2 > 0) & ground).sum())]
    # ---- step 4: reduced against approved
    An = np.asarray(A)
    red = cv2.resize(H.astype(np.float32), (aw, ah), interpolation=cv2.INTER_AREA)
    diff = np.abs(red - An.astype(np.float32)); del red
    weapon_f = (An != G_RGB).any(axis=2)
    dw = diff[weapon_f]
    per = dict(mean=[round(float(v), 4) for v in dw.mean(axis=0)], p999=[round(float(np.percentile(dw[:, c], 99.9)), 2) for c in range(3)], largest=[round(float(v), 2) for v in dw.max(axis=0)])
    dmax = diff.max(axis=2); dmax[~weapon_f] = 0
    order = np.argsort(dmax.ravel())[::-1][:8]
    worst = [dict(frame_xy=[int(i % aw), int(i // aw)], hires_xy=[int(round(f2h(i % aw))), int(round(f2h(i // aw)))], levels=round(float(dmax.ravel()[i]), 2)) for i in order]
    num['reduced_area_vs_approved'] = dict(weapon_px=int(weapon_f.sum()), weapon_is='approved pixels that are not exactly 110,110,112', per_channel_rgb=per,
        worst_channel=dict(mean=max(per['mean']), p999=max(per['p999']), largest=max(per['largest'])), limits=dict(mean=0.30, p999=2.5, largest=12),
        px_over_12=int((dmax > 12).sum()), worst_places=worst,
        maker=meas.get('reduced_vs_approved', {}))
    # ground outside the outline: approved ground pixels whose reduced picture differs
    num['approved_ground_px_where_reduced_differs_by_more_than_1'] = int(((diff.max(axis=2) > 1) & ~weapon_f).sum())
    del diff, dw, dmax
    # ---- overshoot against the approved picture's local range (3x3 frame px)
    U = enlarge(A, (Ww, Hh))
    k3 = np.ones((3, 3), np.uint8)
    mx = cv2.dilate(An, k3); mn = cv2.erode(An, k3)
    fy = np.clip(np.round(h2f(np.arange(Hh))).astype(int), 0, ah - 1); fx = np.clip(np.round(h2f(np.arange(Ww))).astype(int), 0, aw - 1)
    wm = M1 >= 128; nw = int(wm.sum())
    over = np.zeros((Hh, Ww), np.int16); under = np.zeros((Hh, Ww), np.int16)
    overU = np.zeros((Hh, Ww), np.int16); underU = np.zeros((Hh, Ww), np.int16)   # the same test on the approved picture plainly enlarged
    for y0 in range(0, Hh, 800):
        sl = slice(y0, min(Hh, y0 + 800))
        hh = H[sl].astype(np.int16)
        over[sl] = (hh - mx[fy[sl]][:, fx].astype(np.int16)).max(axis=2)
        under[sl] = (mn[fy[sl]][:, fx].astype(np.int16) - hh).max(axis=2)
        uu = U[sl].astype(np.int16)
        overU[sl] = (uu - mx[fy[sl]][:, fx].astype(np.int16)).max(axis=2)
        underU[sl] = (mn[fy[sl]][:, fx].astype(np.int16) - uu).max(axis=2)
    over[~wm] = 0; under[~wm] = 0; overU[~wm] = 0; underU[~wm] = 0
    oc, on = clusters(((over > 24) | (under > 24)).astype(np.uint8), grow=15, top=8, least=6)
    num['overshoot'] = dict(weapon_px_hires=nw, brighter_by_more_than_12=round(float((over > 12).sum()) / nw, 5), darker_by_more_than_12=round(float((under > 12).sum()) / nw, 5),
        brighter_by_more_than_24=round(float((over > 24).sum()) / nw, 5), darker_by_more_than_24=round(float((under > 24).sum()) / nw, 5),
        largest_brighter=int(over.max()), largest_darker=int(under.max()), densest_places_over_24=oc, places_over_24=on, maker=meas.get('overshoot', {}))
    ov24 = ((over > 24) | (under > 24))
    uo = dict(brighter_by_more_than_12=round(float((overU > 12).sum()) / nw, 5), darker_by_more_than_12=round(float((underU > 12).sum()) / nw, 5),
              brighter_by_more_than_24=round(float((overU > 24).sum()) / nw, 5), darker_by_more_than_24=round(float((underU > 24).sum()) / nw, 5), largest_brighter=int(overU.max()), largest_darker=int(underU.max()))
    del mx, mn
    # ---- step 3: masks
    mk = {}
    labP, stP, cenP, idP = closed_regions(ground.astype(np.uint8))
    mk['closed_ground_regions_picture_exact_ground'] = region_counts(stP, idP)
    flagged = []; spots = []
    for name, M in (('mask', M1), ('closed_mask', M2)):
        r = {}
        labM, stM, cenM, idM = closed_regions((M < 128).astype(np.uint8))
        r['closed_regions_below_half_cover'] = region_counts(stM, idM)
        labZ, stZ, cenZ, idZ = closed_regions((M == 0).astype(np.uint8))
        r['closed_regions_mask_0'] = region_counts(stZ, idZ); del labZ
        # picture holes that the mask does not open
        shut = []
        for i in idP:
            x, y, w, h, a = stP[i]
            if a < 25: continue
            sel = labP[y:y + h, x:x + w] == i
            share = float((M[y:y + h, x:x + w][sel] < 128).mean())
            if share < 0.5: shut.append(dict(box=[int(x), int(y), int(x + w), int(y + h)], px=int(a), share_open_in_mask=round(share, 2)))
        r['picture_holes_25px_up_not_open_in_mask'] = dict(n=len(shut), largest=sorted(shut, key=lambda t: -t['px'])[:12])
        # mask holes where the picture is not ground
        wrong = []
        for i in idM:
            x, y, w, h, a = stM[i]
            if a < 25: continue
            sel = labM[y:y + h, x:x + w] == i
            share = float(ground[y:y + h, x:x + w][sel].mean())
            if share < 0.5: wrong.append(dict(box=[int(x), int(y), int(x + w), int(y + h)], px=int(a), share_exact_ground_in_picture=round(share, 2)))
            if name == 'mask': spots.append((float(cenM[i][0]), float(cenM[i][1]), 10))
        r['mask_holes_25px_up_where_picture_is_not_ground'] = dict(n=len(wrong), largest=sorted(wrong, key=lambda t: -t['px'])[:12])
        for t in shut + wrong: flagged.append(((t['box'][0] + t['box'][2]) / 2.0, (t['box'][1] + t['box'][3]) / 2.0, 1000 if t['px'] >= 100 else 100))
        del labM
        # islands
        for lvl, key in ((1, 'pieces_mask_over_0'), (128, 'pieces_at_half_cover')):
            n, lab, st, _ = cv2.connectedComponentsWithStats((M >= lvl).astype(np.uint8), connectivity=8)
            ids = [i for i in range(1, n)]
            ids.sort(key=lambda i: -st[i, 4])
            isl = []; bare = 0
            for i in ids[1:]:
                x, y, w, h, a = st[i]
                sel = lab[y:y + h, x:x + w] == i
                notg = int((~ground[y:y + h, x:x + w][sel]).sum())
                if notg == 0: bare += 1
                isl.append(dict(box=[int(x), int(y), int(x + w), int(y + h)], px=int(a), picture_px_not_ground=notg))
            r[key] = dict(pieces=len(ids), islands=len(isl), islands_on_bare_ground=bare, largest_islands=isl[:8],
                          islands_by_size=dict(px1_to_4=sum(1 for t in isl if t['px'] <= 4), px5_to_24=sum(1 for t in isl if 5 <= t['px'] < 25), px25_up=sum(1 for t in isl if t['px'] >= 25)),
                          islands_on_bare_ground_list=[t for t in isl if t['picture_px_not_ground'] == 0][:12])
            if lvl == 128:
                for t in isl[:20]: flagged.append(((t['box'][0] + t['box'][2]) / 2.0, (t['box'][1] + t['box'][3]) / 2.0, 200 if t['picture_px_not_ground'] == 0 else 20))
            del lab
        # edge: weapon colour outside the half-cover edge, ground inside it
        offg = np.abs(H.astype(np.int16) - G_RGB.astype(np.int16)).max(axis=2)
        d_out = cv2.distanceTransform((M < 128).astype(np.uint8), cv2.DIST_L2, 5)
        fr2 = (d_out > 2) & (offg > 12); fr3 = (d_out > 3) & (offg > 12)
        c3, n3 = clusters(fr3.astype(np.uint8), grow=9, top=8, least=1)
        offU = np.abs(U.astype(np.int16) - G_RGB.astype(np.int16)).max(axis=2)
        r['weapon_colour_outside_half_cover_edge'] = dict(rule='picture more than 12 levels off the ground AND farther outside the edge than N px', px_farther_than_2=int(fr2.sum()), px_farther_than_3=int(fr3.sum()),
                                                          same_count_in_approved_enlarged_farther_than_3=int(((d_out > 3) & (offU > 12)).sum()), px_farther_than_3_over_30_levels=int(((d_out > 3) & (offg > 30)).sum()),
                                                          same_in_approved_enlarged_over_30_levels=int(((d_out > 3) & (offU > 30)).sum()),
                                                          largest_off_ground_farther_than_3=int(offg[d_out > 3].max()) if (d_out > 3).any() else 0, places_farther_than_3=c3, n_places=n3)
        for t in c3[:4]: flagged.append(((t['box'][0] + t['box'][2]) / 2.0, (t['box'][1] + t['box'][3]) / 2.0, 500))
        del d_out, fr2, fr3, offU
        d_in = cv2.distanceTransform((M >= 128).astype(np.uint8), cv2.DIST_L2, 5)
        bite = (d_in > 3) & ground
        cb, nb = clusters(bite.astype(np.uint8), grow=5, top=8, least=5)
        r['exact_ground_inside_half_cover_edge'] = dict(rule='picture exactly 110,110,112 AND farther inside the edge than 3 px; places of 5 px or more listed', px=int(bite.sum()), places=cb, n_places=nb)
        for t in cb[:4]: flagged.append(((t['box'][0] + t['box'][2]) / 2.0, (t['box'][1] + t['box'][3]) / 2.0, 500))
        if name == 'mask':
            band = (d_in > 0) & (d_in <= 3); nb_ = max(1, int(band.sum()))
            num['overshoot']['outline_band_3px'] = dict(px=nb_, what='weapon pixels within 3 px inside the half-cover edge; share beyond the approved 3x3 range; second number: the approved picture plainly enlarged',
                darker_by_more_than_12=[round(float((under[band] > 12).sum()) / nb_, 4), round(float((underU[band] > 12).sum()) / nb_, 4)],
                darker_by_more_than_24=[round(float((under[band] > 24).sum()) / nb_, 4), round(float((underU[band] > 24).sum()) / nb_, 4)],
                brighter_by_more_than_12=[round(float((over[band] > 12).sum()) / nb_, 4), round(float((overU[band] > 12).sum()) / nb_, 4)],
                brighter_by_more_than_24=[round(float((over[band] > 24).sum()) / nb_, 4), round(float((overU[band] > 24).sum()) / nb_, 4)])
            del band
            thin = ((d_in > 0) & (d_in <= 3.5) & (d_in >= cv2.dilate(d_in, np.ones((3, 3), np.uint8)) - 1e-3)).astype(np.uint8)
            ys, xs = np.where(thin)
            step = max(1, len(xs) // 4000)
            for x, y in zip(xs[::step], ys[::step]): spots.append((float(x), float(y), 0.02 * step))
        del d_in, bite, offg
        mk[name] = r
    del labP, over, under, overU, underU
    num['masks'] = mk
    num['overshoot']['approved_plainly_enlarged_same_test'] = uo
    # ---- tiles
    wy, wx = np.where((M1 > 0) | ~ground)
    bx0, bx1, by0, by1 = int(wx.min()), int(wx.max()) + 1, int(wy.min()), int(wy.max()) + 1
    num['weapon_box_hires'] = [bx0, by0, bx1, by1]
    xs = grid(bx0, bx1, PW, Ww); ys = grid(by0, by1, PH, Hh)
    secs = meas.get('sections', [])
    sec_x = sorted(set(round(f2h(v), 1) for s in secs for v in (s['box_frame'][0], s['box_frame'][2])))
    sec_y = sorted(set(round(f2h(v), 1) for s in secs for v in (s['box_frame'][1], s['box_frame'][3])))
    if (sec_y and max(sec_y) > Hh + 2) or (sec_x and max(sec_x) > Ww + 2):
        # lying picture: the maker's section boxes are in upright order (x and y swapped); reported by sweetheart_a_worker on BD201
        sec_x, sec_y = sec_y, sec_x
    areas_h = [[f2h(a['box'][0]), f2h(a['box'][1]), f2h(a['box'][2]), f2h(a['box'][3])] for a in meas.get('enlarged_only_areas', [])]
    num['enlarged_only_areas_hires'] = [[int(round(v)) for v in b] for b in areas_h]
    num['section_borders_hires'] = dict(x=sec_x, y=sec_y)
    lines = ['# %s tiles (look at every one, in this order)' % code, '', 'Pane 590 x 930 hi-res px at 100 %; left approved x 5/3, right hi-res. Yellow ticks: a section box border. Cyan brackets: an enlarged-only area.', '',
             '| file | hi-res box | weapon px | section borders in it (x; y) | enlarged-only areas | px over 24 beyond the approved range |', '|---|---|---|---|---|---|']
    made = 0; skipped = 0
    for r, y0 in enumerate(ys):
        for c, x0 in enumerate(xs):
            wp = int(((M1[y0:y0 + PH, x0:x0 + PW] > 0) | ~ground[y0:y0 + PH, x0:x0 + PW]).sum())
            if wp == 0: skipped += 1; continue
            img, box = pair(U, H, x0, y0, '%s r%d c%d' % (code, r + 1, c + 1), areas_h, sec_x, sec_y)
            name = 'tiles/%s_r%d_c%d.jpg' % (code, r + 1, c + 1)
            save(img, od + name); made += 1
            inx = [v for v in sec_x if box[0] <= v < box[2]]; iny = [v for v in sec_y if box[1] <= v < box[3]]
            ars = [i + 1 for i, b in enumerate(areas_h) if b[2] > box[0] and b[0] < box[2] and b[3] > box[1] and b[1] < box[3]]
            lines.append('| %s | %s | %d | %s; %s | %s | %d |' % (name, list(box), wp, inx, iny, ars, int(ov24[box[1]:box[3], box[0]:box[2]].sum())))
    num['tiles'] = dict(made=made, skipped_no_weapon=skipped, grid_cols=len(xs), grid_rows=len(ys), pane_wh=[PW, PH], least_overlap=OV)
    # ---- mask overview
    m = 40
    cx0, cy0, cx1, cy1 = max(0, bx0 - m), max(0, by0 - m), min(Ww, bx1 + m), min(Hh, by1 + m)
    s = min(1.0, math.sqrt(1.10e6 / float((cx1 - cx0) * (cy1 - cy0))))
    sz = (max(1, int((cx1 - cx0) * s)), max(1, int((cy1 - cy0) * s)))
    ov_img = cv2.resize(H[cy0:cy1, cx0:cx1], sz, interpolation=cv2.INTER_AREA)
    for M, col in ((M2, (255, 0, 255)), (M1, (0, 255, 0))):
        mr = (cv2.resize(M[cy0:cy1, cx0:cx1], sz, interpolation=cv2.INTER_AREA) >= 128).astype(np.uint8)
        edge = (cv2.dilate(mr, np.ones((3, 3), np.uint8)) > 0) & (mr == 0)
        ov_img[edge] = col
    save(np.vstack([header(sz[0], '%s masks, reduced x %.3f, box [%d, %d, %d, %d]  green: outline mask  magenta: closed mask where it differs' % (code, s, cx0, cy0, cx1, cy1)), ov_img]), od + 'mask/overview.jpg')
    num['mask_overview'] = dict(scale=round(s, 4), box=[cx0, cy0, cx1, cy1])
    # ---- mask spots at 100 %
    SW, SH = 590, 460
    score = {}
    for (x, y, wgt) in spots + flagged:
        key = (int(x) // SW, int(y) // SH); score[key] = score.get(key, 0) + wgt
    best = sorted(score.items(), key=lambda t: -t[1])[:8]
    num['mask_spots'] = []
    e1 = (cv2.dilate((M1 >= 128).astype(np.uint8), k3) > 0) & (M1 < 128)
    e2 = (cv2.dilate((M2 >= 128).astype(np.uint8), k3) > 0) & (M2 < 128)
    rows = []
    for (kx, ky), sc in best:
        x0 = min(Ww - SW, kx * SW); y0 = min(Hh - SH, ky * SH)
        plain = H[y0:y0 + SH, x0:x0 + SW].copy(); ovl = plain.copy()
        ovl[e2[y0:y0 + SH, x0:x0 + SW]] = (255, 0, 255); ovl[e1[y0:y0 + SH, x0:x0 + SW]] = (0, 255, 0)
        body = np.hstack([plain, np.zeros((SH, GAP, 3), np.uint8), ovl])
        rows.append(np.vstack([header(body.shape[1], '%s mask spot, hi-res box [%d, %d, %d, %d] 100 %%  LEFT plain  RIGHT edges on the first pixel outside: green mask, magenta closed mask' % (code, x0, y0, x0 + SW, y0 + SH)), body]))
        num['mask_spots'].append(dict(box=[x0, y0, x0 + SW, y0 + SH], score=round(sc, 1)))
    for i in range(0, len(rows), 2):
        save(np.vstack(rows[i:i + 2]), od + 'mask/spot_%d.jpg' % (i // 2 + 1))
    lines += ['', 'Mask pictures: mask/overview.jpg, then mask/spot_1.jpg to spot_%d.jpg (two places each). Flagged places and numbers: numbers.json.' % ((len(rows) + 1) // 2)]
    open(od + 'tiles.md', 'w').write('\n'.join(lines) + '\n')
    json.dump(num, open(od + 'numbers.json', 'w'), indent=1)
    # ---- short print
    ra = num['reduced_area_vs_approved']; o = num['overshoot']
    print('%s  size %s (5/3 of approved: %s)  corners %s' % (code, num['size_wh'], num['size_is_5_3'], num['corners_rgb']))
    print('mask 0 but picture not ground (mask, closed): %s' % num['mask_0_but_picture_not_ground_px'])
    print('reduced (INTER_AREA) against approved, %d weapon px, worst channel: mean %.3f  99.9th %.2f  largest %.2f  (limits 0.30, 2.5, 12); px over 12: %d; worst places (hi-res x,y, levels): %s'
          % (ra['weapon_px'], ra['worst_channel']['mean'], ra['worst_channel']['p999'], ra['worst_channel']['largest'], ra['px_over_12'], [(w['hires_xy'], w['levels']) for w in ra['worst_places'][:4]]))
    print('overshoot beyond the approved 3x3 range: >12 brighter %.2f %% darker %.2f %%; >24 brighter %.3f %% darker %.3f %%; largest +%d / -%d; densest places over 24: %s'
          % (100 * o['brighter_by_more_than_12'], 100 * o['darker_by_more_than_12'], 100 * o['brighter_by_more_than_24'], 100 * o['darker_by_more_than_24'], o['largest_brighter'], o['largest_darker'], [(t['px'], t['box']) for t in oc[:5]]))
    ob = o['outline_band_3px']
    print('  the approved picture plainly enlarged, same test: >12 brighter %.2f %% darker %.2f %%; >24 brighter %.3f %% darker %.3f %%; largest +%d / -%d' % (100 * uo['brighter_by_more_than_12'], 100 * uo['darker_by_more_than_12'], 100 * uo['brighter_by_more_than_24'], 100 * uo['darker_by_more_than_24'], uo['largest_brighter'], uo['largest_darker']))
    print('  outline band (3 px inside the edge, %d px), hi-res / approved enlarged: darker >12 %.1f %% / %.1f %%, darker >24 %.2f %% / %.2f %%, brighter >12 %.1f %% / %.1f %%, brighter >24 %.2f %% / %.2f %%'
          % (ob['px'], 100 * ob['darker_by_more_than_12'][0], 100 * ob['darker_by_more_than_12'][1], 100 * ob['darker_by_more_than_24'][0], 100 * ob['darker_by_more_than_24'][1], 100 * ob['brighter_by_more_than_12'][0], 100 * ob['brighter_by_more_than_12'][1], 100 * ob['brighter_by_more_than_24'][0], 100 * ob['brighter_by_more_than_24'][1]))
    print('closed ground regions, picture (exact ground): %s' % mk['closed_ground_regions_picture_exact_ground'])
    for name in ('mask', 'closed_mask'):
        r = mk[name]
        print('%s: closed regions below half cover %s; at mask 0 %s' % (name, r['closed_regions_below_half_cover'], r['closed_regions_mask_0']))
        print('  picture holes (25 px up) not open in it: %d %s' % (r['picture_holes_25px_up_not_open_in_mask']['n'], [(t['px'], t['box']) for t in r['picture_holes_25px_up_not_open_in_mask']['largest'][:4]]))
        print('  its holes (25 px up) where the picture is not ground: %d %s' % (r['mask_holes_25px_up_where_picture_is_not_ground']['n'], [(t['px'], t['box']) for t in r['mask_holes_25px_up_where_picture_is_not_ground']['largest'][:4]]))
        print('  pieces at half cover %d (islands %d: sizes %s; on bare ground %d %s; largest %s); pieces over 0: %d (islands on bare ground %d)' % (r['pieces_at_half_cover']['pieces'], r['pieces_at_half_cover']['islands'], r['pieces_at_half_cover']['islands_by_size'], r['pieces_at_half_cover']['islands_on_bare_ground'],
              [(t['px'], t['box']) for t in r['pieces_at_half_cover']['islands_on_bare_ground_list'][:3]], [(t['px'], t['box']) for t in r['pieces_at_half_cover']['largest_islands'][:3]], r['pieces_mask_over_0']['pieces'], r['pieces_mask_over_0']['islands_on_bare_ground']))
        w = r['weapon_colour_outside_half_cover_edge']; b = r['exact_ground_inside_half_cover_edge']
        print('  weapon colour (>12 off ground) outside the edge by more than 2 px: %d, more than 3 px: %d (approved enlarged, same test: %d; over 30 levels: %d against %d) %s; exact ground more than 3 px inside: %d px, places of 5 px up: %d %s'
              % (w['px_farther_than_2'], w['px_farther_than_3'], w['same_count_in_approved_enlarged_farther_than_3'], w['px_farther_than_3_over_30_levels'], w['same_in_approved_enlarged_over_30_levels'], [(t['px'], t['box']) for t in w['places_farther_than_3'][:3]], b['px'], b['n_places'], [(t['px'], t['box']) for t in b['places'][:3]]))
    print('tiles: %d made, %d skipped (no weapon), grid %d x %d; mask pictures: overview + %d spot pictures; enlarged-only areas: %d; list in %stiles.md' % (made, skipped, len(xs), len(ys), (len(rows) + 1) // 2, len(areas_h), od))


def main_extra(code, what, x, y, name):
    H, A, M1, M2, meas, files = load(code)
    Hh, Ww = H.shape[:2]
    od = '%s/%s/' % (OUT, code)
    if what in ('zoom', 'pair'):
        U = enlarge(A, (Ww, Hh))
        if what == 'zoom':
            img, box = pair(U, H, x - PW // 6, y - PH // 6, '%s zoom' % code, k=3)
        else:
            img, box = pair(U, H, x, y, '%s pair' % code)
        p = od + 'extra/%s_%s.jpg' % (what, name or '%d_%d' % (x, y))
    elif what == 'mz':
        k = 3; sw, sh = PW // k, PH // k
        x0 = int(max(0, min(Ww - sw, x - sw // 2))); y0 = int(max(0, min(Hh - sh, y - sh // 2)))
        plain = np.repeat(np.repeat(H[y0:y0 + sh, x0:x0 + sw], k, 0), k, 1).copy(); ovl = plain.copy()
        for M, col in ((M2, (255, 0, 255)), (M1, (0, 255, 0))):
            up = np.repeat(np.repeat((M[y0:y0 + sh, x0:x0 + sw] >= 128).astype(np.uint8), k, 0), k, 1)
            ovl[(up > 0) & (cv2.erode(up, np.ones((3, 3), np.uint8)) == 0)] = col
        body = np.hstack([plain, np.zeros((plain.shape[0], GAP, 3), np.uint8), ovl]); box = (x0, y0, x0 + sw, y0 + sh)
        img = np.vstack([header(body.shape[1], '%s mask zoom, hi-res box [%d, %d, %d, %d] 300 %%  LEFT plain  RIGHT half-cover edges, inner third of the edge pixel: green mask, magenta closed' % ((code,) + box)), body])
        p = od + 'extra/mz_%s.jpg' % (name or '%d_%d' % (x, y))
    else:
        raise SystemExit('unknown: ' + what)
    save(img, p); print(p, 'hi-res box', list(box))


if __name__ == '__main__':
    if len(sys.argv) == 2: main_all(sys.argv[1])
    elif len(sys.argv) >= 5: main_extra(sys.argv[1], sys.argv[2], int(float(sys.argv[3])), int(float(sys.argv[4])), sys.argv[5] if len(sys.argv) > 5 else '')
    else: print(open(__file__).read().split('\n#\n')[0])
