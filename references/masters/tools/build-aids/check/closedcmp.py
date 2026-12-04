"""bardic_worker. What differs between two runs of closedtest.py (old json, new json). Prints; writes nothing."""
import json, sys
A = json.load(open(sys.argv[1])); B = json.load(open(sys.argv[2]))
def j200(r): return sorted(set((b['second_piece_px'], tuple(b['second_piece_box'])) for b in r['t5']['bridges'] if b['second_piece_px'] > 200))
def s200(r): return sorted((tuple(e['box']), e['px_before'], e['px_after']) for e in r['t3']['slits_over_200'])
def deepnew(r): return sorted((tuple(e['box']), e['px']) for e in r['t3'].get('new_holes_deeper_than_2_list', r['t3']['new_holes_largest']) if e['deepest_px_from_closed_mask'] > 2.0)
for c in B:
    a, b = A[c], B[c]; d = []
    if a['plain_mask_sha256'] != b['plain_mask_sha256']: d.append('plain mask is another file')
    for name, f in (('joined over 200', j200), ('slits over 200', s200), ('new holes deeper than 2', deepnew)):
        if f(a) != f(b): d.append('%s: was %s now %s' % (name, f(a), f(b)))
    for k in ('pieces_before', 'pieces_after', 'joined_pieces_over_200', 'largest_joined_piece_px'):
        if a['t5'][k] != b['t5'][k]: d.append('%s %s > %s' % (k, a['t5'][k], b['t5'][k]))
    for k in ('holes_before', 'holes_after', 'real_openings', 'new_holes_from_open_ground', 'slits', 'slits_shut'):
        if a['t3'][k] != b['t3'][k]: d.append('%s %s > %s' % (k, a['t3'][k], b['t3'][k]))
    d.append('raised %d > %d' % (a['t4']['px_raised'], b['t4']['px_raised']))
    print(c, '|', ' | '.join(d))
