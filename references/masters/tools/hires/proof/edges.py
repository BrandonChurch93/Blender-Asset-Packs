#!/usr/bin/env python3
"""Lead: how much harder the dark drawn edge reads in the hi-res front than in the approved picture plainly enlarged.
For the second place of every weapon in picks.json (an edge against the ground or a broad surface), box 270x400 hi-res px:
pixels darker than 40 (mean of R, G, B), the darkest and the brightest pixel, in the approved picture enlarged 5/3 (Lanczos) and in the hi-res front.
Reads only. Writes edges.json and edges.md."""
import json, glob, numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
W = '/home/user/workspace'
pk = json.load(open(W + '/mw/hires/proof/picks.json'))
cw, ch = pk['crop']
rows = []
for setname, ws in pk['sets'].items():
    for w in ws:
        c = w['code']
        if c == 'BD195': continue                                   # not approved
        hp = glob.glob(f'{W}/mw/hires/{c}/out/*front view at rendered resolution - *.png')[0]
        ap = glob.glob(f'{W}/wap2/references/approved/*{c} *.png')[0]
        H = Image.open(hp).convert('RGB'); A = Image.open(ap).convert('RGB')
        for i, p in enumerate(w['places']):
            x0 = max(0, min(H.width - cw, p['x'] - cw // 2)); y0 = max(0, min(H.height - ch, p['y'] - ch // 2))
            pad = 12
            fx0 = int(np.floor((x0 - pad) * 0.6)); fy0 = int(np.floor((y0 - pad) * 0.6)); fx1 = int(np.ceil((x0 + cw + pad) * 0.6)) + 1; fy1 = int(np.ceil((y0 + ch + pad) * 0.6)) + 1
            fx0 = max(fx0, 0); fy0 = max(fy0, 0); fx1 = min(fx1, A.width); fy1 = min(fy1, A.height)
            # enlarge the whole neighbourhood so the crop is the same as a crop of the whole picture enlarged (to within the filter's reach)
            sub = A.crop((fx0, fy0, fx1, fy1)); sw, sh = sub.size
            # exact 5/3 only if the sub-box maps to whole hi-res pixels: use box sizes that are multiples of 3
            fx0 -= fx0 % 3; fy0 -= fy0 % 3; fx1 += (-fx1) % 3; fy1 += (-fy1) % 3
            fx1 = min(fx1, A.width); fy1 = min(fy1, A.height)
            sub = A.crop((fx0, fy0, fx1, fy1))
            E = sub.resize((sub.width * 5 // 3, sub.height * 5 // 3), Image.LANCZOS)
            ox = x0 - fx0 * 5 // 3; oy = y0 - fy0 * 5 // 3
            e = np.asarray(E.crop((ox, oy, ox + cw, oy + ch)), dtype=np.float32).mean(axis=2)
            h = np.asarray(H.crop((x0, y0, x0 + cw, y0 + ch)), dtype=np.float32).mean(axis=2)
            rows.append(dict(code=c, name=w['name'], place=i + 1, what=p['what'], box=[x0, y0, x0 + cw, y0 + ch],
                             darker_than_40_enlarged=int((e < 40).sum()), darker_than_40_hires=int((h < 40).sum()),
                             darkest_enlarged=round(float(e.min()), 1), darkest_hires=round(float(h.min()), 1),
                             brightest_enlarged=round(float(e.max()), 1), brightest_hires=round(float(h.max()), 1)))
json.dump(rows, open(W + '/mw/hires/proof/edges.json', 'w'), indent=1)
L = ['# Edges: the hi-res front against the approved picture plainly enlarged (MEASURED by the lead, edges.py)\n',
     'Box 270x400 hi-res px round each place of `picks.json`. "Darker than 40": pixels whose mean of R, G and B is under 40. Enlarged = the approved picture, 5/3, Lanczos.\n',
     '| Weapon | Place | Box (hi-res px) | Darker than 40: enlarged / hi-res | Darkest: enlarged / hi-res | Brightest: enlarged / hi-res |', '|---|---|---|---|---|---|']
for r in rows:
    L.append('| %s %s | %s | %s | %d / %d | %.0f / %.0f | %.0f / %.0f |' % (r['code'], r['name'], r['what'], r['box'], r['darker_than_40_enlarged'], r['darker_than_40_hires'], r['darkest_enlarged'], r['darkest_hires'], r['brightest_enlarged'], r['brightest_hires']))
open(W + '/mw/hires/proof/edges.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
