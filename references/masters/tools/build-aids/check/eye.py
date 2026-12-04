# by-eye pictures (item 8), the turn of BD201's top mask proved on its picture, mirror/turn scores for every pair, closed mask at frame size
import json, sys, numpy as np, cv2
W = '/home/user/workspace'; B = W + '/access-test/lead/references/build-aids'
IDX = json.load(open(B + '/index.json')); WP = IDX['weapons']; G = np.array([110, 110, 112])
def rd(p): return cv2.imread(p, cv2.IMREAD_UNCHANGED)
def path(c, f): return B + '/' + c + '/' + f
def iou(a, b): return float((a & b).sum()) / float((a | b).sum())
def shown(p): return np.abs(p[:, :, ::-1].astype(np.int16) - G).max(2) > 12
out = {}
what = sys.argv[1]
if what == 'scores':
    for c, w in WP.items():
        out[c] = {}
        for vk, v in w['views'].items():
            if vk == 'back': continue
            pairs = [(vk, v['picture'], v['mask'])]
            if vk == 'front': pairs += [('front_hires', v['picture_hires'], v['mask_hires']), ('front_hires_closed', v['picture_hires'], v['mask_hires_closed'])]
            for name, pf, mf in pairs:
                p = rd(path(c, pf)); m = rd(path(c, mf)) >= 128; s = shown(p)
                if max(s.shape) > 4000: s = s[::2, ::2]; m = m[::2, ::2]
                r = {'as_it_is': iou(s, m), 'mirrored_left_right': iou(s, m[:, ::-1]), 'mirrored_top_bottom': iou(s, m[::-1]), 'turned_half': iou(s, m[::-1, ::-1])}
                for k, (dy, dx) in {'moved_4px_right': (0, 4), 'moved_4px_left': (0, -4), 'moved_4px_down': (4, 0), 'moved_4px_up': (-4, 0)}.items(): r[k] = iou(s, np.roll(m, (dy, dx), (0, 1)))
                r = {k: round(x, 4) for k, x in r.items()}; r['as_it_is_is_best'] = r['as_it_is'] == max(r.values()) and list(r.values()).count(r['as_it_is']) == 1
                out[c][name] = r; print(c, name, r, flush=True)
    json.dump(out, open('res_scores.json', 'w'), indent=1)
if what == 'bd201':
    w = WP['BD201']; v = w['views']['top']; p = rd(path('BD201', v['picture'])); s = shown(p); m = rd(path('BD201', v['mask'])) >= 128
    lm = json.load(open([path('BD201', f['file']) for f in w['files'] if f['role'] == 'landmarks'][0])); print('landmarks files:', json.dumps(lm.get('files'))[:600])
    src = rd(W + '/mw/views/BD201/work/top_t3_mask.png'); print('work mask size (w,h):', src.shape[1], src.shape[0], '| picture', p.shape[1], p.shape[0], '| package mask', m.shape[1], m.shape[0])
    for name, k in (('quarter turn anticlockwise', 1), ('quarter turn clockwise', 3)):
        t = np.rot90(src, k) >= 128; print(name, '| same pixels as the package mask:', bool((t == m).all()), '| overlap with what the picture shows (intersection over union):', round(iou(s, t), 4), '| picture px shown outside it:', int((s & ~t).sum()), '| its px on bare ground:', int((t & ~s).sum()))
