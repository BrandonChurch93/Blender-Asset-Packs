"""Cut a rendered view from its ground and place it on the 2160x3840 canvas on the front picture's rows.

  python3 place.py CODE side|top|front TAKE_PNG [k_doubt [tag [seeds]]]      TAKE_PNG must be named <CODE>_<view>_tN.png; output is work/<view>_tN<tag>.*
  view front = a strict front take, placed on the approved picture. view top = the top view of a lying weapon (worked on turned a quarter turn clockwise).

No picture model here. The take is cut out with the pack's matte tool (matte.py, not changed), scaled by ONE factor so that
its top and bottom rows are the front picture's top and bottom rows, and set on flat grey RGB 110,110,112.
Left to right: the back view is set where it overlaps the mirrored front best (rows fixed); the side view is set with the
middle of its lowest tenth (grip end / pommel) on the column where the front has it.
Optional "shift_cols": n in landmarks/<CODE>.json moves a side or top view n columns sideways (minus = left, plus = right), for a weapon
whose side view is much wider on one side of the axis than the canvas has room for (a bow with its arrow). Rows and scale do not change. The record
says how many columns and pixels fell off the canvas ("off_canvas") and place.py prints a WARNING if any did.
Writes work/<view>_<take>.png (placed picture), work/<view>_<take>_mask.png, work/<view>_<take>.json.
"""
import sys, os, glob, json
import numpy as np, cv2
sys.path.insert(0, '/home/user/workspace/wap2/references/masters/tools'); sys.path.insert(0, '/home/user/workspace/mw/views/tools')
import matte
G = np.array([110, 110, 112], np.uint8); W, H = 2160, 3840
# the front picture comes from vcommon.front (vcommon.front_source): approved/, or fronts_not_approved.json for a code that is not in approved/
V = '/home/user/workspace/mw/views/'

def front(code, approved=False):
    import vcommon; return vcommon.front(code, approved)

def rows(m):
    r = np.where(m.any(1))[0]; return int(r[0]), int(r[-1])

def clean(m, min_area=400):
    """drop specks that are not joined to the weapon and are small"""
    n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    keep = np.zeros_like(m)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] >= min_area: keep |= lab == i
    return keep

def iou(a, b): return float((a & b).sum()) / float((a | b).sum())

