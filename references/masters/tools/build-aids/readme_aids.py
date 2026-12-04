#!/usr/bin/env python3
"""Lead: write references/build-aids/README.md in the build repo clone from index.json, the hi-res measures, the second looks and the notes below.
  python3 readme_aids.py "December 4, 2026, H:MM AM Mountain Time"      (the time is read from the clock by the lead and passed in)
Reads only; writes the README."""
import sys, os, json, glob, re
W = '/home/user/workspace'
OUT = W + '/access-test/lead/references/build-aids'
HR = W + '/mw/hires'
when = sys.argv[1]
ix = json.load(open(OUT + '/index.json'))
extra = json.load(open(W + '/mw/build_aids/readme_extra.json'))       # what cannot be read from files: words the lead wrote
why = json.load(open(HR + '/why_largest.json')) if os.path.exists(HR + '/why_largest.json') else {}
rows_h = []; rows_v = []; nfail = []; looks = {}
tot_files = 0; tot_bytes = 0
for c, w in ix['weapons'].items():
    m = json.load(open(f'{HR}/{c}/out/measures.json'))
    r = m['reduced_vs_approved']; g = m['gain']; L = m['lock']
    ok = L['pass']
    fails = [k[:-3] for k in ('size_ok', 'corner_ok', 'mean_ok', 'p999_ok', 'max_ok', 'iou_ok', 'outside_ok', 'not_bitten_ok') if not L[k]]
    if not ok: nfail.append((c, w, r, fails))
    lk = f'{HR}/second/{c}/look.md'
    v = open(lk).readline().strip().replace('VERDICT:', '').strip() if os.path.exists(lk) else 'not looked at yet'
    looks[c] = v
    verdict = 'pass' if ok else 'FAIL on "largest" only (%d px)' % r['px_over_largest_limit'] if fails == ['max'] else 'FAIL: ' + ', '.join(fails)
    rows_h.append('| %s %s %s | %dx%d | %.3f / %.2f / %.1f | %s | %.4f | x%.2f (x%.2f) | %.1f %% | %s |' % (
        c, w['slot'], w['name'], m['size'][0], m['size'][1], r['mean_worst'], r['p999_worst'], r['max_worst'], verdict,
        m['outline']['iou'], g['laplacian_ratio'], g['laplacian_ratio_over_control'], 100 * m['enlarged_only_share'], v.capitalize() if v.isupper() is False else v))
    vv = w['views']; kinds = [k for k in vv if k not in ('front', 'back')]
    rows_v.append('| %s %s %s | `%s/` | %s | %s | %s |' % (c, w['slot'], w['name'], c, ', '.join({'side': 'side', 'top': 'top (from above)', 'strict_front': 'strict front'}[k] for k in kinds),
                  w['side_view_against_the_front'], w['do_not_trust_in_the_side_view']))
    tot_files += len(w['files']); tot_bytes += sum(f['bytes'] for f in w['files'])
roles = {}
for c, w in ix['weapons'].items():
    for f in w['files']:
        roles.setdefault(f['role'], [f['what'], 0, f['file']])[1] += 1
ROLE_ORDER = ['front_hires', 'front_hires_mask', 'front_hires_mask_closed', 'front_hires_details_sheet', 'front_hires_notes', 'front_hires_measures', 'front_hires_second_look',
              'approved_mask', 'strict_front', 'strict_front_mask', 'side', 'side_mask', 'top', 'top_mask', 'three_view_sheet', 'views_notes', 'landmarks', 'outline_numbers', 'outline_numbers_check',
              'outline_curve_svg', 'outline_curve_json', 'outline_curve_check']
def ending(role):
    f = roles[role][2]
    e = f.split(' - ', 1)[1]
    c = e.split(' ')[0]; name = [w['name'] for k, w in ix['weapons'].items() if k == c][0]
    e = e[len(c) + 1 + len(name) + 1:]
    e = re.sub(r'\d{4}x\d{4}', 'WxH', e)
    return e
