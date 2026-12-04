#!/usr/bin/env python3
"""Outline files read once more (bardic_worker, Dec 4 2026). Read only: writes nothing outside mw/build_aids/check/.
  python3 svgread.py pack   [CODE..]   the outline files in references/build-aids/ as they stand (not-approved/BD195 too)
  python3 svgread.py source [CODE..]   the outline files in wap2/references/masters/views/ (remade, slit holes left out of the SVG)
Both against the masks of the pack. For every SVG:
  A  the outline check of check.py (SVG against polygons JSON, frame, ids, area, ends, axis), now knowing holes_slit
  B  the SVG read by a standard SVG library (cairosvg, cairo behind it): a copy in memory with fill white and stroke none,
     rendered at the frame's own size with the file's own fill-rule, cut at half cover (grey 128 and up), compared with the mask at 128.
     Twice: all paths, and only the paths whose id begins piece_. A third reading of all paths with shape-rendering crispEdges.
     "own" = the lead's own fill (crossings and fill_band of outlines.py, imported, not rewritten) of the rings the SVG holds.
Writes res_svgread_<set>.json."""
import sys
sys.dont_write_bytecode = True
import os, io, re, json, glob
import numpy as np, cv2
from PIL import Image
import xml.etree.ElementTree as ET
import cairosvg, cairocffi
import check as C
sys.path.insert(0, C.W + '/wap2/references/masters/tools/views/outlines')
from outlines import crossings, fill_band           # the lead's own fill: a pixel is inside if its centre is, even-odd over all rings

NS = '{http://www.w3.org/2000/svg}'

def views(codes):
    for c, w in C.WP.items():
        if codes and c not in codes: continue
        for vk, v in w['views'].items():
            if 'outline_svg' in v: yield c, c, vk, v, w['length_runs_along'] == 'columns'
    for c, w in C.I.get('not_approved', {}).items():
        if codes and c not in codes: continue
        for vk, v in w['views'].items():
            if 'outline_svg' in v: yield c, 'not-approved/' + c, vk, v, w['length_runs_along'] == 'columns'

def svg_rings(path):
    """rings per path id, read by the standard XML reader; the list of things that are not as they should be"""
    bad = []; root = ET.parse(path).getroot()
    kids = list(root); other = [k.tag for k in kids if k.tag != NS + 'path']
    if root.tag != NS + 'svg': bad.append('root is %s' % root.tag)
    if other: bad.append('elements other than path: %s' % sorted(set(other)))
    paths = [k for k in kids if k.tag == NS + 'path']; ids = [p.get('id') for p in paths]
    if len(set(ids)) != len(ids): bad.append('ids not unique')
    badid = [i for i in ids if not re.fullmatch(r'(piece|sliver)_\d{3}', i or '')]
    if badid: bad.append('ids not piece_NNN / sliver_NNN: %s' % badid[:5])
    fr = sorted(set(p.get('fill-rule') for p in paths)); fl = sorted(set(p.get('fill') for p in paths)); st = sorted(set(p.get('stroke') for p in paths))
    if fr != ['evenodd']: bad.append('fill-rule %s' % fr)
    svg = {}
    for p in paths:
        dd = p.get('d'); rings = []
        if not re.fullmatch(r'[MLZ0-9.\- \n]+', dd): bad.append('%s: d holds something else than M, L, Z and numbers' % p.get('id'))
        for sub in [x for x in dd.split('Z') if x.strip()]:
            tk = sub.split()
            if tk[0] != 'M' or any(t != 'L' for t in tk[3::3]) or len(tk) % 3 != 0: bad.append('%s: a sub-path is not M x y (L x y)*' % p.get('id')); continue
            rings.append(np.array([[float(tk[i + 1]), float(tk[i + 2])] for i in range(0, len(tk), 3)]))
        if not dd.strip().endswith('Z'): bad.append('%s: path not closed by Z' % p.get('id'))
        svg[p.get('id')] = rings
    return root, svg, bad, dict(fill=fl, stroke=st, fill_rule=fr)

