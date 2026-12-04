"""Cut the pot-helmet goblin (third from the left) out of GB1 take 3, as the design reference
for the Tripo format test. Take 3 is the model's own output, before the scale fix made the row smaller,
so the goblin has more pixels here. Fragments of the neighbours at the crop's edges are painted out."""
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
SRC = "gen/take3/GB1-take3.png"
S, Y0, E, Y1 = 1255, 371, 1739, 1160
M = 44
im = Image.open(SRC).convert("RGB")
box = (S - M, Y0 - M, E + M, Y1 + M + 16)
c = im.crop(box); a = np.asarray(c).astype(np.float32)
bg = np.median(a.reshape(-1, 3), axis=0)
sat = a.max(2) - a.min(2); diff = np.abs(a - bg).max(2)
fg = ndi.binary_closing((sat > 20) | (diff > 30), iterations=2)
lab, n = ndi.label(fg)
sizes = ndi.sum(fg, lab, range(1, n + 1)); big = 1 + int(np.argmax(sizes))
wipe = np.zeros(fg.shape, bool)
for i in range(1, n + 1):
    if i == big: continue
    ys, xs = np.where(lab == i)
    if xs.min() <= 2 or xs.max() >= a.shape[1] - 3:
        wipe |= (lab == i); print("painted out", i, int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max()), len(xs))
wipe = ndi.binary_dilation(wipe, iterations=6)
bgmask = ~ndi.binary_dilation(fg, iterations=4)
num = np.stack([ndi.gaussian_filter(a[..., k] * bgmask, 25) for k in range(3)], -1)
den = ndi.gaussian_filter(bgmask.astype(np.float32), 25)[..., None] + 1e-6
out = a.copy(); out[wipe] = (num / den)[wipe]
o = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
o.save("view/tripo-ref-goblin3-clean.jpg", quality=93)
o2 = o.resize((o.size[0] * 2, o.size[1] * 2), Image.LANCZOS)
o2.save("tripo/ref/GB1-goblin3-brute.jpg", quality=95)
print("crop", box, o.size, "->", o2.size)
