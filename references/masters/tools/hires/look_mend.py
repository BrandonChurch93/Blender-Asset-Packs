"""Look tiles of the three mended boxes: before the mend / now / the approved picture enlarged plainly.
Usage: python3 look_mend.py CODE   -> <CODE>/look/<CODE>_look_mend_now_<n>.jpg (rows top to bottom: before, now, plain), 5 times size, nearest.
Reads only; writes only into <CODE>/look/."""
import sys, os, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hires as h, noblend as nb, final as f
code = sys.argv[1]
A8, alpha8, tall = h.load_weapon(code)
pic, msk, cls = nb.files(code)
H8 = h.rd(pic); old = h.rd(f.before_file(code, pic))
x0, y0, x1, y1 = f.mend_entries(code, "held solve")[0]["box"]
HH, HW = H8.shape[:2]
U8 = np.clip(h.up(A8.astype(np.float32), (HW, HH)) + 0.5, 0, 255).astype(np.uint8)
ch = (H8[y0:y1, x0:x1] != old[y0:y1, x0:x1]).any(axis=2).astype(np.float32)
W, Hh, Z = 240, 120, 5
dens = cv2.boxFilter(ch, -1, (W, Hh), normalize=False, borderType=cv2.BORDER_CONSTANT)
out = []
for n in range(3):
    cy, cx = np.unravel_index(int(dens.argmax()), dens.shape)
    if dens[cy, cx] < 50: break
    wx = int(np.clip(x0 + cx - W // 2, 0, HW - W)); wy = int(np.clip(y0 + cy - Hh // 2, 0, HH - Hh))
    rows = [cv2.resize(P[wy:wy + Hh, wx:wx + W], (W * Z, Hh * Z), interpolation=cv2.INTER_NEAREST) for P in (old, H8, U8)]
    sep = np.full((6, W * Z, 3), 255, np.uint8)
    img = np.vstack([rows[0], sep, rows[1], sep, rows[2]])
    p = os.path.join(h.OUT, code, "look", f"{code}_look_mend_now_{n + 1}.jpg")
    cv2.imwrite(p, img[:, :, ::-1] if getattr(h, "RGB", True) else img, [cv2.IMWRITE_JPEG_QUALITY, 93])
    print(p, "window", [wx, wy, wx + W, wy + Hh], "changed px in it", int(dens[cy, cx]))
    dens[max(0, cy - Hh):cy + Hh, max(0, cx - W):cx + W] = 0
