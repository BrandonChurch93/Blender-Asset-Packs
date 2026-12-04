# job C part f: the frame pixels over 12 before the mend: do they lie on the outline of the approved cut-out? Reads only.
import json, os, glob, numpy as np, cv2
B = '/home/user/workspace/access-test/lead/references/build-aids'; I = json.load(open(B + '/index.json')); BEF = '/home/user/workspace/mw/hires/second/mendcheck/before/'
def rgb(p): return cv2.imread(p, cv2.IMREAD_COLOR)[:, :, ::-1]
def red25(P):
    P = P.astype(np.int32); H, Wd = P.shape[:2]; R = P.reshape(H // 5, 5, Wd, 3)
    Y = np.stack([3 * R[:, 0] + 2 * R[:, 1], R[:, 1] + 3 * R[:, 2] + R[:, 3], 2 * R[:, 3] + 3 * R[:, 4]], 1).reshape(H // 5 * 3, Wd, 3)
    C = Y.reshape(Y.shape[0], Wd // 5, 5, 3)
    return np.stack([3 * C[:, :, 0] + 2 * C[:, :, 1], C[:, :, 1] + 3 * C[:, :, 2] + C[:, :, 3], 2 * C[:, :, 3] + 3 * C[:, :, 4]], 2).reshape(Y.shape[0], Wd // 5 * 3, 3)
out = {}; k = np.ones((3, 3), np.uint8)
for c in ('SW127', 'BD77', 'TR94'):
    w = I['weapons'][c]; d = B + '/' + w['folder'].rstrip('/') + '/'; v = w['views']['front']
    A = rgb(os.path.normpath(d + v['picture'])); am = cv2.imread(d + v['mask'], 0); lo = cv2.erode(am, k); r = {}
    for name, p in (('before', [f for f in glob.glob(BEF + c + '/*3600x6400.png') if 'mask' not in f][0]), ('after', d + v['picture_hires'])):
        D = np.abs(red25(rgb(p)) - 25 * A.astype(np.int32)).max(axis=2) * (am > 0); ys, xs = np.nonzero(D > 300)
        r[name] = dict(px_over_12=len(ys), with_a_px_under_half_cover_in_its_3x3=int((lo[ys, xs] < 128).sum()), with_a_px_of_mask_0_in_its_3x3=int((lo[ys, xs] == 0).sum()), with_a_px_under_255_in_its_3x3=int((lo[ys, xs] < 255).sum()),
                       frame_rows=[int(ys.min()), int(ys.max())], px=[[int(x), int(y), round(float(D[y, x]) / 25, 2), int(am[y, x]), int(lo[y, x])] for y, x in zip(ys, xs)][:8] if name == 'before' else None)
    out[c] = r; print(c, r, flush=True)
json.dump(out, open('res_fbefore.json', 'w'), indent=1)
