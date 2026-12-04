"""Before and after of each mended place, at 400 %, two windows per place where the fault was strongest.
  python3 mend_look.py CODE...   -> ../CODE/look/mend_<n>_<k>_400.png  (top: before | after; below: approved enlarged plainly | changed pixels in red; nearest-neighbour zoom)
Reads ../CODE/work/before_mend/ and ../CODE/out/. Writes only into ../CODE/look/."""
import sys, os, json, glob
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hires as h, noblend as nb
Z, S = 4, 120
for code in sys.argv[1:]:
    jobs = json.load(open(h.MEND_P))[code]
    pat = "*front view at rendered resolution*x*.png"
    new = h.rd(glob.glob(os.path.join(h.OUT, code, "out", pat))[0])
    old = h.rd(glob.glob(os.path.join(h.OUT, code, "work", "before_mend", pat))[0])
    m8 = cv2.imread(nb.files(code)[1], cv2.IMREAD_GRAYSCALE)
    A8 = h.rd(h.approved_path(code))
    lo, hi = nb.local_range(A8, (new.shape[1], new.shape[0]))
    U8 = np.clip(h.up(A8.astype(np.float32), (new.shape[1], new.shape[0])) + 0.5, 0, 255).astype(np.uint8)
    for n, j in enumerate(jobs, 1):
        if j.get("mend") != "held solve":
            continue
        x0, y0, x1, y1 = j["box"]
        over, under = nb.beyond(old[y0:y1, x0:x1], lo[y0:y1, x0:x1], hi[y0:y1, x0:x1])
        e = (np.maximum(over, under) * (m8[y0:y1, x0:x1] <= 1)).astype(np.float32)
        e = cv2.boxFilter(np.maximum(e - 10, 0), -1, (61, 61), normalize=False)
        for k in range(1, 3):
            cy, cx = np.unravel_index(int(e.argmax()), e.shape)
            if e[cy, cx] <= 0 and k > 1:
                break
            e[max(0, cy - S):cy + S, max(0, cx - S):cx + S] = -1
            X = int(min(max(0, x0 + cx - S // 2), new.shape[1] - S)); Y = int(min(max(0, y0 + cy - S // 2), new.shape[0] - S))
            z = lambda P: cv2.resize(P[Y:Y + S, X:X + S], None, fx=Z, fy=Z, interpolation=cv2.INTER_NEAREST)
            mark = np.full_like(new, 255); chg = (old != new).any(axis=2); mark[chg] = (200, 30, 30); mark[(m8 >= 128) & ~chg] = 205; mark[(m8 >= 128) & chg] = (120, 20, 20)
            bar = np.full((S * Z, 6, 3), 255, np.uint8)
            row = np.vstack([np.hstack([z(old), bar, z(new)]), np.full((6, 2 * S * Z + 6, 3), 255, np.uint8), np.hstack([z(U8), bar, z(mark)])])
            head = np.full((22, row.shape[1], 3), 20, np.uint8)
            cv2.putText(head, f"{code} hi-res box [{X}, {Y}, {X+S}, {Y+S}] at {Z*100} %: top: before the mend | after. Below: the approved picture enlarged plainly | changed pixels red (grey = inside half cover)", (4, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (230, 230, 230), 1, cv2.LINE_AA)
            p = os.path.join(h.OUT, code, "look", f"mend_{n}_{k}_{Z*100}.png")
            cv2.imwrite(p, cv2.cvtColor(np.vstack([head, row]), cv2.COLOR_RGB2BGR))
            print(p, [X, Y, X + S, Y + S], "px changed in window", int((old[Y:Y+S, X:X+S] != new[Y:Y+S, X:X+S]).any(axis=2).sum()))
