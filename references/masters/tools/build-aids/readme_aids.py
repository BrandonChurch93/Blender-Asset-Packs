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
# The edge mend. mend.json = which boxes; finish_dry.json = the numbers of the run that was then written; finish_written.json = what was written.
import hashlib
mend = json.load(open(HR + '/mend.json')); fdry = json.load(open(HR + '/finish_dry.json')); fwr = json.load(open(HR + '/finish_written.json'))
MENDED = [c for c in ix['weapons'] if any(j['mend'] == 'held solve' for j in mend.get(c, []))]
def mbox(c): return [j for j in mend[c] if j['mend'] == 'held solve'][0]['box']
for c in MENDED:      # the records must speak of the picture that is on disk, and dry run and writing must agree
    assert hashlib.sha256(open(fwr[c]['picture'], 'rb').read()).hexdigest() == fwr[c]['sha256'], c + ': the picture on disk is not the one the mend record speaks of'
    assert fwr[c]['changed_px'] == fdry[c]['held_solve_changed_px'] and fwr[c]['changed_outside_boxes_px'] == 0 and fwr[c]['boxes'] == [mbox(c)], c + ': dry run, written record and mend.json differ'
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
    if c in MENDED:   # measures.json must carry the numbers of the mended picture, the same as the mend's own record
        la = fdry[c]['lock_after_held_solve']
        assert fails == ['max'] and r['px_over_largest_limit'] == la['whole']['px_over_12'] and abs(r['max_worst'] - la['whole']['largest']) < 0.006, c + ': measures.json and the mend record differ'
        verdict = 'FAIL on "largest" only (%d px: %d in the mended box, %d outside it)' % (la['whole']['px_over_12'], la['inside_boxes']['px_over_12'], la['outside_boxes']['px_over_12'])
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
A('- `index.json`: every weapon, every view and every file in the weapon folders and in `not-approved/BD195/` (%d files; not itself, this README or the checksum list), with what it is and how the views fit together. **Read file names from here**: paths beginning `/home/user/workspace/` are those of the machine that made the files and lead nowhere in this repo. They stand inside the other JSON files (`landmarks.json` and the outline polygons: `picture`, `mask_file`, `files`) and in one or two lines of each weapon\'s views notes ("Front the side view is placed on: ..."). Paths beginning `mw/` in the notes of the high-resolution fronts and in the second looks are work folders on that same machine. Scripts, tables, logs and reports from those folders are kept in the main repo under `references/masters/tools/`: `mw/hires/tools/` as `hires/`, `mw/hires/lead_try/` as `hires/lead/`, `mw/hires/second/` as `hires/second/` (the looks in `looks/`, each `results/` folder merged into its parent), `mw/build_aids/` as `build-aids/`. Not every file is there: the crops and tiles that the looks name, more than a thousand small pictures, and the arrays of tried pixels (`.npz`) are on that machine only.' % (sum(len(w['files']) for w in ix['weapons'].values()) + sum(len(v['files']) for v in ix.get('not_approved', {}).values())))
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
A('- **The masks are soft** (the approved cut-out\'s own edge). Use them as cover, not as a hard line. For a hard outline use the curves, or the mask "closed for tracing". At half cover the plain high-resolution mask has loose specks and slits along some edges, named in the second looks (for example TR287, a 1 px wide island 341 px long beside the shaft; BD191, a slit 198 px long inside the handle\'s left edge).')
# The mask "closed for tracing": every number from the facts in each weapon's measures.json (key closed_mask). The facts were counted on the file read back,
# and counted again by a worker who did not write the rule, with code of his own (mw/build_aids/check/report_closed.md).
cms = {c: json.load(open(f'{HR}/{c}/out/measures.json'))['closed_mask'] for c in ix['weapons']}
for c, cm in cms.items():
    assert cm['made_by'] == 'closed_from_plain' and cm['gap_px'] == 2 and cm['raised_to'] == 255 and cm['guard'] == 'cuts', c + ': closed mask not made by the rule of record'
    assert cm['px_lower_than_plain'] == 0 and cm['real_openings_rule_holds'] is True and cm['holes']['real_openings_before'] == cm['holes']['real_openings_after'], c + ': the closed mask breaks its rule'
    assert cm['holes']['real_openings_lost'] == 0 and cm['holes']['real_openings_split'] == 0 and cm['holes']['real_openings_deep_px_raised'] == 0, c + ': a real opening is touched'
    pk = OUT + '/' + c + '/' + ix['weapons'][c]['views']['front']['mask_hires_closed']
    assert hashlib.sha256(open(pk, 'rb').read()).hexdigest() == cm['sha256'], c + ': the closed mask in the pack is not the file its facts speak of'