def part_a(dsj, dm, v, lying):
    r = {}; fw, fh = v['size']
    root, svg, bad, att = svg_rings(dsj + v['outline_svg']); r['svg_attributes'] = att
    if [root.get('width'), root.get('height'), root.get('viewBox')] != [str(fw), str(fh), '0 0 %d %d' % (fw, fh)]: bad.append('width/height/viewBox %s %s %s against frame %dx%d' % (root.get('width'), root.get('height'), root.get('viewBox'), fw, fh))
    J = json.load(open(dsj + v['outline_json'])); ck = J['check']
    if J.get('frame') != [fw, fh]: bad.append('JSON frame %s' % J.get('frame'))
    slits_in = ck.get('slit_holes_written_to_svg', True); has_flags = all('holes_slit' in p for p in J['pieces'])
    if not slits_in and not has_flags: bad.append('JSON says slit holes are not written to the SVG but has no holes_slit')
    full = {p['id']: [p['outer']] + p['holes'] for p in J['pieces']}
    kept = {p['id']: [p['outer']] + [h for h, sl in zip(p['holes'], p.get('holes_slit', [False] * len(p['holes']))) if slits_in or not sl] for p in J['pieces']}
    left = [(p['id'], j + 1, h) for p in J['pieces'] for j, (h, sl) in enumerate(zip(p['holes'], p.get('holes_slit', [False] * len(p['holes'])))) if sl and not slits_in]
    flagged = sum(sum(p.get('holes_slit', [])) for p in J['pieces'])
    for p in J['pieces']:
        if 'holes_slit' in p and len(p['holes_slit']) != len(p['holes']): bad.append('%s: holes_slit has %d flags for %d holes' % (p['id'], len(p['holes_slit']), len(p['holes'])))
    if len(J['pieces']) != len(full): bad.append('JSON ids not unique')
    if sorted(kept) != sorted(svg): bad.append('pieces differ: only in SVG %s, only in JSON %s' % (sorted(set(svg) - set(kept))[:5], sorted(set(kept) - set(svg))[:5]))
    worst = 0.0; nd = 0
    for i in set(kept) & set(svg):
        if [len(x) for x in kept[i]] != [len(x) for x in svg[i]]: nd += 1; continue
        for a, b in zip(kept[i], svg[i]): worst = max(worst, float(np.abs(np.asarray(a) - np.asarray(b)).max()))
    if nd: bad.append('%d pieces whose rings have other node counts in the SVG than in the JSON (slit holes taken out where the JSON says so)' % nd)
    if worst > 0.0006: bad.append('largest coordinate difference SVG against JSON %.4f' % worst)
    allp = np.concatenate([np.asarray(x) for rr in full.values() for x in rr])
    r['x_range'] = [float(allp[:, 0].min()), float(allp[:, 0].max())]; r['y_range'] = [float(allp[:, 1].min()), float(allp[:, 1].max())]
    if allp[:, 0].min() < 0 or allp[:, 1].min() < 0 or allp[:, 0].max() > fw or allp[:, 1].max() > fh: bad.append('coordinates outside the frame')
    ar = lambda rings: sum(abs(C.ring_area(rr[0])) - sum(abs(C.ring_area(h)) for h in rr[1:]) for rr in rings.values())
    area_full = ar(full); area_svg = sum(abs(C.ring_area(rr[0])) - sum(abs(C.ring_area(h)) for h in rr[1:]) for rr in svg.values())
    area_left = sum(abs(C.ring_area(h)) for _, _, h in left)
    m = C.gray(dm + v['mask']); n = int((m >= 128).sum())
    sw = ck.get('svg_as_written')
    r.update({'paths': len(svg), 'pieces': sum(1 for i in svg if i.startswith('piece')), 'slivers': sum(1 for i in svg if i.startswith('sliver')),
              'rings_in_svg': sum(len(x) for x in svg.values()), 'holes_in_svg': sum(len(x) - 1 for x in svg.values()), 'holes_in_json': sum(len(x) - 1 for x in full.values()),
              'holes_flagged_slit_in_json': flagged, 'slit_holes_left_out_of_svg_counted': len(left), 'slit_holes_left_out_area_px_counted': round(area_left, 2),
              'json_thin_slit_holes': ck.get('thin_slit_holes'), 'json_slit_holes_written_to_svg': ck.get('slit_holes_written_to_svg'),
              'json_svg_as_written': {k: sw[k] for k in ('pieces', 'holes', 'slit_holes_left_out', 'slit_holes_left_out_area_px', 'polygon_area_px')} if sw else None,
              'json_svg_as_written_fill': sw['filled_back_at_mask_size'] if sw else None, 'json_fill_all_rings': ck.get('filled_back_at_mask_size'),
              'largest_coordinate_difference_svg_json': worst, 'area_all_json_rings_px': round(area_full, 1), 'area_svg_rings_px': round(area_svg, 1), 'json_polygon_area_px': ck.get('polygon_area_px'),
              'mask_px_at_128': n, 'area_all_json_rings_minus_mask_px': round(area_full - n, 1), 'area_svg_rings_minus_mask_px': round(area_svg - n, 1), 'area_svg_off_pct': round((area_svg - n) / n * 100, 4),
              'index_mask_px_at_half_cover': v['mask_px_at_half_cover'], 'json_mask_pixels': ck.get('filled_back_at_mask_size', {}).get('mask_pixels')})
    if v['mask_px_at_half_cover'] != n: bad.append('index mask_px_at_half_cover %d, the mask has %d' % (v['mask_px_at_half_cover'], n))
    if r['json_mask_pixels'] != n: bad.append('JSON mask_pixels %s, the mask of the pack has %d' % (r['json_mask_pixels'], n))
    if abs(area_svg - n) / n > 0.005: bad.append('SVG rings area is %.3f %% off the mask' % ((area_svg - n) / n * 100))
    if abs(area_full - (ck.get('polygon_area_px') or 0)) > 0.6: bad.append('JSON polygon_area_px %s, all rings of the JSON give %.1f' % (ck.get('polygon_area_px'), area_full))
    if ck.get('thin_slit_holes') is not None and has_flags and ck['thin_slit_holes'] != flagged: bad.append('JSON thin_slit_holes %d, holes_slit flags %d' % (ck['thin_slit_holes'], flagged))
    if sw:
        if sw['slit_holes_left_out'] != len(left): bad.append('svg_as_written.slit_holes_left_out %d, counted %d' % (sw['slit_holes_left_out'], len(left)))
        if abs(sw['slit_holes_left_out_area_px'] - area_left) > 0.15: bad.append('svg_as_written.slit_holes_left_out_area_px %.1f, the rings give %.2f' % (sw['slit_holes_left_out_area_px'], area_left))
        if abs(sw['polygon_area_px'] - area_svg) > 0.6: bad.append('svg_as_written.polygon_area_px %.1f, the SVG rings give %.1f' % (sw['polygon_area_px'], area_svg))
        if sw['pieces'] != len(svg) or sw['holes'] != r['holes_in_svg']: bad.append('svg_as_written pieces/holes %d/%d, the SVG has %d/%d' % (sw['pieces'], sw['holes'], len(svg), r['holes_in_svg']))
    txt = open(dsj + v['outline_svg']).read(); cm = re.search(r'WITHOUT its (\d+) thin slit holes', txt)
    r['svg_comment_says_left_out'] = int(cm.group(1)) if cm else (0 if 'has no thin slit holes' in txt else None)
    if r['svg_comment_says_left_out'] is not None and r['svg_comment_says_left_out'] != len(left): bad.append('the SVG comment says %d slit holes left out, counted %d' % (r['svg_comment_says_left_out'], len(left)))
    ys, xs = np.where(m >= 128); ends = [int(xs.min()), int(xs.max())] if lying else [int(ys.min()), int(ys.max())]
    ie = v.get('weapon_ends_columns' if lying else 'weapon_ends_rows'); r['weapon_ends_index'] = ie; r['mask_first_last'] = ends; r['curve_first_last'] = r['x_range'] if lying else r['y_range']
    if ie != ends: bad.append('weapon ends in the index %s, the mask at 128 runs %s to %s' % (ie, ends[0], ends[1]))
    ja = J.get('axis', {}); ia = v.get('axis', {})
    if any(ja.get(k) != ia.get(k) for k in ia): bad.append('axis in the index %s, in the outline JSON %s' % (ia, {k: ja.get(k) for k in ia}))
    r['bad'] = bad
    return r, svg, m >= 128, left, txt

