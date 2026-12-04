#!/usr/bin/env python3
"""Lead: collect every build aid of the approved weapons into the build repo clone, references/build-aids/<CODE>/.
  python3 collect.py [--dry]            (no commit; the lead commits)
Sources (read only):
  mw/hires/<CODE>/out/                      front view at 3600x6400, two masks, details sheet, notes, measures.json
  mw/hires/second/<CODE>/look.md            the independent look at the hi-res front, if there
  the masks named in each weapon's landmarks.json (key files)   copied under a name that says the view; a lying weapon's mask is turned to its picture
  wap2/references/masters/views/<CODE>/     side view (top view, strict front), three-view sheet, notes, outline numbers, curves
Writes: <CODE>/ files, index.json (what each file is), MANIFEST.sha256. Old files in a <CODE>/ folder are removed first.
Only weapons with exactly one picture in the main repo's references/approved/ are taken."""
import sys, os, glob, shutil, json, hashlib, re, subprocess, tempfile
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
DRY = '--dry' in sys.argv
W = '/home/user/workspace'
AP = W + '/wap2/references/approved'
VW = W + '/wap2/references/masters/views'
HR = W + '/mw/hires'
OUT = W + '/access-test/lead/references/build-aids'
ORDER = ['SW184','SW190','SW218','SW127','SW187','SW216','BD191','BD197','BD201','BD77','BD140','TR251','TR287','TR284','TR157','TR94','TR54']
SLOT = {'SW184':'S1','SW190':'S2','SW218':'S3','SW127':'S4','SW187':'S6','SW216':'S7','BD195':'B1','BD191':'B2','BD197':'B3','BD201':'B4','BD77':'B5','BD140':'B6',
        'TR251':'T1','TR287':'T2','TR284':'T3','TR157':'T4','TR94':'T5','TR54':'T6'}
