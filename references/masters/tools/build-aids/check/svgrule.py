#!/usr/bin/env python3
"""Control (bardic_worker): does the library's reading hang on the fill-rule? The same copy rendered by cairosvg with fill-rule evenodd (as written) and with nonzero put in its place. Writes res_svgrule.json."""
import sys
sys.dont_write_bytecode = True
import json, numpy as np
import check as C
from svgread import views, render
res = {}
for which in ('pack', 'source'):
    for c, folder, vk, v, lying in views([]):
        d = '%s/%s/' % (C.B, folder) if which == 'pack' else '%s/%s/' % (C.VW, c); fw, fh = v['size']
        t = open(d + v['outline_svg']).read().replace('fill="none"', 'fill="#ffffff"').replace('stroke="#00a000"', 'stroke="none"')
        a = render(t, fw, fh) >= 128; b = render(t.replace('fill-rule="evenodd"', 'fill-rule="nonzero"'), fw, fh) >= 128
        res['%s %s %s' % (which, c, vk)] = {'evenodd_px': int(a.sum()), 'nonzero_px': int(b.sum()), 'differ_px': int((a != b).sum())}
        print(which, c, vk, res['%s %s %s' % (which, c, vk)], flush=True)
json.dump(res, open(C.HERE + '/res_svgrule.json', 'w'), indent=1)
