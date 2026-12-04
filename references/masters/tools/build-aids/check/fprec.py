# job C part f: why my exact mean differs from the table's in the 4th decimal. Reads only.
import json, sys, numpy as np, cv2
sys.argv = sys.argv[:1] + ['none'] + sys.argv[1:]
B = '/home/user/workspace/access-test/lead/references/build-aids'; I = json.load(open(B + '/index.json'))
import importlib.util, os
def rgb(p): return cv2.imread(p, cv2.IMREAD_COLOR)[:, :, ::-1]
def red25(P):
    P = P.astype(np.int32); H, Wd = P.shape[:2]
    R = P.reshape(H // 5, 5, Wd, 3)
    Y = np.stack([3 * R[:, 0] + 2 * R[:, 1], R[:, 1] + 3 * R[:, 2] + R[:, 3], 2 * R[:, 3] + 3 * R[:, 4]], 1).reshape(H // 5 * 3, Wd, 3)
    C = Y.reshape(Y.shape[0], Wd // 5, 5, 3)
    return np.stack([3 * C[:, :, 0] + 2 * C[:, :, 1], C[:, :, 1] + 3 * C[:, :, 2] + C[:, :, 3], 2 * C[:, :, 3] + 3 * C[:, :, 4]], 2).reshape(Y.shape[0], Wd // 5 * 3, 3)
for c in sys.argv[2:]:
    w = I['weapons'][c]; d = B + '/' + w['folder'].rstrip('/') + '/'; v = w['views']['front']
    P = np.ascontiguousarray(rgb(d + v['picture_hires'])); A = np.ascontiguousarray(rgb(os.path.normpath(d + v['picture']))); wpn = cv2.imread(d + v['mask'], cv2.IMREAD_GRAYSCALE) > 0
    ex = red25(P) / 25.0
    f32 = cv2.resize(P.astype(np.float32), (A.shape[1], A.shape[0]), interpolation=cv2.INTER_AREA)
    f64 = cv2.resize(P.astype(np.float64), (A.shape[1], A.shape[0]), interpolation=cv2.INTER_AREA)
    out = {}
    for name, R in (('exact', ex), ('cv2 float32', f32), ('cv2 float64', f64)):
        dw = np.abs(R - A.astype(R.dtype))[wpn]
        out[name] = dict(mean_per_channel_same_type=[round(float(x), 5) for x in dw.mean(axis=0)], mean_per_channel_in_float64=[round(float(x), 5) for x in dw.astype(np.float64).mean(axis=0)],
                         p999=round(float(np.percentile(dw, 99.9, axis=0).max()), 3), largest=round(float(dw.max()), 3), over_12=int((dw.max(axis=1) > 12).sum()))
    out['largest_difference_cv2_float32_from_exact'] = float(np.abs(f32.astype(np.float64) - ex).max())
    print(c, json.dumps(out, indent=1), flush=True)
