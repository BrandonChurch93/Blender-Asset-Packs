"""What the half-cover line does to thin parts: numbers per view, read from the files outlines.py wrote.

    python3 /home/user/workspace/mw/views/outlines/thin_parts.py            every weapon in outlines/out/
    python3 /home/user/workspace/mw/views/outlines/thin_parts.py BD77 SW218 --crops /tmp/thin     also enlarged crops to look at

Per view, MEASURED on the mask the curve was traced from:
  pieces                       separate pieces in the curve file (nothing is bridged)
  thin kept                    pixels inside the curve that sit in parts under 2 px wide (taken away by a 2x2 opening)
  pieces if corner contacts joined   groups of the mask above half cover, pixels touching by an edge OR a corner, 12 pixels or more
  pieces at one-eighth cover   the same count where the mask has at least one eighth cover (a soft mask joins thin bridges there)
  curve ends short             how far inside the first pixel with one-eighth cover the curve's outermost point lies, per side
  cover left outside           pixels with at least one eighth cover in the mask that lie more than 2 px outside the curve
                               (thin parts that fell below half cover, and dropped specks), and in how many groups
Writes outlines/out/thin_parts.json and thin_parts.md; crops only where --crops says.
"""
import sys, os, glob, json
import numpy as np, cv2
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outlines as O


