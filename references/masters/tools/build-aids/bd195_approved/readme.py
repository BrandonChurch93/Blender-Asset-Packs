#!/usr/bin/env python3
"""trickster_a_worker, December 4, 2026, on the lead's order. After move.py, text.py and index.py: the build-aids README of the build
repo clone, brought from 17 to 18 approved weapons by exact replacements (readme_aids.py is not run: it is written for the 17 and stops
on BD195). Counts measured over the 17 before the Eclipse staff was approved are left as measured and the page says so.
Every number put in here is read from index.json, the BD195 measures.json, numbers.json of outlines.py or was measured on the files
(the chunk and mask-0 facts: measured by hand just before, printed in the worker's log).   python3 readme.py "2:12 PM" """
import sys, os, re, json, hashlib
T = sys.argv[1]
W = '/home/user/workspace'; OUT = W + '/access-test/lead/references/build-aids'
ix = json.load(open(OUT + '/index.json')); c = 'BD195'; w = ix['weapons'][c]; na = ix['not_approved'][c]
assert len(ix['weapons']) == 18
p = OUT + '/README.md'; s = open(p).read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:80], s.count(a)); s = s.replace(a, b)
tot_files = sum(len(x['files']) for x in ix['weapons'].values()); tot_bytes = sum(f['bytes'] for x in ix['weapons'].values() for f in x['files'])
nb = sum(f['bytes'] for f in w['files']); nab = sum(f['bytes'] for f in na['files'])
assert tot_files + len(na['files']) == 379
# --- head
rep('Written by the Building chat, December 4, 2026, 4:18 AM Mountain Time. Made from the 17 approved final pictures in `../approved/`.',
    'Written by the Building chat, December 4, 2026, 4:18 AM Mountain Time, when 17 final pictures were approved. Brought up to the 18th, the Eclipse staff, on December 4, 2026, %s Mountain Time. Made from the 18 approved final pictures in `../approved/`.' % T)
a = s.index('- B1 BD195 Eclipse staff is in the pack but its picture is not approved'); b = s.index('\n', a)
s = s[:a] + ('- B1 BD195 Eclipse staff is approved with shaft version B (the same picture with only the shaft strip redrawn with invented marks). Brandon, December 4, 2026, 1:42 PM Mountain Time, in the Building chat: "Go with version B for the eclipse staff" (STATED by the lead). With it 18 of 18 weapons are approved. Its aids are in `BD195/`, named like the others\'. '
    'Version A (the shaft marks as picked; its second mark reads as the othala rune) is the version he did not choose: it is kept in `not-approved/BD195/` and is **not to be built from**. See "B1 BD195 Eclipse staff" near the end of this page.\n'
    '- **Where this page still says "the 17"**, the count was made before the Eclipse staff was approved and is over the other 17 weapons; it is left as it was measured. The Eclipse staff has its own row in the tables and its own numbers in its section near the end.') + s[b:]
rep('- One folder per weapon, named by its code: 17 folders, 348 files, 266 MB (MEASURED).', '- One folder per weapon, named by its code: %d folders, %d files, %.0f MB (MEASURED).' % (len(ix['weapons']), tot_files, tot_bytes / 1e6))
rep('- `not-approved/BD195/`: the Eclipse staff, both versions, NOT approved. Kept apart so that nothing in it is taken for an approved aid. See its section near the end.',
    '- `not-approved/BD195/`: the Eclipse staff, version A, NOT approved: the version Brandon did not choose. Kept apart so that nothing in it is taken for an approved aid; not to be built from. %d files, one of them its own README. See the section near the end.' % len(na['files']))
# --- the table of file names, made as readme_aids.py makes it
roles = {}
for cc, ww in ix['weapons'].items():
    for f in ww['files']: roles.setdefault(f['role'], [f['what'], 0, f['file']])[1] += 1
ROLE_ORDER = ['front_hires', 'front_hires_mask', 'front_hires_mask_closed', 'front_hires_details_sheet', 'front_hires_notes', 'front_hires_measures', 'front_hires_second_look',
              'approved_mask', 'strict_front', 'strict_front_mask', 'side', 'side_mask', 'top', 'top_mask', 'three_view_sheet', 'views_notes', 'landmarks', 'outline_numbers', 'outline_numbers_check',
              'outline_curve_svg', 'outline_curve_json', 'outline_curve_check']
