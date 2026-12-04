#!/usr/bin/env python3
"""trickster_a_worker, December 4, 2026, on the lead's order. Step 2 of 3 for the build repo clone, after move.py:
the words in version B's hi-res notes, measures.json and second look that name the old file names or say "not approved".
No number is changed. The time is read from the clock by the caller and passed in:   python3 text.py "2:07 PM" """
import sys, shutil
T = sys.argv[1]
W = '/home/user/workspace'; D = W + '/access-test/lead/references/build-aids/BD195/'
P = 'Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff '
TAG = ' (shaft with invented marks)'
NAMES = [(P + 'front view at rendered resolution%s - 3600x6400.png' % TAG, P + 'front view at rendered resolution - 3600x6400.png'),
         (P + 'front view outline mask closed for tracing%s - 3600x6400.png' % TAG, P + 'front view outline mask closed for tracing - 3600x6400.png'),
         (P + 'front view outline mask%s - 3600x6400.png' % TAG, P + 'front view outline mask - 3600x6400.png'),
         (P + 'rendered resolution beside the final picture enlarged%s, full-size details - 2060x1648.jpg' % TAG, P + 'rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg')]
def edit(path, pairs, names=1):
    s = open(path).read()
    for a, b in NAMES:
        assert s.count(a) >= names, (path, a); s = s.replace(a, b)
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:70], s.count(a)); s = s.replace(a, b)
    open(path, 'w').write(s)
# 1. the hi-res notes
edit(D + P + 'front view at rendered resolution - notes.md', [
 ("# BD195 Eclipse staff (shaft with invented marks): front view at rendered resolution, 3600x6400\n\nMade ahead of Brandon's pick. Not approved.\n\n"
  "- This is version B of two: shaft with invented marks. The other is in `mw/hires/BD195A/out/`.\n",
  "# BD195 Eclipse staff: front view at rendered resolution, 3600x6400\n\n"
  "Approved picture: Brandon chose this version, version B with the invented shaft marks, on December 4, 2026, 1:42 PM Mountain Time (STATED by the lead; his words: \"Go with version B for the eclipse staff\"). "
  "These notes were written earlier that day by the maker's tool, before he chose. On December 4, 2026, %s Mountain Time trickster_a_worker changed this head, the file names under \"Files\" and three sentences that said the picture was not approved; no number was changed and no file was made again.\n\n"
  "- This is version B of two: shaft with invented marks. The other, version A (shaft as picked), is the version Brandon did not choose; it is kept in `../not-approved/BD195/` and is not to be built from. On the machine that made them the two are `mw/hires/BD195B/out/` and `mw/hires/BD195A/out/`, where the file names still carry the version in brackets.\n" % T),
 ("- Neither source picture is in `references/approved`. Where these notes say \"final picture\" they mean that source picture.",
  "- When these notes were written neither source picture was in `references/approved`. Version B is there now, the same file (sha256 starts f25eaa6f9e3d98a6, MEASURED). Where these notes say \"final picture\" they mean that picture, the approved picture."),
 ("Nothing was mended there. Not approved: made ahead of Brandon's pick, from a source picture that is not in `references/approved`.",
  "Nothing was mended there. Made before Brandon chose, from a source picture that was not yet in `references/approved`; he has approved it since (see the head of these notes)."),
 ("it finds neither for these two (not approved, and the version is in the file names). It was not edited and not run.",
  "it finds neither for these two (when this was written neither was approved, and the version was in the file names). It was not edited and not run.")])
# 2. measures.json: the three file names it holds (text replaced, nothing else)
edit(D + P + 'front view at rendered resolution - measures.json', [], names=0)
# 3. the second look: the worker's own file; the source is changed and copied
src = W + '/mw/hires/second/BD195B/look.md'; s = open(src).read()
for a, b in (("The picture itself is clean, things named. The front is not approved.",
              "The picture itself is clean, things named. When this was written the front was not approved; Brandon approved it, version B, on December 4, 2026, 1:42 PM Mountain Time (STATED by the lead; this sentence and one in the next paragraph changed at %s the same day by the same worker, nothing else)." % T),
             ("The left pane of every pair is the FINAL picture (not approved) enlarged by 5/3;", "The left pane of every pair is the FINAL picture (not approved at the time of the look; approved since) enlarged by 5/3;")):
    assert s.count(a) == 1, a; s = s.replace(a, b)
open(src, 'w').write(s)
shutil.copy2(src, D + P + 'front view at rendered resolution - second look.md')
print('done', T)
