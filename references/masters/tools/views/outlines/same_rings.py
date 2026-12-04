"""Proof that naming the slivers and leaving the thin slit holes out of the SVG moved nothing: compares two runs of outlines.py, file by file.

    python3 /home/user/workspace/mw/views/outlines/same_rings.py BEFORE_DIR [AFTER_DIR]      (AFTER_DIR default: outlines/out/)

BEFORE_DIR is a run of an earlier tool (outlines_before_slivers.py or outlines_before_slits.py; same masks, same options) written
with --out, or a copy of its out/ folder.
Per view (JSON): the same pieces are found by their outer ring (every number equal); for each, holes (same order), area_px,
bounding_box and nodes must be equal; frame, units, rule, picture and axis equal; every key the old check has must have the same
value in the new check (in thin_slit_holes_list the added "slit": true aside). "holes_slit", if the new file has it, must have one
true or false per hole and agree with check.thin_slit_holes_list, hole by hole.
Per view (SVG), read from the file's text, ring by ring (a ring = one "M ... Z"), character for character:
  - written with --keep-slits (or by a tool before the slits): every path has the identical d string as before;
  - written without the slit holes: every path = the old path's rings minus exactly the rings flagged in "holes_slit", the rest
    the identical strings in the same order. So every ring that is not a flagged slit is the same ring as before.
Also checks the new order (real pieces largest first, then slivers largest first; JSON order = SVG order; ids agree) and the
SVG rules (parses; only M, L, Z and numbers; no style, no transform; fill="none" as an attribute; an id on every path, none twice).
Reads only. Prints one line per view and a total; exit code 1 if anything differs.
"""
import sys, os, glob, json, re, copy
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


def raw_paths(svg):
    """(id or None, [ring strings]) of every path, read from the text of the file, nothing parsed in between"""
    out = []
    for m in re.finditer(r'<path\b([^>]*?)\bd="([^"]*)"', open(svg).read()):
        i = re.search(r'\bid="([^"]*)"', m.group(1)); out.append((i.group(1) if i else None, m.group(2).split('\n')))
    return out