def endings(role):
    n = {}
    for cc, ww in ix['weapons'].items():
        for f in ww['files']:
            if f['role'] != role: continue
            e = f['file'].split(' - ', 1)[1][len(cc) + 1 + len(ww['name']) + 1:]; e = re.sub(r'\d{4}x\d{4}', 'WxH', e); n[e] = n.get(e, 0) + 1
    return sorted(n.items(), key=lambda t: (-t[1], t[0]))
rows = []
for role in [r for r in ROLE_ORDER if r in roles] + [r for r in roles if r not in ROLE_ORDER]:
    en = endings(role); rows.append('| %s | %s | %s |' % ('<br>'.join('`%s`' % e for e, _ in en), '<br>'.join(str(k) for _, k in en), roles[role][0]))
head = '| The name goes on | Files with exactly this name | What it is |\n|---|---|---|\n'
a = s.index(head) + len(head); b = s.index('\n\n', a); old_rows = s[a:b].split('\n')
assert len(old_rows) == len(rows) == 22
for o, n in zip(old_rows, rows):      # only the counts may differ, each by one, and only for the kinds BD195 has
    oc, nc = o.split(' | ')[1].split('<br>'), n.split(' | ')[1].split('<br>')
    assert o.split(' | ')[0] == n.split(' | ')[0] and o.split(' | ')[2:] == n.split(' | ')[2:] and len(oc) == len(nc), (o[:80], n[:80])
    assert all(int(y) - int(x) in (0, 1) for x, y in zip(oc, nc)), (o[:60], oc, nc)      # each wording gains at most the one BD195 file
s = s[:a] + '\n'.join(rows) + s[b:]
rep('For the other 15 the outline files of the approved picture say `front view`.', 'For the other 16 the outline files of the approved picture say `front view`.')
def _ax(v): return v['axis'].get('axis_x', v['axis'].get('axis_y'))
d = [(cc, abs(_ax(ww['views']['front']) - _ax(ww['views']['side']))) for cc, ww in ix['weapons'].items() if 'side' in ww['views']]
assert sorted(cc for cc, x in d if x == 2) == ['SW184', 'TR287'] and all(x in (0, 1, 2) for _, x in d)
rep("MEASURED: of the 16 side views 8 have the front's axis column, 6 are 1 px beside it and 2 are 2 px beside it (SW184, TR287)",
    "MEASURED: of the %d side views %d have the front's axis column, %d are 1 px beside it and %d are 2 px beside it (SW184, TR287)" % (len(d), sum(1 for _, x in d if x == 0), sum(1 for _, x in d if x == 1), sum(1 for _, x in d if x == 2)))
# measured on BD195's three hi-res PNGs just before (chunks IHDR, IDAT, IEND only; modes RGB, L, L; mask 0 px not exact ground: 0 and 0)
rep('The 51 high-resolution PNGs (17 pictures, 34 masks) hold only the chunks IHDR, IDAT and IEND', 'The 54 high-resolution PNGs (18 pictures, 36 masks) hold only the chunks IHDR, IDAT and IEND')
rep('(0 pixels break it, in both masks of all 17)', '(0 pixels break it, in both masks of all 18)')
rep("the Eclipse staff's two versions, kept apart below, have 63 each)", "the Eclipse staff, approved after this count and not among these 17, has 63, version B as version A)")
# --- the hi-res table and the lock
m = json.load(open(OUT + '/BD195/Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff front view at rendered resolution - measures.json'))
r = m['reduced_vs_approved']; g = m['gain']; L = m['lock']
fails = [k[:-3] for k in ('size_ok', 'corner_ok', 'mean_ok', 'p999_ok', 'max_ok', 'iou_ok', 'outside_ok', 'not_bitten_ok') if not L[k]]
assert fails == ['max'] and not L['pass']
look = open(OUT + '/BD195/Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff front view at rendered resolution - second look.md').readline().strip().replace('VERDICT:', '').strip()
assert look == 'CLEAN, THINGS NAMED'
row_h = '| %s %s %s | %dx%d | %.3f / %.2f / %.1f | %s | %.4f | x%.2f (x%.2f) | %.1f %% | %s |' % (c, w['slot'], w['name'], m['size'][0], m['size'][1], r['mean_worst'], r['p999_worst'], r['max_worst'],
    'FAIL on "largest" only (%d px, none at the cut-out line, no mend)' % r['px_over_largest_limit'], m['outline']['iou'], g['laplacian_ratio'], g['laplacian_ratio_over_control'], 100 * m['enlarged_only_share'], look)