def hb(b): return '%d,%d-%d,%d' % tuple(b)
c_sl = [(c, t) for c, cm in cms.items() for t in cm['holes']['slits_over_200_list']]
c_th = [(c, t) for c, cm in cms.items() for t in cm['holes']['thin_holes_kept_by_the_rule']]
c_nd = [(c, t) for c, cm in cms.items() for t in cm['holes']['new_deeper_than_2_list']]
assert sorted(set(c for c, _ in c_th)) == sorted(extra['thin_holes']), 'the thin holes in the facts are not the ones the lead has words for'
c_raised = sorted(cm['px_raised'] for cm in cms.values()); c_u200 = sorted((cm['pieces']['under_200_px_after'], c) for c, cm in cms.items())
A('- **The mask "closed for tracing"** is the plain mask with pixels raised to 255 only where a closing at half cover shuts gaps of up to 2 px: thin slits just inside an edge and gaps of one or two pixels between parts of one piece. Nothing is lowered. MEASURED on the %d files, and counted again by a worker who did not write the rule, with code of his own: '
  '%s pixels raised in all (%s to %s a mask), none farther than %.2f px from the plain mask at half cover; all %d real openings (holes with a point deeper than 2.0 px: string gaps, rings, cages, chain links) are still one hole each; slits %s before, %d after. Of the raised pixels %d lie on exact ground (single notches in a rim, %d to %d a mask).' % (
      len(cms), format(sum(c_raised), ','), format(c_raised[0], ','), format(c_raised[-1], ','), max(cm['farthest_raised_from_plain_half_cover_px'] for cm in cms.values()),
      sum(cm['holes']['real_openings_after'] for cm in cms.values()), format(sum(cm['holes']['slits_before'] for cm in cms.values()), ','), sum(cm['holes']['slits_after'] for cm in cms.values()),
      sum(cm['raised_px_on_exact_ground'] for cm in cms.values()), min(cm['raised_px_on_exact_ground'] for cm in cms.values()), max(cm['raised_px_on_exact_ground'] for cm in cms.values())))
A('- **What the closed mask leaves to do when tracing.** Loose specks remain, %d to %d pieces under 200 px a mask (%s has the most): **drop every piece under 200 px, or use the outline curves**. '
  'Slits over 200 px, shut or nearly: %s. Thin holes the rule keeps, because their deepest point is over 2.0 px: %s. '
  'Where the mouth of a small bay is shut, a new small hole is left: %d in all, %d of them deeper than 2.0 px (%s). '
  'Where a hairline runs just inside the rim of a real opening it is left as the plain mask has it, so that the opening is not parted: %s px in %d masks (%s).\n' % (
      c_u200[0][0], c_u200[-1][0], c_u200[-1][1],
      '; '.join('%s box %s, %d px, %d left' % (c, hb(t['box']), t['px_before'], t['px_left']) for c, t in c_sl) or 'none',
      '; '.join('%s box %s, %d px, %d after: %s' % (c, hb(t['box']), t['px_before'], t['px_after'], extra['thin_holes'][c]) for c, t in c_th) or 'none',
      sum(cm['holes']['new_from_bays_whose_mouth_was_shut'] for cm in cms.values()), len(c_nd),
      '; '.join('%s %d px at %s' % (c, t['px'], hb(t['box'])) for c, t in c_nd) or 'none',
      format(sum(cm['bridges_put_back_px'] for cm in cms.values()), ','), sum(1 for cm in cms.values() if cm['bridges_put_back_px'] > 0),
      ', '.join('%s %d' % (c, cm['bridges_put_back_px']) for c, cm in cms.items() if cm['bridges_put_back_px'] > 0)))
