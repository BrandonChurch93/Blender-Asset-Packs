#!/usr/bin/env python3
"""trickster_a_worker, December 4, 2026, on the lead's order: B1 BD195 Eclipse staff is approved with shaft version B.
Step 1 of 3 for the build repo clone: move version B's aids from not-approved/BD195/ to BD195/ under the names the other 17 use
(git mv), move version B's final picture to ../approved/ (git mv; it must be the same file as the main repo's), bring the
view files up to the ones in wap2/references/masters/views/BD195/ (made again by the view tools on the approved front).
Nothing is deleted. Version A's files stay in not-approved/BD195/.   python3 move.py [--dry]"""
import sys, os, subprocess, hashlib, shutil, glob
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
DRY = '--dry' in sys.argv
W = '/home/user/workspace'; REPO = W + '/access-test/lead'
B = REPO + '/references/build-aids'; NA = B + '/not-approved/BD195'; D = B + '/BD195'; AP = REPO + '/references/approved'
MAIN_AP = W + '/wap2/references/approved'; VW = W + '/wap2/references/masters/views/BD195'
P = 'Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff '
T = ' (shaft with invented marks)'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
MOVES = [   # (name in not-approved/BD195, name in BD195/)
 ('front view at rendered resolution%s - 3600x6400.png' % T, 'front view at rendered resolution - 3600x6400.png'),
 ('front view at rendered resolution%s - measures.json' % T, 'front view at rendered resolution - measures.json'),
 ('front view at rendered resolution%s - notes.md' % T, 'front view at rendered resolution - notes.md'),
 ('front view at rendered resolution%s - second look.md' % T, 'front view at rendered resolution - second look.md'),
 ('front view outline mask%s - 3600x6400.png' % T, 'front view outline mask - 3600x6400.png'),
 ('front view outline mask closed for tracing%s - 3600x6400.png' % T, 'front view outline mask closed for tracing - 3600x6400.png'),
 ('rendered resolution beside the final picture enlarged%s, full-size details - 2060x1648.jpg' % T, 'rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg'),
 ('front view (not approved) outline mask - 2160x3840.png', 'approved picture outline mask - 2160x3840.png'),
 ('front view (not approved) outline for Blender.svg', 'front view outline for Blender.svg'),
 ('front view (not approved) outline polygons.json', 'front view outline polygons.json'),
 ('front, side and back views - 3670x2076.jpg',) * 2,
 ('landmarks.json',) * 2,
 ('outline by row drawn back on the pictures - 1436x2000.jpg', 'outline by row drawn back on the pictures - 1187x2000.jpg'),
 ('outline by row, front and side.csv',) * 2,
 ('outline curves drawn on the pictures - 2212x2000.jpg',) * 2,
 ('side and back views - notes.md',) * 2,
 ('side view - 2160x3840.png',) * 2,
 ('side view outline for Blender.svg',) * 2,
 ('side view outline mask - 2160x3840.png',) * 2,
 ('side view outline polygons.json',) * 2]
STAY = ['final picture - 2160x3840.png', 'final picture - notes.md', 'shaft marks as picked and invented - 1128x1144.jpg'] + \
       [a.replace(T, ' (shaft as picked)') for a, _ in MOVES[:7]]
BPIC = P + 'final picture with invented marks - 2160x3840.png'
have = sorted(os.listdir(NA))
want = sorted([P + a for a, _ in MOVES] + [P + s for s in STAY] + [BPIC])
assert have == want, ('not-approved/BD195 is not as expected', set(have) ^ set(want))
assert not os.path.exists(D), 'BD195/ is there already'
assert sha(NA + '/' + BPIC) == sha(MAIN_AP + '/' + BPIC), 'version B in the pack is not the picture approved in the main repo'
def git(*a):
    print('git', ' '.join(x.replace(REPO + '/', '') for x in a)[:230])
    if not DRY: subprocess.run(['git', '-C', REPO] + list(a), check=True)
if not DRY: os.makedirs(D)
git('mv', NA + '/' + BPIC, AP + '/' + BPIC)
for a, b in MOVES: git('mv', NA + '/' + P + a, D + '/' + P + b)
if DRY: print('dry: nothing done;', len(MOVES), 'to BD195/,', len(STAY), 'stay, 1 to approved/'); sys.exit(0)
# the approved folder's checksum list, from the main repo
shutil.copy2(MAIN_AP + '/MANIFEST.sha256', AP + '/MANIFEST.sha256')
# the view files as the view tools wrote them on the approved front (11 files)
vf = sorted(os.listdir(VW)); assert len(vf) == 11, vf
for f in vf:
    assert os.path.exists(D + '/' + f), 'a view file has a name the pack has not: ' + f
    shutil.copy2(VW + '/' + f, D + '/' + f)
# the two frame masks must still be the masks the numbers and curves were made from (as collect.py checks)
import json
lm = json.load(open(D + '/' + P + 'landmarks.json'))
chk = {m['view']: m for m in lm['mask_checks']}
for v, name in (('front', 'approved picture outline mask - 2160x3840.png'), ('side', 'side view outline mask - 2160x3840.png')):
    src = np.array(Image.open(lm['files'][v]['mask']).convert('L')); got = np.array(Image.open(D + '/' + P + name))
    assert src.shape == got.shape and (src == got).all(), v + ': the mask in the pack is not the mask landmarks.json names'
    n = int((got >= 128).sum()); assert n == chk[v]['mask_px'], (v, n, chk[v]['mask_px'])
    print(v, 'mask: same pixels as', lm['files'][v]['mask'], '|', n, 'px at 128 or more, as landmarks.json says')
print('BD195/:', len(os.listdir(D)), 'files | not-approved/BD195/:', len(os.listdir(NA)), 'files | approved/:', len(glob.glob(AP + '/*.png')), 'PNGs')
