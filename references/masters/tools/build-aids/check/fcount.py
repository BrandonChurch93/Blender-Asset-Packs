# job C, part f: the numbers of the README's new paragraphs, counted on the package files with my own code.
# Reads only. Writes res_fcount.json in this folder.
# Definitions taken from the words of the tools (read, not run): plain enlargement = cv2 INTER_LANCZOS4 of the
# approved picture, rounded to 8 bits; local range = lowest/highest of the approved picture in 3x3 frame pixels;
# weapon pixels = approved mask over 0; true outside = ground regions at half cover of more than 600 px, joined edge to edge.
import json, os, sys, struct, glob, numpy as np, cv2
W = '/home/user/workspace'; B = W + '/access-test/lead/references/build-aids'
I = json.load(open(B + '/index.json')); G = np.array([110, 110, 112], np.int16)
BEF = W + '/mw/hires/second/mendcheck/before/'
BOX = {'SW127': [1515, 5945, 1995, 6147], 'BD77': [2243, 5901, 2669, 6147], 'TR94': [1500, 5890, 2160, 6165]}
OTHER = {'BD197': [3160, 5880, 3520, 5940], 'TR251': [1630, 6030, 2040, 6135], 'TR284': [1600, 6030, 1810, 6130]}

def rgb(p): return cv2.imread(p, cv2.IMREAD_COLOR)[:, :, ::-1]
def grey(p): return cv2.imread(p, cv2.IMREAD_GRAYSCALE)
def chunks(p):
    b = open(p, 'rb').read(); i = 8; t = []
    while i < len(b):
        n = struct.unpack('>I', b[i:i + 4])[0]; t.append(b[i + 4:i + 8].decode()); i += 12 + n
    return t

