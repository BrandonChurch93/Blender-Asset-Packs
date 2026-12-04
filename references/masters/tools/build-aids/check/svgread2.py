#!/usr/bin/env python3
"""A second standard SVG library on the same copies (bardic_worker): resvg (resvg-py). All paths and pieces only, at half cover, against the mask and against cairo's fill kept by svgread.py.
  python3 svgread2.py pack|source     writes res_svgread2_<set>.json"""
import sys
sys.dont_write_bytecode = True
import io, re, json
import numpy as np
from PIL import Image
import resvg_py
import check as C
from svgread import views, blobs, cmp
def render(txt, fw, fh):
    png = bytes(resvg_py.svg_to_bytes(svg_string=txt, width=fw, height=fh, background='#000000'))
    im = Image.open(io.BytesIO(png)); assert im.size == (fw, fh), im.size
    a = np.array(im.convert('RGB')); assert (a[..., 0] == a[..., 1]).all() and (a[..., 0] == a[..., 2]).all()
    return a[..., 0]
which = sys.argv[1]; res = {}
for c, folder, vk, v, lying in views(sys.argv[2:]):
    dm = '%s/%s/' % (C.B, folder); dsj = dm if which == 'pack' else '%s/%s/' % (C.VW, c); fw, fh = v['size']
    txt = open(dsj + v['outline_svg']).read(); t = txt.replace('fill="none"', 'fill="#ffffff"').replace('stroke="#00a000"', 'stroke="none"')
    tp, ns = re.subn(r'<path id="sliver_\d+"[^>]*/>\n?', '', t)
    ga = render(t, fw, fh); gp = render(tp, fw, fh) if ns else ga; fa, fp = ga >= 128, gp >= 128
    mask = C.gray(dm + v['mask']) >= 128
    ca = np.unpackbits(np.load('%s/svgread_tmp/%s_%s_%s.npy' % (C.HERE, which, c, vk)))[:fw * fh].reshape(fh, fw).astype(bool)
    r = {'resvg_all_paths_vs_mask': cmp(fa, mask), 'resvg_pieces_only_vs_mask': cmp(fp, mask), 'resvg_all_paths_vs_cairo': cmp(fa, ca), 'resvg_cover_area_all_paths_px': round(float(ga.sum(dtype=np.float64)) / 255.0, 1)}
    res['%s %s' % (c, vk)] = r; x, y = r['resvg_all_paths_vs_mask'], r['resvg_all_paths_vs_cairo']
    print('%-18s resvg all: differ %5d overlap %.6f surplus %+5d | pieces only: differ %5d overlap %.6f | resvg vs cairo: %4d px, largest clump %d, deepest %.2f | cover area %.1f' % ('%s %s' % (c, vk), x['differ_px'], x['overlap'], x['surplus_px'],
          r['resvg_pieces_only_vs_mask']['differ_px'], r['resvg_pieces_only_vs_mask']['overlap'], y['differ_px'], y['differ_largest_clump_px'], y['differ_deepest_px'], r['resvg_cover_area_all_paths_px']), flush=True)
    json.dump({'set': which, 'library': 'resvg-py 0.5.0', 'results': res}, open('%s/res_svgread2_%s.json' % (C.HERE, which), 'w'), indent=1)
