#!/usr/bin/env python3
"""Byte-for-byte proof: sha256 of every picture, outline mask and closed mask in mw/hires/<CODE>/out/ against before/SHA256SUMS.txt.
For each file that differs: how many pixels differ, where (box), and for a mask how the values moved and how many cross half cover.
  python3 same17.py     -> results/same17.json and one line per file that differs. Reads only outside this folder."""
import os, sys, json, hashlib, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; HIRES = "/home/user/workspace/mw/hires/"
STRIP = [2084, 3415, 2096, 3592]          # box of record for the BD195A/B outline mask (mw/hires/mend.json)
NARROW = [2089, 3423, 2090, 3584]         # the narrower box the lead named first
BOX = {"SW127": [1515, 5945, 1995, 6147], "BD77": [2243, 5901, 2669, 6147], "TR94": [1500, 5890, 2160, 6165]}
def sha(p):
    h = hashlib.sha256(); h.update(open(p, "rb").read()); return h.hexdigest()
def inb(x, y, b): return (x >= b[0]) & (x < b[2]) & (y >= b[1]) & (y < b[3])
res = dict(files=0, same=0, differ=[], missing=[]); per = {}
for line in open(HERE + "before/SHA256SUMS.txt"):
    h0, rel = line.rstrip("\n").split("  ", 1); code, name = rel.split("/", 1)
    if not name.endswith(".png"): continue
    res["files"] += 1; p = HIRES + code + "/out/" + name
    kind = "closed mask" if "closed for tracing" in name else ("outline mask" if "outline mask" in name else "picture")
    if not os.path.exists(p): res["missing"].append(rel); continue
    assert sha(HERE + "before/" + rel) == h0, "my own before copy changed: " + rel
    h1 = sha(p); per.setdefault(code, {})[kind] = "same" if h1 == h0 else "DIFFERS"
    if h1 == h0: res["same"] += 1; continue
    a = np.asarray(Image.open(HERE + "before/" + rel)); b = np.asarray(Image.open(p))
    d = dict(code=code, kind=kind, sha256_before=h0, sha256_now=h1, mode=[Image.open(HERE + "before/" + rel).mode, Image.open(p).mode], size_same=a.shape == b.shape)
    df = (a != b) if a.ndim == 2 else (a != b).any(axis=2); ys, xs = np.nonzero(df)
    d.update(px_differ=int(df.sum()), box_of_the_differing_px=[int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1] if len(xs) else None)
    if kind != "picture":
        av = a[ys, xs].astype(int); bv = b[ys, xs].astype(int)
        d.update(outside_box_of_record=int((~inb(xs, ys, STRIP)).sum()), outside_the_narrower_box=int((~inb(xs, ys, NARROW)).sum()), raised=int((bv > av).sum()), lowered=int((bv < av).sum()),
                 crossed_up_to_half_cover_or_more=int(((av < 128) & (bv >= 128)).sum()), crossed_down_under_half_cover=int(((av >= 128) & (bv < 128)).sum()),
                 was_0_before=int((av == 0).sum()), is_0_now=int((bv == 0).sum()), is_255_now=int((bv == 255).sum()), largest_rise=int((bv - av).max()), largest_fall=int((av - bv).max()),
                 columns=sorted(set(int(x) for x in xs)), rows=[int(ys.min()), int(ys.max())],
                 lowered_px=[dict(xy=[int(x), int(y)], before=int(u), now=int(v)) for x, y, u, v in zip(xs, ys, av, bv) if v < u],
                 values_before_hist={str(k): int(n) for k, n in zip(*np.unique(av, return_counts=True))}, values_now_hist={str(k): int(n) for k, n in zip(*np.unique(bv, return_counts=True))},
                 all_px=[[int(x), int(y), int(u), int(v)] for x, y, u, v in zip(xs, ys, av, bv)])
    else:
        bx = BOX.get(code); d.update(outside_the_mended_box=int((~inb(xs, ys, bx)).sum()) if bx else int(df.sum()), mended_box=bx)
    res["differ"].append(d)
res["per_weapon"] = per
json.dump(res, open(HERE + "results/same17.json", "w"), indent=1)
print("%d PNG files in before/SHA256SUMS.txt: %d byte for byte the same in out/, %d differ, %d missing" % (res["files"], res["same"], len(res["differ"]), len(res["missing"])))
for c in sorted(per): print("  %-7s" % c, "  ".join("%s %s" % (k, v) for k, v in sorted(per[c].items())))
for d in res["differ"]:
    print({k: v for k, v in d.items() if k not in ("all_px", "sha256_before")})
