"""After a mend: prove that nothing outside the mended boxes changed. Reads only the out/ files and the copies kept before.
  python3 mend_check.py CODE    -> ../CODE/mend_check.json
Before the rebuild, the three PNGs of ../CODE/out/ must have been copied to ../CODE/work/before_mend/."""
import sys, os, json, glob
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hires as h
for code in sys.argv[1:]:
    boxes = [j["box"] for j in json.load(open(h.MEND_P))[code]]
    od, bd = os.path.join(h.OUT, code, "out"), os.path.join(h.OUT, code, "work", "before_mend")
    res = dict(code=code, boxes=boxes)
    for key, pat in (("picture", "*front view at rendered resolution*x*.png"), ("mask", "*front view outline mask - *x*.png"), ("closed_mask", "*outline mask closed for tracing*x*.png")):
        a = glob.glob(os.path.join(od, pat)); b = glob.glob(os.path.join(bd, pat))
        assert len(a) == 1 and len(b) == 1, (key, a, b)
        assert os.path.basename(a[0]) == os.path.basename(b[0])
        A = cv2.imread(a[0], cv2.IMREAD_UNCHANGED); B = cv2.imread(b[0], cv2.IMREAD_UNCHANGED)
        assert A.shape == B.shape
        d = np.abs(A.astype(np.int16) - B.astype(np.int16))
        ch = d.max(axis=2) > 0 if d.ndim == 3 else d > 0
        inb = np.zeros(ch.shape, bool)
        for x0, y0, x1, y1 in boxes:
            inb[y0:y1, x0:x1] = True
        res[f"{key}_px_changed_in_boxes"] = int((ch & inb).sum()); res[f"{key}_px_changed_outside_boxes"] = int((ch & ~inb).sum())
        res[f"{key}_largest_change"] = int(d.max())
        if ch.any():
            ys, xs = np.nonzero(ch); res[f"{key}_changed_box"] = [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1]
    res["mask_largest_change"] = max(res["mask_largest_change"], res["closed_mask_largest_change"])
    json.dump(res, open(os.path.join(h.OUT, code, "mend_check.json"), "w"), indent=1)
    print(json.dumps(res))
