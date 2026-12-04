#!/usr/bin/env python3
"""trickster_a_worker, December 4, 2026, on the lead's order. Step 3 of 3 for the build repo clone, after move.py and text.py:
index.json gets BD195 under "weapons", made the way collect.py makes the other 17 (its role texts are taken from collect.py itself,
which is not changed and not run); "not_approved" keeps version A only; MANIFEST.sha256 is written anew from the files on disk
(every line of the 17 other weapons must come out as it was).   python3 index.py "2:10 PM" """
import sys, os, re, json, glob, hashlib
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
T = sys.argv[1]
W = '/home/user/workspace'; OUT = W + '/access-test/lead/references/build-aids'; AP = W + '/access-test/lead/references/approved'
c = 'BD195'; name = 'Eclipse staff'; P = 'Fantasy RPG Weapon Pack 2 - '; D = f'{OUT}/{c}'; NA = f'{OUT}/not-approved/{c}'
src = open(W + '/mw/build_aids/collect.py').read()
ns = {'re': re}; exec(src[src.index('def role_of'):src.index('def sha(p)')], ns); role_of = ns['role_of']
st = json.load(open(W + '/mw/views/lead/status.json'))
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for ch in iter(lambda: f.read(1 << 20), b''): h.update(ch)
    return h.hexdigest()
ix = json.load(open(OUT + '/index.json')); old_manifest = open(OUT + '/MANIFEST.sha256').read().strip().split('\n')
assert c not in ix['weapons'] and len(ix['weapons']) == 17
problems = []
def rec_of(folder, b, role, what):
    f = folder + '/' + b; size = None
    if b.lower().endswith(('.png', '.jpg')):
        with Image.open(f) as im: size = list(im.size)
        m = re.search(r' - (\d+)x(\d+)\.(png|jpg)$', b)
        if not m or [int(m.group(1)), int(m.group(2))] != size: problems.append(f'size in the name differs from the file: {b} is {size}')
    return {'file': b, 'role': role, 'what': what, 'bytes': os.path.getsize(f), **({'size': size} if size else {})}
# ---- BD195 under "weapons", as collect.py does it for an approved weapon
have = sorted(os.listdir(D))
hi = [b for b in have if re.search(r' front view at rendered resolution - \d+x\d+\.png$| front view at rendered resolution - notes\.md$| front view outline mask( closed for tracing)? - 3600x6400\.png$| rendered resolution beside ', b)]
order = hi + [f'{P}{c} {name} front view at rendered resolution - measures.json', f'{P}{c} {name} front view at rendered resolution - second look.md']
masks = [f'{P}{c} {name} approved picture outline mask - 2160x3840.png', f'{P}{c} {name} side view outline mask - 2160x3840.png']
order += [b for b in have if b not in order and b not in masks] + masks
assert sorted(order) == have and len(order) == 20, (len(order), set(order) ^ set(have))
recs = []
for b in order:
    assert b.startswith(P + c + ' '), b
    role, what = role_of(b); assert role, 'no role for ' + b
    recs.append(rec_of(D, b, role, what))
roles = [r['role'] for r in recs]
for need in ('front_hires', 'front_hires_mask', 'front_hires_mask_closed', 'front_hires_details_sheet', 'front_hires_notes', 'front_hires_measures', 'front_hires_second_look', 'three_view_sheet', 'views_notes', 'outline_numbers', 'landmarks', 'approved_mask', 'side', 'side_mask', 'outline_numbers_check', 'outline_curve_check'):
    assert roles.count(need) == 1, (need, roles.count(need))