def main():
    a = sys.argv[1:]
    if not a: raise SystemExit(__doc__)
    before = a[0].rstrip('/') + '/'; after = (a[1].rstrip('/') + '/') if len(a) > 1 else HERE + 'out/'
    files = sorted(glob.glob(before + '*/* outline polygons.json')); wrong = 0; tot = dict(views=0, pieces=0, slivers=0, small_real=0, rings=0, nodes=0, check_keys=0, paths=0, holes=0, slits=0, svg_rings=0, svg_rings_same=0, svg_left_out=0, keep=0)
    for f in files:
        g = after + f[len(before):]; A = json.load(open(f)); B = json.load(open(g)); err = []
        for k in ('code', 'name', 'view', 'frame', 'units', 'rule', 'picture', 'axis'):
            if A.get(k) != B.get(k): err.append('%s differs' % k)
        for k, v in A['check'].items():
            tot['check_keys'] += 1
            w = B['check'].get(k)
            if k == 'thin_slit_holes_list' and w is not None: w = [{x: y for x, y in q.items() if x != 'slit'} for q in w]; v = [{x: y for x, y in q.items() if x != 'slit'} for q in v]
            if w != v: err.append('check.%s differs: %r -> %r' % (k, v, B['check'].get(k)))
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
        # holes_slit against the list in check
        has = all('holes_slit' in p for p in B['pieces']); flagged = set()
        if has:
            for p in B['pieces']:
                if len(p['holes_slit']) != len(p['holes']) or any(x not in (True, False) for x in p['holes_slit']): err.append('%s: holes_slit does not fit holes' % p['id'])
                flagged |= set((p['id'], j + 1) for j, x in enumerate(p['holes_slit']) if x)
            if flagged != set((q['of'], q['hole']) for q in B['check']['thin_slit_holes_list']) or len(flagged) != B['check']['thin_slit_holes']: err.append('holes_slit and check.thin_slit_holes_list do not agree')
        tot['holes'] += sum(len(p['holes']) for p in B['pieces']); tot['slits'] += len(flagged)
        # SVG, ring by ring, from the text of the files
        ra = raw_paths(sa); rb = raw_paths(sb); keep = (not has) or bool(B['check'].get('slit_holes_written_to_svg')); tot['keep'] += keep
        olds = {}
        for _, R in ra: olds.setdefault(R[0], []).append(R)
        byid2 = {p['id']: p for p in B['pieces']}
        if len(rb) != len(pb): err.append('SVG read as text and as XML give a different count of paths')
        if B['check'].get('slivers_written_to_svg', True) and len(ra) != len(rb): err.append('SVG paths %d -> %d' % (len(ra), len(rb)))
        for i, R in rb:
            O = olds.get(R[0], [])
            if len(O) != 1: err.append('SVG path %s: its outer ring is %d times in the old file' % (i, len(O))); continue
            O = O[0]; tot['svg_rings'] += len(O)
            if keep:
                if R != O: err.append('SVG path %s: data differ from the old file' % i)
                else: tot['svg_rings_same'] += len(R)
            else:
                fl = [False] + list(byid2[i]['holes_slit'])
                if len(fl) != len(O): err.append('SVG path %s: old file has %d rings, the JSON %d' % (i, len(O), len(fl))); continue
                if R != [r for r, x in zip(O, fl) if not x]: err.append('SVG path %s: is not the old path minus its flagged slit holes' % i)
                else: tot['svg_rings_same'] += len(R); tot['svg_left_out'] += sum(fl)
                sw = B['check'].get('svg_as_written') or {}
        if not keep and sum(sum(p['holes_slit']) for p in B['pieces'] if p['id'] in dict(rb)) != (B['check'].get('svg_as_written') or {}).get('slit_holes_left_out'): err.append('check.svg_as_written.slit_holes_left_out is not the count left out')
        want = [p['id'] for p in B['pieces']] if B['check'].get('slivers_written_to_svg', True) else [p['id'] for p in real]
        if [i for i, _ in pb] != want: err.append('SVG ids are not the JSON ids in the same order')
        # every SVG ring = the JSON ring written with three decimals
        fmt = lambda P: ' '.join(('M' if j == 0 else 'L') + ' %.3f %.3f' % (x, y) for j, (x, y) in enumerate(P)) + ' Z'
        byid = {p['id']: p for p in B['pieces']}
        for i, d in pb:
            hs = [h for j, h in enumerate(byid[i]['holes']) if keep or not byid[i]['holes_slit'][j]] if i in byid else []
            if i in byid and d != ' '.join([fmt(byid[i]['outer'])] + [fmt(h) for h in hs]): err.append('SVG path %s is not the JSON ring' % i)   # the XML reader turns the line breaks between rings into spaces
        tot['views'] += 1; tot['pieces'] += len(B['pieces']); tot['slivers'] += len(slv); tot['small_real'] += sum(1 for p in real if p['area_px'] < 200); tot['paths'] += len(pb)
        print('%-6s %-25s %s | pieces %d = %d real + %d slivers | holes %d, flagged slits %d | SVG paths %d, slit holes %s' % (A['code'], A['view'], 'SAME' if not err else 'DIFFERS: ' + '; '.join(err[:6]), len(B['pieces']), len(real), len(slv),
              sum(len(p['holes']) for p in B['pieces']), len(flagged), len(pb), 'written' if keep else 'left out'))
        wrong += bool(err)
    print('views compared %(views)d | pieces %(pieces)d (slivers %(slivers)d, small pieces that are not slivers %(small_real)d) | JSON rings compared %(rings)d, nodes %(nodes)d | holes %(holes)d, flagged slits %(slits)d | old check values compared %(check_keys)d | SVG paths %(paths)d' % tot)
    print('SVG rings of the old files %(svg_rings)d | found again as the identical string %(svg_rings_same)d | left out as flagged slit holes %(svg_left_out)d | views written with the slit holes %(keep)d' % tot)
    print('views that differ: %d' % wrong); sys.exit(1 if wrong else 0)


if __name__ == '__main__':
    main()