SET = {'S':'Sweetheart','B':'Bardic','T':'Trickster'}
st = json.load(open(W + '/mw/views/lead/status.json'))
TMP = tempfile.mkdtemp(prefix='aids_')
P = 'Fantasy RPG Weapon Pack 2 - '
def role_of(b, na=False):
    R = [
         (r' approved picture outline mask - \d+x\d+\.png$', 'approved_mask', 'Cut-out mask of the approved picture at its own size: white weapon on black, 8-bit, soft edge. The outline numbers and curves of the approved picture were made from it at half cover (128 or more).'),
         (r' strict front view outline mask - \d+x\d+\.png$', 'strict_front_mask', 'Mask of the strict front view (white weapon on black). Its outline numbers and curves were made from it at 128 or more.'),
         (r' side view outline mask - \d+x\d+\.png$', 'side_mask', 'Mask of the side view (white weapon on black). Its outline numbers and curves were made from it at 128 or more. It sits a few pixels inside the drawn rim; the views notes name the places.'),
         (r' top view outline mask - \d+x\d+\.png$', 'top_mask', 'Mask of the top view (white weapon on black), turned to the picture. Its outline numbers and curves were made from it at 128 or more.'),
         (r' front view at rendered resolution[^/]* - \d+x\d+\.png$', 'front_hires', 'Front view at 3600x6400 (hand cannon 6400x3600): the approved picture with the finer detail of its rendered sections put back. Ground exactly 110,110,112.'),
         (r' front view at rendered resolution[^/]* - notes\.md$', 'front_hires_notes', 'How the hi-res front was made, what it was measured against, what is enlarged only.'),
         (r' front view at rendered resolution[^/]* - measures\.json$', 'front_hires_measures', 'Every number of the hi-res front (lock against the approved picture, mask rule, detail, areas).'),
         (r' front view at rendered resolution[^/]* - second look\.md$', 'front_hires_second_look', 'A worker who did not make the hi-res front looked at all of it at 100 % and wrote this.'),
         (r' front view outline mask closed for tracing[^/]* - \d+x\d+\.png$', 'front_hires_mask_closed', 'The plain mask with pixels raised to 255 only where a closing shuts gaps of up to 2 px (thin slits just inside an edge, gaps of one or two pixels between parts of one piece). Nothing is lowered; every real opening is still one hole. For tracing: drop pieces under 200 px, or use the outline curves. 8-bit, soft edge.'),
         (r' front view outline mask[^/]* - \d+x\d+\.png$', 'front_hires_mask', 'Cut-out mask of the hi-res front: white weapon on black, 8-bit, soft edge. Where it is 0 the picture is exact ground.'),
         (r' rendered resolution beside the [^/]* full-size details - \d+x\d+\.jpg$', 'front_hires_details_sheet', 'Six places at 100 %: approved picture enlarged beside the hi-res front.'),
         (r' strict front view - \d+x\d+\.png$', 'strict_front', 'Front view with the head square to the camera (the approved picture shows the head turned). 2160x3840, same rows as the approved picture.'),
         (r' side view - \d+x\d+\.png$', 'side', 'Side view, 2160x3840, on the same rows as the approved picture; its own axis column is in index.json (the front\'s, or 1 to 2 px beside it). The picture model\'s drawing: read the notes before trusting a part.'),
         (r' top view - \d+x\d+\.png$', 'top', 'View from above (hand cannon), 3840x2160, on the same columns as the approved picture. Its axis row is another line than the front\'s (see the README).'),
         (r' front, (side|top) and back views - \d+x\d+\.jpg$', 'three_view_sheet', 'Front, side (or top) and back on one ruled sheet. The back is the front mirrored; the notes say what must not be mirrored.'),
         (r' (side|top) and back views - notes\.md$', 'views_notes', 'The gate table (landmarks, front against side), what is made up or hidden in the side view, the second look, what the lead did with it, marks named.'),
         (r' outline by (row|column)[^/]*\.csv$', 'outline_numbers', 'Left and right edge of the weapon in every row of the frame (hand cannon: top and bottom in every column), per view. Frame pixels.'),
         (r' landmarks\.json$', 'landmarks', 'The landmarks with front and side rows and widths, the gate verdict, the cautions, which picture and mask each view was read from.'),
         (r' outline by (row|column) drawn back on the pictures - \d+x\d+\.jpg$', 'outline_numbers_check', 'Check picture: the outline numbers drawn back on the pictures.'),
         (r' (approved picture|front view|strict front view|side view|top view) outline for Blender\.svg$', 'outline_curve_svg', 'Outline as closed straight-segment paths in frame pixels (one path per piece, its real holes as sub-paths; thin slit holes left out, they stay in the JSON). Import into Blender NOT tested.'),
         (r' (approved picture|front view|strict front view|side view|top view) outline polygons\.json$', 'outline_curve_json', 'The same rings as numbers (every hole, thin slits flagged in holes_slit), with area, bounding box, axis and the check numbers.'),
         (r' outline curves drawn on the pictures - \d+x\d+\.jpg$', 'outline_curve_check', 'Check picture: the curves drawn on the pictures.')]
    NA = [
         (r' final picture - \d+x\d+\.png$', 'final_picture_not_approved', 'Version A: the final picture with the shaft marks as picked. NOT APPROVED. Its second mark reads as the othala rune.'),
         (r' final picture with invented marks - \d+x\d+\.png$', 'final_picture_not_approved', 'Version B: the same picture with only the shaft strip redrawn with invented marks. NOT APPROVED.'),
         (r' shaft marks as picked and invented - \d+x\d+\.jpg$', 'shaft_marks_sheet', 'The shaft strip of version A and of version B side by side.'),
         (r' final picture - notes\.md$', 'final_picture_notes', 'What the final picture was made from, what was unclear, the marks named, both versions.'),
         (r' front view \(not approved\) outline mask - \d+x\d+\.png$', 'front_mask_not_approved', 'Cut-out mask of the final picture at its own size (it serves both versions: their ground is the same pixel for pixel). White weapon on black, 8-bit, soft edge.'),
         (r' front view \(not approved\) outline for Blender\.svg$', 'outline_curve_svg', 'Outline as closed straight-segment paths in frame pixels (one path per piece, its real holes as sub-paths; thin slit holes left out, they stay in the JSON). Import into Blender NOT tested.'),
         (r' front view \(not approved\) outline polygons\.json$', 'outline_curve_json', 'The same rings as numbers (every hole, thin slits flagged in holes_slit), with area, bounding box, axis and the check numbers.')]
    for rx, role, what in (NA if na else []) + R:
        if re.search(rx, b):
            if na:   # BD195 is not approved: its role texts must not call its picture approved
                what = (what.replace(' (hand cannon 6400x3600)', '').replace('approved picture enlarged', 'the final picture of this version enlarged')
                            .replace('the approved picture', 'the final picture of this version (not approved)'))
                if role in ('side', 'top'): what = what.replace('of this version ', '')   # the side view serves both versions
            return role, what
    return None, None
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for ch in iter(lambda: f.read(1 << 20), b''): h.update(ch)
    return h.hexdigest()