def red25(P):
    """25 x the picture reduced 5 to 3 by area averaging, in whole numbers."""
    P = P.astype(np.int32); H, Wd = P.shape[:2]
    R = P.reshape(H // 5, 5, Wd, 3)
    Y = np.stack([3 * R[:, 0] + 2 * R[:, 1], R[:, 1] + 3 * R[:, 2] + R[:, 3], 2 * R[:, 3] + 3 * R[:, 4]], 1).reshape(H // 5 * 3, Wd, 3)
    C = Y.reshape(Y.shape[0], Wd // 5, 5, 3)
    return np.stack([3 * C[:, :, 0] + 2 * C[:, :, 1], C[:, :, 1] + 3 * C[:, :, 2] + C[:, :, 3], 2 * C[:, :, 3] + 3 * C[:, :, 4]], 2).reshape(Y.shape[0], Wd // 5 * 3, 3)

def nums(D, sel):
    dw = D[sel]
    if not len(dw): return dict(px=0)
    mx = dw.max(axis=1)
    return dict(px=int(sel.sum()), mean=round(float(dw.mean(axis=0).max()) / 25, 4), p999=round(float(np.percentile(dw, 99.9, axis=0).max()) / 25, 3),
                largest=round(float(dw.max()) / 25, 2), px_over_12=int((mx > 300).sum()), px_at_exactly_12=int((mx == 300).sum()))

def lock(P, A, wpn, hbox=None):
    D = np.abs(red25(P) - 25 * A.astype(np.int32))
    r = dict(whole=nums(D, wpn))
    if hbox is not None:
        x0, y0, x1, y1 = hbox; f = np.zeros(wpn.shape, bool)
        f[max(0, int(y0 * 0.6) - 1):int(y1 * 0.6) + 2, max(0, int(x0 * 0.6) - 1):int(x1 * 0.6) + 2] = True
        r['inside_the_box'] = nums(D, wpn & f); r['outside_the_box'] = nums(D, wpn & ~f)
        g = np.zeros(wpn.shape, bool); g[int(y0 * 0.6):-(-y1 * 3 // 5), int(x0 * 0.6):-(-x1 * 3 // 5)] = True
        r['inside_the_box_no_margin'] = nums(D, wpn & g)
    return r

def up_nearest(a, H, Wd):
    return a[(np.arange(H) * 3 // 5)[:, None], (np.arange(Wd) * 3 // 5)[None, :]]

def prep(A, H, Wd):
    U = np.clip(cv2.resize(A.astype(np.float32), (Wd, H), interpolation=cv2.INTER_LANCZOS4) + 0.5, 0, 255).astype(np.uint8)
    k = np.ones((3, 3), np.uint8)
    hi = up_nearest(cv2.dilate(np.ascontiguousarray(A), k), H, Wd).astype(np.int16); lo = up_nearest(cv2.erode(np.ascontiguousarray(A), k), H, Wd).astype(np.int16)
    return U, lo, hi

def edge(P, U, lo, hi, m, boxes):
    q = P.astype(np.int16)
    over = (q - hi).max(axis=2); under = (lo - q).max(axis=2); beyond = np.maximum(over, under)
    slo = np.minimum(U, G.astype(np.uint8)).astype(np.int16); shi = np.maximum(U, G.astype(np.uint8)).astype(np.int16)
    outspan = np.maximum((q - shi).max(axis=2), (slo - q).max(axis=2))
    n, lab, st, _ = cv2.connectedComponentsWithStats((m < 128).astype(np.uint8), connectivity=4)
    big = st[:, cv2.CC_STAT_AREA] > 600; big[0] = False; outside = big[lab]; del lab
    ew = np.minimum(beyond, outspan) * outside
    black0 = (P == 0).all(axis=2); blk8 = black0 & (U.max(axis=2) > 8); blkU = black0 & ~(U == 0).all(axis=2)
    r = dict(stray_over_30_under_half_cover=int((ew > 30).sum()), stray_over_30_on_mask_0_or_1=int(((ew > 30) & (m <= 1)).sum()),
             stray_over_10_under_half_cover=int((ew > 10).sum()), stray_over_10_on_mask_0_or_1=int(((ew > 10) & (m <= 1)).sum()),
             pure_black_where_plain_is_over_8_whole=int(blk8.sum()), pure_black_that_plain_has_not_whole=int(blkU.sum()), boxes={})
    for name, (x0, y0, x1, y1) in boxes.items():
        s = np.s_[y0:y1, x0:x1]; gs = m[s] < 128
        r['boxes'][name] = dict(box=[x0, y0, x1, y1],
            ground_side_beyond_over_30=int((gs & (beyond[s] > 30)).sum()), of_them_paler_than_the_highest=int((gs & (over[s] > 30)).sum()), of_them_darker_than_the_lowest=int((gs & (under[s] > 30)).sum()),
            ground_side_beyond_over_10=int((gs & (beyond[s] > 10)).sum()),
            stray_over_30_under_half_cover=int((ew[s] > 30).sum()), stray_over_30_on_mask_0_or_1=int(((ew[s] > 30) & (m[s] <= 1)).sum()),
            pure_black_where_plain_is_over_8=int(blk8[s].sum()), pure_black_that_plain_has_not=int(blkU[s].sum()), pure_black=int(black0[s].sum()))
    return r

def small_pieces(c):
    r = {}
    for con in (8, 4):
        n, lab, st, _ = cv2.connectedComponentsWithStats((c >= 128).astype(np.uint8), connectivity=con)
        a = st[1:, cv2.CC_STAT_AREA]; r['joined_%d_way' % con] = dict(pieces=int(n - 1), under_200_px=int((a < 200).sum()))
    return r

out = {}; todo = sys.argv[1:] or list(I['weapons']) + ['BD195']
if os.path.exists('res_fcount.json'): out = json.load(open('res_fcount.json'))
for c in todo:
    if c == 'BD195':
        w = I['not_approved']['BD195']; d = B + '/' + w['folder'].rstrip('/') + '/'; fs = {r['file']: r['role'] for r in w['files']}
        out['BD195'] = dict(files=len(os.listdir(d)), bytes=sum(os.path.getsize(d + f) for f in os.listdir(d)), roles=sorted(set(fs.values())))
        def one(sub):
            h = [f for f in fs if sub in f]; assert len(h) == 1, (sub, h); return d + h[0]
        V = w['versions']; mA = grey(d + V['A']['mask_hires']); mB = grey(d + V['B']['mask_hires']); cA = grey(d + V['A']['mask_hires_closed']); cB = grey(d + V['B']['mask_hires_closed'])
        out['BD195']['masks_A_and_B_same_px'] = [bool((mA == mB).all()), bool((cA == cB).all())]; m = mA; cl = cA; del mB, cB
        am = grey(d + w['views']['front']['mask']); wpn = am > 0
        out['BD195']['weapon_px'] = int(wpn.sum()); out['BD195']['closed'] = dict(raised=int((cl > m).sum()), lowered=int((cl < m).sum()), small=small_pieces(cl), small_plain=small_pieces(m))
        for v in ('A', 'B'):
            P = rgb(d + V[v]['picture_hires']); A = rgb(d + V[v]['final_picture']); U, lo, hi = prep(A, *P.shape[:2])
            r = dict(lock=lock(P, A, wpn), edge=edge(P, U, lo, hi, m, {}), raised_on_exact_ground=int(((cl > m) & (P == G.astype(np.uint8)).all(axis=2)).sum()))
            D = np.abs(red25(P) - 25 * A.astype(np.int32)).max(axis=2) * wpn; ys, xs = np.nonzero(D > 300)
            r['over_12_frame_px'] = [[int(x), int(y), round(float(D[y, x]) / 25, 2), int(am[y, x])] for y, x in zip(ys, xs)]
            out['BD195'][v] = r; print('BD195', v, json.dumps(r)[:900], flush=True)
        json.dump(out, open('res_fcount.json', 'w'), indent=1); continue
    w = I['weapons'][c]; d = B + '/' + w['folder'].rstrip('/') + '/'; v = w['views']['front']
    P = rgb(os.path.normpath(d + v['picture_hires'])); m = grey(d + v['mask_hires']); cl = grey(d + v['mask_hires_closed'])
    A = rgb(os.path.normpath(d + v['picture'])); am = grey(d + v['mask']); wpn = am > 0
    meas = json.load(open(glob.glob(glob.escape(d) + '*measures.json')[0]))
    r = dict(weapon_px=int(wpn.sum()), weapon_px_in_measures=meas['reduced_vs_approved']['weapon_px'], hires_size=[P.shape[1], P.shape[0]],
             chunks={k: sorted(set(chunks(os.path.normpath(d + v[k])))) for k in ('picture_hires', 'mask_hires', 'mask_hires_closed')})
    exact = (P == G.astype(np.uint8)).all(axis=2); raised = cl > m
    r['closed'] = dict(raised=int(raised.sum()), lowered=int((cl < m).sum()), raised_on_exact_ground=int((raised & exact).sum()), small=small_pieces(cl), small_plain=small_pieces(m))
    r['lock'] = lock(P, A, wpn, BOX.get(c) or OTHER.get(c))
    U, lo, hi = prep(A, *P.shape[:2])
    boxes = {}
    if c in BOX: boxes['mended'] = BOX[c]
    if c in OTHER: boxes['named'] = OTHER[c]
    r['edge'] = edge(P, U, lo, hi, m, boxes)
    if c in BOX:
        bp = glob.glob(BEF + c + '/*3600x6400.png'); bp = [f for f in bp if 'mask' not in f]; assert len(bp) == 1, bp
        Pb = rgb(bp[0]); r['before'] = dict(lock=lock(Pb, A, wpn, BOX[c]), edge=edge(Pb, U, lo, hi, m, boxes))
        ch = (P != Pb).any(axis=2); x0, y0, x1, y1 = BOX[c]; ib = np.zeros(ch.shape, bool); ib[y0:y1, x0:x1] = True
        r['mend'] = dict(changed_px=int(ch.sum()), changed_outside_the_box=int((ch & ~ib).sum()), changed_at_half_cover_or_more=int((ch & (m >= 128)).sum()), changed_under_half_cover=int((ch & (m < 128)).sum()))
    out[c] = r; print(c, json.dumps(r)[:1500], flush=True)
    json.dump(out, open('res_fcount.json', 'w'), indent=1)
