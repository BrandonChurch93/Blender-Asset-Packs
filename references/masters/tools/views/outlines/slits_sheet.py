"""Contact sheets of every thin slit hole of the outline curves, to look at: a flaw of the mask, or a real narrow gap?

    python3 /home/user/workspace/mw/views/outlines/slits_sheet.py                 reads outlines/out/, writes outlines/out/slits/
    python3 /home/user/workspace/mw/views/outlines/slits_sheet.py --src DIR --to DIR

Reads check.thin_slit_holes_list of every "outline polygons.json" (the holes outlines.py measured as thin slits, and the ones it
measured and kept because the picture shows ground in them). Every tile: left the picture, right the mask (white = weapon), enlarged
6 to 8 times (nearest pixel); the hole's ring magenta, other outer lines green, other holes orange. Sheets are 1072 px at most, so a
viewer shows them at full size. A hole longer than 100 px is cut into stretches shown side by side (or one under the other).
Above the tile: weapon, view, piece and hole number, the numbers of the rule, and MEASURED here once more from picture and mask:
  ground = share of the hole's pixels where the picture is within 12 levels of the ground colour (110, 110, 112): 1.00 = the picture
           shows ground all along the slit (a real gap in the picture), 0.00 = the picture shows weapon there (a flaw of the mask);
  cover  = median cover of the mask in those pixels, 0 to 1.
Also writes slit_holes.json and slit_holes.md (one line per hole). Reads only.
"""
import sys, os, glob, json
import numpy as np, cv2
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outlines as O
MAG = (255, 0, 255); G = np.array([112, 110, 110], np.int16)   # BGR of the ground


def hole_pixels(h, mask, level):
    """the pixels of the slit: centre inside the ring or within about 1 px of it, and under half cover in the mask"""
    x0, y0 = int(np.floor(h[:, 0].min())) - 2, int(np.floor(h[:, 1].min())) - 2; x1, y1 = int(np.ceil(h[:, 0].max())) + 2, int(np.ceil(h[:, 1].max())) + 2
    x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(mask.shape[1], x1), min(mask.shape[0], y1)
    c = np.zeros((y1 - y0, x1 - x0), np.uint8); q = np.round((h - [x0 + 0.5, y0 + 0.5]) * 16).astype(np.int32).reshape(-1, 1, 2)
    cv2.fillPoly(c, [q], 1, cv2.LINE_8, 4); cv2.polylines(c, [q], True, 1, 2, cv2.LINE_8, 4)
    return (c > 0) & (mask[y0:y1, x0:x1] <= level), (x0, y0, x1, y1)


def picture_numbers(h, mask, top, pic):
    m, (x0, y0, x1, y1) = hole_pixels(h, mask, top / 2.0)
    if not m.any(): return dict(pixels=0, ground_share=None, cover_median=None)
    d = np.abs(pic[y0:y1, x0:x1].astype(np.int16) - G).max(2)
    return dict(pixels=int(m.sum()), ground_share=round(float((d[m] <= 12).mean()), 3), cover_median=round(float(np.median(mask[y0:y1, x0:x1][m]) / top), 3))