assert roles.count('outline_curve_svg') == 2 and roles.count('outline_curve_json') == 2
sw = ix['weapons']['SW184']
assert sorted(roles) == sorted(f['role'] for f in sw['files']), 'BD195 has other kinds of file than SW184'
lm = json.load(open(f'{D}/{P}{c} {name} landmarks.json')); assert 'approved' not in lm['files'] and lm['length_runs_along'] == 'rows'
chk = {m['view']: m for m in lm['mask_checks']}
ap = glob.glob(f'{AP}/*{c} *.png'); assert len(ap) == 1; appr = os.path.basename(ap[0])
with Image.open(ap[0]) as im: fw, fh = im.size
by = {r['role']: r['file'] for r in recs}
views = {}
for v, key, label, outl, what in (('front', 'front', 'approved picture', 'front view', 'The approved picture.'), ('side', 'side', 'side view', 'side view', "Side view (the picture model's drawing).")):
    ff = lm['files'][v]
    with Image.open(ff['picture']) as im: pw, ph = im.size
    mb = f'{P}{c} {name} {label} outline mask - {pw}x{ph}.png'
    import numpy as np
    n = int((np.array(Image.open(D + '/' + mb)) >= 128).sum()); assert n == chk[v]['mask_px'], (v, n)
    pic = '../../approved/' + os.path.basename(ff['picture']) if '/references/approved/' in ff['picture'] else os.path.basename(ff['picture'])
    oj = f'{P}{c} {name} {outl} outline polygons.json'; ax = json.load(open(D + '/' + oj))['axis']
    views[key] = {'what': what, 'picture': pic, 'size': [pw, ph], 'mask': mb, 'mask_px_at_half_cover': n,
                  'outline_svg': f'{P}{c} {name} {outl} outline for Blender.svg', 'outline_json': oj,
                  'axis': {k: ax[k] for k in ax if k != 'source'}, 'weapon_ends_rows': lm['weapon_ends_in_the_csv'][v]}
views['back'] = dict(sw['views']['back'])
hw, hh = [r for r in recs if r['role'] == 'front_hires'][0]['size']; k = fw / hw; fa = views['front']['axis']
views['front'].update({'picture_hires': by['front_hires'], 'size_hires': [hw, hh], 'mask_hires': by['front_hires_mask'], 'mask_hires_closed': by['front_hires_mask_closed'],
    'axis_hires': {'axis_x': round(fa['axis_x'] / k, 3), 'note': 'edge coordinates: 0.0 is the left (top) edge of the first pixel; hi-res = frame / %s' % round(k, 6)}})
names = [r['file'] for r in recs]
for vk, vv in views.items():
    for kk in ('picture', 'mask', 'outline_svg', 'outline_json', 'picture_hires', 'mask_hires', 'mask_hires_closed'):
        if kk in vv and not vv[kk].startswith('../'): assert vv[kk] in names, (vk, kk, vv[kk])
assert views['front']['picture'] == '../../approved/' + appr and views['side']['picture'] in names
entry = {'slot': 'B1', 'set': 'Bardic', 'name': name, 'folder': c + '/', 'approved_picture': '../../approved/' + appr, 'frame': [fw, fh], 'hires': [hw, hh],
         'hires_to_frame': 'frame = (hires + 0.5) * %s - 0.5  (pixel centres; frame/hires = %s)' % (round(fw / hw, 6), round(fw / hw, 6)),
         'length_runs_along': lm['length_runs_along'], 'views': views,
         'side_view_against_the_front': st[c]['gate'], 'do_not_trust_in_the_side_view': st[c]['cautions'], 'files': recs}
assert list(entry) == list(sw) and list(entry['views']['front']) == list(sw['views']['front']) and list(entry['views']['side']) == list(sw['views']['side']), 'BD195 is not shaped like SW184'
old_na = ix['not_approved'][c]
assert entry['views']['front']['axis'] == old_na['views']['front']['axis'] and entry['views']['side']['axis'] == old_na['views']['side']['axis'] and entry['views']['front']['axis_hires']['axis_x'] == old_na['axis_hires']['axis_x']
for v in ('front', 'side'):
    for kk in ('mask_px_at_half_cover', 'weapon_ends_rows', 'size'): assert entry['views'][v][kk] == old_na['views'][v][kk], (v, kk)
# BD195 goes in as the first of the Bardic six (B1), before BD191 (B2)
new = {}
for code, w in ix['weapons'].items():
    if code == 'BD191': new[c] = entry
    new[code] = w
ix['weapons'] = new; assert list(new).index(c) == 6 and len(new) == 18
# ---- "not_approved": version A only, the version Brandon did not choose
stay = sorted(os.listdir(NA)); assert len(stay) == 11 and 'README.md' in stay, stay
old = {f['file']: f for f in old_na['files']}
WHAT = {'final_picture_not_approved': 'Version A: the final picture with the shaft marks as picked. NOT APPROVED: the version Brandon did not choose. Its second mark reads as the othala rune. Kept, not to be built from.',
        'shaft_marks_sheet': 'The shaft strip of version A (not chosen) and of version B (approved) side by side.',
        'final_picture_notes': 'What the final picture was made from, what was unclear, the marks named, both versions. Written before Brandon chose version B.'}
