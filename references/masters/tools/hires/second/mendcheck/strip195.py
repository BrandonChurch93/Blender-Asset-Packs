#!/usr/bin/env python3
"""BD195A/B outline mask, box [2084,3415,2096,3592]: does the mend do what its words say, and no more?
Words (mask_mend.py): inside the box, wherever the mask and the plainly enlarged cover lie on different sides of half cover,
the mask takes the enlarged cover's value; everything else byte for byte. I enlarge the cover myself, two ways. Reads only."""
import sys, os, glob, json, numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; BOX = [2084, 3415, 2096, 3592]; out = {}
al = np.asarray(Image.open("/home/user/workspace/mw/BD195/final_alpha.png").convert("L"))
for code in ("BD195A", "BD195B"):
    f = [p for p in glob.glob(HERE + "before/%s/*.png" % code) if "outline mask" in p and "closed" not in p][0]
    a = np.asarray(Image.open(f)); b = np.asarray(Image.open("/home/user/workspace/mw/hires/%s/out/%s" % (code, os.path.basename(f))))
    r = dict(cover_size=list(al.shape[::-1]), mask_size=list(a.shape[::-1]))
    x0, y0, x1, y1 = BOX
    for nm, E in (("bicubic (OpenCV), the maker's way", np.clip(cv2.resize(al.astype(np.float32), a.shape[::-1], interpolation=cv2.INTER_CUBIC) + 0.5, 0, 255).astype(np.uint8)),
                  ("bicubic (Pillow)", np.asarray(Image.fromarray(al).resize(a.shape[::-1], Image.BICUBIC))),
                  ("Lanczos (Pillow)", np.asarray(Image.fromarray(al).resize(a.shape[::-1], Image.LANCZOS)))):
        mine = a.copy(); sub = mine[y0:y1, x0:x1]; e = E[y0:y1, x0:x1]; dis = (sub >= 128) != (e >= 128); sub[dis] = e[dis]
        left = ((b[y0:y1, x0:x1] >= 128) != (e >= 128))
        r[nm] = dict(px_my_own_mend_changes=int((mine != a).sum()), px_where_my_mend_differs_from_the_file=int((mine != b).sum()), largest_difference=int(np.abs(mine.astype(int) - b.astype(int)).max()),
                     px_in_the_box_still_on_the_other_side_of_half_cover_than_the_enlarged_cover=int(left.sum()))
    out[code] = r; print(code, json.dumps(r))
    if code == "BD195A":
        # the half-cover line along the chime's left side in the box: per row, the leftmost column at half cover or more
        for nm, m in (("before", a), ("now", b)):
            w = m[y0:y1, x0:x1] >= 128; first = w.argmax(axis=1) + x0; runs = np.unique(first, return_counts=True)
            gaps = int(sum(((w[i, int(w[i].argmax()):] == 0).any()) for i in range(w.shape[0])))
            print("  %s: leftmost column at half cover per row: %s; rows with a gap under half cover to the right of it inside the box: %d; steps of that edge from row to row: %d" % (
                nm, dict(zip(runs[0].tolist(), runs[1].tolist())), gaps, int((np.diff(first) != 0).sum())))
json.dump(out, open(HERE + "results/strip195.json", "w"), indent=1)
