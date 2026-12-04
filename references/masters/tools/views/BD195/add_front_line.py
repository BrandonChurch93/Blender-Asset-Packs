"""BD195 only. Run AFTER sheet.py and notes.py (they have no place for this sentence; a rerun of either drops it, then run this again).
Puts the lead's sentence (order of Dec 4, 1:58 AM MT) (1) on the sheet, in the empty dark header band right of the title, and
(2) into the notes as the third line. Touches nothing but the two files in BD195/out/. No weapon pixel is changed: the script stops if
the place on the sheet is not empty header.  python3 BD195/add_front_line.py"""
import glob, numpy as np
from PIL import Image, ImageDraw, ImageFont
LINE = "Front used: version B (invented marks). NOT APPROVED: Brandon has not picked the shaft. Versions A and B differ only in the shaft band; the side view was made with that band plain."
O = '/home/user/workspace/mw/views/BD195/out/'
(sheet,) = glob.glob(O + '* front, side and back views - *.jpg'); (notes,) = glob.glob(O + '* side and back views - notes.md')
S = Image.open(sheet).convert('RGB'); d = ImageDraw.Draw(S)
FB = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 38); F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20)
x0 = 24 + int(d.textlength('BD195 Eclipse staff - front, side and back views', font=FB)) + 60; w = int(d.textlength(LINE, font=F)); y0 = 26
assert x0 + w < S.size[0] - 20, 'the sentence does not fit beside the title'
box = np.asarray(S)[y0 - 4:y0 + 30, x0 - 10:x0 + w + 10].astype(int)
if np.abs(box - np.array([24, 24, 26])).max() > 12: print('sheet: the place beside the title is not empty (already written, or not header): nothing done to the sheet')
else: d.text((x0, y0), LINE, font=F, fill=(255, 235, 60)); S.save(sheet, quality=92); print('sheet: sentence at x %d to %d, y %d' % (x0, x0 + w, y0))
t = open(notes).read().split('\n')
if LINE in t[:8]: print('notes: already there')
else:
    assert t[0].startswith('# ') and t[1] == '', 'notes do not start as expected'
    t[2:2] = ['(made ahead of the pick, from version B, not approved)', '', LINE, '', '**Side view: NOT PASSED** (one landmark of eleven fails; the gate was not changed; kept and named as not passed on the lead\'s word).', '']
    open(notes, 'w').write('\n'.join(t)); print('notes: put in after the title')