P = []
A = P.append
A('# Build aids: what the Blender build works from\n')
A('Written by the Building chat, %s. Made from the 17 approved final pictures in `../approved/`.\n' % when)
A('- These are **aids, not final pictures**. Brandon approved the pictures in `../approved/`; he has not approved anything in this folder and does not need to. **Where an aid and the approved picture differ, the approved picture rules.**')
A('- **Nothing here was tested in Blender.** Blender stays closed until Brandon gives the word to build. What Blender does with a file is STATED from its source code where this page says so, not tried.')
A('- B1 BD195 Eclipse staff is in the pack but its picture is not approved (Brandon has not chosen the shaft). %s' % extra['bd195'])
A('- Words on the numbers: MEASURED = a script or a person measured it here. STATED = copied from somewhere else, not measured here. UNKNOWN = not known.\n')
A('## What is here\n')
A('- `index.json`: every weapon, every view and every file, with what it is and how the views fit together. **Read file names from here**: paths beginning `/home/user/workspace/` are those of the machine that made the files and lead nowhere in this repo. They stand inside the other JSON files (`landmarks.json` and the outline polygons: `picture`, `mask_file`, `files`) and in one or two lines of each weapon\'s views notes ("Front the side view is placed on: ...").')
A('- `MANIFEST.sha256`: a checksum for every file in this folder but itself (this README and `index.json` included). Check with `cd references/build-aids && sha256sum -c MANIFEST.sha256`.')
A('- One folder per weapon, named by its code: %d folders, %d files, %.0f MB (MEASURED).' % (len(ix['weapons']), tot_files, tot_bytes / 1e6))
if ix.get('not_approved'):
    A('- `not-approved/BD195/`: the Eclipse staff, both versions, NOT approved. Kept apart so that nothing in it is taken for an approved aid. See its section near the end.')
A('')
A('Every file name begins `Fantasy RPG Weapon Pack 2 - <CODE> <name> ` and goes on as below.\n')
def endings(role):
    """every wording the name of this kind of file has, with the number of files that carry exactly it (sizes written WxH)"""
    n = {}
    for c, w in ix['weapons'].items():
        for f in w['files']:
            if f['role'] != role: continue
            e = f['file'].split(' - ', 1)[1][len(c) + 1 + len(w['name']) + 1:]
            e = re.sub(r'\d{4}x\d{4}', 'WxH', e)
            n[e] = n.get(e, 0) + 1
    return sorted(n.items(), key=lambda t: (-t[1], t[0]))
A('| The name goes on | Files with exactly this name | What it is |')
A('|---|---|---|')
for role in [r for r in ROLE_ORDER if r in roles] + [r for r in roles if r not in ROLE_ORDER]:
    en = endings(role)
    A('| %s | %s | %s |' % ('<br>'.join('`%s`' % e for e, _ in en), '<br>'.join(str(k) for _, k in en), roles[role][0]))
A('')
A('A name with a size stands for one file a weapon with its own size in place of WxH. Where a kind of file has more than one wording, each wording is on its own line with its own count: BD201 has a top view where the others have a side view and its outline numbers run by column; BD191 and TR94 have three views.\n')
A('BD191 Pride of lions hammer and TR94 Strongman\'s great mallet were approved in a turned view, so they have a strict front view as well, and their outline files say `approved picture`, `strict front view` and `side view`. For the other 15 the outline files of the approved picture say `front view`. BD201 Lion\'s fanfare hand cannon lies in its picture (3840x2160) and has a top view in place of a side view.\n')
A('## How the views fit together\n')
A('- **One frame per weapon.** Approved picture, strict front, side view and top view are all 2160x3840 (BD201 3840x2160) and show the weapon at the same size on the same rows: a part at row 1,800 in the front is at row 1,800 in the side view, as far as the gate table in the views notes says. Give all pictures of a weapon the same height in the build and they fit.')
def _ax(v): return v['axis'].get('axis_x', v['axis'].get('axis_y'))
d_side = sorted(abs(_ax(w['views']['front']) - _ax(w['views']['side'])) for w in ix['weapons'].values() if 'side' in w['views'])
d_strict = sorted(abs(_ax(w['views']['front']) - _ax(w['views']['strict_front'])) for w in ix['weapons'].values() if 'strict_front' in w['views'])
two = [c for c, w in ix['weapons'].items() if 'side' in w['views'] and abs(_ax(w['views']['front']) - _ax(w['views']['side'])) >= 2]
bd = ix['weapons']['BD201']['views']
A('- **Each view has its own axis.** `index.json` gives `axis_x` for every view (`axis_y` for BD201): the line the weapon\'s length runs along. Line the views up on their axes, not on the picture edge. MEASURED: of the %d side views %d have the front\'s axis column, %d are 1 px beside it and %d are 2 px beside it (%s); the %d strict fronts are %s beside their approved picture\'s.' % (
    len(d_side), sum(1 for d in d_side if d == 0), sum(1 for d in d_side if d == 1), sum(1 for d in d_side if d == 2), ', '.join(two), len(d_strict),
    ('each %g px' % d_strict[0]) if len(set(d_strict)) == 1 else ' and '.join('%g' % d for d in d_strict) + ' px'))
