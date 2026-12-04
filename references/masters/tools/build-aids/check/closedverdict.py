"""bardic_worker. The sums for the short verdict, from res_closedtest.json and res_closedwide.json. Prints; writes nothing."""
import json
ME = '/home/user/workspace/mw/build_aids/check/'
R = json.load(open(ME + 'res_closedtest.json')); W = json.load(open(ME + 'res_closedwide.json'))
own = [c for c in R if c != 'BD195B']
print('sha', sorted(set(r['closed_py_sha256'] for r in R.values())), 'same at end all', all(r['closed_py_same_at_end'] for r in R.values()), 'input untouched all', all(r['input_left_untouched'] for r in R.values()))
print('lower sum', sum(r['t1_px_closed_lower_than_plain'] for r in R.values()), '| not255', sum(r['t2']['px_not_255_in_closed'] for r in R.values()), '| were>=128', sum(r['t2']['px_that_were_128_or_more_in_plain'] for r in R.values()), '| highest plain raised', max(r['t2']['plain_highest_there'] for r in R.values()))
print('3x3 blocks', sum(r['t4']['squares_3x3_all_raised'] for r in R.values()), '| no 8 nb', sum(r['t4']['raised_px_with_no_mask_px_among_its_8_neighbours'] for r in R.values()))
print('real openings all 19', sum(r['t3']['real_openings'] for r in R.values()), 'own 18', sum(R[c]['t3']['real_openings'] for c in own), '| not one hole', sum(len(r['t3']['real_not_one_hole_after']) for r in R.values()), '| lost deep', sum(len(r['t3']['real_that_lost_a_deep_px']) for r in R.values()),
      '| lost rim', sum(len(r['t3']['real_that_lost_rim']) for r in R.values()), '| real fell <=200', [(c, e['box'], e['px_before'], e['px_after']) for c, r in R.items() for e in r['t3']['real_fell_from_over_200_to_200_or_under']])
print('t6: raised not in my closing', sum(r['t6']['raised_but_not_in_my_closing'] for r in R.values()), '| put back in open ground', sum(r['t6']['put_back_in_open_ground'] for r in R.values()), '| in slits', sum(r['t3']['slits_px_put_back'] for r in R.values()))
print('put back per weapon (px, groups by sides, largest, real openings with put back, groups that part nothing):')
for c in own:
    t6 = R[c]['t6']; t = R[c]['t3']
    if t6['px_put_back']: print('  ', c, t6['px_put_back'], t6['put_back_groups_by_sides'], t6['largest_put_back_group_by_sides'], len(t['real_with_px_put_back']), len(t['put_back_groups_that_part_nothing']), '| would be holes:', [e.get('holes_if_not_put_back') for e in t['real_with_px_put_back']])
print('put back sum', sum(R[c]['t6']['px_put_back'] for c in own), 'groups', sum(R[c]['t6']['put_back_groups_by_sides'] for c in own), 'openings', sum(len(R[c]['t3']['real_with_px_put_back']) for c in own), 'part nothing', sum(len(R[c]['t3']['put_back_groups_that_part_nothing']) for c in own))
print('every opening with put back would be >1 hole without it:', all(e.get('holes_if_not_put_back', 0) > 1 for r in R.values() for e in r['t3']['real_with_px_put_back']), '| put-back list same as its, all:', all(r['put_back_list_same_as_its'] for r in R.values()))
print('slits over 200:', [(c, e['box'], e['px_before'], e['px_after'], e['holes_after'], e['deepest_px_from_mask']) for c in own for e in R[c]['t3']['slits_over_200']], 'list same all', all(r['slits_over_200_list_same_as_its'] for r in R.values()))
print('thin real:', [(c, e['box'], e['px_before'], e['px_after'], e['deepest_px_from_mask']) for c in own for e in R[c]['t3']['thin_real']])
print('new holes all 19', sum(r['t3']['new_holes_from_open_ground'] for r in R.values()), 'own', sum(R[c]['t3']['new_holes_from_open_ground'] for c in own), 'largest', max(r['t3']['new_holes_largest'][0]['px'] for r in R.values() if r['t3']['new_holes_largest']), '| deeper than 2:', [(c, e['box'], e['px'], e['deepest_px_from_closed_mask']) for c in own for e in R[c]['t3']['new_holes_deeper_than_2_list']])
print('clumps: code, its px, mine, its widest, mine, where')
for c in R:
    f = R[c]['its_facts']; w = W[c]; print('  ', c, f.get('raised_px_in_clumps_wider_than_2'), w['px_wider_than_2'], f.get('raised_clump_widest_px'), w['widest'], w['where_widest'], '| exact ground its', f.get('raised_px_on_exact_ground'), 'mine', w['raised_on_exact_ground'], 'largest clump', w['ground_clumps'][0]['px'] if w['ground_clumps'] else 0, '| 3x3 windows with 9/8/7:', w['windows_3x3_with_9'], w['with_8'], w['with_7'])
print('raised per weapon:', {c: R[c]['t4']['px_raised'] for c in R}, 'largest region', max((R[c]['t4']['largest'][0]['px'], c, R[c]['t4']['largest'][0]['box']) for c in R))
print('pieces: joined over 200:', sorted(set((c, b['second_piece_px'], tuple(b['second_piece_box'])) for c in own for b in R[c]['t5']['bridges'] if b['second_piece_px'] > 200), key=lambda x: -x[1]))
d = [(c, e['what'], e['its'], e['mine']) for c, r in R.items() for e in r['facts_beside_mine'] if not e['same']]
print('facts compared:', len(R['BD140']['facts_beside_mine']), 'per weapon; differences:', len(d), d[:12])
print('facts keys:', R['BD140']['facts_keys']); print('holes keys:', R['BD140']['facts_holes_keys'])