def render(txt, fw, fh):
    png = cairosvg.svg2png(bytestring=txt.encode('utf-8'), output_width=fw, output_height=fh, background_color='#000000')
    im = Image.open(io.BytesIO(png)); assert im.size == (fw, fh), im.size
    a = np.array(im.convert('RGB')); assert (a[..., 0] == a[..., 1]).all() and (a[..., 0] == a[..., 2]).all()
    return a[..., 0]

def blobs(D):
    """how many pixels, the largest clump (8-connected), and how deep the deepest pixel lies inside its clump (1.0 = clumps one pixel thick)"""
    n = int(D.sum())
    if n == 0: return dict(px=0, largest_clump_px=0, deepest_px=0.0, clumps=0)
    u = D.astype(np.uint8); k, lab, st, _ = cv2.connectedComponentsWithStats(u, connectivity=8)
    dep = float(cv2.distanceTransform(np.pad(u, 1), cv2.DIST_L2, 5).max())
    return dict(px=n, largest_clump_px=int(st[1:, cv2.CC_STAT_AREA].max()), deepest_px=round(dep, 2), clumps=int(k - 1))

def cmp(f, m):
    d = f != m; i = int((f & m).sum()); u = int((f | m).sum())
    return dict(filled_px=int(f.sum()), differ_px=int(d.sum()), only_in_fill_px=int((f & ~m).sum()), only_in_mask_px=int((m & ~f).sum()), overlap=round(i / float(max(u, 1)), 6), surplus_px=int(f.sum()) - int(m.sum()), **{'differ_' + k: x for k, x in blobs(d).items() if k != 'px'})