A('- **BD201\'s two axes are two different lines.** Its front axis is row %g; its top view\'s axis is row %g. They are %g px apart and are not to be laid on each other: line the two views up by the columns (the place along the length), which they share as far as the gate table in its notes says (the top view did not pass: three of its six landmarks are off by 0.6 to 0.9 %% of the length).' % (
    _ax(bd['front']), _ax(bd['top']), abs(_ax(bd['front']) - _ax(bd['top']))))
A('- **The high-resolution front is the same frame, finer**: 3600x6400 (BD201 6400x3600), exactly 5/3 of the approved picture. Pixel centres: frame = (hi-res + 0.5) x 0.6 - 0.5. Edges: hi-res = frame / 0.6. So the hi-res front fits the side view when both are given the same height.')
A('- **Back view: no file.** The picture model gives the front back mirrored when asked for a back (5 of 5 takes in the pilot), so the back\'s outline is the front mirrored left to right about the axis. Seen from behind in a 3D view a front picture already shows mirrored. Each weapon\'s views notes list what must not be mirrored (spirals, wraps, twisted poles, strings, marks, anything one-sided). What is on the back face is drawn nowhere.')
A('- **Outline numbers and curves are in frame pixels**, x = 0.0 at the left edge of the first pixel, y down. They were made from the masks named in `index.json` at half cover (128 or more of 255).\n')
A('## File facts (MEASURED)\n')
A('- Pictures: PNG, 8 bits a channel, RGB, no alpha, not interlaced. Masks: PNG, 8-bit grey. The 51 high-resolution PNGs (17 pictures, 34 masks) hold only the chunks IHDR, IDAT and IEND: no gamma, no colour profile, no sRGB chunk, no text. So nothing in a file tells a reader to change the colours; "sRGB" is what the reader assumes.')
A('- STATED, not tried: in Blender the pictures are read as sRGB by default and a mask should be set to Non-Color.')
A('- Ground: exactly RGB 110, 110, 112 outside the weapon in every picture. In the high-resolution fronts one rule ties mask and picture: **wherever the mask is 0, the picture is exactly 110, 110, 112** (0 pixels break it, in both masks of all 17).')
A('- **The masks are soft** (the approved cut-out\'s own edge). Use them as cover, not as a hard line. For a hard outline use the curves, or the mask "closed for tracing". At half cover the plain high-resolution mask has loose specks and slits along some edges, named in the second looks (for example TR287, a 1 px wide island 341 px long beside the shaft; BD191, a slit 198 px long inside the handle\'s left edge).\n')
A('## The front view at 3600x6400: what it is and what it is not\n')
A('- **What it is.** The approved picture enlarged by 5/3, with the fine detail of its own rendered sections put back at the size the picture model rendered them. It is locked to the approved picture: reduced by area averaging to 2160x3840 it gives the approved picture back within the limits below. The lock holds for area averaging (cv2 INTER_AREA) only; other filters give larger differences because the edges are sharper.')
A('- **What it is not.** It is a finer picture, not a pixel-sharp one. Against the plain enlargement the fine-detail measure (Laplacian energy) is x%.2f to x%.2f; the part that comes from the rendered sections themselves, and not from the sharpening of the lock, is x%.2f to x%.2f (the number in brackets below). The gain shows in fine relief, engraving and weave; smooth and glowing places look nearly the same as the enlargement.' % (
    min(json.load(open(f'{HR}/{c}/out/measures.json'))['gain']['laplacian_ratio'] for c in ix['weapons']), max(json.load(open(f'{HR}/{c}/out/measures.json'))['gain']['laplacian_ratio'] for c in ix['weapons']),
    min(json.load(open(f'{HR}/{c}/out/measures.json'))['gain']['laplacian_ratio_over_control'] for c in ix['weapons']), max(json.load(open(f'{HR}/{c}/out/measures.json'))['gain']['laplacian_ratio_over_control'] for c in ix['weapons'])))
