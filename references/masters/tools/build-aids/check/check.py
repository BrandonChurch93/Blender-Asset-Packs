#!/usr/bin/env python3
"""Independent check of references/build-aids/ (bardic_worker, Dec 4 2026). Read only: writes nothing outside mw/build_aids/check/.
  python3 check.py manifest | bytes | format | maskpic [CODE..] | mapping [CODE..] | outline | index
Each part writes res_<part>.json here and prints its findings."""
import sys, os, glob, json, hashlib, re, struct, zlib
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
W = '/home/user/workspace'
B = W + '/access-test/lead/references/build-aids'
AP = W + '/access-test/lead/references/approved'
AP2 = W + '/wap2/references/approved'
VW = W + '/wap2/references/masters/views'
HR = W + '/mw/hires'
HERE = W + '/mw/build_aids/check'
P = 'Fantasy RPG Weapon Pack 2 - '
G = np.array([110, 110, 112])
I = json.load(open(B + '/index.json')); WP = I['weapons']
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for ch in iter(lambda: f.read(1 << 20), b''): h.update(ch)
    return h.hexdigest()
def save(part, res, finds):
    json.dump({'part': part, 'results': res, 'findings': finds}, open('%s/res_%s.json' % (HERE, part), 'w'), indent=1, ensure_ascii=False)
    print('%s: %d findings' % (part, len(finds)))
    for f in finds: print('  FINDING', json.dumps(f, ensure_ascii=False)[:600])
def gray(p): 
    im = Image.open(p); return np.array(im.convert('L')) if im.mode != 'L' else np.array(im)
def rgb(p): return np.array(Image.open(p).convert('RGB'))

def part_manifest():
    finds = []; res = {}
    lines = [l for l in open(B + '/MANIFEST.sha256').read().split('\n') if l]
    listed = {}
    for l in lines:
        h, n = l.split('  ', 1)
        if n in listed: finds.append({'w': 2, 'what': 'listed twice in the manifest', 'file': n})
        listed[n] = h
    on_disk = sorted(os.path.relpath(os.path.join(d, f), B) for d, _, fs in os.walk(B) for f in fs)
    on_disk_dirs = sorted(d for d in os.listdir(B) if os.path.isdir(B + '/' + d))
    bad = 0
    for n, h in listed.items():
        p = B + '/' + n
        if not os.path.isfile(p): finds.append({'w': 3, 'what': 'listed in the manifest, not there', 'file': n}); continue
        if sha(p) != h: bad += 1; finds.append({'w': 3, 'what': 'sha256 differs from the manifest', 'file': n})
    extra = [n for n in on_disk if n not in listed and n != 'MANIFEST.sha256']
    for n in extra: finds.append({'w': 2, 'what': 'file in the folders that the manifest does not list', 'file': n})
    named = set(['index.json'])
    for c, w in WP.items():
        for r in w['files']: named.add(c + '/' + r['file'])
    NA = I.get('not_approved', {})
    for c, w in NA.items():
        for r in w['files']: named.add(w['folder'].rstrip('/') + '/' + r['file'])
    for n in on_disk:
        if n not in named and n != 'MANIFEST.sha256': finds.append({'w': 2, 'what': 'file in the folders that index.json does not name', 'file': n})
    for n in named:
        if n not in on_disk: finds.append({'w': 3, 'what': 'named in index.json, not there', 'file': n})
    for d in on_disk_dirs:
        if d not in WP and not (d == 'not-approved' and NA): finds.append({'w': 2, 'what': 'folder that index.json does not name', 'file': d})
    sub = [d for d, ds, _ in os.walk(B) if d != B and ds and not (os.path.basename(d) == 'not-approved' and sorted(ds) == sorted(NA))]
    if sub: finds.append({'w': 2, 'what': 'folders inside a weapon folder', 'file': sub})
    res = {'manifest_lines': len(lines), 'files_on_disk_without_the_manifest_itself': len(on_disk) - 1, 'sha_ok': len(listed) - bad, 'weapon_folders': len(on_disk_dirs), 'weapons_in_index': len(WP),
           'files_named_in_index': len(named) - 1, 'per_weapon_files': {c: len(w['files']) for c, w in WP.items()}, 'not_approved_files': {c: len(w['files']) for c, w in NA.items()}}
    print(res); save('manifest', res, finds)

def sources(c):
    """every file the package should hold for one weapon: {package name: source path}; the frame-size masks are not in it (made, not copied)"""
    name = WP[c]['name']; S = {}
    for f in sorted(glob.glob('%s/%s/out/*' % (HR, c))):
        b = os.path.basename(f)
        S['%s%s %s front view at rendered resolution - measures.json' % (P, c, name) if b == 'measures.json' else b] = f
    sl = '%s/second/%s/look.md' % (HR, c)
    if os.path.exists(sl): S['%s%s %s front view at rendered resolution - second look.md' % (P, c, name)] = sl
    for f in sorted(glob.glob('%s/%s/*' % (VW, c))): S[os.path.basename(f)] = f
    return S
