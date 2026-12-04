"""Landmark rows and widths in the front and in the placed side view, found from the outline, and the accept gate.
  python3 landmarks.py CODE     reads mw/views/landmarks/<CODE>.json, prints the table and the gate, writes <CODE>/work/landmarks_out.json
  python3 landmarks.py CODE strict     the same for a strict front take ("strict_front": "front_t1") against the approved picture; uses
                                       "strict_landmarks" if given, else "landmarks"; writes <CODE>/work/landmarks_strict_out.json

landmarks/<CODE>.json:
  {"name": "...", "side": "side_t1",          <- the placed take to measure (file <CODE>/work/side_t1.png)
   "landmarks": [
    {"name": "blade tip (top)", "kind": "top"},
    {"name": "ring 1 widest", "kind": "widest_ext", "rows": [1650, 1900], "half_cols": 380, "round": true},
    {"name": "lower collar widest", "kind": "widest", "rows": [3480, 3565], "round": true},
    {"name": "neck above the bell narrowest", "kind": "narrowest", "rows": [3400, 3520], "round": true},
    {"name": "eyes", "kind": "by_eye", "front_row": 1235, "side_row": 1230},
    {"name": "pommel bottom", "kind": "bottom"}]}
Both pictures are measured the same way: the pixels of the picture itself more than 12 levels off the ground colour (not the cut-out mask).
kinds: top / bottom  first and last weapon row (place.py scales the take to the front's ends, so these are within a few px)
       widest / narrowest   the row inside "rows" where the run of weapon pixels through the long axis is widest / narrowest
                            (on a plateau the middle of all rows within 2 px of the extreme)
       widest_ext / narrowest_ext   the same on the full extent inside axis +- "half_cols" columns: for hoops and parts that do not touch
                            the axis; half_cols keeps wings and blades at the same rows out
       "cols": [x0, x1] on a top, bottom, widest_ext or narrowest_ext landmark: measure only inside that column range, in both pictures.
                For two weapons in one picture (TR157): give each weapon its own top, bottom and parts with its own cols; then top and
                bottom are measured, not by construction.
       by_eye   rows you read yourself on a ruled strip (ruled.py); say so in the notes, good to about 15 px
"round": true   the part is round, so its width must be the same in front and side; it is held to the 5 % gate.
Optional "axis": {"front": col, "side": col} sets the long axis column by hand where the lowest tenth of the weapon is not on it.
Choose windows with profile.py (widths row by row) and ruled.py; a window must hold the part in BOTH pictures and nothing wider.
Gate: every landmark within 0.5 % of the weapon's height; every round part within 5 % of the front's width.
Shared script: only the tools' owner edits it."""
import sys, json, numpy as np, cv2
sys.path.insert(0, '/home/user/workspace/mw/views/tools')
import vcommon
from profile import axis_col, run
V = vcommon.V
def find(Wd, kind, y0, y1):
    seg = Wd[y0:y1 + 1].astype(float)
    if kind == 'narrowest': seg[seg <= 0] = 1e9; e = seg.min(); ok = np.where(seg <= e + 2)[0]
    else: e = seg.max(); ok = np.where(seg >= e - 2)[0]
    return int(y0 + round((ok[0] + ok[-1]) / 2))
def old(lm):   # the pilot's list form [name, kind, y0, y1, half_cols]
    d = {'name': lm[0], 'kind': lm[1]}
    if lm[1] not in ('top', 'bottom'): d['rows'] = [lm[2], lm[3]]
    if len(lm) > 4: d['half_cols'] = lm[4]
    return d