index = {'pack': 'Fantasy RPG Weapon Pack 2', 'ground_rgb': [110, 110, 112], 'weapons': {}}
total = 0; problems = []
for c in ORDER:
    ap = glob.glob(f'{AP}/*{c} *.png')
    if len(ap) != 1: problems.append(f'{c}: {len(ap)} pictures in approved, skipped'); continue
    name = st[c]['name']
    dst = f'{OUT}/{c}'
    files = []
    hs = sorted(glob.glob(f'{HR}/{c}/out/*'))
    for f in hs:
        b = os.path.basename(f)
        if b == 'measures.json':
            b = f'{P}{c} {name} front view at rendered resolution - measures.json'
        files.append((f, b))
    sl = f'{HR}/second/{c}/look.md'
    if os.path.exists(sl): files.append((sl, f'{P}{c} {name} front view at rendered resolution - second look.md'))
    else: problems.append(f'{c}: no second look of the hi-res front yet')
    for f in sorted(glob.glob(f'{VW}/{c}/*')): files.append((f, os.path.basename(f)))
    # the masks every view's numbers and curves were made from (frame size); named by view
    lm = json.load(open(glob.glob(f'{VW}/{c}/*landmarks.json')[0]))
    strict = 'approved' in lm['files']
    LABEL = {'approved': 'approved picture', 'front': 'strict front view' if strict else 'approved picture', 'side': 'side view', 'topview': 'top view'}
    OUTL = {'approved': 'approved picture', 'front': 'strict front view' if strict else 'front view', 'side': 'side view', 'topview': 'top view'}
    KEY = {'approved': 'front', 'front': 'strict_front' if strict else 'front', 'side': 'side', 'topview': 'top'}
    chk = {m['view']: m for m in lm['mask_checks']}
    views = {}; made = []
    for v, ff in lm['files'].items():
        m = np.array(Image.open(ff['mask']).convert('L'))
        with Image.open(ff['picture']) as im: pw, ph = im.size
        turned = False
        if m.shape != (ph, pw):
            m = np.ascontiguousarray(np.rot90(m, 1)); turned = True          # a lying weapon's work mask, turned back as profiles.py and outlines.py do
        if m.shape != (ph, pw): problems.append(f'{c}: {v} mask {m.shape} does not fit its picture {pw}x{ph}'); continue
        n = int((m >= 128).sum())
        if n != chk[v]['mask_px']: problems.append(f"{c}: {v} mask has {n} px at 128 or more, landmarks.json says {chk[v]['mask_px']}")
        mb = f'{P}{c} {name} {LABEL[v]} outline mask - {pw}x{ph}.png'
        tmp = f'{TMP}/{mb}'
        if turned or not ff['mask'].lower().endswith('.png') or Image.open(ff['mask']).mode != 'L':
            Image.fromarray(m).save(tmp, optimize=True)
        else: shutil.copy2(ff['mask'], tmp)
        back = np.array(Image.open(tmp))
        if back.shape != m.shape or not (back == m).all(): problems.append(f'{c}: {v} mask copy differs from its source')
        files.append((tmp, mb))
        pic = '../../approved/' + os.path.basename(ff['picture']) if '/references/approved/' in ff['picture'] else os.path.basename(ff['picture'])
        oj = f'{P}{c} {name} {OUTL[v]} outline polygons.json'
        ax = json.load(open(f'{VW}/{c}/{oj}'))['axis']
        views[KEY[v]] = {'what': {'front': 'The approved picture.', 'strict_front': 'The head square to the camera; the approved picture shows it turned.', 'side': 'Side view (the picture model\'s drawing).', 'top': 'View from above (the picture model\'s drawing).'}[KEY[v]],
            'picture': pic, 'size': [pw, ph], 'mask': mb, 'mask_px_at_half_cover': n,
            'outline_svg': f'{P}{c} {name} {OUTL[v]} outline for Blender.svg', 'outline_json': oj,
            'axis': {k: ax[k] for k in ax if k != 'source'}, 'weapon_ends_%s' % ('columns' if lm['length_runs_along'] == 'columns' else 'rows'): lm['weapon_ends_in_the_csv'][v]}
    views['back'] = {'what': 'No file. The back is the front mirrored left to right (the picture model gives the mirrored front back when asked for a back). The views notes list what must not be mirrored.'}
    recs = []
    for f, b in files:
        if not b.startswith(P + c + ' '): problems.append(f'{c}: odd name {b}'); continue
        role, what = role_of(b)
        if role is None: problems.append(f'{c}: no role for {b}'); continue
        size = None
        if b.lower().endswith(('.png', '.jpg')):
            with Image.open(f) as im: size = list(im.size)
            m = re.search(r' - (\d+)x(\d+)\.(png|jpg)$', b)
            if not m or [int(m.group(1)), int(m.group(2))] != size: problems.append(f'{c}: size in the name differs from the file: {b} is {size}')
        recs.append({'file': b, 'role': role, 'what': what, 'bytes': os.path.getsize(f), **({'size': size} if size else {}), '_src': f})
    roles = [r['role'] for r in recs]
    for need in ('front_hires', 'front_hires_mask', 'front_hires_mask_closed', 'front_hires_details_sheet', 'front_hires_notes', 'front_hires_measures', 'three_view_sheet', 'views_notes', 'outline_numbers', 'landmarks', 'outline_curve_svg', 'outline_curve_json', 'approved_mask'):
        if need not in roles: problems.append(f'{c}: missing {need}')
    if not ({'side', 'top'} & set(roles)): problems.append(f'{c}: no side or top view')
    for one in ('front_hires', 'front_hires_mask', 'front_hires_mask_closed', 'front_hires_details_sheet', 'front_hires_notes', 'front_hires_measures', 'three_view_sheet', 'views_notes', 'outline_numbers', 'landmarks', 'approved_mask', 'side', 'top', 'strict_front', 'side_mask', 'top_mask', 'strict_front_mask'):
        if roles.count(one) > 1: problems.append(f'{c}: {roles.count(one)} files with the role {one}')
    appr = os.path.basename(ap[0])
    with Image.open(ap[0]) as im: fw, fh = im.size
    hi = [r for r in recs if r['role'] == 'front_hires']
    hw, hh = hi[0]['size'] if hi else (None, None)
    by = {r['role']: r['file'] for r in recs}
    k = fw / hw
    fa = views['front']['axis']
    views['front'].update({'picture_hires': by.get('front_hires'), 'size_hires': [hw, hh], 'mask_hires': by.get('front_hires_mask'), 'mask_hires_closed': by.get('front_hires_mask_closed'),
        'axis_hires': {('axis_x' if 'axis_x' in fa else 'axis_y'): round((fa.get('axis_x', fa.get('axis_y'))) / k, 3), 'note': 'edge coordinates: 0.0 is the left (top) edge of the first pixel; hi-res = frame / %s' % round(k, 6)}})
    for vk, vv in views.items():
        for kk in ('picture', 'mask', 'outline_svg', 'outline_json', 'picture_hires', 'mask_hires', 'mask_hires_closed'):
            if kk in vv and vv[kk] and not vv[kk].startswith('../') and vv[kk] not in [r['file'] for r in recs]: problems.append(f'{c}: index names a file that is not there: {vk} {kk} {vv[kk]}')
    index['weapons'][c] = {'slot': SLOT[c], 'set': SET[SLOT[c][0]], 'name': name, 'folder': c + '/',
        'approved_picture': '../../approved/' + appr, 'frame': [fw, fh], 'hires': [hw, hh],
        'hires_to_frame': 'frame = (hires + 0.5) * %s - 0.5  (pixel centres; frame/hires = %s)' % (round(fw / hw, 6) if hw else '?', round(fw / hw, 6) if hw else '?'),
        'length_runs_along': lm['length_runs_along'], 'views': views,
        'side_view_against_the_front': st[c]['gate'], 'do_not_trust_in_the_side_view': st[c]['cautions'],
        'files': [{k: v for k, v in r.items() if k != '_src'} for r in recs]}
    total += sum(r['bytes'] for r in recs)
    if not DRY:
        if os.path.isdir(dst): shutil.rmtree(dst)
        os.makedirs(dst)
        for r in recs: shutil.copy2(r['_src'], f"{dst}/{r['file']}")
    print(c, name, len(recs), 'files', round(sum(r['bytes'] for r in recs) / 1e6, 1), 'MB')