MASKROLES = ('approved_mask', 'strict_front_mask', 'side_mask', 'top_mask')
def part_bytes():
    finds = []; res = {}
    for c, w in WP.items():
        S = sources(c); pk = {r['file']: r for r in w['files']}
        same = diff = 0; made = []
        for b, r in pk.items():
            if r['role'] in MASKROLES: made.append(b); continue
            if b not in S: finds.append({'w': 2, 'code': c, 'what': 'file in the package with no source of that name', 'file': b}); continue
            if sha(S[b]) == sha('%s/%s/%s' % (B, c, b)): same += 1
            else:
                diff += 1; finds.append({'w': 3, 'code': c, 'what': 'bytes differ from the source', 'file': b, 'source': S[b], 'bytes_package': os.path.getsize('%s/%s/%s' % (B, c, b)), 'bytes_source': os.path.getsize(S[b]),
                                         'mtime_source': os.path.getmtime(S[b]), 'mtime_package': os.path.getmtime('%s/%s/%s' % (B, c, b))})
        for b in S:
            if b not in pk: finds.append({'w': 2, 'code': c, 'what': 'file at the source that is not in the package', 'file': b, 'source': S[b]})
        # approved picture: the clone's against wap2's
        a1 = glob.glob('%s/*%s *.png' % (AP, c)); a2 = glob.glob('%s/*%s *.png' % (AP2, c))
        apsame = len(a1) == 1 and len(a2) == 1 and sha(a1[0]) == sha(a2[0]) and os.path.basename(a1[0]) == os.path.basename(a2[0])
        if not apsame: finds.append({'w': 3, 'code': c, 'what': 'approved picture: the clone and wap2 do not hold the same one file', 'clone': a1, 'wap2': a2})
        if os.path.basename(a1[0]) != os.path.basename(w['approved_picture']): finds.append({'w': 2, 'code': c, 'what': 'index approved_picture is not the file in approved/', 'index': w['approved_picture']})
        # frame-size masks: pixels against the source mask named in landmarks.json
        lm = json.load(open('%s/%s/%s%s %s landmarks.json' % (B, c, P, c, w['name'])))
        lms = json.load(open(glob.glob('%s/%s/*landmarks.json' % (VW, c))[0]))
        strict = 'approved' in lm['files']
        LABEL = {'approved': 'approved picture', 'front': 'strict front view' if strict else 'approved picture', 'side': 'side view', 'topview': 'top view'}
        mk = {}
        for v, ff in lm['files'].items():
            pw, ph = Image.open(ff['picture']).size
            mb = '%s%s %s %s outline mask - %dx%d.png' % (P, c, w['name'], LABEL[v], pw, ph)
            if mb not in pk: finds.append({'w': 3, 'code': c, 'what': 'no package mask for the view', 'view': v, 'expected': mb}); continue
            a = gray('%s/%s/%s' % (B, c, mb)); s = gray(ff['mask']); how = 'as it is'
            if s.shape != a.shape:
                cand = {'a quarter turn anticlockwise (numpy rot90 k=1)': np.rot90(s, 1), 'a quarter turn clockwise (rot90 k=3)': np.rot90(s, 3)}
                how = [k for k, x in cand.items() if x.shape == a.shape and (x == a).all()]
                how = how[0] if how else 'NO TURN FITS'
                eq = how != 'NO TURN FITS'
            else: eq = bool((s == a).all())
            mode = Image.open(ff['mask']).mode
            mk[v] = {'package': mb, 'source': ff['mask'].replace(W + '/', ''), 'source_mode': mode, 'source_size': list(s.shape[::-1]), 'pixels_equal': eq, 'source_laid': how, 'same_bytes': sha(ff['mask']) == sha('%s/%s/%s' % (B, c, mb))}
            if not eq: finds.append({'w': 3, 'code': c, 'what': 'frame-size mask differs in pixels from the source mask named in landmarks.json', 'view': v, **mk[v]})
        for b in made:
            if b not in [m['package'] for m in mk.values()]: finds.append({'w': 2, 'code': c, 'what': 'mask in the package that no view in landmarks.json accounts for', 'file': b})
        res[c] = {'copied_same_bytes': same, 'copied_differ': diff, 'source_files': len(S), 'approved_same_in_clone_and_wap2': apsame, 'masks': mk, 'landmarks_files_same_as_source': lm['files'] == lms['files']}
        print(c, same, diff, len(S), {v: (m['pixels_equal'], m['source_laid'], m['same_bytes']) for v, m in mk.items()}, flush=True)
    save('bytes', res, finds)


def png_info(p):
    """IHDR and the chunk names of a PNG, read from the bytes (not through a picture library)"""
    d = open(p, 'rb').read(); assert d[:8] == b'\x89PNG\r\n\x1a\n', 'not a PNG'
    i = 8; ch = []
    while i < len(d):
        n, t = struct.unpack('>I4s', d[i:i + 8]); t = t.decode('latin1')
        if t == 'IHDR': w, h, bd, ct, _, _, il = struct.unpack('>IIBBBBB', d[i + 8:i + 21])
        ch.append(t); i += 12 + n
    return dict(size=[w, h], bit_depth=bd, colour_type=ct, interlace=il, chunks=sorted(set(ch)))
