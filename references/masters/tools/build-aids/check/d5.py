# job D part d: TR157's two named boxes: ground-side pixels over 30 beyond the approved values, pure-black pixels the plain enlargement has not, lock largest. Reads only.
import json, os, numpy as np, cv2
B = '/home/user/workspace/access-test/lead/references/build-aids'; I = json.load(open(B + '/index.json'))
def rgb(p): return cv2.imread(p, cv2.IMREAD_COLOR)[:, :, ::-1]
def red25(P):
    P = P.astype(np.int32); H, Wd = P.shape[:2]; R = P.reshape(H // 5, 5, Wd, 3)
    Y = np.stack([3 * R[:, 0] + 2 * R[:, 1], R[:, 1] + 3 * R[:, 2] + R[:, 3], 2 * R[:, 3] + 3 * R[:, 4]], 1).reshape(H // 5 * 3, Wd, 3)
    C = Y.reshape(Y.shape[0], Wd // 5, 5, 3)
    return np.stack([3 * C[:, :, 0] + 2 * C[:, :, 1], C[:, :, 1] + 3 * C[:, :, 2] + C[:, :, 3], 2 * C[:, :, 3] + 3 * C[:, :, 4]], 2).reshape(Y.shape[0], Wd // 5 * 3, 3)
c = 'TR157'; w = I['weapons'][c]; d = B + '/' + w['folder'].rstrip('/') + '/'; v = w['views']['front']
P = rgb(d + v['picture_hires']); A = np.ascontiguousarray(rgb(os.path.normpath(d + v['picture']))); m = cv2.imread(d + v['mask_hires'], 0); am = cv2.imread(d + v['mask'], 0)
U = cv2.resize(A, (P.shape[1], P.shape[0]), interpolation=cv2.INTER_LANCZOS4); D = np.abs(red25(P) - 25 * A.astype(np.int32)).max(axis=2) * (am > 0)
k = np.ones((3, 3), np.uint8); HI = cv2.dilate(A, k); LO = cv2.erode(A, k); out = {}
for x0, y0, x1, y1 in ([860, 5890, 1070, 5990], [2600, 5880, 2810, 5980]):
    ys = np.arange(y0, y1) * 3 // 5; xs = np.arange(x0, x1) * 3 // 5
    hi = HI[ys[:, None], xs[None, :]].astype(np.int16); lo = LO[ys[:, None], xs[None, :]].astype(np.int16); q = P[y0:y1, x0:x1].astype(np.int16)
    ex = np.maximum((q - hi).max(axis=2), (lo - q).max(axis=2)); gs = m[y0:y1, x0:x1] < 128; s = q.sum(axis=2)
    black = (P[y0:y1, x0:x1] == 0).all(axis=2) & (U[y0:y1, x0:x1].max(axis=2) > 8)
    f = D[int(y0 * 0.6):-(-y1 * 3 // 5), int(x0 * 0.6):-(-x1 * 3 // 5)]
    out['%d,%d-%d,%d' % (x0, y0, x1, y1)] = dict(ground_side_over_30=int((gs & (ex > 30)).sum()), of_them_paler_than_ground=int((gs & (ex > 30) & (s > 332)).sum()), ground_side_over_10=int((gs & (ex > 10)).sum()),
        pure_black_where_plain_is_over_8=int(black.sum()), lock_largest_in_box=round(float(f.max()) / 25, 2), weapon_px_in_box_at_half_cover=int((~gs).sum()))
    print(out, flush=True)
out['whole_weapon_largest'] = round(float(D.max()) / 25, 2); print(out['whole_weapon_largest'])
json.dump(out, open('res_d5.json', 'w'), indent=1)