if what == 'closed':
    def red(a): h, w_ = a.shape; return cv2.resize(a, (w_ * 3 // 5, h * 3 // 5), interpolation=cv2.INTER_AREA).astype(np.float32)
    import re, glob
    for c, w in WP.items():
        v = w['views']['front']; o = red(rd(path(c, v['mask_hires']))); cl = red(rd(path(c, v['mask_hires_closed'])))
        oh = o >= 127.5; ch = cl >= 127.5; far = cv2.distanceTransform((~oh).astype(np.uint8), cv2.DIST_L2, 5)
        nt = open([path(c, f['file']) for f in w['files'] if f['role'] == 'front_hires_notes'][0]).read(); mm = re.search(r'gaps of one pixel closed \(([^)]*)\)', nt)
        r = {'removed_at_half_cover_frame_px': int((oh & ~ch).sum()), 'added_at_half_cover_frame_px': int((ch & ~oh).sum()), 'added_farthest_from_open_px': round(float(far[ch & ~oh].max()), 1) if (ch & ~oh).any() else 0, 'largest_drop_levels': round(float((o - cl).max()), 1), 'px_dropping_more_than_8_levels': int(((o - cl) > 8).sum()), 'notes_say': mm.group(1) if mm else None}
        out[c] = r; print(c, r, flush=True)
    json.dump(out, open('res_closed_frame.json', 'w'), indent=1)
if what == 'look':
    def edge(m): k = np.ones((3, 3), np.uint8); return cv2.dilate(m, k) != cv2.erode(m, k)
    def fit(a, W_, H_):
        s = min(W_ / a.shape[1], H_ / a.shape[0]); return cv2.resize(a, (int(a.shape[1] * s), int(a.shape[0] * s)), interpolation=cv2.INTER_AREA)
    def over(p, m):
        o = p.copy(); mb = (m >= 128).astype(np.uint8); s = shown(p)
        o[(mb == 0) & s] = (0, 255, 255); o[edge(mb)] = (255, 0, 255); return o   # yellow: picture shows something where the mask is black; magenta: the mask's edge
    def row(tiles, lab, fn):
        H_ = max(t.shape[0] for t in tiles); tiles = [cv2.copyMakeBorder(t if t.ndim == 3 else cv2.cvtColor(t, cv2.COLOR_GRAY2BGR), 0, H_ - t.shape[0], 0, 4, cv2.BORDER_CONSTANT, value=(0, 0, 160)) for t in tiles]
        im = np.hstack(tiles); cv2.imwrite(fn, im); print(fn, im.shape[1], im.shape[0], lab)
    for c in sys.argv[2:]:
        w = WP[c]; lying = w['length_runs_along'] == 'columns'; v = w['views']['front']
        p = rd(path(c, v['picture_hires'])); m = rd(path(c, v['mask_hires'])); mc = rd(path(c, v['mask_hires_closed']))
        tw, th = (736, 414) if lying else (366, 760)
        t = [fit(p, tw, th), fit(m, tw, th), fit(mc, tw, th)]; t.append(over(t[0], t[1]))
        if lying:
            row(t[:2], 'hi-res picture | mask', 'look_%s_front_a.png' % c); row(t[2:], 'closed mask | picture with the mask edge (made after reducing)', 'look_%s_front_b.png' % c)
        else: row(t, 'hi-res picture | mask | closed mask | picture with the mask edge', 'look_%s_front.png' % c)
        # one place at full size with the mask's edge drawn: the top end of the weapon (left end when lying)
        ys, xs = np.where(m >= 128); 
        if lying: x0 = max(0, xs.min() - 40); yy = ys[xs < x0 + 1480]; y0 = max(0, int((yy.min() + yy.max()) / 2) - 380)
        else: y0 = max(0, ys.min() - 40); xx = xs[ys < y0 + 760]; x0 = max(0, int((xx.min() + xx.max()) / 2) - 740)
        cp = p[y0:y0 + 760, x0:x0 + 1480]; cm = m[y0:y0 + 760, x0:x0 + 1480]; o = cp.copy(); o[edge((cm >= 128).astype(np.uint8))] = (255, 0, 255)
        cv2.imwrite('look_%s_front_full_size.png' % c, np.vstack([o])); print('look_%s_front_full_size.png' % c, 'crop at', x0, y0)
        for vk in ('side', 'top', 'strict_front'):
            if vk not in w['views']: continue
            v2 = w['views'][vk]; p2 = rd(path(c, v2['picture'])); m2 = rd(path(c, v2['mask'])); tw, th = (736, 414) if lying else (424, 754)
            a = fit(p2, tw, th); b = fit(m2, tw, th)
            if lying: row([a, b], vk + ' picture | mask', 'look_%s_%s_a.png' % (c, vk)); row([over(a, b)], 'picture with mask edge', 'look_%s_%s_b.png' % (c, vk))
            else: row([a, b, over(a, b)], vk + ' picture | mask | picture with the mask edge', 'look_%s_%s.png' % (c, vk))