PICROLES = ('front_hires', 'strict_front', 'side', 'top'); MROLES = MASKROLES + ('front_hires_mask', 'front_hires_mask_closed')
def part_format():
    finds = []; res = {}
    for c, w in WP.items():
        res[c] = {}
        todo = [(r['file'], r['role'], '%s/%s/%s' % (B, c, r['file']), r.get('size')) for r in w['files']] + [(os.path.basename(w['approved_picture']), 'approved_picture', AP + '/' + os.path.basename(w['approved_picture']), w['frame'])]
        for b, role, p, isz in todo:
            m = re.search(r' - (\d+)x(\d+)\.(png|jpg)$', b)
            if b.lower().endswith(('.png', '.jpg')):
                with Image.open(p) as im: sz = list(im.size); mode = im.mode; info = sorted(k for k in im.info.keys())
                if not m: finds.append({'w': 2, 'code': c, 'what': 'picture file without a size in its name', 'file': b, 'size': sz})
                elif [int(m.group(1)), int(m.group(2))] != sz: finds.append({'w': 2, 'code': c, 'what': 'size in the name is not the size of the file', 'file': b, 'size': sz})
                if isz != sz: finds.append({'w': 2, 'code': c, 'what': 'size in index.json is not the size of the file', 'file': b, 'size': sz, 'index': isz})
            if not b.lower().endswith('.png'): continue
            pi = png_info(p); bad = []
            if pi['size'] != sz: bad.append('IHDR size %s' % pi['size'])
            if pi['bit_depth'] != 8: bad.append('bit depth %d' % pi['bit_depth'])
            if pi['interlace']: bad.append('interlaced')
            odd = [t for t in pi['chunks'] if t not in ('IHDR', 'IDAT', 'IEND')]
            if role in PICROLES + ('approved_picture',):
                if pi['colour_type'] != 2: bad.append('colour type %d, not 2 (RGB without alpha)' % pi['colour_type'])
                a = rgb(p); cor = [a[y, x].tolist() for y, x in ((0, 0), (0, -1), (-1, 0), (-1, -1))]
                if any(k != [110, 110, 112] for k in cor): bad.append('corners %s' % cor)
            elif role in MROLES:
                if pi['colour_type'] != 0: bad.append('colour type %d, not 0 (grey)' % pi['colour_type'])
            else: bad.append('a PNG with a role that is neither picture nor mask: %s' % role)
            if [t for t in odd if t in ('iCCP', 'tEXt', 'zTXt', 'iTXt', 'eXIf', 'sRGB', 'gAMA', 'cHRM')]: bad.append('chunks %s' % odd)
            res[c][b] = {'role': role, **pi, 'other_chunks': odd, 'bad': bad}
            if bad: finds.append({'w': 2, 'code': c, 'what': 'picture or mask format', 'file': b, 'role': role, 'bad': bad})
        print(c, len(res[c]), 'PNGs', sorted(set(t for v in res[c].values() for t in v['other_chunks'])), flush=True)
    save('format', res, finds)

def narrow_rows(pic_solid, mk, along_rows=True):
    """the lead's rule from the views README: rows where the picture shows at least 5 px and at least a quarter more than the mask holds, 20 rows up"""
    ax = 1 if along_rows else 0
    pc = pic_solid.sum(ax); mc = mk.sum(ax); bad = (pc >= 5) & (pc >= 1.25 * mc)
    runs = []; i = 0; n = len(bad)
    while i < n:
        if bad[i]:
            j = i
            while j + 1 < n and bad[j + 1]: j += 1
            if j - i + 1 >= 20: runs.append([int(i), int(j), int(pc[i:j + 1].sum()), int(mc[i:j + 1].sum())])
            i = j + 1
        else: i += 1
    return runs
def pair(picp, maskp, lying=False):
    import cv2
    a = rgb(picp); m = gray(maskp); out = {'picture_size': [a.shape[1], a.shape[0]], 'mask_size': [m.shape[1], m.shape[0]]}
    if a.shape[:2] != m.shape: out['same_size'] = False; return out
    out['same_size'] = True
    off = np.abs(a.astype(np.int16) - G.astype(np.int16)).max(2)
    z = m == 0
    out['mask_0_px'] = int(z.sum()); out['not_exact_ground_where_mask_is_0'] = int((z & (off > 0)).sum())
    far = z & (off > 12); out['more_than_12_levels_off_where_mask_is_0'] = int(far.sum())
    if far.any():
        n, lab, st, cen = cv2.connectedComponentsWithStats(far.astype(np.uint8), 8)
        k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); out['clusters'] = int(n - 1)
        out['largest_cluster'] = {'px': int(st[k, cv2.CC_STAT_AREA]), 'x': [int(st[k, 0]), int(st[k, 0] + st[k, 2] - 1)], 'y': [int(st[k, 1]), int(st[k, 1] + st[k, 3] - 1)]}
        del lab
    h = m >= 128; solid = off > 12
    out['mask_px_at_128'] = int(h.sum()); out['picture_px_more_than_12_off'] = int(solid.sum())
    out['more_than_12_off_outside_mask_at_128'] = int((solid & ~h).sum()); out['exact_ground_inside_mask_at_128'] = int((h & (off == 0)).sum())
    ys, xs = np.where(h); out['mask_rows'] = [int(ys.min()), int(ys.max())]; out['mask_cols'] = [int(xs.min()), int(xs.max())]
    ys, xs = np.where(solid); out['picture_rows'] = [int(ys.min()), int(ys.max())]; out['picture_cols'] = [int(xs.min()), int(xs.max())]
    out['narrow_runs_rows_first_last_picpx_maskpx'] = narrow_rows(solid, h, along_rows=not lying)
    return out
