"""bardic_worker. Writes report_closed.md from res_closedtest.json and res_closedwide.json, and prints the short table. The by-eye part and the
findings are in report_closed_tail.md (written by hand) and are appended."""
import json, subprocess, os
ME = '/home/user/workspace/mw/build_aids/check/'
R = json.load(open(ME + 'res_closedtest.json')); W = json.load(open(ME + 'res_closedwide.json'))
now = subprocess.check_output('TZ=America/Boise date "+%-I:%M %p, %b %-d %Y"', shell=True).decode().strip()
L = []; A = L.append
shas = sorted(set(r['closed_py_sha256'] for r in R.values()))
A('# Test of closed_from_plain on the 19 plain hi-res outline masks'); A('')
A('bardic_worker, %s Mountain Time. Read only; everything here is in mw/build_aids/check/.' % now); A('')
A('File tested: mw/hires/tools/closed.py, sha256 %s (MEASURED; same at the end of the run: %s). Called as closed_from_plain(plain, ground=picture is exactly 110,110,112), nothing else given.' % (' and '.join(shas), all(r['closed_py_same_at_end'] for r in R.values())))
A('My code: closedtest.py (PIL to read, scipy.ndimage to label, to measure distance and to make my own 3x3 closing; holes = ground groups joined by sides that do not touch the frame; pieces = groups at half cover joined by sides or corners; depth = distance centre to centre to the nearest pixel at 128 or more), closedwide.py, closedsum.py, closedlook.py, closedreport.py. Results res_closedtest.json, res_closedwide.json. Looks look4_*.png (400 %, picture left, plain mask right with the raised pixels red).')
A('All numbers MEASURED by my code unless marked. BD195A and BD195B have the same plain mask byte for byte (same sha256), so their rows are equal. The run on the 2:52 AM file is kept as report_closed_0252.md, res_closedtest_0252.json, res_closedwide_0252.json; the run on the 3:02 AM file (sha 26971c02..., first form of the bridge rule) as res_closedtest_0302.json and log5_closedtest_0302.txt.'); A('')
A('## Tests 1, 2, 4'); A('')
A('| weapon | px closed lower | px that differ | not 255 in closed | were 128+ in plain | highest plain value raised | raised on exact ground colour | regions | largest region px, box x0 y0 x1 y1 | 3x3 blocks all raised | raised px with no mask px among 8 neighbours | px where the raised run is over 2 px in every direction | widest there |')
A('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for c, r in R.items():
    t2, t4, w = r['t2'], r['t4'], W[c]; g = t4['largest'][0]
    A('| %s | %d | %d | %d | %d | %d | %d | %d | %d, %s | %d | %d | %d | %s |' % (c, r['t1_px_closed_lower_than_plain'], t2['px_that_differ'], t2['px_not_255_in_closed'], t2['px_that_were_128_or_more_in_plain'], t2['plain_highest_there'], t2['on_exact_ground_colour_in_picture'], t4['regions'], g['px'], ' '.join(map(str, g['box'])), t4['squares_3x3_all_raised'], t4['raised_px_with_no_mask_px_among_its_8_neighbours'], w['px_wider_than_2'], w['widest']))
A(''); A('Width: "widest there" is the least of the raised run through the pixel along its row, its column and its two diagonals (x 1.414).'); A('')
A('## Test 3: holes'); A('')
A('| weapon | holes before | after | real openings (deepest over 2.0 px) | not one hole after | lost a pixel deeper than 2.0 | lost rim | their px before | after | slits | slits shut | slits over 200 px | of them shut or 200 or under | new holes from open ground | their px | largest | deeper than 2.0 |')
A('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for c, r in R.items():
    t = r['t3']
    A('| %s | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d |' % (c, t['holes_before'], t['holes_after'], t['real_openings'], len(t['real_not_one_hole_after']), len(t['real_that_lost_a_deep_px']), len(t['real_that_lost_rim']), t['real_px_before'], t['real_px_after'], t['slits'], t['slits_shut'], len(t['slits_over_200']), len(t['slits_over_200_shut_or_200_or_under']), t['new_holes_from_open_ground'], t['new_holes_px'], t['new_holes_largest'][0]['px'] if t['new_holes_largest'] else 0, t['new_holes_deeper_than_2']))
A(''); A('## The bridge test: what the closing would raise and what was put back'); A('')
A('"My closing" is my own 3x3 closing of the plain mask at half cover (outside the frame counts as ground). Put back = my closing would raise the pixel, the function did not.'); A('')
A('| weapon | my closing would raise | raised by the function but not in my closing | px put back | in how many clumps | largest clump | put back in open ground | put back in slits | put back in real openings | real openings with px put back | each of them one hole after | each would be more than one hole without the put-back | same list as the function\'s |')
A('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
tot = 0
for c, r in R.items():
    t6 = r['t6']; t = r['t3']; rp = t['real_with_px_put_back']
    if c != 'BD195B': tot += t6['px_put_back']
    A('| %s | %d | %d | %d | %d | %d | %d | %d | %d | %d | %s | %s | %s |' % (c, t6['my_closing_would_raise'], t6['raised_but_not_in_my_closing'], t6['px_put_back'], t6['put_back_clumps'], t6['largest_put_back_clump'], t6['put_back_in_open_ground'], t['slits_px_put_back'], sum(e['px_put_back'] for e in rp), len(rp), all(e['holes_after'] == 1 for e in rp), all(e.get('holes_if_not_put_back', 0) > 1 for e in rp), r['put_back_list_same_as_its']))
A(''); A('Px put back, sum over the weapons (BD195B left out, it has none of its own): %d, against 13,847 on the 2:52 AM file.' % tot); A('')
A('Real openings with pixels put back, every one (box, px before > after, px put back, holes it would be without the put-back):'); A('')
for c, r in R.items():
    for e in r['t3']['real_with_px_put_back']: A('- %s %s: %d > %d, put back %d, would be %s' % (c, e['box'], e['px_before'], e['px_after'], e['px_put_back'], e.get('holes_if_not_put_back')))
A(''); A('Put-back groups one by one (groups joined by sides; test: were this group alone raised, would its opening be in more than one piece):'); A('')
A('| weapon | groups by sides | largest | groups that would part nothing |'); A('|---|---|---|---|')
for c, r in R.items():
    t6 = r['t6']; A('| %s | %d | %d | %d |' % (c, t6['put_back_groups_by_sides'], t6['largest_put_back_group_by_sides'], len(r['t3']['put_back_groups_that_part_nothing'])))
A('')
for c, r in R.items():
    for e in r['t3']['put_back_groups_that_part_nothing']: A('- parts nothing by itself: %s group box %s, %d px, in the opening %s' % (c, e['group_box'], e['px'], e['opening_box']))
A(''); A('### Thin real openings (deepest point over 2.0 but not over 3.0 px), every one'); A('')
for c, r in R.items():
    for e in r['t3']['thin_real']: A('- %s %s: %d > %d px, deepest %.2f, %d hole after' % (c, e['box'], e['px_before'], e['px_after'], e['deepest_px_from_mask'], e['holes_after']))
A(''); A('### Slits over 200 px (3b), every one'); A('')
for c, r in R.items():
    for e in r['t3']['slits_over_200']: A('- %s box %s: %d px before, %d left in %d piece(s), largest %d, deepest point %.2f px. Same in the function\'s list: %s' % (c, e['box'], e['px_before'], e['px_after'], e['holes_after'], e['largest_after'], e['deepest_px_from_mask'], r['slits_over_200_list_same_as_its']))
A(''); A('### Real openings that lost rim, every one (box, px before > after, deepest point)'); A('')
for c, r in R.items():
    for e in r['t3']['real_that_lost_rim']: A('- %s %s: %d > %d, deepest %.2f' % (c, e['box'], e['px_before'], e['px_after'], e['deepest_px_from_mask']))
A(''); A('### New holes deeper than 2.0 px, made of ground that was open before'); A('')
for c, r in R.items():
    for e in r['t3']['new_holes_deeper_than_2_list']:
        if e['deepest_px_from_closed_mask'] > 2.0: A('- %s %s: %d px, deepest %.2f' % (c, e['box'], e['px'], e['deepest_px_from_closed_mask']))
A(''); A('## Test 5: pieces'); A('')
A('| weapon | pieces before | after | over 200 px before | joined: 6 px or under | 7 to 200 px | over 200 px | largest joined px | bridge px on exact ground colour | largest clump of raised px on exact ground |')
A('|---|---|---|---|---|---|---|---|---|---|')
for c, r in R.items():
    q = r['t5']; w = W[c]
    A('| %s | %d | %d | %d | %d | %d | %d | %d | %d | %d |' % (c, q['pieces_before'], q['pieces_after'], q['pieces_over_200_before'], q['joined_pieces_6_px_or_under'], q['joined_pieces_7_to_200'], q['joined_pieces_over_200'], q['largest_joined_piece_px'], q['bridge_px_on_exact_ground'], w['ground_clumps'][0]['px'] if w['ground_clumps'] else 0))
A(''); A('Joined pieces over 200 px:'); A('')
seen = set()
for c, r in R.items():
    for b in r['t5']['bridges']:
        k = (c, tuple(b['second_piece_box']))
        if b['second_piece_px'] > 200 and k not in seen: seen.add(k); A('- %s: piece of %d px, box %s' % (c, b['second_piece_px'], b['second_piece_box']))
A(''); A('## The function\'s own facts beside my counts'); A('')
d = [(c, e['what'], e['its'], e['mine']) for c, r in R.items() for e in r['facts_beside_mine'] if not e['same']]
A('Compared per weapon: %s. Differences: %d%s. Slit lists equal in all 19: %s. Put-back lists equal in all 19: %s.' % (', '.join(e['what'] for e in R['BD140']['facts_beside_mine']), len(d), (' ' + str(d)) if d else '', all(r['slits_over_200_list_same_as_its'] for r in R.values()), all(r['put_back_list_same_as_its'] for r in R.values())))
A(''); A('### Do the facts carry 1a (clumps) and 1c (new holes)'); A('')
A('| weapon | its raised_px_in_clumps_wider_than_2 | mine | its raised_clump_widest_px | mine | its new_from_bays_whose_mouth_was_shut | mine | its new_deeper_than_2_list (box, px, deepest) | same as mine | its thin_holes_kept_by_the_rule, n | mine |')
A('|---|---|---|---|---|---|---|---|---|---|---|'); cd = 0
for c, r in R.items():
    f = r['its_facts']; fh = f.get('holes', {}); w = W[c]; t = r['t3']
    il = sorted((tuple(e['box']), e['px'], e['deepest_px']) for e in fh.get('new_deeper_than_2_list', [])); ml = sorted((tuple(e['box']), e['px'], e['deepest_px_from_closed_mask']) for e in t['new_holes_deeper_than_2_list'])
    same = f.get('raised_px_in_clumps_wider_than_2') == w['px_wider_than_2'] and f.get('raised_clump_widest_px') == (w['widest'] if w['px_wider_than_2'] or w['widest'] else 0.0) and il == ml and 'new_deeper_than_2_list' in fh
    cd += not same
    A('| %s | %s | %d | %s | %s | %s | %d | %s | %s | %s | %d |' % (c, f.get('raised_px_in_clumps_wider_than_2'), w['px_wider_than_2'], f.get('raised_clump_widest_px'), w['widest'], fh.get('new_from_bays_whose_mouth_was_shut'), t['new_holes_from_open_ground'],
      '; '.join('%s %d px %.2f' % (' '.join(map(str, b_)), n_, d_) for b_, n_, d_ in il) if il else ('none' if 'new_deeper_than_2_list' in fh else 'KEY MISSING'), il == ml, len(fh['thin_holes_kept_by_the_rule']) if 'thin_holes_kept_by_the_rule' in fh else 'KEY MISSING', len(t['thin_real'])))
A(''); A('Weapons where a clump fact or the list of new holes deeper than 2.0 differs from mine: %d.' % cd)
tail = ME + 'report_closed_tail.md'
if os.path.exists(tail): L.append(''); L.append(open(tail).read().rstrip())
open(ME + 'report_closed.md', 'w').write('\n'.join(L) + '\n'); print(len(L), 'lines', now, 'put back total', tot)
