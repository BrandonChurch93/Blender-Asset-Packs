"""the per-weapon tables from the facts.json files of the dry run:  python3 table.py [gap] [guard]  -> table_gap<N>_<guard>.md (full) and short_gap<N>_<guard>.md (the lead's one line each)"""
import json, glob, sys
gap = int(sys.argv[1]) if len(sys.argv) > 1 else 2; guard = sys.argv[2] if len(sys.argv) > 2 else 'cuts'; sub = '' if (gap, guard) == (2, 'cuts') else 'gap%d_value255_%s/' % (gap, guard)
codes = sorted(p.split('/')[0] for p in glob.glob('*/' + sub + 'facts.json')); F = {c: json.load(open(c + '/' + sub + 'facts.json')) for c in codes}
n = lambda v: format(v, ',')
head = '# Closed mask, dry run, gap %d px, raised to 255, guard "%s". Counted on the PNG read back from disk (3600x6400; BD201 6400x3600).' % (gap, guard)
S = [head, '', '| Weapon | Px raised | Real openings before > after | Needed a bridge put back: openings, bridges, px | Slits over 200 px, each before > after | New holes: count, px in sum, largest (deeper than 2.0: px each) | Pieces before > after (6 px or under after; under 200 px after) | Raised px in clumps wider than 2 px (widest) | Raised px on exact ground |', '|---|---|---|---|---|---|---|---|---|']
L = [head, '', '| Weapon | Plain mask file time (UTC) | Px raised | Places | Lower than plain | Farthest raised px from plain half cover | Real openings before > after | Their px before > after (rim only) | Guarded: openings, bridges, px put back, largest bridge | Deep px raised | Rule holds | Slits before > after | Slits shut / in part / not touched | Small slits (200 px or under) shut: count, px | Pinholes 6 px or under before > after | New holes: count, px in sum, largest, deeper than 2.0 | Pieces before > after (joined) | Pieces after: 6 px or under, under 200 px | Clumps wider than 2: px, widest | Raised px on exact ground | Raised px where plain was 0 |', '|' + '---|' * 21]
T = dict(slits=[], guarded=[], five=[], thin=[], new=[]); tot = [0, 0]
for c in codes:
    f = F[c]; h = f['holes']; q = f['pieces']; assert f['counted_on_the_file_read_back'] and f['real_openings_rule_holds'] and f['px_lower_than_plain'] == 0 and h['real_openings_deep_px_raised'] == 0
    sl = '; '.join('%d > %d' % (s['px_before'], s['px_left']) for s in h['slits_over_200_list']) or 'none'
    nd = ', '.join(str(s['px']) for s in h['new_deeper_than_2_list']) or 'none'
    S.append('| %s | %s | %d > %d | %d, %s, %d | %s | %d, %s, %d (%s) | %d > %d (%d; %d) | %d (%.2f) | %s |' % (c, n(f['px_raised']), h['real_openings_before'], h['real_openings_after'], f['real_openings_guarded'], f['bridges_put_back'], f['bridges_put_back_px'], sl,
             h['new_from_bays_whose_mouth_was_shut'], n(h['new_px_in_sum']), h['new_largest_px'], nd, q['before'], q['after'], q['specks_6_or_under_after'], q['under_200_px_after'], f['raised_px_in_clumps_wider_than_2'], f['raised_clump_widest_px'], f['raised_px_on_exact_ground']))
    L.append('| %s | %s | %s | %s | %d | %.2f | %d > %d | %s > %s | %d, %s, %d, %d | %d | %s | %d > %d | %d / %d / %d | %d, %s | %d > %d | %d, %s, %d, %d | %d > %d (%d) | %d, %d | %d, %.2f | %s | %s |' % (
        c, f['plain_mask_file_time'][5:16], n(f['px_raised']), n(f['places_raised']), f['px_lower_than_plain'], f['farthest_raised_from_plain_half_cover_px'],
        h['real_openings_before'], h['real_openings_after'], n(h['real_openings_px_before']), n(h['real_openings_px_after']),
        f['real_openings_guarded'], f['bridges_put_back'], f['bridges_put_back_px'], f['largest_bridge_put_back_px'], h['real_openings_deep_px_raised'], 'yes',
        h['slits_before'], h['slits_after'], h['slits_shut'], h['slits_shut_in_part'], h['slits_not_touched'], h['small_slits_shut'], n(h['small_slits_shut_px']), h['pinholes_6_or_under_before'], h['pinholes_6_or_under_after'],
        h['new_from_bays_whose_mouth_was_shut'], n(h['new_px_in_sum']), h['new_largest_px'], h['new_deeper_than_2'], q['before'], q['after'], q['joined'], q['specks_6_or_under_after'], q['under_200_px_after'],
        f['raised_px_in_clumps_wider_than_2'], f['raised_clump_widest_px'], f['raised_px_on_exact_ground'], n(f['raised_px_where_plain_was_0'])))
    tot[0] += f['px_raised']; tot[1] += len(h['slits_over_200_list'])
    for s in h['slits_over_200_list']: T['slits'].append('- %s: box %d,%d-%d,%d; %d px before, %d px left; deepest point %.2f px; %s' % (c, *s['box'], s['px_before'], s['px_left'], s['deepest_px'], s['state']))
    for s in f['real_openings_guarded_list']: T['guarded'].append('- %s: box %d,%d-%d,%d; %d px; deepest point %.2f px; the plain closing would have left it as %d holes; %d px put back' % (c, *s['box'], s['px'], s['deepest_px'], s['holes_it_would_have_become'], s['px_put_back']))
    for s in h['thin_holes_kept_by_the_rule']: T['thin'].append('- %s: box %d,%d-%d,%d; %d px before, %d px after; deepest point %.2f px; %d hole after' % (c, *s['box'], s['px_before'], s['px_after'], s['deepest_px'], s['holes_after']))
    for s in h['new_deeper_than_2_list']: T['new'].append('- %s: box %d,%d-%d,%d; %d px; deepest point %.2f px' % (c, *s['box'], s['px'], s['deepest_px']))
    T['five'].append('- %s: ' % c + '; '.join('box %d,%d-%d,%d %d px' % (*p['box'], p['px']) for p in f['largest_places']))
X = ['', '## Slits over 200 px (every one, with what the closing did to it): %d' % tot[1], ''] + (T['slits'] or ['- none'])
X += ['', '## Thin holes kept by the rule (real openings whose deepest point is over 2.0 but not over 3.0 px)', ''] + (T['thin'] or ['- none'])
X += ['', '## New holes deeper than 2.0 px (open ground before; a bay whose mouth of up to %d px was shut)' % gap, ''] + (T['new'] or ['- none'])
X += ['', '## Real openings that needed a bridge put back (the plain closing would have left them as more than one hole)', ''] + (T['guarded'] or ['- none'])
open('short_gap%d_%s.md' % (gap, guard), 'w').write('\n'.join(S + X) + '\n')
open('table_gap%d_%s.md' % (gap, guard), 'w').write('\n'.join(L + X + ['', '## The five largest places of raised pixels (box, px)', ''] + T['five']) + '\n'); print('\n'.join(S + X))