if __name__ == '__main__':
    code = sys.argv[1]; cfg = vcommon.settings(code); strict = len(sys.argv) > 2 and sys.argv[2] == 'strict'
    if strict:   # the strict front take against the approved picture
        if 'strict_front' not in cfg: raise SystemExit('set "strict_front": "front_t1" (the placed strict front take) in landmarks/%s.json first' % code)
        frgb, _, ffile = vcommon.front(code, approved=True); cfg = dict(cfg, side=cfg['strict_front'], landmarks=cfg.get('strict_landmarks', cfg['landmarks']))
    else: frgb, _, ffile = vcommon.front(code)
    # both pictures measured the same way: pixels of the picture itself more than 12 levels off the ground (vcommon.solid), not the cut-out mask
    masks = {'front': vcommon.solid(frgb), 'side': vcommon.solid(vcommon.placed(code, cfg['side']))}
    prof = {}
    for k, m in masks.items():
        ax = axis_col(m) if strict else vcommon.axis(code, k, m); L, R, _, _ = run(m, ax); prof[k] = (np.where(L >= 0, R - L + 1, 0), np.where(m.any(1))[0], ax)
    Hh = int(prof['front'][1][-1] - prof['front'][1][0] + 1)
    out = {'code': code, 'side': cfg['side'], 'front_file': ffile, 'height_px': Hh, 'axis': {k: int(prof[k][2]) for k in prof},
           'front_rows': [int(prof['front'][1][0]), int(prof['front'][1][-1])], 'side_rows': [int(prof['side'][1][0]), int(prof['side'][1][-1])], 'rows': []}
    print(code, ('strict front take' if strict else 'side take'), cfg['side'], '| height', Hh, 'px | axis columns', out['axis'])
    out['measure'] = 'picture pixels more than 12 levels off the ground, front and take alike'
    print('%-38s %6s %6s %7s  %-18s %s' % ('landmark', 'front', 'side', 'off %', 'width front/side', 'gate'))
    bad = 0
    for lm in cfg['landmarks']:
        if isinstance(lm, list): lm = old(lm)
        name, kind = lm['name'], lm['kind']; w = None
        cl = lm.get('cols')     # a column range [x0, x1]: measure only inside it (one of two weapons in a picture)
        if kind in ('top', 'bottom') and cl:
            r = {k: int(np.where(m[:, cl[0]:cl[1] + 1].any(1))[0][0 if kind == 'top' else -1]) for k, m in masks.items()}
        elif kind == 'top': r = {k: int(prof[k][1][0]) for k in prof}
        elif kind == 'bottom': r = {k: int(prof[k][1][-1]) for k in prof}
        elif kind == 'by_eye': r = {'front': int(lm['front_row']), 'side': int(lm['side_row'])}
        else:
            y0, y1 = lm['rows']
            if kind.endswith('_ext'):
                P = {}
                for k, m in masks.items():
                    ax = prof[k][2]; sub = m[:, cl[0]:cl[1] + 1] if cl else m[:, max(0, ax - lm['half_cols']):ax + lm['half_cols'] + 1]; a = sub.any(1)
                    P[k] = np.where(a, sub.shape[1] - sub[:, ::-1].argmax(1) - sub.argmax(1), 0)
            else: P = {k: prof[k][0] for k in prof}
            r = {k: find(P[k], kind.replace('_ext', ''), y0, y1) for k in prof}; w = {k: int(P[k][r[k]]) for k in prof}
            edge = [k for k in prof if r[k] in (y0, y1)]
        off = 100.0 * (r['side'] - r['front']) / Hh; ok = abs(off) <= 0.5; rec = {'name': name, 'kind': kind, 'row': r, 'side_off_pct': round(off, 2), 'round': bool(lm.get('round'))}
        note = ('end, set by place.py' if not cl else 'inside cols %d-%d' % tuple(cl)) if kind in ('top', 'bottom') else ('read by eye' if kind == 'by_eye' else '')
        if w:
            rec['width'] = w; rec['window'] = lm['rows']
            if lm.get('round') and w['front'] > 0:
                wo = 100.0 * (w['side'] - w['front']) / w['front']; rec['width_off_pct'] = round(wo, 1); ok = ok and abs(wo) <= 5.0; note = 'round, width %+.1f %%' % wo
            if edge: note += ' | WINDOW EDGE HIT in ' + ','.join(edge) + ': widen or move the window'
        rec['ok'] = bool(ok); bad += not ok; out['rows'].append(rec)
        print('%-38s %6d %6d %+7.2f  %-18s %s %s' % (name[:38], r['front'], r['side'], off, ('%d / %d' % (w['front'], w['side'])) if w else '-', 'ok  ' if ok else 'FAIL', note))
    n = sum(1 for r, l in zip(out['rows'], cfg['landmarks']) if r['kind'] not in ('top', 'bottom') or (isinstance(l, dict) and l.get('cols'))); out['gate_pass'] = bad == 0 and n >= 5
    print('GATE (0.5 %% of height, round parts 5 %% of width): %s; %d landmarks besides top and bottom (5 to 7 wanted), %d failed' % ('PASS' if out['gate_pass'] else 'FAIL', n, bad))
    json.dump(out, open(V + code + '/work/' + ('landmarks_strict_out.json' if strict else 'landmarks_out.json'), 'w'), indent=1)
