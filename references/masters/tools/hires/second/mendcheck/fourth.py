#!/usr/bin/env python3
"""Is there a fourth weapon with the fault of BD77 / SW127 / TR94 (a hard black saw-tooth on the cut-out line with pale dots
on the ground side of it)? My own form of the pair test, over all 19, whole picture, in cells of 100 hi-res px (each cell
counted with 20 px more on every side, so that a cluster on a cell border is not split).
  S30  speck on the ground side: outline mask under 128, more than 30 levels beyond the approved picture's lowest and highest
       within one frame pixel (3 x 3), and more than 30 further from the ground than a blend by the mask allows
       (S30p the paler ones, S30d the darker ones)
  K    pixel at exactly 0,0,0 where the plain enlargement (Lanczos, 4 lobes) is over 8 in some channel, within 4 px of the
       half-cover line of the outline mask on either side (black inside the weapon, far from the cut-out line, is not counted;
       Kall counts those too)
  D30  tooth: weapon side (mask 128 or more) within 4 px of the ground side, more than 30 levels darker than the approved
       picture's lowest within one frame pixel
A cell FIRES (the pair) when S30 >= 1 and K >= 1; STRONG when S30 >= 5 and K >= 5. Cells with S30 >= 5 and K = 0 are listed
apart as "specks only". Pictures: before/ (the 2:16 AM files); with --now also the files in out/.
  python3 fourth.py [--now] [CODE...]  -> results/fourth.json (fourth_now.json), one line per weapon and firing cell. Reads only."""