def part_maskpic(codes=None):
    old = json.load(open(HERE + '/res_maskpic.json')) if os.path.exists(HERE + '/res_maskpic.json') else {'results': {}}
    res = old['results']
    for c in (codes or list(WP)):
        w = WP[c]; res[c] = {}; lying = w['length_runs_along'] == 'columns'; d = '%s/%s/' % (B, c)
        for vk, v in w['views'].items():
            if 'picture' not in v: continue
            pp = (AP + '/' + os.path.basename(v['picture'])) if v['picture'].startswith('../') else d + v['picture']
            res[c][vk] = pair(pp, d + v['mask'], lying)
            if vk == 'front':
                res[c]['front_hires'] = pair(d + v['picture_hires'], d + v['mask_hires'], lying)
                mc = gray(d + v['mask_hires_closed']); mo = gray(d + v['mask_hires'])
                a = rgb(d + v['picture_hires']); off = np.abs(a.astype(np.int16) - G.astype(np.int16)).max(2)
                res[c]['front_hires_closed'] = {'same_size': mc.shape == mo.shape, 'closed_below_open_px': int((mc < mo).sum()), 'closed_above_open_px': int((mc > mo).sum()), 'closed_px_at_128': int((mc >= 128).sum()),
                                                'not_exact_ground_where_closed_is_0': int(((mc == 0) & (off > 0)).sum()), 'exact_ground_px_where_closed_is_above_0': int(((mc > 0) & (off == 0)).sum())}
                del mc, mo, a, off
        print(c, json.dumps({k: {a: b for a, b in v.items() if a in ('same_size', 'not_exact_ground_where_mask_is_0', 'more_than_12_levels_off_where_mask_is_0', 'largest_cluster', 'narrow_runs_rows_first_last_picpx_maskpx', 'closed_below_open_px', 'not_exact_ground_where_closed_is_0')} for k, v in res[c].items()})[:1500], flush=True)
        json.dump({'part': 'maskpic', 'results': res, 'findings': []}, open(HERE + '/res_maskpic.json', 'w'), indent=1)


def red53(a, axis):
    """plain area averaging 5 -> 3 along one axis: frame pixel i covers hi-res [5i/3, 5(i+1)/3)"""
    a = np.moveaxis(a, axis, 0); n = a.shape[0] // 5; a = a.reshape((n, 5) + a.shape[1:])
    o = np.empty((n, 3) + a.shape[2:], np.float32)
    o[:, 0] = (a[:, 0] + a[:, 1] * (2 / 3)) * 0.6; o[:, 1] = (a[:, 1] / 3 + a[:, 2] + a[:, 3] / 3) * 0.6; o[:, 2] = (a[:, 3] * (2 / 3) + a[:, 4]) * 0.6
    return np.moveaxis(o.reshape((n * 3,) + a.shape[2:]), 0, axis)
def reduce(a): return red53(red53(a.astype(np.float32), 0), 1)
def ext(h):
    ys, xs = np.where(h); return [int(ys.min()), int(ys.max())], [int(xs.min()), int(xs.max())]