A('- **No larger size exists.** %s' % extra['no_larger'])
A('- **Edges come out harder.** %s' % extra['harder'])
A('- **Places that are enlarged only** (no rendered section showed them as approved: mends, kept base pixels) are listed with their boxes in each weapon\'s notes; their share of the weapon is in the table.')
A('- Limits of the lock, set on the pilot and not loosened: mean 0.30, 99.9th percentile 2.5, largest 12 levels (worst channel, over weapon pixels); outline overlap 0.999 at half cover.\n')
A('| Weapon | Size | Reduced against the approved picture: mean / 99.9th / largest | Lock | Outline overlap | Fine detail against the plain enlargement (from the sections alone) | Enlarged only | Independent look at 100 % |')
A('|---|---|---|---|---|---|---|---|')
P.extend(rows_h)
A('')
if nfail:
    A('**The %d that fail "largest"** (%s) fail on %s single pixels each and pass everything else. %s\n' % (
        len(nfail), ', '.join(c for c, *_ in nfail), ' to '.join(str(x) for x in sorted({min(r['px_over_largest_limit'] for _, _, r, _ in nfail), max(r['px_over_largest_limit'] for _, _, r, _ in nfail)})), extra['why_largest']))
cnt = {}
for c, v in looks.items(): cnt[v] = cnt.get(v, 0) + 1
lead_in = 'A second worker, who did not make the file, looked at each high-resolution front at 100 %% beside the approved picture and at its masks. Verdicts (first line of each `second look.md`): %s.' % '; '.join(
    '%d %s' % (n, v) for v, n in sorted(cnt.items(), key=lambda t: -t[1]))
A('**Independent look.** %s %s\n' % (lead_in, extra['second_look']))
A('## Side views: what to trust\n')
A('- Made by the picture model (`nano_banana_pro`) from the approved front, placed on the front\'s rows, then measured against the front at named landmarks. The gate: every landmark within 0.5 % of the weapon\'s length of its row in the front, round parts within 5 % of their width in the front.')
A('- **A side view can be trusted for**: heights, the width of round parts, which parts lie in one plane, the look of a head from its side. **It cannot tell**: the thickness of flat parts (blades, wings, plates), the depth of gems, any engraving. Those are the picture model\'s guesses.')
A('- A side view that did not pass its gate is kept and named as not passed. Read the weapon\'s views notes before using any part of it.')
A('- %s\n' % extra['narrow'])
A('| Weapon | Folder | Views besides the front | Measured against the front | What not to trust in it |')
A('|---|---|---|---|---|')
P.extend(rows_v)
A('')
A('**Marks named.** %s\n' % extra['marks'])
A('## Outline curves (SVG) and what Blender\'s importer will do with them\n')
on = json.load(open(W + '/mw/views/outlines/out/numbers.json'))
ov = [(c, v, d) for c in ix['weapons'] for v, d in on[c]['views'].items()]
o_real = sum(d['pieces'] - d['slivers'] for _, _, d in ov); o_sl = sum(d['slivers'] for _, _, d in ov)
o_holes = sum(d['holes'] for _, _, d in ov); o_slits = sum(d.get('thin_slit_holes', 0) for _, _, d in ov)
o_worst = min(ov, key=lambda t: t[2]['filled_back_at_mask_size']['intersection_over_union'])
o_far = max(d['largest_distance_curve_to_traced_line_px'] for _, _, d in ov)
o_open = sum(d['lines_not_closed'] for _, _, d in ov)
assert len(ov) == sum(len([k for k in w['views'] if k != 'back']) for w in ix['weapons'].values()), 'views in numbers.json and index.json differ'
o_worst2 = min(ov, key=lambda t: t[2]['svg_as_written']['filled_back_at_mask_size']['intersection_over_union'])
A('- MEASURED by `outlines.py` at its last run, over the %d views of the 17 weapons: %d real pieces and %d slivers; %d holes, of which %d are thin slits; %d lines not closed; '
  'the curves lie within %.2f frame px of the mask\'s half-cover line. Filled back at the mask\'s own size, all rings of the JSON give the mask back with an overlap of %.4f or better (lowest: %s %s); '
  'the SVG as written, with the thin slits left out, %.4f or better (lowest: %s %s).' % (
      len(ov), o_real, o_sl, o_holes, o_slits, o_open, o_far, o_worst[2]['filled_back_at_mask_size']['intersection_over_union'], o_worst[0], o_worst[1],
      o_worst2[2]['svg_as_written']['filled_back_at_mask_size']['intersection_over_union'], o_worst2[0], o_worst2[1]))
