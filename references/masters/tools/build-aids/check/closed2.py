# the closed-for-tracing hi-res mask, reduced 5-to-3 by area, against the approved-picture mask of the package (the notes' own comparison is at frame size)
import json, numpy as np, cv2
W = '/home/user/workspace'; B = W + '/access-test/lead/references/build-aids'; WP = json.load(open(B + '/index.json'))['weapons']; out = {}
for c, w in WP.items():
    v = w['views']['front']; a = cv2.imread(B + '/' + c + '/' + v['mask'], -1); ch = cv2.imread(B + '/' + c + '/' + v['mask_hires_closed'], -1)
    cl = cv2.resize(ch, (a.shape[1], a.shape[0]), interpolation=cv2.INTER_AREA).astype(np.float32); A = a >= 128; C = cl >= 127.5
    d = cv2.distanceTransform((~A).astype(np.uint8), cv2.DIST_L2, cv2.DIST_MASK_PRECISE); add = C & ~A
    out[c] = {'removed_frame_px': int((A & ~C).sum()), 'added_frame_px': int(add.sum()), 'added_farthest_px': round(float(d[add].max()), 2) if add.any() else 0, 'added_farther_than_1px': int((d[add] > 1.0).sum()), 'added_farther_than_1.5px': int((d[add] > 1.5).sum()), 'added_farther_than_2px': int((d[add] > 2.0).sum())}
    print(c, out[c], flush=True)
json.dump(out, open('res_closed_vs_approved.json', 'w'), indent=1)
