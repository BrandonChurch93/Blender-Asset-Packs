# extra, not in the order: the folder not-approved/BD195/ that came with the 2:16 AM repack. Light check of the same kinds.
import json, os, re, glob, hashlib, sys, numpy as np, cv2
sys.argv = ['x']; import check as C
B = C.B; I = C.I; w = I['not_approved']['BD195']; d = B + '/' + w['folder']; out = {}; finds = []
def F(wt, what, **k): finds.append(dict(w=wt, what=what, **k)); print('  FINDING', wt, what, k)
names = [r['file'] for r in w['files']]; disk = sorted(os.listdir(d))
out['files_in_index'] = len(names); out['files_on_disk'] = len(disk); out['same_set'] = sorted(names) == disk
if not out['same_set']: F(2, 'index files and folder differ', only_index=sorted(set(names) - set(disk)), only_disk=sorted(set(disk) - set(names)))
out['roles'] = {}
for r in w['files']:
    p = d + r['file']; out['roles'].setdefault(r['role'], 0); out['roles'][r['role']] += 1
    if not r['file'].startswith(C.P + 'BD195 Eclipse staff '): F(2, 'name does not begin with the pack, code and name', file=r['file'])
    if os.path.getsize(p) != r['bytes']: F(2, 'bytes in index differ', file=r['file'], index=r['bytes'], file_bytes=os.path.getsize(p))
    if r['file'].lower().endswith(('.png', '.jpg')):
        im = C.Image.open(p); sz = list(im.size); m = re.search(r' - (\d+)x(\d+)\.(png|jpg)$', r['file'])
        if not m or [int(m.group(1)), int(m.group(2))] != sz: F(2, 'size in the name is not the size of the file', file=r['file'], size=sz)
        if r.get('size') != sz: F(2, 'size in index differs', file=r['file'], size=sz, index=r.get('size'))
    if r['file'].lower().endswith('.png'):
        pi = C.png_info(p); odd = [t for t in pi['chunks'] if t not in ('IHDR', 'IDAT', 'IEND')]; ismask = 'mask' in r['role']
        bad = []
        if pi['bit_depth'] != 8 or pi['interlace'] or odd: bad.append('depth %s interlace %s chunks %s' % (pi['bit_depth'], pi['interlace'], odd))
        if pi['colour_type'] != (0 if ismask else 2): bad.append('colour type %d' % pi['colour_type'])
        if not ismask:
            a = C.rgb(p); cor = [a[y, x].tolist() for y, x in ((0, 0), (0, -1), (-1, 0), (-1, -1))]
            if any(k != [110, 110, 112] for k in cor): bad.append('corners %s' % cor)
        if bad: F(2, 'PNG format', file=r['file'], bad=bad)
        out.setdefault('pngs', {})[r['file'][len(C.P) + 20:]] = {'role': r['role'], 'colour_type': pi['colour_type'], 'bad': bad}
    # a file of the same name and bytes anywhere at the sources
    hits = [h for h in glob.glob(C.W + '/mw/**/' + glob.escape(r['file']), recursive=True) + glob.glob(C.W + '/wap2/references/**/' + glob.escape(r['file']), recursive=True) if '/build_aids/' not in h]
    same = [h for h in hits if C.sha(h) == C.sha(p)]
    out.setdefault('sources', {})[r['file'][len(C.P) + 20:]] = {'same_name_found': len(hits), 'same_bytes': len(same), 'where': (same or hits or [''])[0].replace(C.W + '/', '')}
    if hits and not same: F(3, 'bytes differ from the same-named source', file=r['file'], source=hits[0])
