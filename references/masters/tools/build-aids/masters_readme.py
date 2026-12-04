#!/usr/bin/env python3
"""Lead: bring references/masters/README.md of the main repo clone up to date with the build aids.
  python3 masters_readme.py "December 4, 2026, H:MM AM Mountain Time"     (the time is read from the clock by the lead and passed in)
Rewrites the date under "Where it stands" and the section "Build aids" (made new each time). Commits nothing."""
import sys, json, re
W = '/home/user/workspace'
when = sys.argv[1]
p = W + '/wap2/references/masters/README.md'
s = open(p).read()
ix = json.load(open(W + '/access-test/lead/references/build-aids/index.json'))
st = json.load(open(W + '/mw/views/lead/status.json'))
codes = list(ix['weapons'])
passed = [c for c in codes if st[c]['gate'].startswith('PASS')]
failed = [c for c in codes if not st[c]['gate'].startswith('PASS')]
nfiles = sum(len(w['files']) for w in ix['weapons'].values()); mb = sum(f['bytes'] for w in ix['weapons'].values() for f in w['files']) / 1e6
na = ix.get('not_approved', {}).get('BD195')
lock_fail = []
for c in codes:
    m = json.load(open(f'{W}/mw/hires/{c}/out/measures.json'))
    if not m['lock']['pass']: lock_fail.append('%s %.1f' % (c, m['reduced_vs_approved']['max_worst']))
gains = [json.load(open(f'{W}/mw/hires/{c}/out/measures.json'))['gain']['laplacian_ratio_over_control'] for c in codes]
sec = '''## Build aids

Made from December 4, 2026, 12:22 AM Mountain Time, on Brandon's word of 12:16 AM ("Keep working until the files are super hi res and perfect for blender."). All of it is made from the approved pictures. None of it is a final picture and none of it needs his approval; where an aid and an approved picture differ, the approved picture rules. Nothing was opened in Blender.

- **Side views** of all 17 approved weapons at 2160x3840, on the rows of the front (a top view for BD201, which lies in its frame; a strict front as well for BD191 and TR94, which were approved in a turned view). Each is measured against the front at named landmarks: %d pass, %d did not pass and are kept and named (%s). `views/<CODE>/`; the table is in `views/README.md`.
- **Outline numbers and outline curves** for every view (CSV by row, SVG and JSON in frame pixels): `views/<CODE>/`. What Blender's SVG importer does with the curves is STATED from its source, not tried.
- **High-resolution fronts** at 3600x6400 (BD201 6400x3600) with their masks: in the build repo, which is private, `references/build-aids/<CODE>/`, with `index.json`, `MANIFEST.sha256` and a README that says what each file is and what can be trusted: %d files, %.0f MB (MEASURED). They are the approved pictures enlarged by 5/3 with the fine detail of their own rendered sections put back; a finer picture, not a pixel-sharp one (fine detail from the sections alone x%.2f to x%.2f against the plain enlargement, MEASURED). Reduced again they give the approved picture back within the lock's limits, except that %d fail the limit "largest" and pass everything else (%s). Those are the ones with a mended edge: at the weapon's lower end the locking step had left a saw-tooth of pure-black pixels with pale dots beside them; it was mended in one box a weapon from the plain enlargement, and inside that box the lock is given up on purpose (the limit was not loosened; the masks and every pixel outside the box are untouched). Other, weaker places of the kind were counted and named, not mended. The mask "closed for tracing" was made again by a new rule after the independent check found the first one lower than the plain mask. No 4320x7680 version exists: tested on two weapons, it adds nothing. The whole package was checked twice by a worker who built none of it: no wrong file, mask or mapping either time; nine findings on numbers and words in the first pass and five in the second, all mended (`tools/build-aids/check/report_C.md`, `report_D.md`; the mends of the second pass were not checked a third time). Here: the tools, settings, measures and second looks in `tools/hires/`, and one proof sheet per set in `views/`.
- **Side views stay at 2160x3840 on purpose.** They are the picture model's drawing; enlarging them would add nothing true.
%s- Everything else that is not here on purpose (real sizes, part lists, materials, rigs, the plan and the kit) is Stage 2, which opens when Stage 1 is closed.
''' % (len(passed), len(failed), ', '.join(failed), nfiles, mb, min(gains), max(gains), len(lock_fail), ', '.join(lock_fail),
       ('- **B1 BD195 Eclipse staff** is not approved (the shaft is not chosen). Aids for both versions were made ahead of his pick and are kept apart under that label: `views/BD195/` here and `references/build-aids/not-approved/BD195/` in the build repo (%d files). Its side view did not pass and tells little.\n' % len(na['files'])) if na else '')
# the date line under "Where it stands"
m = re.search(r'## Where it stands\n\n(December \d+, 2026, [0-9:]+ [AP]M Mountain Time)\.', s)
assert m, 'date line not found'
s = s.replace(m.group(0), '## Where it stands\n\n%s.' % when)
# the section: replace if there, else put it before "## Working files, on disk only"
if '## Build aids\n' in s:
    a = s.index('## Build aids\n'); b = s.index('## Working files, on disk only')
    s = s[:a] + sec + '\n' + s[b:]
else:
    assert s.count('## Working files, on disk only') == 1
    s = s.replace('## Working files, on disk only', sec + '\n## Working files, on disk only')
open(p, 'w').write(s)
print('written:', len(passed), 'pass,', len(failed), 'not passed;', nfiles, 'files,', round(mb), 'MB; lock fails:', lock_fail)