def part_mapping(codes=None):
    old = json.load(open(HERE + '/res_mapping.json')) if os.path.exists(HERE + '/res_mapping.json') else {'results': {}}
    res = old['results']
    for c in (codes or list(WP)):
        w = WP[c]; d = '%s/%s/' % (B, c); v = w['views']['front']; r = {}
        fw, fh = w['frame']; hw, hh = w['hires']
        r['ratio'] = [fw / hw, fh / hh]; r['divides_5_to_3'] = (hw % 5 == 0 and hh % 5 == 0 and hw * 3 == fw * 5 and hh * 3 == fh * 5)
        r['formula_in_index'] = w['hires_to_frame']
        mh = gray(d + v['mask_hires']); ma = gray(d + v['mask']).astype(np.float32); rm = reduce(mh)
        df = np.abs(rm - ma); r['mask'] = {'mean_abs_diff': round(float(df.mean()), 4), 'largest_diff': round(float(df.max()), 1), 'share_within_8_levels_pct': round(float((df <= 8).mean() * 100), 4),
                                         'px_that_differ_by_more_than_8': int((df > 8).sum()), 'px_that_differ_by_more_than_64': int((df > 64).sum())}
        edge = (ma > 0) & (ma < 255) | (rm > 0.5) & (rm < 254.5); r['mask']['mean_abs_diff_on_soft_edge_px'] = round(float(df[edge].mean()), 3) if edge.any() else 0.0; r['mask']['soft_edge_px'] = int(edge.sum())
        # is the unshifted fit the best? the approved mask moved by one frame pixel each way
        sh = {}
        for name, dy, dx in (('0', 0, 0), ('right 1', 0, 1), ('left 1', 0, -1), ('down 1', 1, 0), ('up 1', -1, 0)):
            sh[name] = round(float(np.abs(rm - np.roll(np.roll(ma, dy, 0), dx, 1)).mean()), 4)
        r['mask']['mean_abs_diff_with_the_approved_mask_moved'] = sh; r['mask']['unmoved_is_best'] = min(sh, key=sh.get) == '0'
        hr, hc = ext(mh >= 128); r['hires_mask_rows_cols_at_128'] = [hr, hc]
        r['hires_ends_as_frame_px'] = [[round((x + 0.5) * 0.6 - 0.5, 2) for x in hr], [round((x + 0.5) * 0.6 - 0.5, 2) for x in hc]]
        r['reduced_hires_mask_rows_cols_at_half'] = list(ext(rm >= 127.5)); r['approved_mask_rows_cols_at_128'] = list(ext(ma >= 128))
        r['rows_cols_same'] = r['reduced_hires_mask_rows_cols_at_half'] == r['approved_mask_rows_cols_at_128']
        del mh
        ph = rgb(d + v['picture_hires']); pa = rgb(AP + '/' + os.path.basename(v['picture'])).astype(np.float32); inside = ma >= 128
        dd = np.zeros(ma.shape, np.float32)
        for k in range(3): dd += np.abs(reduce(ph[:, :, k]) - pa[:, :, k])
        dd /= 3; r['picture'] = {'mean_abs_diff_inside_mask': round(float(dd[inside].mean()), 3), 'mean_abs_diff_outside_mask': round(float(dd[~inside].mean()), 4), 'largest_diff_inside_mask_mean_of_3_channels': round(float(dd[inside].max()), 1),
                                 'share_inside_within_8_levels_pct': round(float((dd[inside] <= 8).mean() * 100), 2)}
        del ph, pa, dd
        # axis
        ax = {}
        for vk, vv in w['views'].items():
            if 'axis' in vv: ax[vk] = vv['axis']
        key = 'axis_x' if 'axis_x' in v['axis'] else 'axis_y'; ik = 'axis_column' if key == 'axis_x' else 'axis_row'
        r['axis'] = {vk: a.get(key) for vk, a in ax.items()}; r['axis_hires'] = v['axis_hires'].get(key)
        r['axis_hires_is_axis_over_0.6'] = abs(v['axis_hires'].get(key) - v['axis'][key] / 0.6) < 0.002
        r['axis_edge_rule_holds'] = all(abs(a[key] - (a[ik] + 0.5)) < 1e-9 for a in ax.values())
        oth = [a[key] for vk, a in ax.items() if vk != 'front']
        r['axis_front_minus_others'] = {vk: round(v['axis'][key] - a[key], 2) for vk, a in ax.items() if vk != 'front'}
        res[c] = r; print(c, json.dumps({k: r[k] for k in ('divides_5_to_3', 'mask', 'rows_cols_same', 'reduced_hires_mask_rows_cols_at_half', 'approved_mask_rows_cols_at_128', 'hires_ends_as_frame_px', 'picture', 'axis', 'axis_hires', 'axis_hires_is_axis_over_0.6', 'axis_edge_rule_holds', 'axis_front_minus_others')})[:1600], flush=True)
        json.dump({'part': 'mapping', 'results': res, 'findings': []}, open(HERE + '/res_mapping.json', 'w'), indent=1)

def ring_area(r):
    a = np.asarray(r, float); x, y = a[:, 0], a[:, 1]; return 0.5 * float(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))
