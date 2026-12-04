"""Hand mend of a placed take: set a DETACHED flare, speck or doubled part back to the ground colour 110,110,112. Shared script: only the tools' owner edits it.
  python3 mend.py CODE TAKE x0 y0 x1 y1 "what was taken out and why" [keep=x,y]
TAKE is a placed take, like side_t3. The box x0 y0 x1 y1 is in the pixels of work/<TAKE>.png (the same numbers as in ruled.py and look.py; for a
lying weapon that is the working position). Everything inside the box becomes ground, in the picture and in its mask.
The script REFUSES if the box holds any pixel of the weapon itself (the largest connected piece of the picture, counted from 4 levels off the ground,
so a faint haze that joins the blob to the weapon counts as joined). Then make the box smaller; if the part is joined to the weapon it cannot be
mended this way: name the fault in the notes or make a new take.
keep=x,y (optional, last): a point ON the weapon, in the same pixels. The connected piece that holds this point is then taken as the weapon,
not the largest piece. Use it when the piece to take out is larger than the weapon's own largest piece (a second head, a face), or when the
weapon is in several pieces and the box must not touch one certain piece. Without keep= the largest piece is protected, as before.
Writes work/<TAKE>m.png, work/<TAKE>m_mask.png, work/<TAKE>m.json (the record, with "hand_mend"). The take itself is not changed.
Then set "side": "<TAKE>m" in landmarks/<CODE>.json and run landmarks.py, sheet.py, notes.py. A second mend: run mend.py on <TAKE>m; it is changed in place.
notes.py lists every hand mend from the record. Say it in findings.md under Faults too."""
import sys, json, numpy as np, cv2
sys.path.insert(0, '/home/user/workspace/mw/views/tools')
import vcommon
if len(sys.argv) not in (8, 9) or (len(sys.argv) == 9 and not sys.argv[8].startswith('keep=')): raise SystemExit(__doc__)
code, take = sys.argv[1:3]; x0, y0, x1, y1 = map(int, sys.argv[3:7]); why = sys.argv[7].strip()
keep = tuple(int(v) for v in sys.argv[8][5:].split(',')) if len(sys.argv) == 9 else None
if not why: raise SystemExit('say what was taken out and why')
d = vcommon.V + code + '/work/'; im = cv2.imread(d + take + '.png'); m = cv2.imread(d + take + '_mask.png', 0); rec = json.load(open(d + take + '.json'))
H, W = im.shape[:2]
if not (0 <= x0 < x1 < W and 0 <= y0 < y1 < H): raise SystemExit('box outside the picture %dx%d, or not x0 < x1, y0 < y1' % (W, H))
G = np.array([112, 110, 110], np.uint8)   # 110,110,112 in BGR
off = np.abs(im.astype(int) - G.astype(int)).max(2) > 3
n, lab, st, _ = cv2.connectedComponentsWithStats(off.astype(np.uint8), connectivity=8)
main = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); which = 'its largest connected piece'
if keep is not None:
    if len(keep) != 2 or not (0 <= keep[0] < W and 0 <= keep[1] < H): raise SystemExit('keep=x,y: a point inside the picture %dx%d' % (W, H))
    main = int(lab[keep[1], keep[0]]); which = 'the piece that holds keep=%d,%d (%d px)' % (keep[0], keep[1], int(st[main, cv2.CC_STAT_AREA]) if main else 0)
    if main == 0: raise SystemExit('keep=%d,%d lies on the ground, not on the weapon. Give a point on the weapon.' % keep)
box = (slice(y0, y1 + 1), slice(x0, x1 + 1))
hit = int((lab[box] == main).sum())
if hit: raise SystemExit('REFUSED: the box holds %d px of the weapon itself (%s). Make the box smaller. If the part is joined to the weapon, it cannot be mended this way.' % (hit, which))
px = int(off[box].sum()); px12 = int(vcommon.solid(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))[box].sum())
if px == 0: raise SystemExit('nothing off the ground colour inside the box: nothing to mend')
im[box] = G; m[box] = 0
out = take if take.endswith('m') else take + 'm'
cv2.imwrite(d + out + '.png', im); cv2.imwrite(d + out + '_mask.png', m)
h = rec.get('hand_mend', []); h = [h] if isinstance(h, str) else h
h.append('box cols %d-%d, rows %d-%d set to ground 110,110,112: %d px off the ground colour (%d of them more than 12 levels off), not joined to the weapon%s. %s' % (x0, x1, y0, y1, px, px12, '' if keep is None else ' (weapon = ' + which + ')', why))
mm = m > 127; rr = np.where(mm.any(1))[0]; cc = np.where(mm.any(0))[0]
if len(rr): rec['view_rows'] = [int(rr[0]), int(rr[-1])]; rec['view_cols'] = [int(cc[0]), int(cc[-1])]   # the record's ranges are measured again on the mended mask
rec['hand_mend'] = h; json.dump(rec, open(d + out + '.json', 'w'), indent=1)
print('wrote', d + out + '.png'); print(h[-1]); print('now set "side": "%s" in landmarks/%s.json and run landmarks.py, sheet.py, notes.py' % (out, code))
