"""Write the notes file of one weapon from the measured files and your findings.
  python3 notes.py CODE     (after sheet.py; needs <CODE>/findings.md with no TODO left)
  python3 notes.py CODE DIR   the same, but the notes are written into DIR and nothing in <CODE>/out/ is touched (a dry run to compare)
The "Written" stamp is kept as it is when nothing else in the notes changed against the notes in <CODE>/out/ (the file is then left alone).
Shared script: only the tools' owner edits it."""
import sys, json, os, glob, subprocess, re
sys.path.insert(0, '/home/user/workspace/mw/views/tools')
import vcommon
V = vcommon.V; code = sys.argv[1]; cfg = vcommon.settings(code); base = vcommon.base(code); lying = vcommon.landscape(code)
view = cfg.get('view_name', 'top' if lying else 'side'); rc = 'col' if lying else 'row'
L = json.load(open(V + code + '/work/landmarks_out.json')); chk = json.load(open(V + code + '/work/ground_check.json'))
find = open(V + code + '/findings.md').read()
if 'TODO' in find: raise SystemExit('findings.md still has TODO lines: fill them in first')
for h in ('## Takes', '## Thickness', '## Faults', '## Do not mirror', '## What the side view cannot tell', '## Verdict', '## Cost'):
    if h not in find: raise SystemExit('findings.md lacks the heading "%s"' % h)
P = json.load(open(V + 'prompts/%s.json' % code))['prompts']
now = subprocess.check_output('TZ=America/Boise date "+%A %b %-d, %Y, %-I:%M %p"', shell=True).decode().strip()
sheet = [os.path.basename(f) for f in glob.glob(V + code + '/out/' + base + ' front, * and back views - *.jpg')]
o = ['# %s %s - %s and back views - notes' % (code, vcommon.name_of(code), view), ''] + [x for h in vcommon.front_head(code) for x in (h, '')] + [
     'Stage 1, step 11: %s view as a build aid, and the back as the front mirrored by script. Written %s Mountain Time.' % (view, now),
     'A build aid, not a final picture. Nothing published, committed or pushed.', ''] + ([vcommon.front_note(code), ''] if vcommon.front_note(code) else []) + [
     'Labels: MEASURED = read from the files by a script or at full size; STATED = my reading or reasoning; UNKNOWN = not found out.', '',
     '## Files', '', '- `%s` (take `%s`)' % (chk['file'], cfg['side'])] + ['- `%s`' % s for s in sheet] + (['- `%s strict front view - 2160x3840.png` (take `%s`), the strict front the side view is placed on' % (base, cfg['strict_front'])] if cfg.get('front') == 'strict' else []) + [
     '- No back picture: the back %s of the sheet is the %s flipped %s by script.' % ('row' if lying else 'column', 'strict front' if cfg.get('front') == 'strict' else vcommon.front_word(code), 'top to bottom (turn it half a turn for the weapon the right way up)' if lying else 'left to right'),
     '- Front the %s view is placed on: `%s`' % (view, L['front_file']), '- Takes: `%s/takes/`. Placed pictures, masks, records: `%s/work/`.' % (code, code), '',
     '## Method', '',
     '1. Reference image: the %s reduced to %s JPG (`make_refs.py`)%s.' % (vcommon.front_word(code), '2048x1152' if lying else '1152x2048', '; for the side call the accepted strict front, `ref_strict_front.jpg`' if cfg.get('front') == 'strict' else '') + ' 2. One call per take: nano_banana_pro, aspect %s, that one reference, prompt unchanged from `prompts/%s.json`. '
     '3. `place.py`: cut-out with the pack\'s matte tool, one scale factor so the take\'s two ends land on the front\'s two ends, set on the front\'s axis, ground 110,110,112. '
     '4. `landmarks.py`: landmark %ss from the outline, front against %s. 5. `sheet.py`: out PNG, ground check, sheet.' % ('16:9' if lying else '9:16', code, rc, view), '']
recs = sorted(f for f in glob.glob(V + code + '/work/*_t*.json'))
o += ['Placed takes (MEASURED):', '', '| placed take | from | scale | weapon %ss | across |' % rc, '|---|---|---|---|---|']
for f in recs:
    j = json.load(open(f)); o.append('| %s | %s | %.4f | %d-%d | %d-%d%s |' % (os.path.basename(f)[:-5], j['take'], j['scale'], j['view_rows'][0], j['view_rows'][1], j['view_cols'][0], j['view_cols'][1],
        (' (moved %+d columns by "shift_cols")' % j['shift_cols'] if j.get('shift_cols') else '') + (' **CUT at the canvas edge: %d px lost**' % j['off_canvas']['px'] if j.get('off_canvas', {}).get('px') else '')))
for f in recs:
    j = json.load(open(f)); h = j.get('hand_mend')
    if h and os.path.basename(f)[:-5] == cfg['side']:
        o += ['', 'Hand mends of `%s` (MEASURED; done after placing, the take itself is unchanged):' % cfg['side']] + ['- ' + x for x in ([h] if isinstance(h, str) else h)]