def part_outline():
    import xml.etree.ElementTree as ET
    finds = []; res = {}
    for c, w in WP.items():
        d = '%s/%s/' % (B, c); res[c] = {}; lying = w['length_runs_along'] == 'columns'
        for vk, v in w['views'].items():
            if 'outline_svg' not in v: continue
            r = {}; bad = []
            fw, fh = v['size']
            try: root = ET.parse(d + v['outline_svg']).getroot()
            except Exception as e: finds.append({'w': 3, 'code': c, 'view': vk, 'what': 'SVG does not parse', 'err': str(e)}); continue
            ns = '{http://www.w3.org/2000/svg}'
            if root.tag != ns + 'svg': bad.append('root is %s' % root.tag)
            if [root.get('width'), root.get('height'), root.get('viewBox')] != [str(fw), str(fh), '0 0 %d %d' % (fw, fh)]: bad.append('width/height/viewBox %s %s %s against frame %dx%d' % (root.get('width'), root.get('height'), root.get('viewBox'), fw, fh))
            kids = list(root); other = [k.tag for k in kids if k.tag != ns + 'path']
            if other: bad.append('elements other than path: %s' % sorted(set(other)))
            paths = [k for k in kids if k.tag == ns + 'path']; ids = [p.get('id') for p in paths]
            if len(set(ids)) != len(ids): bad.append('ids not unique')
            badid = [i for i in ids if not re.fullmatch(r'(piece|sliver)_\d{3}', i or '')]
            if badid: bad.append('ids not piece_NNN / sliver_NNN: %s' % badid[:5])
            svg = {}
            for p in paths:
                dd = p.get('d')
                if not re.fullmatch(r'[MLZ0-9.\- ]+', dd): bad.append('%s: d holds something else than M, L, Z and numbers: %s' % (p.get('id'), sorted(set(re.sub(r'[MLZ0-9.\- ]', '', dd)))))
                rings = []
                for sub in [x for x in dd.split('Z') if x.strip()]:
                    tk = sub.split()
                    if tk[0] != 'M' or any(t != 'L' for t in tk[3::3]) or len(tk) % 3 != 0: bad.append('%s: a sub-path is not M x y (L x y)*' % p.get('id')); continue
                    rings.append([[float(tk[i + 1]), float(tk[i + 2])] for i in range(0, len(tk), 3)])
                if not dd.strip().endswith('Z'): bad.append('%s: path not closed by Z' % p.get('id'))
                svg[p.get('id')] = rings
            J = json.load(open(d + v['outline_json']))
            if J.get('frame') != [fw, fh]: bad.append('JSON frame %s' % J.get('frame'))
            jr = {p['id']: [p['outer']] + p['holes'] for p in J['pieces']}
            if len(J['pieces']) != len(jr): bad.append('JSON ids not unique')
            if sorted(jr) != sorted(svg): bad.append('pieces differ: only in SVG %s, only in JSON %s' % (sorted(set(svg) - set(jr))[:5], sorted(set(jr) - set(svg))[:5]))
            worst = 0.0; nd = 0
            for i in set(jr) & set(svg):
                if [len(x) for x in jr[i]] != [len(x) for x in svg[i]]: nd += 1; continue
                for a, b in zip(jr[i], svg[i]): worst = max(worst, float(np.abs(np.asarray(a) - np.asarray(b)).max()))
            if nd: bad.append('%d pieces whose rings have other node counts in SVG and JSON' % nd)
            if worst > 0.0006: bad.append('largest coordinate difference SVG against JSON %.4f' % worst)
            allp = np.concatenate([np.asarray(x) for rr in jr.values() for x in rr])
            r['x_range'] = [float(allp[:, 0].min()), float(allp[:, 0].max())]; r['y_range'] = [float(allp[:, 1].min()), float(allp[:, 1].max())]
            if allp[:, 0].min() < 0 or allp[:, 1].min() < 0 or allp[:, 0].max() > fw or allp[:, 1].max() > fh: bad.append('coordinates outside the frame')
            area = sum(abs(ring_area(rr[0])) - sum(abs(ring_area(h)) for h in rr[1:]) for rr in jr.values())
            m = gray(d + v['mask']); n = int((m >= 128).sum())
            r.update({'paths': len(paths), 'pieces': sum(1 for i in ids if i.startswith('piece')), 'slivers': sum(1 for i in ids if i.startswith('sliver')), 'rings': sum(len(x) for x in jr.values()), 'holes': sum(len(x) - 1 for x in jr.values()),
                      'largest_coordinate_difference_svg_json': worst, 'rings_area_px': round(area, 1), 'mask_px_at_128': n, 'area_minus_mask_px': round(area - n, 1), 'area_off_pct': round((area - n) / n * 100, 4),
                      'index_mask_px_at_half_cover': v['mask_px_at_half_cover'], 'json_polygon_area_px': J['check'].get('polygon_area_px'), 'json_mask_pixels': J['check'].get('filled_back_at_mask_size', {}).get('mask_pixels')})
            if v['mask_px_at_half_cover'] != n: bad.append('index mask_px_at_half_cover %d, the mask has %d' % (v['mask_px_at_half_cover'], n))
            if abs(area - n) / n > 0.005: bad.append('rings area is %.3f %% off the mask' % ((area - n) / n * 100))
            ys, xs = np.where(m >= 128); ends = [int(xs.min()), int(xs.max())] if lying else [int(ys.min()), int(ys.max())]
            ie = v.get('weapon_ends_columns' if lying else 'weapon_ends_rows'); r['weapon_ends_index'] = ie; r['mask_first_last'] = ends
            cr = r['x_range'] if lying else r['y_range']; r['curve_first_last'] = cr
            if ie != ends: bad.append('weapon ends in the index %s, the mask at 128 runs %s to %s' % (ie, ends[0], ends[1]))
            ja = J.get('axis', {}); ia = v.get('axis', {})
            if any(ja.get(k) != ia.get(k) for k in ia): bad.append('axis in the index %s, in the outline JSON %s' % (ia, {k: ja.get(k) for k in ia}))
            r['bad'] = bad; res[c][vk] = r
            if bad: finds.append({'w': 2, 'code': c, 'view': vk, 'what': 'outline files', 'bad': bad})
        print(c, json.dumps({vk: {k: r[k] for k in ('paths', 'pieces', 'slivers', 'holes', 'area_off_pct', 'area_minus_mask_px', 'weapon_ends_index', 'mask_first_last', 'bad')} for vk, r in res[c].items()})[:1500], flush=True)
    save('outline', res, finds)

