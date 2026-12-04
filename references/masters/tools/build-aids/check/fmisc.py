# job C part f, small counts on single places. Reads only.
import json, os, glob, numpy as np, cv2
B = '/home/user/workspace/access-test/lead/references/build-aids'; I = json.load(open(B + '/index.json')); out = {}
def rgb(p): return cv2.imread(p, cv2.IMREAD_COLOR)[:, :, ::-1]
def files(c):
    w = I['weapons'][c]; d = B + '/' + w['folder'].rstrip('/') + '/'; v = w['views']['front']
    return d, v
G = np.array([110, 110, 112], np.uint8)
# BD191: the slit 198 px long, in the plain and in the closed mask; and the place the second look names in the old closed mask
d, v = files('BD191'); m = cv2.imread(d + v['mask_hires'], 0); cl = cv2.imread(d + v['mask_hires_closed'], 0)
def under(a, b): x0, y0, x1, y1 = b; return int((a[y0:y1 + 1, x0:x1 + 1] < 128).sum())
def runs(col):
    r = []; n = 0
    for t in col:
        if t: n += 1
        else:
            if n: r.append(n)
            n = 0
    if n: r.append(n)
    return sorted(r, reverse=True)[:4]
out['BD191'] = {'slit_box_1702_4372_1703_4570': dict(plain_under_half=under(m, [1702, 4372, 1703, 4570]), closed_under_half=under(cl, [1702, 4372, 1703, 4570]),
                   plain_longest_runs_down_column_1702=runs(m[4300:4650, 1702] < 128), plain_longest_runs_down_column_1703=runs(m[4300:4650, 1703] < 128),
                   closed_longest_runs_down_columns_1700_to_1704=[runs(cl[4300:4650, x] < 128) for x in range(1700, 1705)]),
                'old_closed_slit_box_1698_4028_1700_4111': dict(plain_under_half=under(m, [1698, 4028, 1700, 4111]), closed_under_half=under(cl, [1698, 4028, 1700, 4111]),
                   closed_longest_runs_down_columns_1697_to_1701=[runs(cl[3930:4330, x] < 128) for x in range(1697, 1702)], plain_longest_runs=[runs(m[3930:4330, x] < 128) for x in range(1697, 1702)])}
print('BD191', out['BD191'], flush=True)
# TR287: the island 1 px wide and 341 px long in the plain mask
d, v = files('TR287'); m = cv2.imread(d + v['mask_hires'], 0); cl = cv2.imread(d + v['mask_hires_closed'], 0)
n, lab, st, _ = cv2.connectedComponentsWithStats((m >= 128).astype(np.uint8), connectivity=8)
big = sorted([(int(st[i, cv2.CC_STAT_HEIGHT]), int(st[i, cv2.CC_STAT_WIDTH]), int(st[i, cv2.CC_STAT_AREA]), int(st[i, 0]), int(st[i, 1])) for i in range(1, n) if st[i, cv2.CC_STAT_AREA] < 5000], reverse=True)[:3]
out['TR287'] = dict(tallest_loose_pieces_of_the_plain_mask_height_width_area_x_y=big)
h, wd, a, x, y = big[0]; n2, lab2, st2, _ = cv2.connectedComponentsWithStats((cl >= 128).astype(np.uint8), connectivity=8)
out['TR287']['in_the_closed_mask_that_piece_belongs_to_a_piece_of_px'] = int(st2[lab2[y + h // 2, x + (wd - 1) // 2 if m[y + h // 2, x + (wd - 1) // 2] >= 128 else x], cv2.CC_STAT_AREA]) if True else None
print('TR287', out['TR287'], flush=True)
# BD197: the wedge between the thin cord and the tassel in the approved picture, frame x 231 to 241, y 2080 to 2153; and the thin hole
d, v = files('BD197'); A = rgb(os.path.normpath(d + v['picture'])); am = cv2.imread(d + v['mask'], 0); P = rgb(d + v['picture_hires']); m = cv2.imread(d + v['mask_hires'], 0); cl = cv2.imread(d + v['mask_hires_closed'], 0)
s = np.s_[2080:2154, 231:242]; ex = (A[s] == G).all(axis=2)
ys, xs = np.nonzero(ex)
out['BD197'] = dict(approved_px_of_exact_ground_in_the_wedge_box=int(ex.sum()), their_box=[int(xs.min()) + 231, int(ys.min()) + 2080, int(xs.max()) + 231, int(ys.max()) + 2080] if ex.any() else None,
                    approved_mask_values_on_them=sorted(set(int(t) for t in am[s][ex])), approved_mask_under_half_in_the_wedge_box=int((am[s] < 128).sum()),
                    grey_of_the_wedge_where_mask_is_255_lowest_highest=[int(A[s][am[s] == 255].min()), int(A[s][am[s] == 255].max())])
h = np.s_[3566:3578, 390:396]; exh = (P[h] == G).all(axis=2)
out['BD197'].update(hires_hole_box_390_3566_395_3577=dict(plain_under_half=int((m[h] < 128).sum()), closed_under_half=int((cl[h] < 128).sum()), picture_px_of_exact_ground=int(exh.sum()),
                    of_them_on_plain_mask_0=int((exh & (m[h] == 0)).sum()), of_them_on_closed_mask_0=int((exh & (cl[h] == 0)).sum()), of_them_on_closed_mask_255=int((exh & (cl[h] == 255)).sum())))
w = np.s_[3486:3672, 354:432]; exw = (P[w] == G).all(axis=2); out['BD197']['hires_px_of_exact_ground_in_354_3486_432_3672_that_lie_in_the_hole_box'] = [int(exw.sum()), int(exh.sum())]
print('BD197', out['BD197'], flush=True)
# SW216, SW187: the rim test of the second looks on the hi-res side, with the plain mask and with the closed mask as it is now
for c, old in (('SW216', [12876, 13155]), ('SW187', [15456, 15919])):
    d, v = files(c); P = rgb(d + v['picture_hires']); off = np.abs(P.astype(np.int16) - G.astype(np.int16)).max(axis=2) > 12; r = {'second_look_says_plain_closed': old}
    for name, f in (('plain', v['mask_hires']), ('closed', v['mask_hires_closed'])):
        mk = cv2.imread(d + f, 0); dist = cv2.distanceTransform((mk < 128).astype(np.uint8), cv2.DIST_L2, cv2.DIST_MASK_PRECISE)
        r[name] = {'farther_than_3_px': int((off & (dist > 3)).sum()), 'farther_than_3.5_px': int((off & (dist > 3.5)).sum()), 'at_3_px_or_more': int((off & (dist >= 3)).sum()), 'farther_than_4': int((off & (dist > 4)).sum())}
    out[c] = r; print(c, r, flush=True)
json.dump(out, open('res_fmisc.json', 'w'), indent=1)