t0, find_rest = find.split('## Thickness', 1)
if cfg.get('front') == 'strict':
    LS = json.load(open(V + code + '/work/landmarks_strict_out.json')); c2 = json.load(open(V + code + '/work/ground_check_strict.json'))
    if LS['side'] != cfg['strict_front']: raise SystemExit('landmarks_strict_out.json is for another take: run landmarks.py CODE strict again')
    o += ['', '## Strict front', '', '%s is in its close-up\'s view, not square-on. A strict front (take `%s`, prompt `front`) was made first, placed on %s\'s top and bottom rows, and the %s view is placed on that strict front. Out file: `%s`. MEASURED against %s:' % (vcommon.picture_word(code, True), cfg['strict_front'], vcommon.picture_word(code), view, c2['file'], vcommon.picture_word(code)), '',
          '| landmark | found | %s row | strict front row | off, %% of length | width %s / strict, px | round part: width off | gate |' % (('approved', 'approved') if vcommon.front_source(code)['approved'] else ('front (not approved)', 'front')), '|---|---|---|---|---|---|---|---|']
    for r in LS['rows']:
        w = r.get('width'); how = {'top': 'end, set by placing', 'bottom': 'end, set by placing', 'by_eye': 'by eye, good to about 15 px'}.get(r['kind'], 'from the outline')
        o.append('| %s | %s | %d | %d | %+.2f | %s | %s | %s |' % (r['name'], how, r['row']['front'], r['row']['side'], r['side_off_pct'], '%d / %d' % (w['front'], w['side']) if w else '-', '%+.1f %%' % r['width_off_pct'] if 'width_off_pct' in r else '-', 'ok' if r['ok'] else 'FAIL'))
    o += ['', 'Strict front gate: **%s**. Widths of parts that %s shows turned are not expected to agree; heights are. Ground: %d px off the ground colour farther than 8 px from the outline; soft edge %d px reaching %.1f px. What the strict front changed against %s is under Faults.' % ('PASS' if LS['gate_pass'] else 'FAIL', vcommon.picture_word(code), c2['not_ground_farther_than_8px'], c2['soft_edge_px'], c2['soft_edge_reach_px'], vcommon.picture_word(code))]
o += ['', t0.strip(), '', '## Numbers', '', 'Weapon length %d px (%ss %d to %d in the front). MEASURED. The take is scaled so that its two ends land on the two ends of the front, so top and bottom are within a few px by placing. Front and take are measured the same way: the pixels of the picture itself more than 12 levels off the ground.' % (L['height_px'], rc, L['front_rows'][0], L['front_rows'][1]), '',
      '| landmark | found | front %s | %s %s | off, %% of length | width front / %s, px | round part: width off | gate |' % (rc, view, rc, view), '|---|---|---|---|---|---|---|---|']
for r in L['rows']:
    w = r.get('width'); how = {'top': 'end, set by placing', 'bottom': 'end, set by placing', 'by_eye': 'by eye, good to about 15 px'}.get(r['kind'], 'from the outline')
    o.append('| %s | %s | %d | %d | %+.2f | %s | %s | %s |' % (r['name'], how, r['row']['front'], r['row']['side'], r['side_off_pct'], '%d / %d' % (w['front'], w['side']) if w else '-',
             '%+.1f %%' % r['width_off_pct'] if 'width_off_pct' in r else '-', 'ok' if r['ok'] else 'FAIL'))
worst = max(L['rows'], key=lambda r: abs(r['side_off_pct']))   # over ALL rows, the two ends too: landmarks.py gates them as well
o += ['', 'Gate (every landmark within 0.5 %% of the length, round parts within 5 %% of the front\'s width): **%s**. Largest offset %+.2f %% (%s). MEASURED.' % ('PASS' if L['gate_pass'] else 'FAIL', worst['side_off_pct'], worst['name']), '',
      'Canvas and ground (MEASURED): %s, %dx%d, %s. Farther than 8 px from the weapon\'s outline %d pixels are off 110,110,112%s. Next to the outline there is a soft blended edge: %d px not exactly the ground colour, reaching %.1f px outside the half-way outline. The take is enlarged by the scale factor above, so the picture is softer than the front.'
      % (chk['file'], chk['size'][0], chk['size'][1], chk['mode'], chk['not_ground_farther_than_8px'], '' if chk['not_ground_farther_than_8px'] else ' (the ground is exact there)', chk['soft_edge_px'], chk['soft_edge_reach_px']), '',
      '## Thickness' + find_rest.rstrip(), '', '## Prompts on file (sent unchanged; the Takes table says which take used which)', '']
for k, v in P.items(): o += ['Prompt `%s` (%d characters):' % (k, len(v)), '', '> ' + v, '']
name = base + ' %s and back views - notes.md' % view; p = V + code + '/out/' + name; text = '\n'.join(o) + '\n'
WR = re.compile(r'Written \w+day \w+ \d+, \d{4}, \d{1,2}:\d{2} [AP]M Mountain Time')
old = open(p).read() if os.path.exists(p) else None; same = old is not None and WR.sub('W', old) == WR.sub('W', text)
if same: text = old   # nothing but the stamp would change: the old stamp stays
if len(sys.argv) > 2:   # dry run: into DIR, out/ untouched
    os.makedirs(sys.argv[2], exist_ok=True); q = os.path.join(sys.argv[2], name); open(q, 'w').write(text); print(q, '(dry run; %s)' % ('the same as out/\'s notes byte for byte, stamp kept' if same else 'DIFFERS from out/\'s notes' if old is not None else 'no notes in out/ yet'))
elif same: print(p, '(nothing changed but the time: file left as it is, stamp kept)')
else:
    for o_ in glob.glob(V + code + '/out/' + base + ' * and back views - notes.md'): os.remove(o_)
    open(p, 'w').write(text); print(p)