ONE = ('front_hires', 'front_hires_mask', 'front_hires_mask_closed', 'front_hires_details_sheet', 'front_hires_notes', 'front_hires_measures', 'three_view_sheet', 'views_notes', 'outline_numbers', 'landmarks', 'approved_mask', 'outline_numbers_check', 'outline_curve_check')
def part_index():
    finds = []; res = {}
    st = json.load(open(W + '/mw/views/lead/status.json'))
    SLOT = {'S': 'Sweetheart', 'B': 'Bardic', 'T': 'Trickster'}; PRE = {'SW': 'S', 'BD': 'B', 'TR': 'T'}
    slots = {}
    for c, w in WP.items():
        d = '%s/%s/' % (B, c); roles = [r['role'] for r in w['files']]; names = [r['file'] for r in w['files']]; bad = []
        for r in w['files']:
            p = d + r['file']
            if not os.path.isfile(p): bad.append('not there: ' + r['file']); continue
            if os.path.getsize(p) != r['bytes']: bad.append('bytes %d in the index, %d on disk: %s' % (r['bytes'], os.path.getsize(p), r['file']))
            if not r['file'].startswith(P + c + ' ' + w['name'] + ' '): bad.append('name does not begin "%s%s %s ": %s' % (P, c, w['name'], r['file']))
            if r['file'].lower().endswith(('.png', '.jpg')):
                with Image.open(p) as im:
                    if list(im.size) != r.get('size'): bad.append('size %s in the index, %s in the file: %s' % (r.get('size'), list(im.size), r['file']))
            elif 'size' in r: bad.append('size given for a file that is no picture: ' + r['file'])
            if not r.get('role') or not r.get('what'): bad.append('no role or no words: ' + r['file'])
        if len(set(names)) != len(names): bad.append('a file named twice in "files"')
        for one in ONE:
            if roles.count(one) != 1: bad.append('role %s: %d files, 1 expected' % (one, roles.count(one)))
        views = [k for k, v in w['views'].items() if 'picture' in v]
        want = {'side': ('side', 'side_mask'), 'top': ('top', 'top_mask'), 'strict_front': ('strict_front', 'strict_front_mask')}
        for vk, rr in want.items():
            for ro in rr:
                if roles.count(ro) != (1 if vk in views else 0): bad.append('role %s: %d files, view %s is %s in the index' % (ro, roles.count(ro), vk, 'there' if vk in views else 'not there'))
        if roles.count('outline_curve_svg') != len(views) or roles.count('outline_curve_json') != len(views): bad.append('outline files: %d svg, %d json for %d views' % (roles.count('outline_curve_svg'), roles.count('outline_curve_json'), len(views)))
        if ('side' in views) == ('top' in views): bad.append('views: neither or both of side and top: %s' % views)
        if 'back' not in w['views'] or 'picture' in w['views']['back']: bad.append('no "back" entry saying there is no file')
        rolemap = {'front': {'mask': 'approved_mask', 'picture_hires': 'front_hires', 'mask_hires': 'front_hires_mask', 'mask_hires_closed': 'front_hires_mask_closed'}, 'side': {'picture': 'side', 'mask': 'side_mask'}, 'top': {'picture': 'top', 'mask': 'top_mask'}, 'strict_front': {'picture': 'strict_front', 'mask': 'strict_front_mask'}}
        by = {r['file']: r['role'] for r in w['files']}
        for vk, v in w['views'].items():
            for kk in ('picture', 'mask', 'outline_svg', 'outline_json', 'picture_hires', 'mask_hires', 'mask_hires_closed'):
                if kk not in v: continue
                if v[kk].startswith('../'):
                    if not os.path.isfile(os.path.normpath(d + v[kk])): bad.append('%s %s points at a file that is not there: %s' % (vk, kk, v[kk]))
                    continue
                if v[kk] not in by: bad.append('%s %s is not in "files": %s' % (vk, kk, v[kk])); continue
                exp = rolemap.get(vk, {}).get(kk) or {'outline_svg': 'outline_curve_svg', 'outline_json': 'outline_curve_json'}.get(kk)
                if by[v[kk]] != exp: bad.append('%s %s has the role %s, %s expected' % (vk, kk, by[v[kk]], exp))
            if 'picture' in v:
                pp = os.path.normpath(d + v['picture'])
                with Image.open(pp) as im:
                    if list(im.size) != v['size']: bad.append('%s size %s in the index, picture is %s' % (vk, v['size'], list(im.size)))
        if not os.path.isfile(os.path.normpath(d + w['approved_picture'])): bad.append('approved_picture is not there')
        if w['views']['front']['picture'] != w['approved_picture']: bad.append('front picture is not the approved picture')
        with Image.open(os.path.normpath(d + w['approved_picture'])) as im:
            if list(im.size) != w['frame']: bad.append('frame %s, approved picture %s' % (w['frame'], list(im.size)))
        if w['views']['front'].get('size_hires') != w['hires']: bad.append('size_hires differs from hires')
        if w['folder'] != c + '/': bad.append('folder %s' % w['folder'])
        if c not in st: bad.append('not in status.json')
        else:
            if w['side_view_against_the_front'] != st[c]['gate']: bad.append('gate words differ from status.json')
            if w['do_not_trust_in_the_side_view'] != st[c]['cautions']: bad.append('cautions differ from status.json')
            if w['name'] != st[c]['name']: bad.append('name %s, status.json %s' % (w['name'], st[c]['name']))
        if w['set'] != SLOT[PRE[c[:2]]] or w['slot'][0] != PRE[c[:2]]: bad.append('slot %s / set %s do not fit the code' % (w['slot'], w['set']))
        slots.setdefault(w['slot'], []).append(c)
        if w['length_runs_along'] != ('columns' if w['frame'][0] > w['frame'][1] else 'rows'): bad.append('length_runs_along %s for frame %s' % (w['length_runs_along'], w['frame']))
        apn = os.path.basename(w['approved_picture'])
        if not apn.startswith(P + c + ' ' + w['name'] + ' '): bad.append('approved picture name does not begin with code and name: ' + apn)
        res[c] = {'files': len(names), 'views': views, 'bad': bad, 'slot': w['slot'], 'set': w['set'], 'gate_first_words': w['side_view_against_the_front'][:40]}
        if bad: finds.append({'w': 2, 'code': c, 'what': 'index.json against the folder', 'bad': bad})
        print(c, w['slot'], w['set'], len(names), views, bad, flush=True)
    for s_, cs in slots.items():
        if len(cs) > 1: finds.append({'w': 2, 'what': 'slot given twice', 'slot': s_, 'codes': cs})
    save('index', res, finds)


