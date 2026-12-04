"""Proof that naming the slivers moved nothing: compares two runs of outlines.py, file by file.

    python3 /home/user/workspace/mw/views/outlines/same_rings.py BEFORE_DIR [AFTER_DIR]      (AFTER_DIR default: outlines/out/)

BEFORE_DIR is a run of outlines_before_slivers.py (same masks, same options) written with --out.
Per view (JSON): the same pieces are found by their outer ring (every number equal); for each, holes (same order), area_px,
bounding_box and nodes must be equal; frame, units, rule, picture and axis equal; every key the old check has must have the same
value in the new check. Per view (SVG): the path data strings (the d attribute) must be the same set, character for character.
Also checks the new order (real pieces largest first, then slivers largest first; JSON order = SVG order; ids agree) and the
SVG rules (parses; only M, L, Z and numbers; no style, no transform; fill="none" as an attribute; an id on every path, none twice).
Reads only. Prints one line per view and a total; exit code 1 if anything differs.
"""
import sys, os, glob, json, re
import xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
NS = '{http://www.w3.org/2000/svg}'
OK_D = re.compile(r'^(?:[MLZ]|-?\d+(?:\.\d+)?|\s)+$')


def paths(svg):
    root = ET.parse(svg).getroot(); out = []; bad = []
    for el in root.iter():
        if 'style' in el.attrib or 'transform' in el.attrib: bad.append('style or transform on <%s>' % el.tag.replace(NS, ''))
    kids = [el.tag.replace(NS, '') for el in root]
    if any(k != 'path' for k in kids): bad.append('elements other than path: %s' % sorted(set(kids) - {'path'}))
    for el in root.iter(NS + 'path'):
        d = el.attrib.get('d', '')
        if not OK_D.match(d): bad.append('path data holds more than M, L, Z and numbers')
        if el.attrib.get('fill') != 'none': bad.append('fill is not "none" on %s' % el.attrib.get('id'))
        if not el.attrib.get('id'): bad.append('a path without id')
        out.append((el.attrib.get('id'), d))
    ids = [i for i, _ in out]
    if len(set(ids)) != len(ids): bad.append('an id twice')
    return out, bad


def main():
    a = sys.argv[1:]
    if not a: raise SystemExit(__doc__)
    before = a[0].rstrip('/') + '/'; after = (a[1].rstrip('/') + '/') if len(a) > 1 else HERE + 'out/'
    files = sorted(glob.glob(before + '*/* outline polygons.json')); wrong = 0; tot = dict(views=0, pieces=0, slivers=0, small_real=0, rings=0, nodes=0, check_keys=0, paths=0)
    for f in files:
        g = after + f[len(before):]; A = json.load(open(f)); B = json.load(open(g)); err = []
        for k in ('code', 'name', 'view', 'frame', 'units', 'rule', 'picture', 'axis'):
            if A.get(k) != B.get(k): err.append('%s differs' % k)
        for k, v in A['check'].items():
            tot['check_keys'] += 1
            if B['check'].get(k) != v: err.append('check.%s differs: %r -> %r' % (k, v, B['check'].get(k)))
        if len(A['pieces']) != len(B['pieces']): err.append('pieces %d -> %d' % (len(A['pieces']), len(B['pieces'])))
        new = {}
        for p in B['pieces']: new.setdefault(json.dumps(p['outer']), []).append(p)
        for p in A['pieces']:
            q = new.get(json.dumps(p['outer']), [])
            if len(q) != 1: err.append('old piece %d: outer ring found %d times in the new file' % (p['piece'], len(q))); continue
            q = q[0]
            for k in ('holes', 'area_px', 'bounding_box', 'nodes'):
                if p[k] != q[k]: err.append('old piece %d (%s): %s differs' % (p['piece'], q.get('id'), k))
            tot['rings'] += 1 + len(p['holes']); tot['nodes'] += p['nodes']
            if p['nodes'] != len(p['outer']) + sum(len(h) for h in p['holes']): err.append('old piece %d: nodes is not the count of points' % p['piece'])
        # the new order and ids
        real = [p for p in B['pieces'] if not p['sliver']]; slv = [p for p in B['pieces'] if p['sliver']]
        if B['pieces'] != real + slv: err.append('slivers are not last')
        if [p['id'] for p in real] != ['piece_%03d' % (i + 1) for i in range(len(real))] or [p['id'] for p in slv] != ['sliver_%03d' % (i + 1) for i in range(len(slv))]: err.append('ids are not in order')
        for grp in (real, slv):
            # the old order within each kind (largest first, as the old file had them)
            pos = [next(i for i, p in enumerate(A['pieces']) if p['outer'] == q['outer']) for q in grp]
            if pos != sorted(pos): err.append('order within a kind is not the old order')
        if [p['piece'] for p in B['pieces']] != list(range(1, len(B['pieces']) + 1)): err.append('"piece" is not the running number')
        # SVG
        sa = f.replace('outline polygons.json', 'outline for Blender.svg'); sb = g.replace('outline polygons.json', 'outline for Blender.svg')
        pa, _ = paths(sa); pb, bad = paths(sb); err += bad
        if sorted(d for _, d in pa) != sorted(d for _, d in pb): err.append('SVG path data differ')
        want = [p['id'] for p in B['pieces']] if B['check'].get('slivers_written_to_svg', True) else [p['id'] for p in real]
        if [i for i, _ in pb] != want: err.append('SVG ids are not the JSON ids in the same order')
        # every SVG ring = the JSON ring written with three decimals
        fmt = lambda P: ' '.join(('M' if j == 0 else 'L') + ' %.3f %.3f' % (x, y) for j, (x, y) in enumerate(P)) + ' Z'
        byid = {p['id']: p for p in B['pieces']}
        for i, d in pb:
            if i in byid and d != ' '.join([fmt(byid[i]['outer'])] + [fmt(h) for h in byid[i]['holes']]): err.append('SVG path %s is not the JSON ring' % i)   # the XML reader turns the line breaks between rings into spaces
        tot['views'] += 1; tot['pieces'] += len(B['pieces']); tot['slivers'] += len(slv); tot['small_real'] += sum(1 for p in real if p['area_px'] < 200); tot['paths'] += len(pb)
        print('%-6s %-17s %s | pieces %d = %d real + %d slivers | SVG paths %d' % (A['code'], A['view'], 'SAME' if not err else 'DIFFERS: ' + '; '.join(err[:6]), len(B['pieces']), len(real), len(slv), len(pb)))
        wrong += bool(err)
    print('views compared %(views)d | pieces %(pieces)d (slivers %(slivers)d, small pieces that are not slivers %(small_real)d) | rings compared %(rings)d, nodes %(nodes)d | old check values compared %(check_keys)d | SVG paths %(paths)d' % tot)
    print('views that differ: %d' % wrong); sys.exit(1 if wrong else 0)


if __name__ == '__main__':
    main()