def pairm(pic, mask, name):
    p = C.rgb(d + pic).astype(np.int16); m = C.gray(d + mask); off = np.abs(p - C.G).max(2); r = {'same_size': p.shape[:2] == m.shape}
    if r['same_size']:
        z = m == 0; r['not_exact_ground_where_mask_is_0'] = int((z & (off > 0)).sum()); r['more_than_12_off_where_mask_is_0'] = int((z & (off > 12)).sum()); r['mask_px_at_128'] = int((m >= 128).sum())
        s = off > 12; mm = m >= 128; io = lambda a, b: round(float((a & b).sum()) / float((a | b).sum()), 4)
        r['overlap_as_it_is'] = io(s, mm); r['overlap_mirrored'] = io(s, mm[:, ::-1]); r['overlap_turned_half'] = io(s, mm[::-1, ::-1]); r['overlap_moved_4px'] = max(io(s, np.roll(mm, sh, ax)) for sh, ax in ((4, 0), (-4, 0), (4, 1), (-4, 1)))
        if (z & (off > 12)).any():
            dist = cv2.distanceTransform(z.astype(np.uint8), cv2.DIST_L2, 5); r['farthest_px_from_the_mask'] = round(float(dist[z & (off > 12)].max()), 1)
        ys, xs = np.where(mm); r['mask_rows'] = [int(ys.min()), int(ys.max())]; r['mask_cols'] = [int(xs.min()), int(xs.max())]
    out.setdefault('pairs', {})[name] = r; print(name, r, flush=True); return r
v = w['views']; pairm(v['front']['picture'], v['front']['mask'], 'front (version B final picture) + front mask'); pairm(v['side']['picture'], v['side']['mask'], 'side + side mask')
pairm(w['versions']['A']['final_picture'], v['front']['mask'], 'version A final picture + front mask')
for k, ver in w['versions'].items():
    pairm(ver['picture_hires'], ver['mask_hires'], 'hi-res %s + its mask' % k); pairm(ver['picture_hires'], ver['mask_hires_closed'], 'hi-res %s + its closed mask' % k)
    hm = C.reduce(C.gray(d + ver['mask_hires'])); fm = C.gray(d + v['front']['mask']).astype(np.float32); df = np.abs(hm - fm)
    hp = np.stack([C.reduce(C.rgb(d + ver['picture_hires'])[:, :, i]) for i in range(3)], 2); fp = C.rgb(d + ver['final_picture']).astype(np.float32); ins = fm >= 128
    out.setdefault('mapping', {})[k] = {'mask_mean_abs_diff': round(float(df.mean()), 4), 'mask_largest_diff': round(float(df.max()), 1), 'share_within_8_pct': round(float((df <= 8).mean() * 100), 4), 'picture_mean_abs_diff_inside_mask': round(float(np.abs(hp - fp).mean(2)[ins].mean()), 3)}
    print('mapping', k, out['mapping'][k], flush=True)
A, Bv = w['versions']['A'], w['versions']['B']
out['masks_of_A_and_B_same_pixels'] = bool((C.gray(d + A['mask_hires']) == C.gray(d + Bv['mask_hires'])).all()) and bool((C.gray(d + A['mask_hires_closed']) == C.gray(d + Bv['mask_hires_closed'])).all())
fa = C.rgb(d + A['final_picture']).astype(np.int16); fb = C.rgb(d + Bv['final_picture']).astype(np.int16); df = np.abs(fa - fb).max(2) > 0; ys, xs = np.where(df)
out['final_A_against_B'] = {'px_that_differ': int(df.sum()), 'x': [int(xs.min()), int(xs.max())], 'y': [int(ys.min()), int(ys.max())], 'index_status_says': '36,032 px, x 1038 to 1119, y 2219 to 2694'}
print('A against B', out['final_A_against_B'], 'masks same', out['masks_of_A_and_B_same_pixels'])
out['axis'] = {'front': v['front']['axis'], 'side': v['side']['axis'], 'axis_hires': w['axis_hires'], 'axis_hires_is_axis_over_0.6': abs(w['axis_hires']['axis_x'] - v['front']['axis']['axis_x'] / 0.6) < 0.002}
st = json.load(open(C.W + '/mw/views/lead/status.json')); out['status_json_has_BD195'] = 'BD195' in json.dumps(st)[:10**7]
json.dump({'results': out, 'findings': finds}, open('res_bd195.json', 'w'), indent=1, ensure_ascii=False); print(len(finds), 'findings'); print(json.dumps(out['roles'])); print(json.dumps(out['axis']))
print(json.dumps({k: (x['same_name_found'], x['same_bytes']) for k, x in out['sources'].items()}, ensure_ascii=False)[:3000])
