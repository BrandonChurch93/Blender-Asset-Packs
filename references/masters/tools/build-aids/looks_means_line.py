#!/usr/bin/env python3
"""Lead's second dated line at the end of nine second looks: the mean the look gives is the look's own reading, summed in
single precision; the table's mean is summed in double precision and rules.
Why: the package checker's second pass (bardic_worker, check/report_D.md, finding D1) found that nine looks give a mean
that is not the mean of measures.json and the README table, and that no sentence said why.
The lead's test of the cause: mw/hires/lead_try/looks_means.py -> looks_means.json (in the main repo under
references/masters/tools/hires/lead/). Words only; nothing above the line is changed. Runs once per look.
usage: looks_means_line.py "December 4, 2026, H:MM AM Mountain Time"   (read the clock first)"""
import sys, os, json, shutil
W = '/home/user/workspace/mw'; SEC = W + '/hires/second'
when = sys.argv[1]; assert 'Mountain Time' in when
T = json.load(open(W + '/hires/lead_try/looks_means.json'))
MARK = 'On the mean only.'
done = []
for c, t in T.items():
    f = '%s/%s/look.md' % (SEC, c); s = open(f).read()
    if MARK in s: continue
    look = t['look_gives']; assert look in s, (c, look)
    nd = len(look.split('.')[1]); single = ('%.' + str(nd) + 'f') % t['single_precision_column_sum']; table = '%.4f' % t['double']
    against = 'the final picture' if c.startswith('BD195') else 'the approved picture'
    line = ('Lead, %s. %s This look gives %s as the mean difference of the reduced picture against %s; the weapon\'s notes, its measures.json and the README table give %s. '
            'Both count the same differences. The table sums them in double precision and equals the exact count of the package checker (bardic_worker, second pass, finding D1), so the table\'s figure rules. '
            % (when, MARK, look, against, table))
    if single == look:
        line += ('MEASURED by the lead (`looks_means.json`): summed in single precision down one column, the same differences give %s, the look\'s figure to the digit. So the look\'s figure is a single-precision sum. '
                 % single)
    else:
        line += ('MEASURED by the lead (`looks_means.json`): summed in single precision down one column, the same differences give %.4f, which is %s at the look\'s three decimals: near the look\'s figure, not the same to the digit. '
                 'That the look summed in single precision in another order is likely, not shown. ' % (t['single_precision_column_sum'], single))
    if c in ('SW127', 'BD77'):
        line += 'The same holds for the mean this look gives of the picture before its mend. '
    line += 'The verdict on the mean is the same either way (limit 0.30: pass). Nothing above this line is changed.'
    shutil.copy(f, '/tmp/looks_before_means_line/%s_look.md' % c)
    open(f, 'w').write(s.rstrip('\n') + '\n\n' + line + '\n'); done.append((c, look, single, table))
for d in done: print(*d)
print(len(done), 'looks got the line')
