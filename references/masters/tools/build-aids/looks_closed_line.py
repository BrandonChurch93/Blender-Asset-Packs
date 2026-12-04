#!/usr/bin/env python3
"""Lead's dated line at the end of each of the 19 second looks: the lines on the closed mask describe the earlier closed mask.
Why: the second looks were written before the mask closed for tracing was made again by the rule it has now (closed.py, rule B).
The package checker (bardic_worker, check/report_C.md, part f, weight 2 item 3) found that no line anywhere said so.
Words only; the first line of every look stays as it is. Runs once: a look that has the line already is left alone.
Run at 3:58 AM for the 17; the two Eclipse staff looks got their own line at 3:59 AM (written by hand then, the same words as below).
usage: looks_closed_line.py "December 4, 2026, H:MM AM Mountain Time"   (read the clock first)"""
import sys, os, glob, hashlib, json
W = '/home/user/workspace/mw'; SEC = W + '/hires/second'
when = sys.argv[1]; assert 'Mountain Time' in when
CLOSED = W + '/hires/tools/closed.py'
sha = hashlib.sha256(open(CLOSED, 'rb').read()).hexdigest()
assert sha == '67ee66b3fd62639b84e47242e36f195f31e19ba88ca1b51fe3e70e9e815275fc', 'closed.py is not the tested one'
MARK = 'was made again by another rule'
# counted on the files as they are now by the package checker (bardic_worker, check/report_C.md part f; res_fmisc.json, res_frim.json)
ONE = {
 'TR287': 'Counted on the file as it is now by the package checker (bardic_worker): the slit [2030, 3997, 2032, 4247] that item 2 and the hole count above give as 357 px under half cover in the closed mask is shut (0 px under half cover in that box).',
 'BD191': 'Counted on the file as it is now by the package checker (bardic_worker): the slit [1698, 4028, 1700, 4111] given above as 83 px in the closed mask is shut (0 px under half cover in that box).',
 'TR94': 'Counted on the file as it is now by the package checker (bardic_worker): the hole [2019, 5992, 2064, 6062] of 218 px, for which the line above says "Closed mask: 0", keeps 83 px open in the closed mask now; the rule shuts it in part only (solid by eye: the notes, thin holes).',
 'SW216': 'Counted on the file as it is now by the package checker (bardic_worker): the rim test with the closed mask reads +10.6 % (12,736 against 11,512), not +11.0 % (13,155 against 11,850). With the plain outline mask it stands as above, +10.5 % (12,876 against 11,653).',
 'SW187': 'Counted on the file as it is now by the package checker (bardic_worker): the rim test with the closed mask reads +12.1 % (15,268 against 13,615), not 15,919 against 14,219. With the plain outline mask it stands as above, +12.0 % (15,456 against 13,800).'}
done = []
for d in sorted(glob.glob(SEC + '/*/look.md')):
    c = os.path.basename(os.path.dirname(d))
    s = open(d).read()
    if MARK in s: continue
    first = s.split('\n', 1)[0]
    line = ('Lead, %s. On the closed mask only. Every line above about the closed mask was written on the earlier closed mask. After this look the mask closed for tracing '
            '%s (the plain mask with pixels raised to 255 only where a closing at half cover shuts gaps of up to 2 px, nothing lowered; `closed.py`, sha256 %s...%s), '
            'and that is the file in the folder now. It was tested by a worker who did not write the rule (`report_closed.md`: all 19 pass), and its numbers stand in this weapon\'s notes and measures.json. '
            % (when, MARK, sha[:8], sha[-4:]))
    if c in ONE: line += ONE[c] + ' The other lines on the closed mask in this look were not counted again one by one.'
    else: line += 'The lines on the closed mask in this look were not counted again one by one.'
    line += ' The first line of this look stays as it is.'
    if c.startswith('BD195'):
        # the two Eclipse staff looks have a later section (3:33 AM) written on the masks as they are now: another line for them
        line = ('Lead, %s. On the closed mask only. The Masks section of 2:26 AM speaks of the earlier closed mask, as the section "After the mask mend" says. '
                'After it the mask closed for tracing %s (the plain mask with pixels raised to 255 only where a closing at half cover shuts gaps of up to 2 px, nothing lowered; '
                '`closed.py`, sha256 %s...%s), and that is the file in the folder now. The section "After the mask mend" of 3:33 AM was written on the masks as they are now; '
                'the package checker (bardic_worker) counted the same on the files: 19,559 pixels raised, none lowered, the three slits 295, 391 and 221 px with 12, 9 and 0 px left under half cover. '
                'The first line of this look stays as it is.') % (when, MARK, sha[:8], sha[-4:])
    open(d, 'w').write(s.rstrip('\n') + '\n\n' + line + '\n')
    assert open(d).read().split('\n', 1)[0] == first
    done.append(c)
print(len(done), 'looks got the line:', ' '.join(done))
