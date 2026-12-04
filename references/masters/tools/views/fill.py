"""Hand fill of a placed take: put back, inside one named box, the pixels of the weapon that the cut-out wrongly took for ground.
Shared script: only the tools' owner edits it. (Made from sweetheart_a_worker's one-off for SW216, SW216/work/fill_holes.py.)
  python3 fill.py CODE TAKE x0 y0 x1 y1 "what was put back and why" [thr=N]
TAKE is a placed take, like side_t3 or side_t3m. The box x0 y0 x1 y1 is in the pixels of work/<TAKE>.png (the same numbers as in ruled.py,
look.py and mend.py; for a lying weapon that is the working position).
It brings back what the TAKE shows and nothing else: every pixel it writes is the take's own pixel (the take scaled by the record's one
factor with Lanczos and set at the record's dx, dy, as place.py does). It never paints, never copies from another place, never invents.
Inside the box a pixel is put back if
  - the placed picture differs there from the scaled take (it is exact ground 110,110,112, or a cut edge blended with the ground), and
  - the take shows the weapon there: more than thr levels (default 12, the measuring tools' line) off the TAKE's own ground in any channel.
    The take's ground is the median of the take over the nearest clear air (placed ground farther than 25 px from the weapon, inside the smallest
    margin of 60, 120, 240 or 400 px round the box that holds 2000 px of it); it is printed, with how even it is.
A pixel where the take shows its own ground is real air: it is left as it is and counted.
REFUSES, writing nothing, if: the box leaves the picture; the scaled take does not lie on the placed picture (mapping check); the box holds no
pixel that differs from the take; or every such pixel is the take's ground (then the gap is the picture model's, not the cut-out's: name it in
the notes, do not fill it).
Look at the TAKE at full size first and keep the box small: on a true outline the box would also put back the take's own soft edge there.
Writes work/<TAKE>f.png, <TAKE>f_mask.png, <TAKE>f.json (the record, with a "hand_mend" line and view_rows / view_cols measured again on the
new mask). A take whose name already ends in f is changed in place. The take in takes/ and work/<TAKE>.* are not changed.
Checks itself: outside the filled pixels the picture must be byte for byte the picture it read; the count of changed pixels there is printed (0).
Then set "side": "<TAKE>f" in landmarks/<CODE>.json and run landmarks.py, sheet.py, notes.py. notes.py lists the line; say it in findings.md too."""
import sys, json, numpy as np, cv2
sys.path.insert(0, '/home/user/workspace/mw/views/tools')
import vcommon
a = sys.argv[1:]
thr = 12
if a and a[-1].startswith('thr='): thr = int(a.pop()[4:])
if len(a) != 7: raise SystemExit(__doc__)
code, take = a[:2]; x0, y0, x1, y1 = map(int, a[2:6]); why = a[6].strip()
if not why: raise SystemExit('say what was put back and why')
if not 3 <= thr <= 60: raise SystemExit('thr must be 3 to 60 levels')
d = vcommon.V + code + '/work/'; im = cv2.imread(d + take + '.png'); m = cv2.imread(d + take + '_mask.png', 0); rec = json.load(open(d + take + '.json'))
H, W = im.shape[:2]
if not (0 <= x0 <= x1 < W and 0 <= y0 <= y1 < H): raise SystemExit('REFUSED: box outside the picture %dx%d, or not x0 <= x1, y0 <= y1. Nothing written.' % (W, H))
takef = vcommon.V + code + '/takes/' + rec['take']
t = cv2.cvtColor(vcommon.to_work(cv2.cvtColor(cv2.imread(takef), cv2.COLOR_BGR2RGB), code), cv2.COLOR_RGB2BGR)   # a lying weapon: working position
s, dx, dy = rec['scale'], rec['dx'], rec['dy']
nw, nh = int(round(t.shape[1] * s)), int(round(t.shape[0] * s))
big = cv2.resize(t, (nw, nh), interpolation=cv2.INTER_LANCZOS4)
can = np.zeros_like(im); have = np.zeros((H, W), bool)
sx0, sy0 = max(0, -dx), max(0, -dy); ex, ey = min(nw, W - dx), min(nh, H - dy)
can[dy + sy0:dy + ey, dx + sx0:dx + ex] = big[sy0:ey, sx0:ex]; have[dy + sy0:dy + ey, dx + sx0:dx + ex] = True
# mapping check: deep inside the weapon the placed picture must be the scaled take
core = cv2.erode((m > 127).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
df = np.abs(can.astype(int) - im.astype(int)).max(2)
if not core.any(): raise SystemExit('REFUSED: the mask has no core to check the mapping on. Nothing written.')
same = float((df[core] <= 1).mean())
print('mapping check: %d core px of the weapon, %.2f %% equal to the scaled take within 1 level' % (int(core.sum()), 100 * same))
if same < 0.99: raise SystemExit('REFUSED: the scaled take does not lie on the placed picture (a hand-made take, or a record that is not this picture\'s). Nothing written.')
# the take's own ground near the box: the take over clear air (placed ground farther than 25 px from anything that is not ground)
G = np.array([112, 110, 110], np.uint8)   # 110,110,112 in BGR
ground = (im == G).all(2)
box = np.zeros((H, W), bool); box[y0:y1 + 1, x0:x1 + 1] = True
if not have[box].all(): raise SystemExit('REFUSED: the box reaches past the take\'s own edge. Nothing written.')
differ = box & (df > 0); gpx = box & ground
if not differ.any(): raise SystemExit('REFUSED: the box holds nothing to fill: every pixel in it already is the take\'s pixel. Nothing written.')
far = (cv2.distanceTransform(ground.astype(np.uint8), cv2.DIST_L2, 3) > 25) & have
for marg in (60, 120, 240, 400, 100000):   # the nearest clear air: the smallest margin round the box that holds 2000 px of it
    near = np.zeros((H, W), bool); near[max(0, y0 - marg):y1 + marg + 1, max(0, x0 - marg):x1 + marg + 1] = True
    sel = far & near
    if sel.sum() >= 2000: break
if sel.sum() < 2000: raise SystemExit('REFUSED: no clear air found to read the take\'s ground from. Nothing written.')
tg = np.median(can[sel].reshape(-1, 3), 0); noise = float(np.percentile(np.abs(can[sel].astype(int) - tg).max(1), 99))
print('the take\'s ground near the box: RGB %d,%d,%d (median of %d px of clear air within %s of the box; 99 %% of them within %.0f levels of it); line for "weapon": more than %d levels off it'
      % (tg[2], tg[1], tg[0], int(sel.sum()), '%d px' % marg if marg < 100000 else 'the whole picture', noise, thr))
if noise >= thr: raise SystemExit('REFUSED: the take\'s ground near the box is not even enough for thr=%d (99 %% within %.0f levels). Look at the take there: haze or a glow beside the box? Then do not fill. Else give a higher thr=N. Nothing written.' % (thr, noise))
off = np.abs(can.astype(int) - tg).max(2)
fill = differ & (off > thr); left = differ & ~fill
n_g, n_e = int((fill & ground).sum()), int((fill & ~ground).sum())
print('box cols %d-%d, rows %d-%d: %d px; %d of them exact ground in the placed picture, %d more differ from the take (cut edge blended with the ground)'
      % (x0, x1, y0, y1, int(box.sum()), int(gpx.sum()), int((differ & ~ground).sum())))
print('  the take shows the weapon at %d of the exact-ground px and at %d of the edge px: these %d px are put back' % (n_g, n_e, n_g + n_e))
print('  the take shows its own ground at %d of the exact-ground px and at %d of the edge px: left as they are' % (int((left & ground).sum()), int((left & ~ground).sum())))
if not fill.any(): raise SystemExit('REFUSED: at every pixel in the box that differs from the take, the take shows its own ground (within %d levels). That is real air or the '
                                    'picture model\'s own gap, not a hole of the cut-out. Nothing written.' % thr)
out = im.copy(); out[fill] = can[fill]; mo = m.copy(); mo[fill] = 255
changed_outside = int((out != im).any(2)[~fill].sum()) + int((mo != m)[~fill].sum())
if changed_outside: raise SystemExit('REFUSED: %d px outside the filled pixels would change. Nothing written.' % changed_outside)
print('check: %d px changed outside the filled pixels (picture and mask); %d px of the picture changed in all' % (changed_outside, int((out != im).any(2).sum())))
name = take if take.endswith('f') else take + 'f'
h = rec.get('hand_mend', []); h = [h] if isinstance(h, str) else h
h.append('fill, box cols %d-%d, rows %d-%d: %d px that the cut-out had taken from the weapon put back from the take %s itself (same scale and place as the placing step, '
         'Lanczos; nothing painted): %d px that were exact ground and %d px of cut edge; set to weapon in the mask. %d px in the box were left as they are because the take '
         'shows its own ground there (within %d levels of RGB %d,%d,%d). 0 px changed outside the filled pixels. %s'
         % (x0, x1, y0, y1, n_g + n_e, rec['take'], n_g, n_e, int(left.sum()), thr, tg[2], tg[1], tg[0], why))
mm = mo > 127; rr = np.where(mm.any(1))[0]; cc = np.where(mm.any(0))[0]
rec['view_rows'] = [int(rr[0]), int(rr[-1])]; rec['view_cols'] = [int(cc[0]), int(cc[-1])]   # measured again on the new mask
rec['hand_mend'] = h
cv2.imwrite(d + name + '.png', out); cv2.imwrite(d + name + '_mask.png', mo); json.dump(rec, open(d + name + '.json', 'w'), indent=1)
print('wrote', d + name + '.png'); print(h[-1]); print('now set "side": "%s" in landmarks/%s.json and run landmarks.py, sheet.py, notes.py' % (name, code))
