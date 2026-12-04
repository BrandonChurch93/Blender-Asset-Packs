"""BD195 Eclipse staff: a squeezed guide to the side view, made by script from version B. No picture call.
On the lead's order of 1:46 AM MT, Dec 4, 2026. bardic_worker's own file; not a shared tool.

  python3 BD195/make_guide.py [k]        (run from mw/views; k defaults to 0.10)

What it does, row by row (every row keeps its height):
- what is round about the long axis stays as it is: the pixels within the round part's half-width r of the axis (r left and
  right of the axis, read from the front's cut-out mask as the run of weapon pixels through the axis; r = 0 above the block
  where the arm joins, that is for the whole head);
- everything farther from the axis than r is pulled in to k of its distance: x' = axis + sign(dx) * (min(|dx|, r) + k * max(|dx| - r, 0)).
- the four marks on the upper shaft are covered with the shaft's own plain wood: each marked row gets, in the marks' columns,
  a blend of the nearest plain row above and the nearest plain row below (rows of the same shaft, same columns).
This is the flat head as if turned about 84 degrees (k = 0.10 is the cosine of 84.3 degrees), not a true 90 degree view,
and it knows nothing about thickness. It is a guide for the picture model, not a view.
Writes BD195/guide_k010.png (2160x3840), BD195/guide_ref.jpg (1152x2048, the reference for the call) and prints what it did.
"""
import sys, cv2, numpy as np
D = '/home/user/workspace/mw/BD195/'
F = D + 'Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff final picture with invented marks - 2160x3840.png'
V = '/home/user/workspace/mw/views/BD195/'
k = float(sys.argv[1]) if len(sys.argv) > 1 else 0.10
AXIS = 1078                      # middle of the shaft (shaft cols 1021 to 1135, collars 992 to 1164)
ROUND_FROM = 1682                # first row of the brass ring over the block where the arm joins; above it r = 0
BLOCK = (1700, 1816, 62, 64)     # rows where the arm is joined to the block: half-widths fixed to the block's own (left, right)
CAP = 95                         # no round part is wider than 2 x 95 px (widest collar 182 px)
G = np.array([110, 110, 112], np.uint8)

img = cv2.cvtColor(cv2.imread(F), cv2.COLOR_BGR2RGB); H, W = img.shape[:2]
alpha = cv2.imread(D + 'final_alpha.png', cv2.IMREAD_UNCHANGED)
if alpha.ndim == 3: alpha = alpha[:, :, -1]
m = alpha > 127

# 1. plain band: cover the marks
x0, x1, y0, y1 = 1036, 1121, 2190, 2712
box = img[y0:y1, x0:x1 + 1].astype(int)
pale = (box[:, :, 0] > 105) & (box[:, :, 1] > 85)                 # the pale inlay against dark red-brown wood
marked = pale.any(1); marked = np.convolve(marked.astype(int), np.ones(11, int), 'same') > 0     # 5 rows of margin
plain = np.where(~marked)[0]; out_band = img.copy(); n_rows = 0
for i in np.where(marked)[0]:
    up = plain[plain < i]; dn = plain[plain > i]
    if len(up) and len(dn):
        a, b = up[-1], dn[0]; t = (i - a) / float(b - a)
        row = (1 - t) * img[y0 + a, x0:x1 + 1].astype(float) + t * img[y0 + b, x0:x1 + 1].astype(float)
    else:
        row = img[y0 + (up[-1] if len(up) else dn[0]), x0:x1 + 1].astype(float)
    out_band[y0 + i, x0:x1 + 1] = np.round(row).astype(np.uint8); n_rows += 1
left = out_band[y0:y1, x0:x1 + 1].astype(int); pale_left = int(((left[:, :, 0] > 105) & (left[:, :, 1] > 85)).sum())
print('marks covered: %d rows of %d-%d in cols %d-%d; pale pixels before %d, after %d' % (n_rows, y0, y1 - 1, x0, x1, int(pale.sum()), pale_left))
img = out_band

# 2. half-widths of the round parts per row
rL = np.zeros(H); rR = np.zeros(H); known = np.zeros(H, bool)
for r in range(ROUND_FROM, H):
    row = m[r]
    if not row[AXIS]: continue
    l = AXIS
    while l > 0 and row[l - 1]: l -= 1
    q = AXIS
    while q < W - 1 and row[q + 1]: q += 1
    rL[r] = min(AXIS - l, CAP); rR[r] = min(q - AXIS, CAP); known[r] = True
rL[BLOCK[0]:BLOCK[1]] = BLOCK[2]; rR[BLOCK[0]:BLOCK[1]] = BLOCK[3]
last = np.where(m.any(1))[0][-1]
print('round rows %d-%d; rows without weapon on the axis there: %d' % (ROUND_FROM, last, int((~known[ROUND_FROM:last + 1]).sum())))

# 3. pull in
blur = cv2.blur(img, (int(round(1 / k)), 1))                         # each guide pixel outside r stands for 1/k front pixels
xs = np.arange(W, dtype=np.float32)[None, :].repeat(H, 0); dx = xs - AXIS
r = np.where(dx < 0, rL[:, None], rR[:, None]).astype(np.float32); adx = np.abs(dx)
inside = adx <= r
src = AXIS + np.sign(dx) * np.where(inside, adx, r + (adx - r) / k)
ys = np.arange(H, dtype=np.float32)[:, None].repeat(W, 1)
far = cv2.remap(blur, src.astype(np.float32), ys, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=tuple(int(v) for v in G))
guide = np.where(inside[:, :, None], img, far)
name = 'guide_k%03d' % int(round(k * 100))
cv2.imwrite(V + name + '.png', cv2.cvtColor(guide, cv2.COLOR_RGB2BGR))
cv2.imwrite(V + 'guide_ref.jpg' if abs(k - 0.10) < 1e-9 else V + name + '_ref.jpg', cv2.cvtColor(cv2.resize(guide, (1152, 2048), interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 95])
gm = np.abs(guide.astype(int) - G.astype(int)).max(2) > 12; rr = np.where(gm.any(1))[0]; cc = np.where(gm.any(0))[0]
print('%s.png: weapon rows %d-%d, cols %d-%d (width %d px); front rows %d-%d' % (name, rr[0], rr[-1], cc[0], cc[-1], cc[-1] - cc[0] + 1, np.where(m.any(1))[0][0], last))
