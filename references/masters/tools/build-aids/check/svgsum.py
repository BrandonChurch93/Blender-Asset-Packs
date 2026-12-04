#!/usr/bin/env python3
"""Sums of svgread.py (bardic_worker). Reads res_svgread_pack.json, res_svgread_source.json and the kept cairo fills in svgread_tmp/. Writes res_svgsum.json and prints tables."""
import json, sys, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(HERE + '/res_svgread_pack.json')); S = json.load(open(HERE + '/res_svgread_source.json'))
out = {'library': P['library'], 'views': {}}
def rng(vals): return [min(vals), max(vals)]
for which, R in (('pack', P), ('source', S)):
    rs = R['results']; print('\n== %s: %d views, findings %d ==' % (which, len(rs), len(R['findings'])))
    for f in R['findings']: print('  FINDING', json.dumps(f)[:600])
    print('view | paths | holes in SVG | left out n (area) | cairo all: differ, overlap, surplus | cairo pieces only: differ, overlap | cairo against own fill: px, largest clump, deepest | crisp against own: px | own against mask: differ (JSON says)')
    for k, r in rs.items():
        a, b = r['A'], r['B']; x, z, y, yc, o = b['cairo_all_paths_vs_mask'], b['cairo_pieces_only_vs_mask'], b['cairo_all_paths_vs_own_fill'], b['cairo_crisp_all_paths_vs_own_fill'], b['own_fill_all_paths_vs_mask']
        js = (a['json_svg_as_written_fill'] or a['json_fill_all_rings'])
        print('%-18s | %2d | %3d | %2d (%6.1f) | %5d %.6f %+5d | %5d %.6f | %4d %3d %.2f | %4d | %5d (%5d, filled %d against %d)' % (k, a['paths'], a['holes_in_svg'], a['slit_holes_left_out_of_svg_counted'], a['slit_holes_left_out_area_px_counted'],
              x['differ_px'], x['overlap'], x['surplus_px'], z['differ_px'], z['overlap'], y['differ_px'], y['differ_largest_clump_px'], y['differ_deepest_px'], yc['differ_px'], o['differ_px'], js['pixels_that_differ'], o['filled_px'], js['filled_pixels']))
    B = [r['B'] for r in rs.values()]; A = [r['A'] for r in rs.values()]
    s = {'views': len(rs),
         'cairo_all_vs_mask_differ_px': rng([b['cairo_all_paths_vs_mask']['differ_px'] for b in B]), 'cairo_all_vs_mask_overlap': rng([b['cairo_all_paths_vs_mask']['overlap'] for b in B]),
         'cairo_all_vs_mask_differ_pct_of_mask': rng([round(100.0 * b['cairo_all_paths_vs_mask']['differ_px'] / a['mask_px_at_128'], 4) for a, b in zip(A, B)]),
         'cairo_all_vs_mask_deepest': rng([b['cairo_all_paths_vs_mask']['differ_deepest_px'] for b in B]),
         'cairo_pieces_vs_mask_differ_px': rng([b['cairo_pieces_only_vs_mask']['differ_px'] for b in B]), 'cairo_pieces_vs_mask_overlap': rng([b['cairo_pieces_only_vs_mask']['overlap'] for b in B]),
         'cairo_all_vs_own_px': rng([b['cairo_all_paths_vs_own_fill']['differ_px'] for b in B]), 'cairo_all_vs_own_overlap': rng([b['cairo_all_paths_vs_own_fill']['overlap'] for b in B]),
         'cairo_all_vs_own_largest_clump': rng([b['cairo_all_paths_vs_own_fill']['differ_largest_clump_px'] for b in B]), 'cairo_all_vs_own_deepest': rng([b['cairo_all_paths_vs_own_fill']['differ_deepest_px'] for b in B]),
         'cairo_pieces_vs_own_px': rng([b['cairo_pieces_only_vs_own_fill']['differ_px'] for b in B]), 'cairo_pieces_vs_own_deepest': rng([b['cairo_pieces_only_vs_own_fill']['differ_deepest_px'] for b in B]),
         'cairo_crisp_vs_own_px': rng([b['cairo_crisp_all_paths_vs_own_fill']['differ_px'] for b in B]), 'cairo_crisp_vs_own_deepest': rng([b['cairo_crisp_all_paths_vs_own_fill']['differ_deepest_px'] for b in B]),
         'own_vs_json_differ_px_off': rng([b['own_fill_all_paths_vs_mask']['differ_px'] - (a['json_svg_as_written_fill'] or a['json_fill_all_rings'])['pixels_that_differ'] for a, b in zip(A, B)]),
         'own_vs_json_filled_px_off': rng([b['own_fill_all_paths_vs_mask']['filled_px'] - (a['json_svg_as_written_fill'] or a['json_fill_all_rings'])['filled_pixels'] for a, b in zip(A, B)]),
         'cover_area_minus_svg_rings_area_px': rng([round(b['cairo_cover_area_all_paths_px'] - a['area_svg_rings_px'], 1) for a, b in zip(A, B)]),
         'largest_coordinate_difference_svg_json': max(a['largest_coordinate_difference_svg_json'] for a in A),
         'sum_paths': sum(a['paths'] for a in A), 'sum_pieces': sum(a['pieces'] for a in A), 'sum_slivers': sum(a['slivers'] for a in A), 'sum_holes_in_svg': sum(a['holes_in_svg'] for a in A), 'sum_holes_in_json': sum(a['holes_in_json'] for a in A),
         'sum_slit_left_out': sum(a['slit_holes_left_out_of_svg_counted'] for a in A), 'sum_slit_left_out_area_px': round(sum(a['slit_holes_left_out_area_px_counted'] for a in A), 1), 'views_with_bad': [k for k, r in rs.items() if r['A']['bad']]}
    out[which] = s; print(json.dumps(s, indent=1))
