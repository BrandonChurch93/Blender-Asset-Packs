"""Lead: one sheet for Brandon: the three mended edges of the high-resolution fronts, before, after and the approved picture enlarged plainly.
  python3 edge_sheet.py            (reads the final files in mw/hires/<CODE>/out/ and the before copies in second/mendcheck/before/)
  python3 edge_sheet.py --trial    (after = the lead's trial arrays, for the layout only)"""
import sys, glob, os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/home/user/workspace/mw/hires/tools')
import hires as h
trial = '--trial' in sys.argv
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
f_t = ImageFont.truetype(FB, 30); f_s = ImageFont.truetype(F, 20); f_l = ImageFont.truetype(FB, 20)
places = [('SW127', 'S4 Prism scimitar: lower edge of the bottom heart crystal', [1702, 6070, 1772, 6126], 9),
          ('BD77', 'B5 Harp great bow: lower edge of the bottom scroll', [2470, 6068, 2590, 6138], 6),
          ('TR94', "T5 Strongman's great mallet: left flank of the lower end", [1582, 6012, 1672, 6082], 7)]
BG = (18, 18, 20); FG = (236, 236, 236); DIM = (170, 170, 174)
rows = []
for code, title, (x0, y0, x1, y1), Z in places:
    B = '/home/user/workspace/mw/hires/second/mendcheck/before/%s/' % code
    before = h.rd(glob.glob(B + '*front view at rendered resolution*x*.png')[0])
    if trial:
        d = np.load('%s_f.npz' % code); ox, oy = d['off']; after = before.copy(); a = d['held']; after[oy:oy + a.shape[0], ox:ox + a.shape[1]] = a
    else:
        after = h.rd(glob.glob('/home/user/workspace/mw/hires/%s/out/*front view at rendered resolution*x*.png' % code)[0])
    A8 = h.rd(h.approved_path(code)); HH, HW = before.shape[:2]
    # plain enlargement of a window only (with margin), on the 3:5 grid
    fx0, fy0 = (int(x0 * 0.6) - 12) // 3 * 3, (int(y0 * 0.6) - 12) // 3 * 3; fx1, fy1 = fx0 + ((int((x1 - x0) * 0.6) + 30) // 3 + 1) * 3, fy0 + ((int((y1 - y0) * 0.6) + 30) // 3 + 1) * 3
    U = np.clip(h.up(A8[fy0:fy1, fx0:fx1].astype(np.float32), ((fx1 - fx0) * 5 // 3, (fy1 - fy0) * 5 // 3)) + 0.5, 0, 255).astype(np.uint8)
    ux, uy = fx0 * 5 // 3, fy0 * 5 // 3
    panes = [('Before the mend', before[y0:y1, x0:x1]), ('After the mend (the file in the pack)', after[y0:y1, x0:x1]), ('Approved picture, enlarged plainly', U[y0 - uy:y1 - uy, x0 - ux:x1 - ux])]
    tiles = [(n, cv2.resize(p, None, fx=Z, fy=Z, interpolation=cv2.INTER_NEAREST)) for n, p in panes]
    rows.append((title + '  (%d %% of the high-resolution file)' % (Z * 100), tiles, int((before[y0:y1, x0:x1] != after[y0:y1, x0:x1]).any(axis=2).sum())))
gap = 16; pad = 28
W = max(sum(t.shape[1] for _, t in tiles) + gap * (len(tiles) - 1) for _, tiles, _ in rows) + 2 * pad
Hh = pad + 46 + 34 + sum(40 + 30 + tiles[0][1].shape[0] + 26 for _, tiles, _ in rows) + pad
S = Image.new('RGB', (W, Hh), BG); D = ImageDraw.Draw(S)
D.text((pad, pad - 6), 'High-resolution fronts: the three edges that were mended', font=f_t, fill=FG)
D.text((pad, pad + 38), 'Each small square is one pixel of the 3600x6400 file. Nothing else in any picture was changed.', font=f_s, fill=DIM)
y = pad + 46 + 34 + 10
for title, tiles, n in rows:
    D.text((pad, y), title, font=f_l, fill=FG); y += 36
    x = pad
    for name, t in tiles:
        D.text((x, y), name, font=f_s, fill=DIM); S.paste(Image.fromarray(t), (x, y + 30)); x += t.shape[1] + gap
    y += 30 + tiles[0][1].shape[0] + 30
out = 'trial_edge_sheet.png' if trial else '/home/user/workspace/mw/hires/proof/out/Fantasy RPG Weapon Pack 2 - high-resolution fronts edge mend before and after - %dx%d.png' % (W, Hh)
S.save(out); print(out, S.size)