# ---- B1 BD195 Eclipse staff: NOT APPROVED (Brandon has not picked the shaft). Kept apart in not-approved/BD195/.
def not_approved_bd195():
    c = 'BD195'; name = 'Eclipse staff'
    if glob.glob(f'{AP}/*{c} *.png'): return None            # approved meanwhile: the usual way takes it
    dst = f'{OUT}/not-approved/{c}'
    files = []
    M = W + '/wap2/references/masters'
    for f in (f'{M}/full/{P}{c} {name} final picture - 2160x3840.png', f'{M}/full/{P}{c} {name} final picture with invented marks - 2160x3840.png',
              f'{M}/{P}{c} {name} shaft marks as picked and invented - 1128x1144.jpg', f'{M}/{P}{c} {name} final picture - notes.md'):
        if os.path.exists(f): files.append((f, os.path.basename(f)))
        else: problems.append(f'{c}: missing {f}')
    versions = {}
    for v, tag, words in (('A', 'shaft as picked', 'The shaft marks as picked; the second mark reads as the othala rune.'), ('B', 'shaft with invented marks', 'The same picture with only the shaft strip redrawn with invented marks.')):
        for f in sorted(glob.glob(f'{HR}/{c}{v}/out/*')):
            b = os.path.basename(f)
            if b == 'measures.json': b = f'{P}{c} {name} front view at rendered resolution ({tag}) - measures.json'
            files.append((f, b))
        sl = f'{HR}/second/{c}{v}/look.md'
        if os.path.exists(sl): files.append((sl, f'{P}{c} {name} front view at rendered resolution ({tag}) - second look.md'))
        else: problems.append(f'{c}{v}: no second look of the hi-res front yet')
        versions[v] = {'what': words, 'tag': tag}
    for f in sorted(glob.glob(f'{VW}/{c}/*')): files.append((f, os.path.basename(f)))
    lm = json.load(open(glob.glob(f'{VW}/{c}/*landmarks.json')[0]))
    chk = {m['view']: m for m in lm['mask_checks']}
    views = {}
    for v, ff in lm['files'].items():
        m = np.array(Image.open(ff['mask']).convert('L'))
        with Image.open(ff['picture']) as im: pw, ph = im.size
        if m.shape != (ph, pw): problems.append(f'{c}: {v} mask {m.shape} does not fit its picture {pw}x{ph}'); continue
        n = int((m >= 128).sum())
        if n != chk[v]['mask_px']: problems.append(f"{c}: {v} mask has {n} px at 128 or more, landmarks.json says {chk[v]['mask_px']}")
        lab = 'front view (not approved)' if v == 'front' else 'side view'
        mb = f'{P}{c} {name} {lab} outline mask - {pw}x{ph}.png'; tmp = f'{TMP}/{mb}'
        if Image.open(ff['mask']).mode != 'L': Image.fromarray(m).save(tmp, optimize=True)
        else: shutil.copy2(ff['mask'], tmp)
        back = np.array(Image.open(tmp))
        if back.shape != m.shape or not (back == m).all(): problems.append(f'{c}: {v} mask copy differs from its source')
        files.append((tmp, mb))
        oj = f'{P}{c} {name} {lab} outline polygons.json'
        ax = json.load(open(f'{VW}/{c}/{oj}'))['axis']
        views[v] = {'what': 'Version B, the picture the side view was made from. NOT APPROVED.' if v == 'front' else 'Side view (the picture model\'s drawing), made with the shaft band plain. It did not pass its gate and tells little.',
                    'picture': os.path.basename(ff['picture']), 'size': [pw, ph], 'mask': mb, 'mask_px_at_half_cover': n,
                    'outline_svg': f'{P}{c} {name} {lab} outline for Blender.svg', 'outline_json': oj,
                    'axis': {k: ax[k] for k in ax if k != 'source'}, 'weapon_ends_rows': lm['weapon_ends_in_the_csv'][v]}
    views['back'] = {'what': 'No file. The back is the front mirrored left to right. The views notes list what must not be mirrored.'}
    recs = []
    for f, b in files:
        if not b.startswith(P + c + ' '): problems.append(f'{c}: odd name {b}'); continue
        role, what = role_of(b, na=True)
        if role is None: problems.append(f'{c}: no role for {b}'); continue
        size = None
        if b.lower().endswith(('.png', '.jpg')):
            with Image.open(f) as im: size = list(im.size)
            m = re.search(r' - (\d+)x(\d+)\.(png|jpg)$', b)
            if not m or [int(m.group(1)), int(m.group(2))] != size: problems.append(f'{c}: size in the name differs from the file: {b} is {size}')
        recs.append({'file': b, 'role': role, 'what': what, 'bytes': os.path.getsize(f), **({'size': size} if size else {}), '_src': f})
    names = [r['file'] for r in recs]
    for v, d in versions.items():
        tag = d['tag']
        def one(pat):
            hit = [n for n in names if re.search(pat, n)]
            if len(hit) != 1: problems.append(f'{c}{v}: {len(hit)} files for {pat}')
            return hit[0] if hit else None
        d.update({'final_picture': one(r' final picture - 2160x3840\.png$' if v == 'A' else r' final picture with invented marks - 2160x3840\.png$'),
                  'picture_hires': one(r' front view at rendered resolution \(%s\) - \d+x\d+\.png$' % re.escape(tag)),
                  'mask_hires': one(r' front view outline mask \(%s\) - \d+x\d+\.png$' % re.escape(tag)),
                  'mask_hires_closed': one(r' front view outline mask closed for tracing \(%s\) - \d+x\d+\.png$' % re.escape(tag)),
                  'notes_hires': one(r' front view at rendered resolution \(%s\) - notes\.md$' % re.escape(tag)),
                  'measures_hires': one(r' front view at rendered resolution \(%s\) - measures\.json$' % re.escape(tag)),
                  'details_sheet': one(r' rendered resolution beside the final picture enlarged \(%s\), full-size details - \d+x\d+\.jpg$' % re.escape(tag))})
        del d['tag']
    for vk, vv in views.items():
        for kk in ('picture', 'mask', 'outline_svg', 'outline_json'):
            if kk in vv and vv[kk] not in names: problems.append(f'{c}: index names a file that is not there: {vk} {kk} {vv[kk]}')
    fa = views['front']['axis']
    rec = {'slot': 'B1', 'set': 'Bardic', 'name': name, 'folder': f'not-approved/{c}/',
           'status': 'NOT APPROVED. Brandon has not picked the shaft: version A (marks as picked; the second reads as the othala rune) or version B (invented marks). The two versions differ only in the shaft strip (36,032 px, all inside x 1038 to 1119, y 2219 to 2694, MEASURED); their ground and outline are the same. Nothing in this folder may be built from until he has chosen; then the chosen version moves to BD195/ and this entry goes.',
           'frame': [2160, 3840], 'hires': [3600, 6400], 'hires_to_frame': 'frame = (hires + 0.5) * 0.6 - 0.5  (pixel centres; frame/hires = 0.6)',
           'axis_hires': {'axis_x': round(fa['axis_x'] / 0.6, 3), 'note': 'edge coordinates: 0.0 is the left edge of the first pixel; hi-res = frame / 0.6'},
           'length_runs_along': lm['length_runs_along'], 'versions': versions, 'views': views,
           'side_view_against_the_front': st[c]['gate'], 'do_not_trust_in_the_side_view': st[c]['cautions'],
           'files': [{k: v for k, v in r.items() if k != '_src'} for r in recs]}
    if not DRY:
        if os.path.isdir(dst): shutil.rmtree(dst)
        os.makedirs(dst)
        for r in recs: shutil.copy2(r['_src'], f"{dst}/{r['file']}")
    print('not-approved', c, name, len(recs), 'files', round(sum(r['bytes'] for r in recs) / 1e6, 1), 'MB')
    return rec
na = not_approved_bd195() if 'BD195' in st else None
if na: index['not_approved'] = {'BD195': na}
print('total', round(total / 1e6, 1), 'MB;', len(index['weapons']), 'weapons')
for p in problems: print('PROBLEM', p)
if DRY: json.dump(index, open('/tmp/index_dry.json', 'w'), indent=1, ensure_ascii=False)
if not DRY:
    json.dump(index, open(OUT + '/index.json', 'w'), indent=1, ensure_ascii=False)
    lines = []
    for c in index['weapons']:
        for r in index['weapons'][c]['files']:
            lines.append(sha(f"{OUT}/{c}/{r['file']}") + '  ' + c + '/' + r['file'])
    for c, w in index.get('not_approved', {}).items():
        for r in w['files']:
            lines.append(sha(f"{OUT}/not-approved/{c}/{r['file']}") + '  not-approved/' + c + '/' + r['file'])
    lines.append(sha(OUT + '/index.json') + '  index.json')
    open(OUT + '/MANIFEST.sha256', 'w').write('\n'.join(lines) + '\n')
    print('wrote index.json and MANIFEST.sha256 with', len(lines), 'lines')