a = s.index('| BD191 B2 Pride of lions hammer | 3600x6400 |'); s = s[:a] + row_h + '\n' + s[a:]
assert 1.85 <= g['laplacian_ratio'] <= 3.37 and 1.17 <= g['laplacian_ratio_over_control'] <= 1.74      # the ranges the page gives still hold with BD195
rep('**The 3 that fail "largest"** (SW127, BD77, TR94) pass everything else, and they are the three with a mended edge (next paragraph). Each failed before the mend as well,',
    '**The 4 that fail "largest"** (SW127, BD77, TR94 and BD195) pass everything else. BD195 Eclipse staff (%d px, largest %.1f) fails on small glints inside the weapon, none of them at the cut-out line, and has no mend: see its section near the end. The other three are the three with a mended edge (next paragraph). Each of these three failed before the mend as well,' % (r['px_over_largest_limit'], r['max_worst']))
rep('the Eclipse staff, which is not among the 17, has a band in mid-staff', 'the Eclipse staff, which was approved after this count and is not among these 17, has a band in mid-staff')
rep('Verdicts (first line of each `second look.md`): 17 CLEAN, THINGS NAMED.', 'Verdicts (first line of each `second look.md`): 18 CLEAN, THINGS NAMED.')
# --- the side-view table
row_v = '| %s %s %s | `%s/` | side | %s | %s |' % (c, w['slot'], w['name'], c, w['side_view_against_the_front'], w['do_not_trust_in_the_side_view'])
a = s.index('| BD191 B2 Pride of lions hammer | `BD191/` |'); s = s[:a] + row_v + '\n' + s[a:]
# --- outlines: BD195's own numbers from numbers.json (the run of 2:01 PM on the approved front)
on = json.load(open(W + '/mw/views/outlines/out/numbers.json'))[c]['views']; assert list(on) == ['front view', 'side view']
def ov(v):
    d_ = on[v]
    return '%s %d real piece%s and %d sliver%s, %d holes of which %d are thin slits, %d lines not closed, overlap %.4f (as written in the SVG %.4f)' % (v, d_['pieces'] - d_['slivers'], '' if d_['pieces'] - d_['slivers'] == 1 else 's', d_['slivers'], '' if d_['slivers'] == 1 else 's',
        d_['holes'], d_['thin_slit_holes'], d_['lines_not_closed'], d_['filled_back_at_mask_size']['intersection_over_union'], d_['svg_as_written']['filled_back_at_mask_size']['intersection_over_union'])
far = max(on[v]['largest_distance_curve_to_traced_line_px'] for v in on)
a = s.index('- MEASURED by `outlines.py` at its last run, over the 36 views of the 17 weapons:'); b = s.index('\n', a)
s = s[:b] + ('\n- The Eclipse staff, not among those 36 views: MEASURED by `outlines.py`, run again on the approved picture on December 4, 2026, 2:01 PM Mountain Time: %s; %s; the curves lie within %.2f frame px of the mask\'s half-cover line. The same numbers as when its front was not yet approved.' % (ov('front view'), ov('side view'), far)) + s[b:]
# --- the BD195 section
a = s.index('## B1 BD195 Eclipse staff: not approved, kept apart in `not-approved/BD195/`'); b = s.index('## Not here, on purpose'); old = s[a:b]
def line(start):
    i = old.index(start); return old[i:old.index('\n', i)]
