# job C part f: of the ground-side pixels over 30 beyond the approved picture's values in a box, how many are paler than the ground. Reads only.
import json, os, glob, numpy as np, cv2
B = '/home/user/workspace/access-test/lead/references/build-aids'; I = json.load(open(B + '/index.json')); BEF = '/home/user/workspace/mw/hires/second/mendcheck/before/'
def rgb(p): return cv2.imread(p, cv2.IMREAD_COLOR)[:, :, ::-1]
J = [('TR251', [1630, 6030, 2040, 6135], 0), ('BD197', [3160, 5880, 3520, 5940], 0), ('SW127', [1515, 5945, 1995, 6147], 1), ('BD77', [2243, 5901, 2669, 6147], 1), ('TR94', [1500, 5890, 2160, 6165], 1)]
out = {}
for c, (x0, y0, x1, y1), before in J:
    w = I['weapons'][c]; d = B + '/' + w['folder'].rstrip('/') + '/'; v = w['views']['front']
    if before: P = rgb([f for f in glob.glob(BEF + c + '/*3600x6400.png') if 'mask' not in f][0])
    else: P = rgb(d + v['picture_hires'])
    A = np.ascontiguousarray(rgb(os.path.normpath(d + v['picture']))); m = cv2.imread(d + v['mask_hires'], cv2.IMREAD_GRAYSCALE)
    k = np.ones((3, 3), np.uint8); ys = np.arange(y0, y1) * 3 // 5; xs = np.arange(x0, x1) * 3 // 5
    hi = cv2.dilate(A, k)[ys[:, None], xs[None, :]].astype(np.int16); lo = cv2.erode(A, k)[ys[:, None], xs[None, :]].astype(np.int16)
    q = P[y0:y1, x0:x1].astype(np.int16); ex = np.maximum((q - hi).max(axis=2), (lo - q).max(axis=2)); sel = (m[y0:y1, x0:x1] < 128) & (ex > 30)
    s = q.sum(axis=2)[sel]
    out[c] = dict(box=[x0, y0, x1, y1], picture='before the mend' if before else 'as it is', px=int(sel.sum()), paler_than_ground=int((s > 332).sum()), darker_than_ground=int((s < 332).sum()), same_sum=int((s == 332).sum()),
                  mask_values=sorted(set(int(t) for t in m[y0:y1, x0:x1][sel]))[:12])
    print(c, out[c], flush=True)
json.dump(out, open('res_fpale.json', 'w'), indent=1)
