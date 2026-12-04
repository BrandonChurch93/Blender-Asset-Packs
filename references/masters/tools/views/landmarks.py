"""Landmark rows in the front and in the placed side and back views, found from the outline, not by eye.
  python3 landmarks.py CODE     -> prints a table and writes <CODE>/work/landmarks_out.json
Each landmark is the row where the run of weapon pixels through the long axis is widest or narrowest inside a row window
(kinds ending in _ext use the full left-to-right extent of the row instead, for hoops that do not touch the axis;
windows per weapon in landmarks.json; on a plateau the middle row of all rows within 2 px of the extreme is taken)."""
import sys, json, numpy as np, cv2
sys.path.insert(0, '/home/user/workspace/mw/views/tools')
from profile import front_mask, axis_col, run, V
def find(Wd, kind, y0, y1, rows):
    if kind == 'top': return int(rows[0])
    if kind == 'bottom': return int(rows[-1])
    seg = Wd[y0:y1 + 1].astype(float)
    if kind == 'narrowest': seg[seg <= 0] = 1e9; e = seg.min(); ok = np.where(seg <= e + 2)[0]
    else: e = seg.max(); ok = np.where(seg >= e - 2)[0]
    return int(y0 + round((ok[0] + ok[-1]) / 2))
if __name__ == '__main__':
    code = sys.argv[1]; cfg = json.load(open(V + 'tools/landmarks.json'))[code]
    fm, _ = front_mask(code); out = {'code': code, 'rows': []}
    masks = {'front': fm, 'side': cv2.imread(V + code + '/work/' + cfg['side'] + '_mask.png', 0) > 127, 'back': cv2.imread(V + code + '/work/' + cfg['back'] + '_mask.png', 0) > 127}
    prof = {}
    for k, m in masks.items():
        ax = axis_col(m); L, R, EL, ER = run(m, ax); prof[k] = (np.where(L >= 0, R - L + 1, 0), np.where(m.any(1))[0], ax, np.where(EL >= 0, ER - EL + 1, 0))
    H = prof['front'][1][-1] - prof['front'][1][0] + 1; out['height_px'] = int(H); out['axis'] = {k: prof[k][2] for k in prof}
    print(code, 'height', H, 'px; axis columns', out['axis'])
    print('%-36s %6s %6s %6s %7s %7s | width at that row: front side back' % ('landmark', 'front', 'side', 'back', 'side %', 'back %'))
    for lm in cfg['landmarks']:
        name, kind, y0, y1 = lm[:4]; kd = kind.replace('_ext', '')
        if kind.endswith('_ext'):   # full extent inside axis +- lm[4] columns (keeps wings and blades out of a hoop's width)
            P = {}
            for k, m in masks.items():
                ax = prof[k][2]; sub = m[:, ax - lm[4]:ax + lm[4] + 1]; a = sub.any(1); P[k] = np.where(a, sub.shape[1] - sub[:, ::-1].argmax(1) - sub.argmax(1), 0)
        else: P = {k: prof[k][0] for k in prof}
        r = {k: find(P[k], kd, y0, y1, prof[k][1]) for k in prof}; w = {k: int(P[k][r[k]]) for k in prof}
        ds, db = 100.0 * (r['side'] - r['front']) / H, 100.0 * (r['back'] - r['front']) / H
        out['rows'].append({'name': name, 'kind': kind, 'window': [y0, y1], 'row': r, 'width': w, 'side_off_pct': round(ds, 2), 'back_off_pct': round(db, 2)})
        print('%-36s %6d %6d %6d %+7.2f %+7.2f | %5d %5d %5d' % (name, r['front'], r['side'], r['back'], ds, db, w['front'], w['side'], w['back']))
    json.dump(out, open(V + code + '/work/landmarks_out.json', 'w'), indent=1)
