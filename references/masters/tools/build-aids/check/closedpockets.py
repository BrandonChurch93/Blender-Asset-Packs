"""bardic_worker. For every real opening that has put-back pixels: the pieces it would fall into were the put-back pixels raised too
(px of each but the largest). From the plain mask and closedtest_tmp/<CODE>.npz. Prints; writes res_closedpockets.json."""
import json, glob, numpy as np
from PIL import Image
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS = None
HI = '/home/user/workspace/mw/hires/'; ME = '/home/user/workspace/mw/build_aids/check/'
R = json.load(open(ME + 'res_closedtest.json')); S4 = ndi.generate_binary_structure(2, 1); S8 = np.ones((3, 3), bool); out = {}
for c in R:
    if c == 'BD195B' or not R[c]['t6']['px_put_back']: continue
    pm = [p for p in glob.glob(HI + c + '/out/* front view outline mask* - *.png') if 'closed for tracing' not in p][0]
    b0 = np.array(Image.open(pm)) >= 128
    z = np.load(ME + 'closedtest_tmp/' + c + '.npz'); sh = tuple(z['shape']); raised = np.unpackbits(z['raised'])[:sh[0] * sh[1]].reshape(sh).astype(bool)
    mine = (~ndi.binary_opening(np.pad(~b0, 3, constant_values=True), structure=S8))[3:-3, 3:-3] & ~b0
    back = mine & ~(b0 | raised); gl, ng = ndi.label(~b0, structure=S4); rows = []
    for e in R[c]['t3']['real_with_px_put_back']:
        x0, y0, x1, y1 = e['box']; sl = (slice(y0, y1), slice(x0, x1)); lab = np.bincount(gl[sl][back[sl]]).argmax()
        sub = (gl[sl] == lab) & ~mine[sl]; ll, n = ndi.label(sub, structure=S4); sz = sorted(np.bincount(ll.ravel())[1:].tolist(), reverse=True)
        rows.append(dict(box=e['box'], px_before=e['px_before'], px_put_back=e['px_put_back'], pieces=n, cut_off_px=sz[1:]))
    out[c] = rows
    print(c, [(r['box'], r['px_before'], r['px_put_back'], r['cut_off_px']) for r in rows], '| cut off in sum', sum(sum(r['cut_off_px']) for r in rows), 'largest', max(max(r['cut_off_px']) for r in rows), flush=True)
json.dump(out, open(ME + 'res_closedpockets.json', 'w'), indent=1)