def part_b(svg, mask, left, txt, v):
    fw, fh = v['size']; r = {}
    npaths = len(svg); t = txt.replace('fill="none"', 'fill="#ffffff"').replace('stroke="#00a000"', 'stroke="none"')
    r['copies_changed'] = {'fill none to white': txt.count('fill="none"'), 'stroke to none': txt.count('stroke="#00a000"'), 'paths': npaths}
    assert txt.count('fill="none"') == npaths and txt.count('stroke="#00a000"') == npaths
    tp, ns = re.subn(r'<path id="sliver_\d+"[^>]*/>\n?', '', t); assert ns == sum(1 for i in svg if i.startswith('sliver')), ns
    tc = t.replace('<path ', '<path shape-rendering="crispEdges" ')
    ga = render(t, fw, fh); gp = render(tp, fw, fh) if ns else ga; gc = render(tc, fw, fh)
    fa, fp, fc = ga >= 128, gp >= 128, gc >= 128
    r['grey_levels_crisp'] = [int(x) for x in np.unique(gc)][:6]
    R, Cc = crossings([x for rr in svg.values() for x in rr], 1.0, 1.0); own = fill_band(R, Cc, 0, fh, fw)
    pr = [x for i, rr in svg.items() if i.startswith('piece') for x in rr]; R2, C2 = crossings(pr, 1.0, 1.0); ownp = fill_band(R2, C2, 0, fh, fw)
    r['cairo_all_paths_vs_mask'] = cmp(fa, mask); r['cairo_pieces_only_vs_mask'] = cmp(fp, mask); r['cairo_crisp_all_paths_vs_mask'] = cmp(fc, mask)
    r['own_fill_all_paths_vs_mask'] = cmp(own, mask); r['own_fill_pieces_only_vs_mask'] = cmp(ownp, mask)
    r['cairo_all_paths_vs_own_fill'] = cmp(fa, own); r['cairo_pieces_only_vs_own_fill'] = cmp(fp, ownp); r['cairo_crisp_all_paths_vs_own_fill'] = cmp(fc, own)
    r['cairo_cover_area_all_paths_px'] = round(float(ga.sum(dtype=np.float64)) / 255.0, 1); r['cairo_cover_area_pieces_only_px'] = round(float(gp.sum(dtype=np.float64)) / 255.0, 1)
    r['sliver_px_cairo'] = int(fa.sum()) - int(fp.sum())
    # the slit holes the SVG leaves out: what cairo fills there, and what the mask has there
    if left:
        box = np.zeros(mask.shape, bool); hole = np.zeros(mask.shape, bool)
        Rh, Ch = crossings([np.asarray(h) for _, _, h in left], 1.0, 1.0); hole = fill_band(Rh, Ch, 0, fh, fw)      # pixels whose centre lies in a left-out slit hole (own fill of those rings alone)
        for _, _, h in left:
            h = np.asarray(h); x0, y0, x1, y1 = int(np.floor(h[:, 0].min())) - 1, int(np.floor(h[:, 1].min())) - 1, int(np.ceil(h[:, 0].max())) + 1, int(np.ceil(h[:, 1].max())) + 1
            box[max(y0, 0):y1, max(x0, 0):x1] = True
        r['slit'] = {'holes_left_out': len(left), 'pixel_centres_inside_the_left_out_holes': int(hole.sum()), 'of_them_filled_by_cairo': int((hole & fa).sum()), 'of_them_empty_in_mask': int((hole & ~mask).sum()),
                     'cairo_only_in_fill_inside_slit_boxes_px': int((fa & ~mask & box).sum()), 'cairo_only_in_fill_outside_slit_boxes_px': int((fa & ~mask & ~box).sum()),
                     'mask_empty_inside_slit_boxes_px': int((~mask & box).sum()), 'cairo_empty_inside_slit_boxes_px': int((~fa & box).sum())}
    return r, fa, ga

