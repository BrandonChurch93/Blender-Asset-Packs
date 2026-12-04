# job C part f: the rim test of the second looks (px more than 12 levels off the ground and more than 3 px outside the half-cover edge;
# hi-res picture against the approved picture enlarged 5/3 with Pillow Lanczos), with the plain mask and with the closed mask as it is now. Reads only.
import json, os, numpy as np, cv2
from PIL import Image
B = '/home/user/workspace/access-test/lead/references/build-aids'; I = json.load(open(B + '/index.json')); out = {}
G = np.array([110, 110, 112], np.int16)
for c, said in (('SW216', dict(plain=[12876, 11653], old_closed=[13155, 11850])), ('SW187', dict(plain=[15456, 13800], old_closed=[15919, 14219]))):
    w = I['weapons'][c]; d = B + '/' + w['folder'].rstrip('/') + '/'; v = w['views']['front']
    P = np.asarray(Image.open(d + v['picture_hires']).convert('RGB')).astype(np.int16)
    A = Image.open(os.path.normpath(d + v['picture'])).convert('RGB'); U = np.asarray(A.resize((P.shape[1], P.shape[0]), Image.LANCZOS)).astype(np.int16)
    offP = np.abs(P - G).max(axis=2) > 12; offU = np.abs(U - G).max(axis=2) > 12; r = {'second_look_says_hires_and_approved_enlarged': said}
    for name, f in (('plain', v['mask_hires']), ('closed_now', v['mask_hires_closed'])):
        mk = cv2.imread(d + f, 0); dist = cv2.distanceTransform((mk < 128).astype(np.uint8), cv2.DIST_L2, 5); far = dist > 3
        h, u = int((offP & far).sum()), int((offU & far).sum()); r[name] = dict(hires=h, approved_enlarged=u, more_percent=round(100.0 * (h - u) / u, 2))
    out[c] = r; print(c, r, flush=True)
json.dump(out, open('res_frim.json', 'w'), indent=1)