def main(code, view, take, k_doubt=8.0, tag='', seeds=''):
    d = V + code + '/'; os.makedirs(d + 'work', exist_ok=True)
    name = view + '_' + os.path.basename(take).split('_')[-1].replace('.png', '') + tag
    rgb = cv2.cvtColor(cv2.imread(take), cv2.COLOR_BGR2RGB)
    import vcommon; rgb = vcommon.to_work(rgb, code)   # a lying weapon (3840x2160 front) is worked on turned a quarter turn clockwise
    out, alpha, info = matte.cut_out(rgb, verbose=False, k_doubt=float(k_doubt), air_seeds=[tuple(int(v) for v in p.split(',')) for p in seeds.split(';') if p])
    m0 = clean(alpha > 0.5)
    alpha = np.where(cv2.dilate(m0.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0, alpha, 0).astype(np.float32)
    frgb, fm, ffile = front(code, approved=(view == 'front'))   # a strict front take is placed on the approved picture; side and top on the front in use
    ft, fb = rows(fm); tt, tb = rows(m0)
    s = (fb - ft) / float(tb - tt)
    nw, nh = int(round(rgb.shape[1] * s)), int(round(rgb.shape[0] * s))
    big = cv2.resize(out, (nw, nh), interpolation=cv2.INTER_LANCZOS4)
    ba = cv2.resize(alpha, (nw, nh), interpolation=cv2.INTER_CUBIC).clip(0, 1)
    bm = ba > 0.5
    t2 = rows(bm)[0]; dy = ft - t2
    def put(dx):
        can = np.empty((H, W, 3), np.uint8); can[:] = G; ca = np.zeros((H, W), np.float32)
        x0, y0 = dx, dy
        sx0, sy0 = max(0, -x0), max(0, -y0); ex, ey = min(nw, W - x0), min(nh, H - y0)
        can[y0 + sy0:y0 + ey, x0 + sx0:x0 + ex] = big[sy0:ey, sx0:ex]; ca[y0 + sy0:y0 + ey, x0 + sx0:x0 + ex] = ba[sy0:ey, sx0:ex]
        return can, ca
    cols = np.where(bm.any(0))[0]
    if view == 'back':
        target = fm[:, ::-1]
        tc = np.where(target.any(0))[0]
        dx0 = int(round((tc[0] + tc[-1]) / 2 - (cols[0] + cols[-1]) / 2)); best = (-1, dx0)
        for dx in range(dx0 - 60, dx0 + 61, 2):
            v = iou(put(dx)[1] > 0.5, target)
            if v > best[0]: best = (v, dx)
        dx = best[1]
    else:
        def axis(m):
            t, b = rows(m); lo = m[int(b - 0.10 * (b - t)):b + 1]
            c = np.where(lo.any(0))[0]; return (c[0] + c[-1]) / 2.0
        dx = int(round(axis(fm) - axis(bm)))
        if vcommon.landscape(code): dx = int(round(W / 2.0 - (cols[0] + cols[-1]) / 2.0))   # top view of a lying weapon: set on the canvas's middle line
    shift = 0 if view in ('back', 'front') else int(vcommon.settings(code).get('shift_cols', 0))   # "shift_cols": n in landmarks/<CODE>.json moves a side or top view n columns (minus = left)
    dx += shift
    lost_l, lost_r = max(0, -(int(cols[0]) + dx)), max(0, int(cols[-1]) + dx - (W - 1))   # columns of the cut-out that fall off the canvas
    lost_px = int(bm[:, :max(0, -dx)].sum() + bm[:, max(0, W - dx):].sum())
    can, ca = put(dx)
    wm = cv2.dilate((ca > 0.02).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    can[~wm] = G
    mask = ca > 0.5
    cv2.imwrite(d + 'work/' + name + '.png', cv2.cvtColor(can, cv2.COLOR_RGB2BGR))
    cv2.imwrite(d + 'work/' + name + '_mask.png', (mask * 255).astype(np.uint8))
    off = (np.abs(can.astype(int) - G.astype(int)).max(2) > 0) & ~wm
    rec = dict(code=code, view=view, placed_on=ffile, take=os.path.basename(take), take_size=[int(rgb.shape[1]), int(rgb.shape[0])], scale=s, dx=dx, dy=dy,
               front_rows=[ft, fb], view_rows=list(rows(mask)), view_cols=[int(np.where(mask.any(0))[0][0]), int(np.where(mask.any(0))[0][-1])],
               front_cols=[int(np.where(fm.any(0))[0][0]), int(np.where(fm.any(0))[0][-1])],
               ground_px_not_exact=int(off.sum()), canvas=[int(can.shape[1]), int(can.shape[0])],
               shift_cols=shift, off_canvas=dict(cols_left=lost_l, cols_right=lost_r, px=lost_px),
               k_doubt=float(k_doubt), air_seeds=seeds, matte={k: v for k, v in info.items() if k in ('air_frac', 'holes', 'leak_into_core')})
    if view == 'back':
        rec['iou_with_mirrored_front'] = iou(mask, fm[:, ::-1]); rec['iou_with_front_not_mirrored'] = iou(mask, fm)
    json.dump(rec, open(d + 'work/' + name + '.json', 'w'), indent=1)
    print(json.dumps(rec))
    if lost_px:
        print('WARNING: %d px of the weapon fall off the canvas (%d columns off the left edge, %d off the right). The placed view is cut there. '
              'Set "shift_cols": n in landmarks/%s.json (minus moves the view left, plus right; now %d) and run place.py again.' % (lost_px, lost_l, lost_r, code, shift))

if __name__ == '__main__':
    main(*sys.argv[1:7])   # optional: k_doubt (default 8, the matte tool's own default), a tag added to the output name,
    # and hand points 'x,y;x,y' (take pixels) in ground seen through a closed window that the cut-out left shut (the matte tool's air_seeds)