def main():
    which = sys.argv[1]; codes = sys.argv[2:]; res = {}; finds = []
    out = '%s/res_svgread_%s.json' % (C.HERE, which)
    for c, folder, vk, v, lying in views(codes):
        dm = '%s/%s/' % (C.B, folder); dsj = dm if which == 'pack' else '%s/%s/' % (C.VW, c)
        key = '%s %s' % (c, vk)
        try: a, svg, mask, left, txt = part_a(dsj, dm, v, lying)
        except Exception as e: finds.append({'w': 3, 'view': key, 'what': 'outline files do not read', 'err': repr(e)}); print(key, 'ERROR', repr(e), flush=True); continue
        b, fa, ga = part_b(svg, mask, left, txt, v)
        np.save('%s/svgread_tmp/%s_%s_%s.npy' % (C.HERE, which, c, vk), np.packbits(fa))   # cairo's half-cover fill of all paths, for the pack against source comparison
        res[key] = {'folder': folder, 'svg': dsj.replace(C.W + '/', '') + v['outline_svg'], 'sha256_svg': C.sha(dsj + v['outline_svg']), 'frame': v['size'], 'A': a, 'B': b}
        if a['bad']: finds.append({'w': 2, 'view': key, 'what': 'outline files', 'bad': a['bad']})
        x = b['cairo_all_paths_vs_mask']; y = b['cairo_all_paths_vs_own_fill']; z = b['cairo_pieces_only_vs_mask']
        print('%-18s paths %2d holes %3d left out %2d (%.1f px) | cairo all: differ %5d overlap %.6f surplus %+5d | pieces only: differ %5d overlap %.6f | cairo vs own: %4d px, largest clump %d, deepest %.2f | own vs mask differ %d (json %s) | bad %s'
              % (key, a['paths'], a['holes_in_svg'], a['slit_holes_left_out_of_svg_counted'], a['slit_holes_left_out_area_px_counted'], x['differ_px'], x['overlap'], x['surplus_px'], z['differ_px'], z['overlap'], y['differ_px'], y['differ_largest_clump_px'], y['differ_deepest_px'],
                 b['own_fill_all_paths_vs_mask']['differ_px'], (a['json_svg_as_written_fill'] or a['json_fill_all_rings'])['pixels_that_differ'], a['bad']), flush=True)
        json.dump({'set': which, 'library': 'cairosvg %s, cairocffi %s, cairo %s' % (cairosvg.__version__, cairocffi.version, cairocffi.cairo_version_string()), 'results': res, 'findings': finds}, open(out, 'w'), indent=1)
    print('%s: %d views, %d findings' % (which, len(res), len(finds)))
    for f in finds: print('  FINDING', json.dumps(f)[:800])

if __name__ == '__main__':
    os.makedirs(C.HERE + '/svgread_tmp', exist_ok=True); main()
