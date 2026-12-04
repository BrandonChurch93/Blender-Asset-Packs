"""bardic_worker. Width of the raised regions, measured at every raised pixel whose 4 side neighbours are raised too:
width there = the least of: raised run through it along the row, along the column, along each diagonal x 1.414.
Also where raised pixels lie on the exact ground colour. Reads closedtest_tmp/*.npz and the pictures. Prints; writes res_closedwide.json."""
import json, glob, numpy as np
from PIL import Image
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS = None
HI = '/home/user/workspace/mw/hires/'; ME = '/home/user/workspace/mw/build_aids/check/'
R = json.load(open(ME + 'res_closedtest.json')); out = {}
def run(r, y, x, dy, dx):
    n = 1
    for s in (1, -1):
        yy, xx = y + s * dy, x + s * dx
        while 0 <= yy < r.shape[0] and 0 <= xx < r.shape[1] and r[yy, xx]: n += 1; yy += s * dy; xx += s * dx
    return n
for c in R:
    z = np.load(ME + 'closedtest_tmp/' + c + '.npz'); sh = tuple(z['shape']); r = np.unpackbits(z['raised'])[:sh[0] * sh[1]].reshape(sh).astype(bool)
    plus = ndi.binary_erosion(r, structure=ndi.generate_binary_structure(2, 1))
    ws = []
    for y, x in zip(*np.nonzero(plus)):
        ws.append((min(run(r, y, x, 0, 1), run(r, y, x, 1, 0), run(r, y, x, 1, 1) * 1.4142, run(r, y, x, 1, -1) * 1.4142), int(x), int(y)))
    k = ndi.uniform_filter(r.astype(np.float32), 3, mode='constant') * 9
    n8 = int((np.rint(k) == 8).sum()); n7 = int((np.rint(k) == 7).sum()); n9 = int((np.rint(k) == 9).sum())
    over = [w for w in ws if w[0] > 2.0]
    pic = np.array(Image.open(glob.glob(HI + c + '/out/* front view at rendered resolution* - *.png')[0]).convert('RGB'))
    g = (pic == np.array([110, 110, 112], np.uint8)).all(2) & r; del pic
    lab, n = ndi.label(g, structure=np.ones((3, 3), bool)); ob = ndi.find_objects(lab)
    gl = [dict(px=int((lab[s] == i + 1).sum()), box=[s[1].start, s[0].start, s[1].stop, s[0].stop]) for i, s in enumerate(ob)]
    gl.sort(key=lambda e: -e['px'])
    out[c] = dict(plus_px=len(ws), widest=round(max(w[0] for w in ws), 2) if ws else None, px_wider_than_2=len(over), where_widest=max(ws)[1:] if ws else None,
                  windows_3x3_with_9=n9, with_8=n8, with_7=n7, raised_on_exact_ground=int(g.sum()), ground_clumps=gl[:6])
    print(c, out[c], flush=True)
json.dump(out, open(ME + 'res_closedwide.json', 'w'), indent=1)