na_recs = [{'file': 'README.md', 'role': 'label', 'what': 'What this folder is: version A of the Eclipse staff, the version Brandon did not choose. Kept, not to be built from.', 'bytes': os.path.getsize(NA + '/README.md')}]
for b in stay:
    if b == 'README.md': continue
    r = dict(old[b]); r['what'] = WHAT.get(r['role'], r['what']).replace('the final picture of this version (not approved)', 'the final picture of version A (not approved, not chosen)').replace('the final picture of this version enlarged', 'the final picture of version A enlarged')
    assert r['bytes'] == os.path.getsize(NA + '/' + b), b
    na_recs.append(r)
va = dict(old_na['versions']['A']); assert all(v in stay for k, v in va.items() if k != 'what'), va
ix['not_approved'] = {c: {'slot': 'B1', 'set': 'Bardic', 'name': name, 'folder': f'not-approved/{c}/',
    'status': 'VERSION A, NOT APPROVED AND NOT CHOSEN. Brandon chose version B (invented shaft marks) on December 4, 2026, 1:42 PM Mountain Time (STATED by the lead; his words: "Go with version B for the eclipse staff"). Version B is the approved picture and its aids are in BD195/, listed under "weapons". '
              'This folder keeps version A (shaft marks as picked; the second reads as the othala rune): kept, not to be built from. The two versions differ only in the shaft strip (36,032 px, all inside x 1038 to 1119, y 2219 to 2694, MEASURED); their ground and outline are the same, so version A has no mask at frame size, outline numbers, curves or side view of its own. Nothing was deleted; what happens to version A is Brandon\'s to say.',
    'chosen_version': {'version': 'B', 'folder': f'{c}/', 'recorded': 'December 4, 2026, %s Mountain Time, by trickster_a_worker on the lead\'s order' % T},
    'frame': old_na['frame'], 'hires': old_na['hires'], 'hires_to_frame': old_na['hires_to_frame'], 'axis_hires': old_na['axis_hires'], 'length_runs_along': old_na['length_runs_along'],
    'versions': {'A': va}, 'files': na_recs}}
assert not problems, problems
json.dump(ix, open(OUT + '/index.json', 'w'), indent=1, ensure_ascii=False)
# ---- MANIFEST.sha256, in the order collect.py and readme_aids.py write it: weapons, not_approved, index.json, README.md
lines = []
for code, w in ix['weapons'].items():
    for r in w['files']: lines.append(sha(f"{OUT}/{code}/{r['file']}") + '  ' + code + '/' + r['file'])
for code, w in ix['not_approved'].items():
    for r in w['files']: lines.append(sha(f"{OUT}/not-approved/{code}/{r['file']}") + '  not-approved/' + code + '/' + r['file'])
lines.append(sha(OUT + '/index.json') + '  index.json')
lines.append(sha(OUT + '/README.md') + '  README.md')
om = {l.split('  ', 1)[1]: l for l in old_manifest}
same = sum(1 for l in lines if om.get(l.split('  ', 1)[1]) == l)
for l in lines:
    p = l.split('  ', 1)[1]
    if not p.startswith(('BD195/', 'not-approved/', 'index.json', 'README.md')): assert om[p] == l, 'a file of the 17 changed: ' + p
on_disk = sorted(os.path.relpath(os.path.join(dp, f), OUT) for dp, _, fs in os.walk(OUT) for f in fs if f != 'MANIFEST.sha256')
assert on_disk == sorted(l.split('  ', 1)[1] for l in lines), set(on_disk) ^ set(l.split('  ', 1)[1] for l in lines)
open(OUT + '/MANIFEST.sha256', 'w').write('\n'.join(lines) + '\n')
tf = sum(len(w['files']) for w in ix['weapons'].values()); tb = sum(f['bytes'] for w in ix['weapons'].values() for f in w['files'])
print('index.json: %d weapons, %d files, %.1f MB in the weapon folders; BD195 %d files, %.1f MB; not-approved/BD195 %d files, %.1f MB' % (len(ix['weapons']), tf, tb / 1e6, len(recs), sum(r['bytes'] for r in recs) / 1e6, len(na_recs), sum(r['bytes'] for r in na_recs) / 1e6))
print('MANIFEST.sha256: %d lines, %d of them as before (old list %d lines)' % (len(lines), same, len(old_manifest)))
