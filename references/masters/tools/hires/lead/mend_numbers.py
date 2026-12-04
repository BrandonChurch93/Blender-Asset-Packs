#!/usr/bin/env python3
"""Lead's own count, reads only. For every high-resolution front: pixels at exactly 0,0,0 where the plain enlargement of the
approved picture (cv2 INTER_LANCZOS4 of the 8-bit picture, rounded) has its brightest channel over 8 ("pure black the plain
enlargement has not"), whole picture, and in clusters (pixels joined when 41 x 41 squares around them touch).
For the three mended fronts also: the same count inside and outside the mended box, before the mend and now.
Writes mend_numbers.json beside this file."""
import sys, os, glob, json, numpy as np, cv2
W = '/home/user/workspace'; HR = W + '/mw/hires'
sys.path.insert(0, HR + '/tools')
import hires as h
mend = json.load(open(HR + '/mend.json'))
def clusters(sel, reach=41):
    k = np.ones((reach, reach), np.uint8)
    n, lab = cv2.connectedComponents(cv2.dilate(sel.astype(np.uint8), k))
    out = []
    ys, xs = np.nonzero(sel); ls = lab[ys, xs]
    for i in np.unique(ls):
        s = ls == i
        out.append(dict(box=[int(xs[s].min()), int(ys[s].min()), int(xs[s].max()) + 1, int(ys[s].max()) + 1], px=int(s.sum())))
    return sorted(out, key=lambda c: -c['px'])
res = {}
codes = sys.argv[1:] or sorted(os.path.basename(os.path.dirname(os.path.dirname(p))) for p in glob.glob(HR + '/*/out/measures.json'))
for code in codes:
    p = [q for q in glob.glob(f'{HR}/{code}/out/*front view at rendered resolution*x*.png')][0]
    H = h.rd(p); A = h.rd(h.approved_path(code))
    U = np.clip(h.up(A.astype(np.float32), (H.shape[1], H.shape[0])) + 0.5, 0, 255).astype(np.uint8)      # the plain enlargement, as the tools make it
    notblack = U.max(axis=2) > 8
    blk = (H.max(axis=2) == 0) & notblack
    r = dict(picture=os.path.basename(p), px_at_0_0_0_where_plain_is_over_8=int(blk.sum()), clusters=clusters(blk)[:8] if blk.any() else [])
    boxes = [j['box'] for j in mend.get(code, []) if j['mend'] == 'held solve']
    if boxes:
        x0, y0, x1, y1 = boxes[0]
        B = h.rd(glob.glob(f'{HR}/second/mendcheck/before/{code}/*front view at rendered resolution*x*.png')[0])
        bb = (B.max(axis=2) == 0) & notblack
        inb = np.zeros(blk.shape, bool); inb[y0:y1, x0:x1] = True
        r['mended_box'] = [x0, y0, x1, y1]
        r['before'] = dict(whole=int(bb.sum()), inside_box=int((bb & inb).sum()), outside_box=int((bb & ~inb).sum()))
        r['now'] = dict(whole=int(blk.sum()), inside_box=int((blk & inb).sum()), outside_box=int((blk & ~inb).sum()))
        r['clusters_outside_box_now'] = clusters(blk & ~inb)[:8] if (blk & ~inb).any() else []
    res[code] = r
    print(code, r['px_at_0_0_0_where_plain_is_over_8'], 'px;', '; '.join('%s %d' % (c['box'], c['px']) for c in r['clusters'][:6]), '|', r.get('before', ''), r.get('now', ''), flush=True)
    json.dump(res, open(HR + '/lead_try/mend_numbers.json', 'w'), indent=1)