import sys, os, json, numpy as np, cv2
a = sys.argv[1:]; now = "--now" in a; codes = [c for c in a if not c.startswith("--")]; sys.argv = sys.argv[:1]
import mendcheck as mc
BOXES = {"SW127": [1515, 5945, 1995, 6147], "BD77": [2243, 5901, 2669, 6147], "TR94": [1500, 5890, 2160, 6165]}
CELL, PAD = 100, 20
codes = codes or sorted(os.listdir(mc.HERE + "before/")); codes = [c for c in codes if os.path.isdir(mc.HERE + "before/" + c)]
res = {}
for code in codes:
    pb, mb, cb = mc.three((mc.HIRES + code + "/out/") if now else (mc.HERE + "before/" + code + "/"))
    P = mc.rgb(pb); M = mc.grey(mb); Ap = mc.rgb(mc.approved_file(code))
    tall = P.shape[0] > P.shape[1]
    if Ap.shape[0] * 5 != P.shape[0] * 3:                      # BD201 lies on its side
        raise SystemExit("%s: approved %s against hi-res %s" % (code, Ap.shape, P.shape))
    lo, hi = mc.local_range(Ap); bey = mc.beyond_range(P, lo, hi)
    Pi = P.astype(np.int16); G = mc.G8.astype(np.int16); m = M.astype(np.float32) / 255.0
    ex = np.full(P.shape[:2], -1e9, np.float32); pal = np.zeros(P.shape[:2], np.float32)
    for c in range(3):
        d = (Pi[..., c] - G[c]).astype(np.float32)
        np.maximum(ex, d - m * (255.0 - G[c]), out=ex); np.maximum(ex, -d - m * G[c], out=ex); pal += d
    S = (M < 128) & (bey > 30) & (ex > 30); Sp = S & (pal > 0); Sd = S & (pal <= 0)
    U = np.clip(cv2.resize(Ap.astype(np.float32), (P.shape[1], P.shape[0]), interpolation=cv2.INTER_LANCZOS4) + 0.5, 0, 255).astype(np.uint8)
    Kall = (P == 0).all(axis=2) & (U.max(axis=2) > 8)
    HH, HW = P.shape[:2]; fy = (np.arange(HH) * 3 // 5)[:, None]; fx = (np.arange(HW) * 3 // 5)[None, :]
    dark = np.zeros(P.shape[:2], np.int16)
    for c in range(3): np.maximum(dark, lo[..., c][fy, fx].astype(np.int16) - Pi[..., c], out=dark)
    near = cv2.dilate((M < 128).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    D = (M >= 128) & near & (dark > 30)
    K = Kall & near & (cv2.dilate((M >= 128).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0)
    def win(X):
        return cv2.boxFilter(X.astype(np.float32), -1, (CELL + 2 * PAD, CELL + 2 * PAD), normalize=False, borderType=cv2.BORDER_CONSTANT)
    wS, wSp, wK, wD = win(S), win(Sp), win(K), win(D)
    bx = BOXES.get(code); cells = []
    for cy in range(CELL // 2, HH, CELL):
        for cx in range(CELL // 2, HW, CELL):
            s, k, dd = int(round(wS[cy, cx])), int(round(wK[cy, cx])), int(round(wD[cy, cx]))
            if s >= 1 and (k >= 1 or s >= 5):
                box = [cx - CELL // 2, cy - CELL // 2, cx + CELL // 2, cy + CELL // 2]
                inside = bool(bx and box[2] + PAD > bx[0] and box[0] - PAD < bx[2] and box[3] + PAD > bx[1] and box[1] - PAD < bx[3])
                cells.append(dict(cell=box, kind="STRONG" if s >= 5 and k >= 5 else ("pair" if k >= 1 else "specks only"), S30=s, S30_paler=int(round(wSp[cy, cx])), K=k, D30=dd, touches_the_named_box=inside))
    def top(w, n=3):
        g = w[CELL // 2::CELL, CELL // 2::CELL]; o = np.argsort(-g, axis=None)[:n]
        return [dict(cell=[int(i % g.shape[1]) * CELL, int(i // g.shape[1]) * CELL, int(i % g.shape[1]) * CELL + CELL, int(i // g.shape[1]) * CELL + CELL], n=int(round(g.flat[i]))) for i in o if g.flat[i] > 0]
    out_c = [c for c in cells if not c["touches_the_named_box"]]
    r = dict(K_anywhere=int(Kall.sum()), strong_cells_outside=sum(c["kind"] == "STRONG" for c in out_c), pair_cells_outside=sum(c["kind"] == "pair" for c in out_c), specks_only_cells_outside=sum(c["kind"] == "specks only" for c in out_c),
             strong_cells_in_box=sum(c["kind"] == "STRONG" and c["touches_the_named_box"] for c in cells), S30=int(S.sum()), S30_paler=int(Sp.sum()), S30_darker=int(Sd.sum()), S30_at_mask_0_or_1=int((S & (M <= 1)).sum()), K=int(K.sum()), D30=int(D.sum()), named_box=bx,
             cells_that_fire=len(cells), cells_that_fire_outside_the_named_box=sum(not c["touches_the_named_box"] for c in cells), cells=cells,
             cells_with_most_S30=top(wS), cells_with_most_K=top(wK), cells_with_most_D30=top(wD))
    res[code] = r
    print("%-7s S30 %4d (paler %d; at mask 0 or 1: %d)  K %4d (anywhere %d)  D30 %4d | outside the named box: STRONG %d, pair %d, specks only %d | in the box: STRONG %d" % (
        code, r["S30"], r["S30_paler"], r["S30_at_mask_0_or_1"], r["K"], r["K_anywhere"], r["D30"], r["strong_cells_outside"], r["pair_cells_outside"], r["specks_only_cells_outside"], r["strong_cells_in_box"]), flush=True)
    for c in sorted(out_c, key=lambda c: -min(c["S30"], max(c["K"], 0.5)))[:8]:
        print("        %-11s cell %s  S30 %d (paler %d)  K %d  D30 %d" % (c["kind"], c["cell"], c["S30"], c["S30_paler"], c["K"], c["D30"]), flush=True)
    json.dump(res, open(mc.HERE + "results/fourth%s.json" % ("_now" if now else ""), "w"), indent=1)