A('## The front view at 3600x6400: what it is and what it is not\n')
A('- **What it is.** The approved picture enlarged by 5/3, with the fine detail of its own rendered sections put back at the size the picture model rendered them. It is locked to the approved picture: reduced by area averaging to 2160x3840 it gives the approved picture back within the limits below. The lock holds for area averaging (cv2 INTER_AREA) only; other filters give larger differences because the edges are sharper.')
A('- **What it is not.** It is a finer picture, not a pixel-sharp one. Against the plain enlargement the fine-detail measure (Laplacian energy) is x%.2f to x%.2f; the part that comes from the rendered sections themselves, and not from the sharpening of the lock, is x%.2f to x%.2f (the number in brackets below). The gain shows in fine relief, engraving and weave; smooth and glowing places look nearly the same as the enlargement.' % (
    min(json.load(open(f'{HR}/{c}/out/measures.json'))['gain']['laplacian_ratio'] for c in ix['weapons']), max(json.load(open(f'{HR}/{c}/out/measures.json'))['gain']['laplacian_ratio'] for c in ix['weapons']),
    min(json.load(open(f'{HR}/{c}/out/measures.json'))['gain']['laplacian_ratio_over_control'] for c in ix['weapons']), max(json.load(open(f'{HR}/{c}/out/measures.json'))['gain']['laplacian_ratio_over_control'] for c in ix['weapons'])))