def part_narrow():
    """side, top and strict front views (the picture model's drawings with a hard mask): (1) the lead's rule from views/lead/mask_narrow.py, written again here
    and run on the package's files; (2) how far from the mask the picture still shows something more than 12 levels off the ground."""
    import cv2
    res = {}; finds = []
    lead = json.load(open(W + '/mw/views/lead/mask_narrow.json'))
    for c, w in WP.items():
        d = '%s/%s/' % (B, c); res[c] = {}
        for vk, v in w['views'].items():
            if vk in ('front', 'back'): continue
            m = gray(d + v['mask']); p = rgb(d + v['picture']).astype(np.int16); off = np.abs(p - G).max(2)
            r = {'mask_values': sorted(set(np.unique(m).tolist()))[:6], 'mask_is_hard_0_255': set(np.unique(m).tolist()) <= {0, 255}}
            near = cv2.dilate((m > 0).astype(np.uint8), np.ones((21, 21), np.uint8)); n, lab = cv2.connectedComponents(near, connectivity=8); found = []
            lying = w['length_runs_along'] == 'columns'
            for i in range(1, n):
                reg = lab == i; ys, xs = np.where(reg)
                if len(ys) < 400: continue
                y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; R = reg[y0:y1, x0:x1]
                mk = (m[y0:y1, x0:x1] > 0) & R; ex = (off[y0:y1, x0:x1] > 12) & R & ~mk
                wm = mk.sum(1); we = ex.sum(1); bad = (we >= 5) & (we >= 0.25 * np.maximum(wm, 1)); q = 0
                while q < len(bad):
                    if bad[q]:
                        s0 = q
                        while q < len(bad) and bad[q]: q += 1
                        if q - s0 >= 20:
                            cols = np.where(ex[s0:q].any(0))[0]
                            found.append({'rows': [int(y0 + s0), int(y0 + q - 1)], 'cols': [int(x0 + cols.min()), int(x0 + cols.max())], 'mask_width_median': float(np.median(wm[s0:q])), 'missed_px_per_row_median': float(np.median(we[s0:q]))})
                    else: q += 1
            r['narrow_places_by_the_leads_rule'] = found
            lk = '%s %s' % (c, {'top': 'topview', 'strict_front': 'front'}.get(vk, vk)); r['lead_json'] = lead.get(lk)
            r['same_as_lead_json'] = found == lead.get(lk)
            # distance of what the picture shows from the mask
            far = (m == 0) & (off > 12); dist = cv2.distanceTransform((m == 0).astype(np.uint8), cv2.DIST_L2, 5)
            dv = dist[far]; r['px_more_than_12_off_where_mask_is_0'] = int(far.sum())
            r['of_them_farther_than_3px_from_the_mask'] = int((dv > 3).sum()); r['farther_than_5px'] = int((dv > 5).sum()); r['farther_than_8px'] = int((dv > 8).sum()); r['farthest_px'] = round(float(dv.max()), 1) if len(dv) else 0.0
            if len(dv):
                k = np.argmax(np.where(far, dist, 0)); r['farthest_at_xy'] = [int(k % m.shape[1]), int(k // m.shape[1])]
            ng = (m == 0) & (off > 0); r['not_exact_ground_farther_than_8px'] = int((ng & (dist > 8)).sum())
            res[c][vk] = r
            print(c, vk, json.dumps({k: r[k] for k in r if k not in ('mask_values',)})[:900], flush=True)
    save('narrow', res, finds)

def part_closed():
    """the closed-for-tracing hi-res mask against the open one"""
    res = {}
    for c, w in WP.items():
        d = '%s/%s/' % (B, c); v = w['views']['front']; mo = gray(d + v['mask_hires']).astype(np.int16); mc = gray(d + v['mask_hires_closed']).astype(np.int16); df = mc - mo
        res[c] = {'px_that_differ': int((df != 0).sum()), 'closed_lower_px': int((df < 0).sum()), 'largest_drop': int(-df.min()), 'closed_higher_px': int((df > 0).sum()), 'largest_rise': int(df.max()),
                  'open_at_128_closed_below_128_px': int(((mo >= 128) & (mc < 128)).sum()), 'closed_at_128_open_below_128_px': int(((mc >= 128) & (mo < 128)).sum()), 'open_above_0_closed_0_px': int(((mo > 0) & (mc == 0)).sum()),
                  'closed_above_0_open_0_px': int(((mc > 0) & (mo == 0)).sum()), 'drops_of_more_than_8_levels_px': int((df < -8).sum()), 'drops_of_more_than_64_levels_px': int((df < -64).sum())}
        print(c, res[c], flush=True)
    save('closed', res, [])

if __name__ == '__main__':
    part = sys.argv[1]; globals()['part_' + part](*([sys.argv[2:]] if len(sys.argv) > 2 else []))