def main():
    a = sys.argv[1:]; crops = None
    if '--crops' in a: i = a.index('--crops'); crops = a[i + 1].rstrip('/') + '/'; del a[i:i + 2]
    codes = a or sorted(os.path.basename(p.rstrip('/')) for p in glob.glob(O.HERE + 'out/*/'))
    npath = O.HERE + 'out/thin_parts.json'; res = json.load(open(npath)) if os.path.exists(npath) else {}
    for code in codes:
        res[code] = {}
        for f in sorted(glob.glob(O.HERE + 'out/%s/* outline polygons.json' % code)):
            J = json.load(open(f)); Wf, Hf = J['frame']; lying = Wf > Hf
            mask, top = O.read_mask(J['check']['mask_file'])
            if lying and mask.shape[0] > mask.shape[1]: mask = np.ascontiguousarray(np.rot90(mask, 1))
            Hm, Wm = mask.shape
            if (Wm, Hm) != (Wf, Hf): print(code, J['view'], 'mask is not at frame size, skipped'); continue
            rings = [np.array(p['outer']) for p in J['pieces']] + [np.array(h) for p in J['pieces'] for h in p['holes']]
            R, C = O.crossings(rings, 1.0, 1.0); kept = O.fill_band(R, C, 0, Hm, Wm).astype(np.uint8)
            thin = kept & (1 - cv2.morphologyEx(kept, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)))
            dist = cv2.distanceTransform(1 - kept, cv2.DIST_L2, 5)
            lost = ((mask >= top / 8.0) & (dist > 2.0)).astype(np.uint8)
            n, lab, st, _ = cv2.connectedComponentsWithStats(lost, connectivity=8)
            groups = sorted(([int(st[i, 4]), [int(st[i, 0]), int(st[i, 1]), int(st[i, 0] + st[i, 2]), int(st[i, 1] + st[i, 3])]] for i in range(1, n)), reverse=True)
            small = [[p['area_px'], [round(v) for v in p['bounding_box']]] for p in J['pieces'] if p['area_px'] < 2000]
            def groups_of(m):                                   # 8-connected groups of at least 12 pixels
                k, _, t, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), connectivity=8); return int((t[1:, 4] >= 12).sum())
            g_half = groups_of(mask > top / 2.0); g_eighth = groups_of(mask >= top / 8.0)
            ys, xs = np.nonzero(mask >= top / 8.0); bb = [min(p['bounding_box'][0] for p in J['pieces']), min(p['bounding_box'][1] for p in J['pieces']), max(p['bounding_box'][2] for p in J['pieces']), max(p['bounding_box'][3] for p in J['pieces'])]
            short = [round(bb[0] - float(xs.min()), 2), round(bb[1] - float(ys.min()), 2), round(float(xs.max()) + 1 - bb[2], 2), round(float(ys.max()) + 1 - bb[3], 2)]
            soft = int(((mask > 0) & (mask < top)).sum())
            r = dict(pieces=len(J['pieces']), holes=sum(len(p['holes']) for p in J['pieces']), pieces_under_2000_px=small,
                     mask_is='soft (%d pixels of part cover)' % soft if soft > 1000 else 'hard (%d pixels of part cover)' % soft,
                     groups_if_corner_contacts_joined_at_half_cover=g_half, groups_at_one_eighth_cover=g_eighth, curve_ends_short_of_one_eighth_cover_px_left_top_right_bottom=short,
                     pixels_inside_the_curve=int(kept.sum()), thin_kept_pixels_in_parts_under_2_px_wide=int(thin.sum()),
                     cover_left_outside_pixels=int(lost.sum()), cover_left_outside_groups=n - 1, largest_groups_left_outside=groups[:6])
            res[code][J['view']] = r
            print('%s %-17s %s | pieces %d, holes %d | thin kept %d px | cover left outside %d px in %d groups; largest %s | small pieces %s | groups with corners joined %d, at 1/8 cover %d | ends short of 1/8 cover L,T,R,B %s'
                  % (code, J['view'], r['mask_is'], r['pieces'], r['holes'], r['thin_kept_pixels_in_parts_under_2_px_wide'], r['cover_left_outside_pixels'], n - 1, groups[:4], small, g_half, g_eighth, short))
            if crops:
                os.makedirs(crops, exist_ok=True); pic = cv2.imread(J['picture'])
                if pic.shape[1] != Wf: pic = cv2.resize(pic, (Wf, Hf), interpolation=cv2.INTER_AREA)
                spots = [g[1] for g in groups[:3]] + [s[1] for s in small[:3]]
                for j, (x0, y0, x1, y1) in enumerate(spots):
                    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2; w, h = 110, 150; z = 6
                    ax, ay = int(np.clip(cx - w // 2, 0, Wf - w)), int(np.clip(cy - h // 2, 0, Hf - h))
                    tiles = []
                    for src in (pic[ay:ay + h, ax:ax + w], cv2.cvtColor((mask[ay:ay + h, ax:ax + w] * (255.0 / top)).astype(np.uint8), cv2.COLOR_GRAY2BGR)):
                        t = cv2.resize(src, None, fx=z, fy=z, interpolation=cv2.INTER_NEAREST)
                        q = lambda P: np.round((np.array(P) - [ax, ay]) * z * 16).astype(np.int32).reshape(-1, 1, 2)
                        for p in J['pieces']:
                            b = p['bounding_box']
                            if b[2] < ax or b[0] > ax + w or b[3] < ay or b[1] > ay + h: continue
                            cv2.polylines(t, [q(p['outer'])], True, O.GREEN, 1, cv2.LINE_AA, 4)
                            for hh in p['holes']: cv2.polylines(t, [q(hh)], True, O.ORANGE, 1, cv2.LINE_AA, 4)
                        tiles.append(t)
                    sheet = np.hstack([tiles[0], np.full((h * z, 6, 3), 255, np.uint8), tiles[1]])
                    cv2.putText(sheet, '%s %s x %d..%d y %d..%d, %dx: picture | mask' % (code, J['view'], ax, ax + w, ay, ay + h, z), (6, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
                    cv2.imwrite('%s%s_%s_%d.png' % (crops, code, J['view'].replace(' ', '_'), j), sheet)
            del mask, kept, dist, lost, lab
        json.dump(res, open(npath, 'w'), indent=1)
    rows = ['| weapon | view | mask | pieces | pieces if corner contacts joined | pieces at one-eighth cover | holes | curve ends short of one-eighth cover: left, top, right, bottom, px | pixels in parts under 2 px wide, kept | cover left more than 2 px outside the curve, px | in groups |', '|' + '---|' * 11]
    for code in sorted(res):
        for v, r in res[code].items():
            rows.append('| %s | %s | %s | %d | %d | %d | %d | %s | %d | %d | %d |' % (code, v, r['mask_is'].split(' ')[0], r['pieces'], r['groups_if_corner_contacts_joined_at_half_cover'], r['groups_at_one_eighth_cover'], r['holes'], ', '.join('%.1f' % x for x in r['curve_ends_short_of_one_eighth_cover_px_left_top_right_bottom']), r['thin_kept_pixels_in_parts_under_2_px_wide'], r['cover_left_outside_pixels'], r['cover_left_outside_groups']))
    open(O.HERE + 'out/thin_parts.md', 'w').write('\n'.join(rows) + '\n')


if __name__ == '__main__':
    main()