A('- **No larger size exists.** %s' % extra['no_larger'])
A('- **Edges come out harder.** %s' % extra['harder'])
ab = json.load(open(HR + '/ab_counts.json'))
w30 = sorted((ab[c]['ground_side_specks']['same_test_at_any_mask_value_under_half_cover']['over_30'], c) for c in ix['weapons'])
n30 = sorted(ab[c]['ground_side_specks']['over_30'] for c in ix['weapons'])
for c in ix['weapons']: assert ab[c]['ground_side_specks']['over_10_at_mask_0'] == 0, c + ': a stray pixel on mask value 0'
bd195_30 = {ab[c]['ground_side_specks']['same_test_at_any_mask_value_under_half_cover']['over_30'] for c in ('BD195A', 'BD195B')}
assert len(bd195_30) == 1 and w30[-2][0] < min(bd195_30) < w30[-1][0], 'BD195 stray pixels: the sentence (second after the most) is not true'
bd195_30 = bd195_30.pop()
A('- **Single stray pixels at the edge.** %s' % (extra['specks'] % dict(lo30=w30[0][0], hi30=w30[-1][0], most30=', '.join('%s %d' % (c, n) for n, c in w30[::-1][:3]), n_lo=n30[0], n_hi=n30[-1], bd195_30=bd195_30)))
A('- **Places that are enlarged only** (no rendered section showed them as approved: mends, kept base pixels) are listed with their boxes in each weapon\'s notes; their share of the weapon is in the table.')
A('- Limits of the lock, set on the pilot and not loosened: mean 0.30, 99.9th percentile 2.5, largest 12 levels (worst channel, over weapon pixels); outline overlap 0.999 at half cover. The means are summed in double precision (the first table summed them in single precision and was one off in the last digit in five rows; found by the package checker, counted again by the maker).\n')
A('| Weapon | Size | Reduced against the approved picture: mean / 99.9th / largest | Lock | Outline overlap | Fine detail against the plain enlargement (from the sections alone) | Enlarged only | Independent look at 100 % |')
A('|---|---|---|---|---|---|---|---|')
P.extend(rows_h)
A('')
if nfail:
    # this paragraph is written for the case that the weapons failing the lock are the mended ones, on "largest" only; anything else stops the run
    assert sorted(c for c, *_ in nfail) == sorted(MENDED), 'the weapons that fail the lock are not the mended ones: write this paragraph anew'
    assert all(f == ['max'] for *_, f in nfail)
    for c in MENDED:   # why_largest.json is the state BEFORE the mend; it must be the same state the mend's record calls "before"
        assert why[c]['failing_px'] == fdry[c]['lock_before']['whole']['px_over_12'] and abs(why[c]['largest_now'] - fdry[c]['lock_before']['whole']['largest']) < 0.006, c + ': why_largest.json is not the state before the mend'
        assert why[c]['on_outline_px'] == why[c]['failing_px'], c + ': not all failing pixels were on the outline'
    best = sorted(why[c]['largest_best_possible_as_built'] for c in MENDED)
    kinds = {}
    for c in MENDED:
        for k, n in why[c]['kinds'].items(): kinds[k] = kinds.get(k, 0) + n
    assert sorted(kinds) == sorted(['range', 'range and mask rule together', 'neither: the block can be met, the passes did not get there']) and sum(kinds.values()) == sum(why[c]['failing_px'] for c in MENDED), 'why_largest.json has kinds the paragraph has no words for'
    assert best[0] > 12, 'one of the three could have passed: the paragraph says otherwise'
    mn = json.load(open(HR + '/lead_try/mend_numbers.json'))      # the lead's own count of pure black the plain enlargement has not
    for c in MENDED: assert mn[c]['mended_box'] == mbox(c), c + ': the lead counted another box'
    A('**The %d that fail "largest"** (%s) pass everything else, and they are the three with a mended edge (next paragraph). Each failed before the mend as well, on a few single pixels, all of them on the outline: %s. %s Over 12 after the mend, inside the mended box / outside it: %s.\n' % (
        len(nfail), ', '.join(c for c, *_ in nfail),
        ', '.join('%s %d px (largest %.1f)' % (c, fdry[c]['lock_before']['whole']['px_over_12'], fdry[c]['lock_before']['whole']['largest']) for c, *_ in nfail),
        extra['why_largest'] % dict(best_lo='%.1f' % best[0], best_hi='%.1f' % best[-1], n=sum(why[c]['failing_px'] for c in MENDED),
                                    k_range=kinds['range'], k_both=kinds['range and mask rule together'], k_neither=kinds['neither: the block can be met, the passes did not get there']),
        '; '.join('%s %d px / %d px (largest %.1f / %.1f)' % (c, fdry[c]['lock_after_held_solve']['inside_boxes']['px_over_12'], fdry[c]['lock_after_held_solve']['outside_boxes']['px_over_12'],
                                                              fdry[c]['lock_after_held_solve']['inside_boxes']['largest'], fdry[c]['lock_after_held_solve']['outside_boxes']['largest']) for c, *_ in nfail)))
    pl = {c: [q for q in fdry[c]['places'] if q['box'] == mbox(c)][0] for c in MENDED}
    mm = {c: json.load(open(f'{HR}/{c}/out/measures.json')) for c in MENDED}
    for c in MENDED: assert mm[c]['edge_mend']['box'] == mbox(c) and mm[c]['edge_mend']['sha256_after'] == fwr[c]['sha256'], c + ': measures.json speaks of another mend'
    # the checker's own counts (sweetheart_b_worker's read of this page, December 4; mw/hires/second/mendcheck/results/readme_nums.json, paler12.json): STATED here, asserted against the counts this script reads
    CK_PALE = {'SW127': (57, 25), 'BD77': (43, 0), 'TR94': (102, 4)}      # ground side over 30 beyond the approved's range, before the mend: paler / darker than the ground
    CK_PALER = {'SW127': 56, 'BD77': 34, 'TR94': 70}                      # of the frame px over 12 (exact count), those where the reduced picture is paler than the approved
    for c in MENDED: assert sum(CK_PALE[c]) == pl[c]['before']['ground_side_beyond_approved_local_range_over_30'], c + ': paler + darker is not the count'
    A('**Edge mend, three places (MEASURED).** %s\n' % (extra['edge_mend'] % dict(
        boxes='; '.join('%s %s, box %s' % (c, extra['edge_mend_where'][c], ', '.join(str(v) for v in mbox(c))) for c in MENDED),
        changed='; '.join('%s %s' % (c, format(fwr[c]['changed_px'], ',')) for c in MENDED),
        black='; '.join('%s %d to %d' % (c, mn[c]['before']['inside_box'], mn[c]['now']['inside_box']) for c in MENDED),
        pale='; '.join('%s %d to %d' % (c, pl[c]['before']['ground_side_beyond_approved_local_range_over_30'], pl[c]['after']['ground_side_beyond_approved_local_range_over_30']) for c in MENDED),
        pale_dark=', '.join('%s %d / %d' % (c, CK_PALE[c][0], CK_PALE[c][1]) for c in MENDED),
        paler_of=', '.join('%d of %d' % (CK_PALER[c], mm[c]['edge_mend']['px_over_12_counted_exactly']) for c in MENDED),
        lock_in='; '.join('%s %.2f to %.2f' % (c, pl[c]['lock_inside_before']['mean'], pl[c]['lock_inside_after']['mean']) for c in MENDED),
        exact=', '.join('%s %d' % (c, mm[c]['edge_mend']['px_over_12_counted_exactly']) for c in MENDED),
        at12=', '.join('%d' % mm[c]['edge_mend']['px_at_exactly_12'] for c in MENDED),
        tool=', '.join('%d' % mm[c]['reduced_vs_approved']['px_over_largest_limit'] for c in MENDED))))
    # the other places of the kind: the lead's own trials and the checker's like-with-like counts
    t197 = json.load(open(HR + '/lead_try/BD197_f.json')); t251 = json.load(open(HR + '/lead_try/TR251_f.json')); c4 = json.load(open(HR + '/second/mendcheck/results/cmp4.json'))
    k197 = c4['BD197 out [3160, 5880, 3520, 5940]']; k251 = c4['TR251 out [1630, 6030, 2040, 6135]']
    yard = [c4[k] for k in c4 if ' before ' in k and any(k.startswith(c + ' before ' + str(mbox(c))) for c in MENDED)]
    assert len(yard) == 3 and t197['before']['whole_over_12'] == 0 and t251['before']['whole_over_12'] == 0
    # 'a quarter to a third as many pale dots, a fifth to a third as many black pixels, per 100 px of outline in the box' must be true of both places against all three mended boxes
    yp = sorted(y['over_30_per_100_line_px'] for y in yard); yb = sorted(y['black_per_100_line_px'] for y in yard)
    for k in (k197, k251):
        assert all(0.24 <= k['over_30_per_100_line_px'] / y <= 0.36 for y in yp), 'pale dots: not a quarter to a third'
        assert all(0.19 <= k['black_per_100_line_px'] / y <= 0.34 for y in yb), 'black pixels: not a fifth to a third'
    KY = dict(k_pale='%.2f and %.2f' % (k197['over_30_per_100_line_px'], k251['over_30_per_100_line_px']), y_pale='%.2f to %.2f' % (yp[0], yp[-1]),
              k_black='%.2f and %.2f' % (k197['black_per_100_line_px'], k251['black_per_100_line_px']), y_black='%.2f to %.2f' % (yb[0], yb[-1]))
    def kn(k): return '%d pale dots over 30 and %d black pixels, lock largest there %.2f' % (k['ground_side_over_30'], k['black_px_the_plain_has_not_near_the_line'], k['lock_largest'])
    def kt(t): return 'largest %.2f to %.2f, %d px over 12' % (t['before']['whole_largest'], t['held']['whole_largest'], t['held']['whole_over_12'])
    hl = json.load(open(HR + '/lead_try/hard_low.json'))      # full cover straight against none, by band of rows, on the approved cut-outs
    six = extra['low_places']; assert set(hl) == set(ix['weapons']) and not set(six) - set(hl)
    def nl(c): return (hl[c]['very_top'][0] + hl[c]['very_rest'][0]) / (hl[c]['very_top'][1] + hl[c]['very_rest'][1])
    s6 = sorted(hl[c]['very_low'][2] for c in six); so = sorted(hl[c]['very_low'][2] for c in hl if c not in six)
    assert s6[0] > so[-1] and max(nl(c) for c in hl) < 0.0025, 'the lower ends of the six are not the hardest: the sentence is not true'
    # the checker's count of teeth at such steps (mendcheck/results/hardlow.json and his message): black px on or beside a full-to-none px, of all black px in the place; share of the place's outline px on or beside one
    ck = json.load(open(HR + '/second/mendcheck/results/hardlow.json'))
    for c in hl: assert ck[c]['low']['full_to_none'] == hl[c]['very_low'][0] and ck[c]['low']['outline_px'] == hl[c]['very_low'][1], c + ': the checker and the lead count differently'
    CK_TEETH = []
    for c in ('BD77', 'TR94', 'BD197', 'TR251'):
        q = ck[c]['place']; bp = q['black_px']; sh = 100 * q['outline_px_on_or_beside_a_full_to_none_px'] / q['outline_px_in_the_place']
        assert 2.0 <= (100 * bp['on_or_beside_one'] / bp['px']) / sh <= 3.6, c + ': not two to three times'
        assert q['full_to_none_px_with_a_black_px_on_them'] * 2 < q['full_to_none_in_the_place'], c + ': most such steps carry a tooth'
        assert 0.25 <= 1 - bp['on_or_beside_one'] / bp['px'] <= 0.60, c + ': not a third to a half of the teeth away from a step'
        CK_TEETH.append((c, bp['on_or_beside_one'], bp['px'], round(sh)))
    b218 = ck['SW218']['band_of_171_rows_with_the_highest_share']; assert b218['rows'] == [3306, 3476] and b218['rows'][1] > ck['SW218']['weapon_rows'][1] - 171
    SW218_BAND = '%.1f' % b218['percent']
    bb = ck['BD195A']['band_of_171_rows_with_the_highest_share']; assert bb['percent'] == 11.4 and bb['full_to_none'] == 39 and bb['outline_px'] == 342
    assert max(hl['TR157']['very_low'][2], hl['TR284']['very_low'][2]) == s6[-1] and min(hl['TR157']['very_low'][2], hl['TR284']['very_low'][2]) == s6[-2], 'the faint ones do not have the highest shares'
    why_low = extra['why_low'] % dict(lo='%.1f' % (100 * s6[0]), hi='%.1f' % (100 * s6[-1]), six=', '.join(six), other='%.1f' % (100 * so[-1]), elsewhere='%.2f' % (100 * max(nl(c) for c in hl)), sw127='%.1f' % (100 * hl['SW127']['very_low'][2]),
        top127='%d of %d, %.1f %%' % (hl['SW127']['very_top'][0], hl['SW127']['very_top'][1], 100 * hl['SW127']['very_top'][2]), bd201='%d of %d' % (hl['BD201']['very_low'][0], hl['BD201']['very_low'][1]),
        teeth=', '.join('%s %d of %d' % (c, a, b) for c, a, b, sh in CK_TEETH), share=', '.join(str(sh) for c, a, b, sh in CK_TEETH), sw218=SW218_BAND)
    A('**Other places of the kind, counted and not mended (MEASURED).** %s\n' % (extra['other_places'] % dict(
        bd197_box='3160,5880-3520,5940', bd197_n=kn(k197), tr251_box='1630,6030-2040,6135', tr251_n=kn(k251), bd197_try=kt(t197), tr251_try=kt(t251), why_low=why_low, **KY)))
