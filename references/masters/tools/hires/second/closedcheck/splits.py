"""what the plain 2 px closing does to the real openings (no guard): per opening that ends as more than one hole, the pieces and where the deep pixels go"""
import sys, glob, json, numpy as np, cv2
sys.path.insert(0, '/home/user/workspace/mw/hires/tools'); import closed as C
HI = '/home/user/workspace/mw/hires/'; out = {}
for code in sys.argv[1:]:
    pm = [p for p in glob.glob(HI + code + '/out/* front view outline mask* - *.png') if 'closed for tracing' not in p][0]
    plain = cv2.imread(pm, 0); b0 = plain >= 128; adds = C.closing_adds(b0, 2)
    nB, labB, stB, holeB, areaB, deepB, depth = C._holes(b0); realB = holeB & (deepB > 2.0001)
    nA, labA, stA = C._groups((~(b0 | adds)).astype(np.uint8), 4)
    parent = np.zeros(nA, np.int64); parent[labA.ravel()] = labB.ravel(); areaA = stA[:, 4]
    deepm = (depth > 2.0001) & realB[labB]; dk = np.bincount(labA[deepm], minlength=nA)      # deep px per after group
    kids = np.bincount(parent[1:], minlength=nB); rows = []
    for i in np.nonzero(realB & (kids != 1))[0]:
        ks = [k for k in np.nonzero(parent == i)[0] if k]; ks.sort(key=lambda k: -areaA[k])
        rows.append(dict(box=C._box(stB, i), px=int(areaB[i]), deepest=round(float(deepB[i]), 2), pieces=[(int(areaA[k]), int(dk[k])) for k in ks], with_deep=sum(1 for k in ks if dk[k] > 0)))
    out[code] = rows
    true = [r for r in rows if r['with_deep'] > 1]
    print(code, 'real openings', int(realB.sum()), '| cut by the plain closing', len(rows), '| of them with deep px in more than one piece', len(true), '| only shallow pieces cut off the rim', len(rows) - len(true))
    for r in rows: print('   ', r['box'], r['px'], 'px deepest', r['deepest'], 'pieces (px, deep px):', r['pieces'][:6])
json.dump(out, open(HI + 'second/closedcheck/splits_plain_closing.json', 'w'), indent=1)
