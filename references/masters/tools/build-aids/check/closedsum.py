"""bardic_worker. Table from res_closedtest.json (made by closedtest.py). Prints; writes nothing."""
import json, sys
R = json.load(open('/home/user/workspace/mw/build_aids/check/res_closedtest.json'))
print('sha of closed.py used:', sorted(set(r['closed_py_sha256'] for r in R.values())), 'same at end:', all(r['closed_py_same_at_end'] for r in R.values()))
print('plain masks with the same bytes:', [(a, b) for a in R for b in R if a < b and R[a]['plain_mask_sha256'] == R[b]['plain_mask_sha256']])
print('code | lower | differ | not 255 | were>=128 | plain max | on exact ground | regions | largest px box | 3x3 | px all-4-nb | far from mask(no 8 nb)')
for c, r in R.items():
    t2, t4 = r['t2'], r['t4']; L = t4['largest'][0] if t4['largest'] else {}
    print(c, '|', r['t1_px_closed_lower_than_plain'], '|', t2['px_that_differ'], '|', t2['px_not_255_in_closed'], '|', t2['px_that_were_128_or_more_in_plain'], '|', t2['plain_highest_there'], '|',
          t2['on_exact_ground_colour_in_picture'], '(plain 0: %d)' % t2['plain_was_0'], '|', t4['regions'], '|', L.get('px'), L.get('box'), '|', t4['squares_3x3_all_raised'], '|', t4['px_with_all_4_neighbours_raised'], '|', t4['raised_px_with_no_mask_px_among_its_8_neighbours'])
print()
print('code | holes before>after | real openings (over 200) | not one hole after | lost deep px | lost rim: n, px before>after, worst | left alone by the function | slits | slits shut | slits>200 | of them shut/<=200 | new holes n, px, largest, deeper than 2')
for c, r in R.items():
    t = r['t3']; lr = t['real_that_lost_rim']; w = lr[0] if lr else None
    print(c, '|', t['holes_before'], '>', t['holes_after'], '|', t['real_openings'], '(%d)' % t['real_openings_over_200'], '|', len(t['real_not_one_hole_after']), '|', len(t['real_that_lost_a_deep_px']), '|', len(lr),
          t['real_px_before'], '>', t['real_px_after'], ('worst %d>%d' % (w['px_before'], w['px_after'])) if w else '', '|', len(r['its_left_alone_list'] or []), '|', t['slits'], '|', t['slits_shut'], '|', len(t['slits_over_200']), '|', len(t['slits_over_200_shut_or_200_or_under']),
          '|', t['new_holes_from_open_ground'], t['new_holes_px'], (t['new_holes_largest'][0]['px'] if t['new_holes_largest'] else 0), t['new_holes_deeper_than_2'], '| real fell <=200:', len(t['real_fell_from_over_200_to_200_or_under']))
print()
print('slits over 200 px, every one:')
for c, r in R.items():
    for e in r['t3']['slits_over_200']: print(' ', c, e)
    if not r['slits_over_200_list_same_as_its']: print('  ', c, 'LIST DIFFERS FROM ITS:', r['its_slits_over_200_list'])
print('real openings that lost rim, per weapon the three that lost most:')
for c, r in R.items():
    for e in r['t3']['real_that_lost_rim'][:3]: print(' ', c, e['box'], e['px_before'], '>', e['px_after'], 'deepest', e['deepest_px_from_mask'], 'deep px', e['px_deeper_than_2'])
print('smallest real opening per weapon:')
for c, r in R.items():
    e = r['t3']['real_smallest']
    if e: print(' ', c, e['box'], e['px_before'], '>', e['px_after'], 'deepest', e['deepest_px_from_mask'])
print('left alone by the function:')
for c, r in R.items():
    for e in r['its_left_alone_list'] or []: print(' ', c, e)
print()
print('code | pieces before>after | over 200 before | joined: <=6 px, 7-200, over 200 | largest joined | groups | bridges, bridge px on exact ground')
for c, r in R.items():
    q = r['t5']
    print(c, '|', q['pieces_before'], '>', q['pieces_after'], '|', q['pieces_over_200_before'], '|', q['joined_pieces_6_px_or_under'], q['joined_pieces_7_to_200'], q['joined_pieces_over_200'], '|', q['largest_joined_piece_px'], '|', q['groups_that_join'], '|', q['bridges_n'], q['bridge_px_on_exact_ground'])
print('joined pieces over 200 px, and the three largest joined anywhere:')
allj = []
for c, r in R.items():
    for b in r['t5']['bridges']:
        allj.append((b['second_piece_px'], c, b))
seen = set()
for n, c, b in sorted(allj, key=lambda x: -x[0]):
    k = (c, tuple(b['second_piece_box']))
    if k in seen: continue
    seen.add(k)
    if n > 200 or len(seen) <= 6: print(' ', c, 'piece', n, 'px box', b['second_piece_box'], 'joined by region', b['region_px'], 'px box', b['region_box'], 'on exact ground', b['on_exact_ground_px'], 'pieces', b['pieces_px'][:4])
print()
print('facts that differ from mine:')
for c, r in R.items():
    d = [e for e in r['facts_beside_mine'] if not e['same']]
    print(' ', c, d if d else 'none', '| slit list same:', r['slits_over_200_list_same_as_its'], '| input untouched:', r['input_left_untouched'], '| its rule flag:', r['its_facts'].get('real_openings_rule_holds'))