for line in extra['curves']: A('- ' + line)
A('')
na = ix.get('not_approved', {}).get('BD195')
if na:
    A('## B1 BD195 Eclipse staff: not approved, kept apart in `not-approved/BD195/`\n')
    A('- **%s**' % na['status'])
    A('- %d files, %.1f MB (MEASURED), listed in `index.json` under `not_approved` and in `MANIFEST.sha256`. File names are as in the weapon folders, with the version in brackets: `(shaft as picked)` is version A, `(shaft with invented marks)` is version B.' % (
        len(na['files']), sum(f['bytes'] for f in na['files']) / 1e6))
    A('- One mask, one set of outline numbers and one set of outline curves serve both versions: the versions differ only inside the shaft strip, not at any edge. Their names say `front view (not approved)`.')
    A('')
    A('| Version | Final picture, 2160x3840 | High-resolution front, 3600x6400 | Reduced against its final picture: mean / 99.9th / largest | Lock | Fine detail against the plain enlargement (from the sections alone) | Independent look at 100 % |')
    A('|---|---|---|---|---|---|---|')
    for v in ('A', 'B'):
        d = na['versions'][v]
        m = json.load(open(f'{HR}/BD195{v}/out/measures.json')); r = m['reduced_vs_approved']; g = m['gain']; L = m['lock']
        fails = [k[:-3] for k in ('size_ok', 'corner_ok', 'mean_ok', 'p999_ok', 'max_ok', 'iou_ok', 'outside_ok', 'not_bitten_ok') if not L[k]]
        verdict = 'pass' if L['pass'] else 'FAIL on "largest" only (%d px)' % r['px_over_largest_limit'] if fails == ['max'] else 'FAIL: ' + ', '.join(fails)
        lk = f'{HR}/second/BD195{v}/look.md'
        look = open(lk).readline().strip().replace('VERDICT:', '').strip() if os.path.exists(lk) else 'not looked at yet'
        A('| %s. %s | `%s` | `%s` | %.3f / %.2f / %.1f | %s | x%.2f (x%.2f) | %s |' % (v, d['what'], d['final_picture'].split(' - ', 1)[1], d['picture_hires'].split(' - ', 1)[1],
            r['mean_worst'], r['p999_worst'], r['max_worst'], verdict, g['laplacian_ratio'], g['laplacian_ratio_over_control'], look))
    A('')
    A('- **Side view** (made from version B with the shaft band plain, so it shows no shaft marks of either version): %s' % na['side_view_against_the_front'])
    A('- What not to trust in it: %s' % na['do_not_trust_in_the_side_view'])
    A('- %s' % extra['bd195_marks'])
    A('- **When he has chosen**: the chosen version\'s final picture goes to `../approved/`, its files move to `BD195/` like the other 17 and this section goes. What happens to the other version is his to say.\n')
A('## Not here, on purpose\n')
for line in extra['not_here']: A('- ' + line)
A('')
A('## Where the rest is\n')
for line in extra['where']: A('- ' + line)
A('')
if len(sys.argv) > 2 and sys.argv[2] == '--dry':            # a trial writing beside the tools; the pack is not touched
    open(W + '/mw/build_aids/README_dry.md', 'w').write('\n'.join(P)); print('dry run written to mw/build_aids/README_dry.md'); sys.exit(0)
open(OUT + '/README.md', 'w').write('\n'.join(P))
# the manifest lists this README too (its line is made new at every writing), so every file but the manifest itself is in it
import hashlib
mp = OUT + '/MANIFEST.sha256'
ml = [l for l in open(mp).read().split('\n') if l and not l.endswith('  README.md')]
ml.append(hashlib.sha256(open(OUT + '/README.md', 'rb').read()).hexdigest() + '  README.md')
open(mp, 'w').write('\n'.join(ml) + '\n')
print('wrote', OUT + '/README.md', len('\n'.join(P)), 'chars;', len(nfail), 'fail the lock;', sum(1 for v in looks.values() if v == 'not looked at yet'), 'not looked at yet')