def main():
    a = sys.argv[1:]; src = O.HERE + 'out/'; to = None
    if '--src' in a: i = a.index('--src'); src = a[i + 1].rstrip('/') + '/'; del a[i:i + 2]
    if '--to' in a: i = a.index('--to'); to = a[i + 1].rstrip('/') + '/'; del a[i:i + 2]
    to = to or src + 'slits/'; os.makedirs(to, exist_ok=True)
    items = []
    for f in sorted(glob.glob(src + '*/* outline polygons.json')):
        J = json.load(open(f)); L = J['check'].get('thin_slit_holes_list') or []
        if not L: continue
        Wf, Hf = J['frame']; lying = Wf > Hf; mask, top = O.read_mask(J['check']['mask_file'])
        if lying and mask.shape[0] > mask.shape[1]: mask = np.ascontiguousarray(np.rot90(mask, 1))
        if mask.shape[1] != Wf: mask = cv2.resize(mask, (Wf, Hf), interpolation=cv2.INTER_AREA)
        pic = cv2.imread(J['picture'])
        if pic.shape[1] != Wf: pic = cv2.resize(pic, (Wf, Hf), interpolation=cv2.INTER_AREA)
        byid = {p['id']: p for p in J['pieces']}
        for q in L:
            p = byid[q['of']]; h = np.array(p['holes'][q['hole'] - 1], np.float64); n = picture_numbers(h, mask, top, pic); b = q['bounding_box']; mar = 8
            ax, ay = int(max(0, np.floor(b[0]) - mar)), int(max(0, np.floor(b[1]) - mar)); bx, by = int(min(Wf, np.ceil(b[2]) + mar)), int(min(Hf, np.ceil(b[3]) + mar))
            z = int(np.clip(200 // max(bx - ax, by - ay), 6, 8))

            def render(ax, ay, bx, by):
                pair = []
                for k, s in enumerate((pic[ay:by, ax:bx], cv2.cvtColor((mask[ay:by, ax:bx] * (255.0 / top)).astype(np.uint8), cv2.COLOR_GRAY2BGR))):
                    t = cv2.resize(s, None, fx=z, fy=z, interpolation=cv2.INTER_NEAREST); sc = lambda P: np.round((np.array(P) - [ax, ay]) * z * 16).astype(np.int32).reshape(-1, 1, 2)
                    for o in J['pieces']:
                        bb = o['bounding_box']
                        if bb[2] < ax or bb[0] > bx or bb[3] < ay or bb[1] > by: continue
                        cv2.polylines(t, [sc(o['outer'])], True, O.GREEN, 1, cv2.LINE_AA, 4)
                        for j, hh in enumerate(o['holes']):
                            if not (o is p and j == q['hole'] - 1): cv2.polylines(t, [sc(hh)], True, O.ORANGE, 1, cv2.LINE_AA, 4)
                    cv2.polylines(t, [sc(h)], True, MAG, 1, cv2.LINE_AA, 4); pair.append(t)
                return np.hstack([pair[0], np.full((pair[0].shape[0], 3, 3), 255, np.uint8), pair[1]])

            # the ring walked in steps of 1 px or less, to cut a slanted long hole into stretches that each hold only their own part of it
            nx = np.roll(h, -1, axis=0); W = np.vstack([np.linspace(a_, b_, max(2, int(np.ceil(np.hypot(*(b_ - a_)))) + 1)) for a_, b_ in zip(h, nx)])

            def across(lo, hi, along, c0, c1):
                w_ = W[(W[:, along] >= lo - 1) & (W[:, along] <= hi + 1)][:, 1 - along]
                return (c0, c1) if not len(w_) else (int(max(c0, np.floor(w_.min()) - mar)), int(min(c1, np.ceil(w_.max()) + mar)))

            if max(bx - ax, by - ay) <= 100: body = render(ax, ay, bx, by)
            elif by - ay >= bx - ax:
                k = int(np.ceil((by - ay) / 100.0)); st = int(np.ceil((by - ay) / float(k)))
                segs = [(lambda lo, hi: render(*(lambda c: (c[0], lo, c[1], hi))(across(lo, hi, 1, ax, bx))))(ay + i * st, min(by, ay + (i + 1) * st)) for i in range(k)]
                if sum(s.shape[1] + 8 for s in segs) > 1050:               # too wide side by side: one under the other
                    ww_ = max(s.shape[1] for s in segs); segs = [np.hstack([s, np.full((s.shape[0], ww_ - s.shape[1], 3), 60, np.uint8)]) for s in segs]
                    body = np.vstack([x for s in segs for x in (s, np.full((8, ww_, 3), 60, np.uint8))][:-1])
                else:
                    hh_ = max(s.shape[0] for s in segs); segs = [np.vstack([s, np.full((hh_ - s.shape[0], s.shape[1], 3), 60, np.uint8)]) for s in segs]
                    body = np.hstack([x for s in segs for x in (s, np.full((hh_, 8, 3), 60, np.uint8))][:-1])
            else:
                k = int(np.ceil((bx - ax) / 100.0)); st = int(np.ceil((bx - ax) / float(k)))
                segs = [(lambda lo, hi: render(*(lambda c: (lo, c[0], hi, c[1]))(across(lo, hi, 0, ay, by))))(ax + i * st, min(bx, ax + (i + 1) * st)) for i in range(k)]
                ww_ = max(s.shape[1] for s in segs); segs = [np.hstack([s, np.full((s.shape[0], ww_ - s.shape[1], 3), 60, np.uint8)]) for s in segs]
                body = np.vstack([x for s in segs for x in (s, np.full((8, ww_, 3), 60, np.uint8))][:-1])
            kept = q.get('slit') is False
            w = max(body.shape[1], 250); head = np.full((44, w, 3), 24, np.uint8)
            if body.shape[1] < w: body = np.hstack([body, np.full((body.shape[0], w - body.shape[1], 3), 24, np.uint8)])
            gs = n['ground_share']; col = (80, 170, 255) if kept or (gs is not None and gs >= 0.5) else (120, 255, 120)
            cv2.putText(head, '%s %s %s h%d %s' % (J['code'], J['view'].replace(' view', '').replace(' (not approved)', '*').replace(' picture', ''), q['of'].replace('piece_', 'p'), q['hole'], 'KEPT' if kept else ''), (3, 12), cv2.FONT_HERSHEY_SIMPLEX, 0.36, col, 1, cv2.LINE_AA)
            cv2.putText(head, '%.0f px, %.0f long, w %.2f, wall %s  %dx' % (q['area_px'], q['length_px'], q['width_px'], q['gap_median_px'], z), (3, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.34, (230, 230, 230), 1, cv2.LINE_AA)
            cv2.putText(head, 'ground %s, cover %s  x%d y%d' % ('-' if gs is None else '%.2f' % gs, '-' if n['cover_median'] is None else '%.2f' % n['cover_median'], round(b[0]), round(b[1])), (3, 38), cv2.FONT_HERSHEY_SIMPLEX, 0.34, col, 1, cv2.LINE_AA)
            row = dict(code=J['code'], view=J['view'], of=q['of'], hole=q['hole'], slit=not kept, box=b, area_px=q['area_px'], length_px=q['length_px'], width_px=q['width_px'], near_share=q['near_share'], wall_median_px=q['gap_median_px'],
                       picture_ground_share=gs, mask_cover_median=n['cover_median'], pixels=n['pixels'])
            items.append((row, np.vstack([head, body])))
        del mask, pic
    # the ones to look at first: kept ones, ground in the picture, over 60 px, long; then the rest in file order
    first = lambda r: (r['slit'] is False) or (r['picture_ground_share'] or 0) >= 0.5 or r['area_px'] > 60
    items = [x for x in items if first(x[0])] + [x for x in items if not first(x[0])]
    SW = SH = 1072; Gp = 6; sheets = []; cur = np.full((SH, SW, 3), 60, np.uint8); x = y = Gp; rowh = 0; bottom = 0
    for n_, (row, t) in enumerate(items):
        h, w = t.shape[:2]
        if w + 2 * Gp > SW or h + 2 * Gp > SH: f_ = min((SW - 2 * Gp) / float(w), (SH - 2 * Gp) / float(h)); t = cv2.resize(t, None, fx=f_, fy=f_, interpolation=cv2.INTER_AREA); h, w = t.shape[:2]; row['tile_reduced_to'] = round(f_, 2)
        if x + w + Gp > SW: x = Gp; y += rowh + Gp; rowh = 0
        if y + h + Gp > SH: sheets.append(cur[:bottom + Gp]); cur = np.full((SH, SW, 3), 60, np.uint8); x = y = Gp; rowh = 0; bottom = 0
        cur[y:y + h, x:x + w] = t; x += w + Gp; rowh = max(rowh, h); bottom = max(bottom, y + h); row['sheet'] = len(sheets) + 1
    if bottom: sheets.append(cur[:bottom + Gp])
    for old in glob.glob(to + 'thin slit holes at 6x or more - sheet *.jpg'): os.remove(old)
    for i, s in enumerate(sheets): cv2.imwrite(to + 'thin slit holes at 6x or more - sheet %02d of %02d.jpg' % (i + 1, len(sheets)), s, [cv2.IMWRITE_JPEG_QUALITY, 92])
    rows = [r for r, _ in items]; json.dump(rows, open(to + 'slit_holes.json', 'w'), indent=1)
    L = ['| sheet | weapon | view | piece | hole | left out of the SVG | area, px | length, px | width, px | wall to the next ring, median px | picture shows ground, share | mask cover, median | box x0, y0, x1, y1 |', '|' + '---|' * 13]
    for r in rows: L.append('| %d | %s | %s | %s | %d | %s | %.1f | %.1f | %.2f | %s | %s | %s | %s |' % (r['sheet'], r['code'], r['view'], r['of'], r['hole'], 'yes' if r['slit'] else 'NO, kept', r['area_px'], r['length_px'], r['width_px'], r['wall_median_px'],
                                                                                              r['picture_ground_share'], r['mask_cover_median'], ', '.join('%.0f' % v for v in r['box'])))
    open(to + 'slit_holes.md', 'w').write('\n'.join(L) + '\n')
    print('%d holes on %d sheets in %s' % (len(rows), len(sheets), to))


if __name__ == '__main__':
    main()
