"""bardic_worker. The put-back groups one by one, for the weapons that have any. From the plain mask and the raised set kept by closedtest.py
(closedtest_tmp/<CODE>.npz); closed.py is not called. For every put-back group (pixels my own 3x3 closing would raise and the function did not,
joined by sides): in which real opening it lies, and how many of the pieces that opening would fall into (all put-back pixels raised) it touches
by a side. A group that touches fewer than two is not a bridge. Prints; writes res_closedbridge.json."""
import json, glob, numpy as np
from PIL import Image
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS = None
HI = '/home/user/workspace/mw/hires/'; ME = '/home/user/workspace/mw/build_aids/check/'
R = json.load(open(ME + 'res_closedtest.json')); S4 = ndi.generate_binary_structure(2, 1); S8 = np.ones((3, 3), bool); out = {}
for c in R:
    if c == 'BD195B' or not R[c]['t6']['px_put_back']: continue
    pm = [p for p in glob.glob(HI + c + '/out/* front view outline mask* - *.png') if 'closed for tracing' not in p][0]
    plain = np.array(Image.open(pm)); b0 = plain >= 128
    z = np.load(ME + 'closedtest_tmp/' + c + '.npz'); sh = tuple(z['shape']); raised = np.unpackbits(z['raised'])[:sh[0] * sh[1]].reshape(sh).astype(bool)
    b1 = b0 | raised
    mine = (~ndi.binary_opening(np.pad(~b0, 3, constant_values=True), structure=S8))[3:-3, 3:-3] & ~b0
    back = mine & ~b1
    gl, ng = ndi.label(~b0, structure=S4)                       # ground groups of the plain mask
    pl, npc = ndi.label(~b0 & ~mine, structure=S4)              # the pieces the full closing would leave
    bl, nb = ndi.label(back, structure=S4); obj = ndi.find_objects(bl); rows = []
    P = np.pad(pl, 1); G = np.pad(gl, 1)
    for g in range(1, nb + 1):
        sl = obj[g - 1]; m = bl[sl] == g; ys, xs = np.nonzero(m); ys += sl[0].start; xs += sl[1].start
        op = np.unique(gl[ys, xs]); touch = set()
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            for v, o in zip(P[ys + 1 + dy, xs + 1 + dx], G[ys + 1 + dy, xs + 1 + dx]):
                if v > 0 and o == op[0]: touch.add(int(v))
        # the narrowest crossing: how many of the group's px touch two different pieces by sides themselves
        rows.append(dict(box=[int(sl[1].start), int(sl[0].start), int(sl[1].stop), int(sl[0].stop)], px=int(m.sum()), openings=len(op), pieces_touched=len(touch),
                         smallest_piece_touched_px=int(min((pl == t).sum() for t in touch)) if touch else 0))
    out[c] = rows
    print(c, 'groups', nb, 'px', int(back.sum()), '| in more than one opening', sum(r['openings'] != 1 for r in rows), '| touching fewer than 2 pieces', sum(r['pieces_touched'] < 2 for r in rows),
          '| largest', sorted([(r['px'], r['box'], r['pieces_touched'], r['smallest_piece_touched_px']) for r in rows], reverse=True)[:3], flush=True)
json.dump(out, open(ME + 'res_closedbridge.json', 'w'), indent=1)
