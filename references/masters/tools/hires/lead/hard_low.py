# Lead: is the approved cut-out's edge harder at the weapon's lower end? Reads only. Frame size 2160x3840 (BD201 3840x2160).
# A hard step (the maker's own definition, hires.py): the cover changes by half or more of full (128 of 255) within one frame pixel.
# Counted on the covered side of the outline (cover 128 or more, with a neighbour under 128 among the 8), by band of rows.
import cv2, glob, json, numpy as np, os, re, sys
PK = '/home/user/workspace/access-test/lead/references/build-aids'
res = {}
for d in sorted(os.listdir(PK)):
    if not re.match(r'^[A-Z]{2}\d+$', d): continue
    f = glob.glob(f'{PK}/{d}/*approved picture outline mask - *.png')
    if not f: continue
    al = cv2.imread(f[0], cv2.IMREAD_GRAYSCALE); ai = al.astype(np.int16)
    k = np.ones((3, 3), np.uint8)
    lo = cv2.erode(al, k).astype(np.int16)
    edge = (al >= 128) & (lo < 128)                       # covered side of the outline
    hard = edge & ((ai - lo) >= 128)
    veryhard = edge & (al >= 250) & (lo <= 5)             # full cover straight against none
    ys = np.where(al >= 128)[0]; y0, y1 = int(ys.min()), int(ys.max())
    low = np.zeros_like(edge); low[y1 - 170:y1 + 1] = True      # the lowest 171 rows of the weapon (file rows: about 285)
    top = np.zeros_like(edge); top[y0:y0 + 171] = True
    def sh(m, band): n = int((edge & band).sum()); return [int((m & band).sum()), n, round(float((m & band).sum()) / max(n, 1), 4)]
    res[d] = {'rows': [y0, y1], 'hard_low': sh(hard, low), 'hard_top': sh(hard, top), 'hard_rest': sh(hard, ~low & ~top),
              'very_low': sh(veryhard, low), 'very_top': sh(veryhard, top), 'very_rest': sh(veryhard, ~low & ~top)}
    r = res[d]; print(d, 'rows', y0, y1, '| hard low/top/rest %.3f %.3f %.3f' % (r['hard_low'][2], r['hard_top'][2], r['hard_rest'][2]),
                    '| very hard %.3f %.3f %.3f' % (r['very_low'][2], r['very_top'][2], r['very_rest'][2]), '| n low', r['hard_low'][1])
json.dump(res, open('/home/user/workspace/mw/hires/lead_try/hard_low.json', 'w'), indent=1)