cnt = {}
for c, v in looks.items(): cnt[v] = cnt.get(v, 0) + 1
lead_in = 'A second worker, who did not make the file, looked at each high-resolution front at 100 %% beside the approved picture and at its masks. Verdicts (first line of each `second look.md`): %s.' % '; '.join(
    '%d %s' % (n, v) for v, n in sorted(cnt.items(), key=lambda t: -t[1]))
assert cms['BD191']['holes']['slits_after'] == 0, 'BD191: a slit is left in the closed mask, the words say none'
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
    mmw = json.load(open(HR + '/mask_mend_written.json'))
    b_cm = {v: json.load(open(f'{HR}/BD195{v}/out/measures.json'))['closed_mask'] for v in 'AB'}
    for v in 'AB':
        assert why['BD195' + v]['on_outline_px'] == 0 and b_cm[v]['made_by'] == 'closed_from_plain' and b_cm[v]['px_lower_than_plain'] == 0 and b_cm[v]['real_openings_rule_holds'] is True
        assert mmw['BD195' + v]['changed_outside_boxes_px'] == 0 and mmw['BD195' + v]['boxes'] == mmw['BD195A']['boxes'] and mmw['BD195' + v]['changed_px'] == mmw['BD195A']['changed_px']
    assert b_cm['A']['sha256'] == b_cm['B']['sha256'] and mmw['BD195A']['sha256'] == mmw['BD195B']['sha256']
    A('- **Both versions fail "largest"** (A %d px, B %d px, largest %.1f; the best any picture built this way could reach there is %.1f), none of those pixels at the cut-out line: %s' % (
        why['BD195A']['failing_px'], why['BD195B']['failing_px'], max(why['BD195A']['largest_now'], why['BD195B']['largest_now']), why['BD195A']['largest_best_possible_as_built'], extra['bd195_lock']))
    A('- **Its masks** are the same for both versions, byte for byte (the shaft marks lie inside the outline). One strip in the plain mask, made by the high-resolution step, was mended: box %s, %d px changed (%d raised, %d lowered), nothing outside the box, the pictures not touched. '
      'The mask closed for tracing is made by the same rule as the 17: %s px raised, none lowered, all %d real openings still one hole each; slits over 200 px shut or nearly: %s.' % (
        hb(mmw['BD195A']['boxes'][0]), mmw['BD195A']['changed_px'], mmw['BD195A']['raised_px'], mmw['BD195A']['lowered_px'], format(b_cm['A']['px_raised'], ','), b_cm['A']['holes']['real_openings_after'],
        '; '.join('box %s, %d px, %d left' % (hb(t['box']), t['px_before'], t['px_left']) for t in b_cm['A']['holes']['slits_over_200_list']) or 'none'))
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
