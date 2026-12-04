"""Contact sheets of every small piece of the outline curves (under 200 px of area, or under 3 px across however long: the pieces
the sliver rule of outlines.py looks at), to look at: is it a sliver or a real small piece?

    python3 /home/user/workspace/mw/views/outlines/slivers_sheet.py                 reads outlines/out/, writes outlines/out/slivers/
    python3 /home/user/workspace/mw/views/outlines/slivers_sheet.py --src DIR --to DIR

Every tile: left the picture, right the mask (white = weapon), both enlarged 6 to 10 times (nearest pixel, so pixels stay squares).
A piece longer than about 90 px is cut into stretches of 120 px or less, shown side by side (or one under the other), first stretch first.
The small piece is magenta (outlined on the picture, filled on the mask); the other pieces' outer lines are green, their holes orange.
Above the tile: weapon, view, the piece's id, the rule's verdict and its numbers (MEASURED again here from the rings in the JSON,
with the same function outlines.py uses). Also writes small_pieces.json and small_pieces.md (one line per small piece). Reads only.
"""
import sys, os, glob, json
import numpy as np, cv2
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outlines as O
MAG = (255, 0, 255)


def main():
    a = sys.argv[1:]; src = O.HERE + 'out/'; to = None
    if '--src' in a: i = a.index('--src'); src = a[i + 1].rstrip('/') + '/'; del a[i:i + 2]
    if '--to' in a: i = a.index('--to'); to = a[i + 1].rstrip('/') + '/'; del a[i:i + 2]
    to = to or src + 'slivers/'; os.makedirs(to, exist_ok=True)
    for old in glob.glob(to + 'small pieces at 4x or more - sheet *.jpg'): os.remove(old)
    tiles = []; rows = []
    for f in sorted(glob.glob(src + '*/* outline polygons.json')):
        J = json.load(open(f)); Wf, Hf = J['frame']; lying = Wf > Hf
        small = [p for p in J['pieces'] if O.measured_for_slivers(p)]
        if not small: continue
        big = [np.array(r, np.float64) for p in J['pieces'] if not O.measured_for_slivers(p) for r in [p['outer']] + p['holes']]
        mask, top = O.read_mask(J['check']['mask_file'])
        if lying and mask.shape[0] > mask.shape[1]: mask = np.ascontiguousarray(np.rot90(mask, 1))
        if mask.shape[1] != Wf: mask = cv2.resize(mask, (Wf, Hf), interpolation=cv2.INTER_AREA)
        pic = cv2.imread(J['picture'])
        if pic.shape[1] != Wf: pic = cv2.resize(pic, (Wf, Hf), interpolation=cv2.INTER_AREA)
        for p in small:
            m = O.small_piece_measures(p['outer'], p['area_px'], big); sl = O.is_sliver(m)
            pid = p.get('id', 'piece_%03d' % p['piece']); b = p['bounding_box']; mar = 14
            ax, ay = int(max(0, np.floor(b[0]) - mar)), int(max(0, np.floor(b[1]) - mar)); bx, by = int(min(Wf, np.ceil(b[2]) + mar)), int(min(Hf, np.ceil(b[3]) + mar))
            z = int(np.clip(330 // max(bx - ax, by - ay), 6, 10))

            def render(ax, ay, bx, by):
                pair = []
                for k, srcim in enumerate((pic[ay:by, ax:bx], cv2.cvtColor((mask[ay:by, ax:bx] * (255.0 / top)).astype(np.uint8), cv2.COLOR_GRAY2BGR))):
                    t = cv2.resize(srcim, None, fx=z, fy=z, interpolation=cv2.INTER_NEAREST)
                    q = lambda P: np.round((np.array(P) - [ax, ay]) * z * 16).astype(np.int32).reshape(-1, 1, 2)
                    if k == 1:
                        ov = t.copy(); cv2.fillPoly(ov, [q(p['outer'])], MAG, cv2.LINE_AA, 4); t = cv2.addWeighted(ov, 0.6, t, 0.4, 0)
                    for o in J['pieces']:
                        bb = o['bounding_box']
                        if o is p or bb[2] < ax or bb[0] > bx or bb[3] < ay or bb[1] > by: continue
                        cv2.polylines(t, [q(o['outer'])], True, O.GREEN, 1, cv2.LINE_AA, 4)
                        for hh in o['holes']: cv2.polylines(t, [q(hh)], True, O.ORANGE, 1, cv2.LINE_AA, 4)
                    cv2.polylines(t, [q(p['outer'])], True, MAG, 1, cv2.LINE_AA, 4); pair.append(t)
                return np.hstack([pair[0], np.full((pair[0].shape[0], 4, 3), 255, np.uint8), pair[1]])

            if max(bx - ax, by - ay) <= 120: body = render(ax, ay, bx, by)
            elif by - ay >= bx - ax:                                     # a long upright piece: stretches side by side
                n = int(np.ceil((by - ay) / 120.0)); st = int(np.ceil((by - ay) / float(n))); segs = [render(ax, ay + i * st, bx, min(by, ay + (i + 1) * st)) for i in range(n)]
                hh_ = max(s.shape[0] for s in segs); segs = [np.vstack([s, np.full((hh_ - s.shape[0], s.shape[1], 3), 60, np.uint8)]) for s in segs]
                body = np.hstack([x for s in segs for x in (s, np.full((hh_, 10, 3), 60, np.uint8))][:-1])
            else:                                                        # a long lying piece: stretches one under the other
                n = int(np.ceil((bx - ax) / 120.0)); st = int(np.ceil((bx - ax) / float(n))); segs = [render(ax + i * st, ay, min(bx, ax + (i + 1) * st), by) for i in range(n)]
                ww_ = max(s.shape[1] for s in segs); segs = [np.hstack([s, np.full((s.shape[0], ww_ - s.shape[1], 3), 60, np.uint8)]) for s in segs]
                body = np.vstack([x for s in segs for x in (s, np.full((10, ww_, 3), 60, np.uint8))][:-1])
            w = max(body.shape[1], 330); head = np.full((50, w, 3), 24, np.uint8)
            if body.shape[1] < w: body = np.hstack([body, np.full((body.shape[0], w - body.shape[1], 3), 24, np.uint8)])
            l1 = '%s %s %s  %s' % (J['code'], J['view'], pid, 'SLIVER' if sl else 'NOT A SLIVER')
            l2 = '%.1f px, %.1f long, width %.2f, near %.2f, gap %s  %dx' % (m['area_px'], m['length_px'], m['width_px'], m['near_share'], m['gap_median_px'], z)
            l3 = 'x %d..%d  y %d..%d' % (round(b[0]), round(b[2]), round(b[1]), round(b[3]))
            cv2.putText(head, l1, (4, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (120, 255, 120) if sl else (80, 170, 255), 1, cv2.LINE_AA)
            cv2.putText(head, l2, (4, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (230, 230, 230), 1, cv2.LINE_AA)
            cv2.putText(head, l3, (4, 45), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (170, 170, 170), 1, cv2.LINE_AA)
            tiles.append(np.vstack([head, body])); rows.append(dict(code=J['code'], view=J['view'], id=pid, sliver=sl, box=[round(v, 1) for v in b], **m))
        del mask, pic
    # pack the tiles into sheets no larger than 1500 x 1500 (shown at full size by the viewer)
    SW, SH, G = 1500, 1500, 8; sheets = []; cur = np.full((SH, SW, 3), 60, np.uint8); x = y = G; rowh = 0; used = False; bottom = 0
    for t in tiles:
        h, w = t.shape[:2]
        if x + w + G > SW: x = G; y += rowh + G; rowh = 0
        if y + h + G > SH:
            sheets.append(cur[:bottom + G]); cur = np.full((SH, SW, 3), 60, np.uint8); x = y = G; rowh = 0; bottom = 0
        cur[y:y + h, x:x + w] = t; x += w + G; rowh = max(rowh, h); bottom = max(bottom, y + h); used = True
    if bottom: sheets.append(cur[:bottom + G])
    for i, s in enumerate(sheets): cv2.imwrite(to + 'small pieces at 4x or more - sheet %02d of %02d.jpg' % (i + 1, len(sheets)), s, [cv2.IMWRITE_JPEG_QUALITY, 92])
    json.dump(rows, open(to + 'small_pieces.json', 'w'), indent=1)
    L = ['| weapon | view | id | sliver | area, px | length, px | width, px | share of length within %g px | gap, median px | gap, largest px | box x0, y0, x1, y1 |' % O.NEAR_PX, '|' + '---|' * 11]
    for r in rows: L.append('| %s | %s | %s | %s | %.1f | %.1f | %.2f | %.2f | %s | %s | %s |' % (r['code'], r['view'], r['id'], 'yes' if r['sliver'] else 'NO', r['area_px'], r['length_px'], r['width_px'], r['near_share'], r['gap_median_px'], r['gap_largest_px'], ', '.join('%g' % v for v in r['box'])))
    open(to + 'small_pieces.md', 'w').write('\n'.join(L) + '\n')
    n = sum(1 for r in rows if r['sliver']); print('%d small pieces: %d slivers, %d not; %d sheets in %s' % (len(rows), n, len(rows) - n, len(sheets), to))
    for r in rows:
        if not r['sliver']: print('  NOT a sliver:', r['code'], r['view'], r['id'], r)


if __name__ == '__main__':
    main()