row_a = line('| A. The shaft marks as picked;'); row_b = line('| B. The same picture with only the shaft strip redrawn')
both = line('- **Both versions fail "largest"**'); masks = line('- **Its masks**'); trust = line('- What not to trust in it:'); marks = line('- **Marks named**')
assert both.endswith(' No mend was made there; these pictures are not approved.') and marks.endswith(" The words are in the final picture's notes in this folder.")
assert trust == '- What not to trust in it: ' + w['do_not_trust_in_the_side_view']
row_a = row_a.replace('| A. The shaft marks as picked;', '| A, NOT APPROVED, not chosen (in `not-approved/BD195/`). The shaft marks as picked;')
hb_old = '`BD195 Eclipse staff front view at rendered resolution (shaft with invented marks) - 3600x6400.png`'; assert hb_old in row_b
row_b = row_b.replace('| B. The same picture', '| B, APPROVED (picture in `../approved/`, aids in `BD195/`). The same picture').replace(hb_old, '`BD195 Eclipse staff front view at rendered resolution - 3600x6400.png`')
new = '\n'.join([
 '## B1 BD195 Eclipse staff: approved with shaft version B; version A kept apart in `not-approved/BD195/`', '',
 '- **Approved with version B.** Brandon, December 4, 2026, 1:42 PM Mountain Time, in the Building chat: "Go with version B for the eclipse staff" (STATED by the lead). Version B is the picture with only the shaft strip redrawn with four invented marks. Its final picture is in `../approved/` (main repo commit `ba949fe`). Its aids are in `BD195/`: %d files, %.1f MB (MEASURED), named and listed like those of the other 17. They were moved there from `not-approved/BD195/` on December 4, 2026, %s Mountain Time; until then both versions waited in that folder.' % (len(w['files']), nb / 1e6, T),
 '- **Version A is the version he did not choose. It is kept and is not to be built from.** `not-approved/BD195/` holds %d files, %.1f MB (MEASURED), listed in `index.json` under `not_approved` and in `MANIFEST.sha256`: version A\'s final picture, the final picture\'s notes (written for both versions before he chose), the sheet of the shaft strip as picked and as invented, version A\'s high-resolution front with its two masks, details sheet, notes, measures and second look (their names carry `(shaft as picked)`), and a README that says what the folder is. Nothing was deleted. What happens to version A is his to say.' % (len(na['files']), nab / 1e6),
 '- The two versions differ only in the shaft strip (36,032 px, all inside x 1038 to 1119, y 2219 to 2694, MEASURED); their ground and outline are the same. The frame-size mask, the outline numbers and the outline curves were first made when neither version was approved, and their names then said `front view (not approved)`. On December 4, 2026, 2:00 to 2:01 PM Mountain Time the view tools were run again on the approved picture: the same rows, widths, gate, pieces and holes came out (MEASURED); only names and labels changed.',
 '- **Renamed, not made again**: the high-resolution picture, its two masks and its details sheet are the files that carried `(shaft with invented marks)` in their names, byte for byte, under the plain names. The details sheet\'s own title still reads "(shaft with invented marks)" and "final picture". In the high-resolution notes, `measures.json` and the second look only the head, the file names and the sentences that said "not approved" were changed, no number; `measures.json` still gives its `code` as `BD195B`, the maker\'s name for version B. Where those notes say "final picture" they mean the approved picture.',
 '',
 '| Version | Final picture, 2160x3840 | High-resolution front, 3600x6400 | Reduced against its final picture: mean / 99.9th / largest | Lock | Fine detail against the plain enlargement (from the sections alone) | Independent look at 100 % |',
 '|---|---|---|---|---|---|---|', row_a, row_b, '',
 both[:-len(' No mend was made there; these pictures are not approved.')] + ' No mend was made there.',
 masks,
 '- **Side view** (made from version B with the shaft band plain, so it shows no shaft marks): ' + w['side_view_against_the_front'],
 trust,
 marks[:-len(" The words are in the final picture's notes in this folder.")] + " The words are in the final picture's notes, written before he chose: `not-approved/BD195/` here, and `references/masters/` in the main repo.",
 '', ''])
s = s[:a] + new + s[b:]
rep('- The approved pictures: `../approved/` (17 PNGs and their `MANIFEST.sha256`)', '- The approved pictures: `../approved/` (18 PNGs and their `MANIFEST.sha256`)')
open(p, 'w').write(s)
# the manifest's line for this README, as readme_aids.py does it
mp = OUT + '/MANIFEST.sha256'
ml = [l for l in open(mp).read().split('\n') if l and not l.endswith('  README.md')]
ml.append(hashlib.sha256(open(p, 'rb').read()).hexdigest() + '  README.md')
open(mp, 'w').write('\n'.join(ml) + '\n')
print('README written,', T, '|', len(ml), 'lines in MANIFEST.sha256 |', tot_files, 'files', round(tot_bytes / 1e6, 1), 'MB |', row_h[:120])