# the slit holes: source (left out) against pack (in), both read by cairo
print('\n== slit holes: the remade SVG (holes left out) against the SVG of the pack (holes in), same masks ==')
print('view | holes left out | JSON area px | rings area px | cairo cover area: remade - pack | cairo half cover px: remade - pack | px that differ remade/pack | of them outside the left-out holes + 1 px | pixel centres in the holes | filled by cairo (remade) | empty in mask | remade surplus over mask px | pack surplus px')
rows = {}
for k, rs in S['results'].items():
    if k not in P['results']: continue
    rp = P['results'][k]; a, b = rs['A'], rs['B']; ap, bp = rp['A'], rp['B']
    c, vk = k.split(' '); fw, fh = rs['frame']
    fs = np.unpackbits(np.load('%s/svgread_tmp/source_%s_%s.npy' % (HERE, c, vk)))[:fw * fh].reshape(fh, fw).astype(bool)
    fp = np.unpackbits(np.load('%s/svgread_tmp/pack_%s_%s.npy' % (HERE, c, vk)))[:fw * fh].reshape(fh, fw).astype(bool)
    d = fs != fp; sl = b.get('slit', {})
    row = {'holes_left_out': a['slit_holes_left_out_of_svg_counted'], 'json_slit_area_px': (a['json_svg_as_written'] or {}).get('slit_holes_left_out_area_px'), 'rings_slit_area_px': a['slit_holes_left_out_area_px_counted'],
           'cairo_cover_area_remade_minus_pack_px': round(b['cairo_cover_area_all_paths_px'] - bp['cairo_cover_area_all_paths_px'], 1), 'cairo_half_cover_px_remade_minus_pack': int(fs.sum()) - int(fp.sum()),
           'px_that_differ_remade_pack': int(d.sum()), 'px_only_in_pack_fill': int((fp & ~fs).sum()), 'pixel_centres_in_left_out_holes': sl.get('pixel_centres_inside_the_left_out_holes', 0), 'of_them_filled_by_cairo_remade': sl.get('of_them_filled_by_cairo', 0),
           'of_them_empty_in_mask': sl.get('of_them_empty_in_mask', 0), 'remade_surplus_over_mask_px': b['cairo_all_paths_vs_mask']['surplus_px'], 'pack_surplus_over_mask_px': bp['cairo_all_paths_vs_mask']['surplus_px'],
           'own_fill_px_remade_minus_pack': b['own_fill_all_paths_vs_mask']['filled_px'] - bp['own_fill_all_paths_vs_mask']['filled_px'],
           'pack_rings_same_as_remade_all_json_rings': abs(ap['area_all_json_rings_px'] - a['area_all_json_rings_px']) < 0.05 and ap['holes_in_json'] == a['holes_in_json'] and ap['paths'] == a['paths'],
           'pack_svg_holes': ap['holes_in_svg'], 'remade_svg_holes': a['holes_in_svg']}
    rows[k] = row
    print('%-18s | %2d | %6s | %7.2f | %+7.1f | %+5d | %5d (only in pack %d) | centres %4d, cairo fills %4d, mask empty %4d | own fill %+5d | surplus %+5d / %+5d | same rings %s' % (k, row['holes_left_out'], row['json_slit_area_px'], row['rings_slit_area_px'], row['cairo_cover_area_remade_minus_pack_px'],
          row['cairo_half_cover_px_remade_minus_pack'], row['px_that_differ_remade_pack'], row['px_only_in_pack_fill'], row['pixel_centres_in_left_out_holes'], row['of_them_filled_by_cairo_remade'], row['of_them_empty_in_mask'], row['own_fill_px_remade_minus_pack'], row['remade_surplus_over_mask_px'], row['pack_surplus_over_mask_px'], row['pack_rings_same_as_remade_all_json_rings']))
out['slit'] = rows
off = [abs(r['cairo_cover_area_remade_minus_pack_px'] - r['rings_slit_area_px']) for r in rows.values()]
out['slit_sums'] = {'views': len(rows), 'views_with_holes_left_out': sum(1 for r in rows.values() if r['holes_left_out']), 'holes_left_out': sum(r['holes_left_out'] for r in rows.values()), 'json_area_px': round(sum(r['json_slit_area_px'] or 0 for r in rows.values()), 1),
                    'cairo_cover_area_px': round(sum(r['cairo_cover_area_remade_minus_pack_px'] for r in rows.values()), 1), 'largest_view_off_cover_area_against_rings_px': round(max(off), 2),
                    'largest_view_off_json_against_rings_px': round(max(abs((r['json_slit_area_px'] or 0) - r['rings_slit_area_px']) for r in rows.values()), 2),
                    'cairo_half_cover_px': sum(r['cairo_half_cover_px_remade_minus_pack'] for r in rows.values()), 'own_fill_px': sum(r['own_fill_px_remade_minus_pack'] for r in rows.values()), 'pixel_centres_in_holes': sum(r['pixel_centres_in_left_out_holes'] for r in rows.values()),
                    'centres_filled_by_cairo': sum(r['of_them_filled_by_cairo_remade'] for r in rows.values()), 'centres_empty_in_mask': sum(r['of_them_empty_in_mask'] for r in rows.values()), 'px_only_in_pack_fill': sum(r['px_only_in_pack_fill'] for r in rows.values()),
                    'views_where_rings_not_same': [k for k, r in rows.items() if not r['pack_rings_same_as_remade_all_json_rings']]}
print(json.dumps(out['slit_sums'], indent=1))
json.dump(out, open(HERE + '/res_svgsum.json', 'w'), indent=1)
